"""Offline Terminal-Bench checks. Optional Docker limit probe requires a local image."""
import argparse
from collections import Counter, defaultdict
import hashlib
import io
import json
import re
import time
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
import math
import subprocess
import urllib.request
import zipfile
from statistics import stdev


def compare(rows):
    """Binary attempts per task, standard errors expressed in percentage points."""
    n = len(rows)
    if n < 2 or any(not r or set(r) - {0, 1} for r in rows):
        raise ValueError("Need at least two nonempty binary task histories")
    sizes = list(map(len, rows))
    total = sum(sizes)
    rates = [sum(r) / len(r) for r in rows]
    score = sum(map(sum, rows)) / total
    variances = [p * (1-p) / (k-1) if k > 1 else 0
                 for p, k in zip(rates, sizes)]
    upstream = math.sqrt(sum(variances)) / n
    fixed = (math.sqrt(sum(k*k*v for k, v in zip(sizes, variances))) / total
             if min(sizes) > 1 else None)
    task = stdev(rates) / math.sqrt(n) if min(sizes) == max(sizes) else None
    return tuple(100*x if x is not None else None for x in (score, upstream, fixed, task))


CASES = {
    "consistent": [[1]*5]*5 + [[0]*5]*5,
    "singleton": [[1], [0]],
    "balanced": [[1,1,0,0,0], [1]*5],
    "unequal": [[1,1,0,0,0], [1]*10],
}


def check():
    for name, rows in CASES.items():
        print(name, *(round(v, 4) if v is not None else "NA" for v in compare(rows)))
    assert compare(CASES["consistent"])[:3] == (50, 0, 0)
    assert math.isclose(compare(CASES["consistent"])[3], 100/6)
    assert compare(CASES["singleton"])[:3] == (50, 0, None)
    _, a, b, _ = compare(CASES["balanced"])
    assert math.isclose(a, b) and math.isclose(a, 50*math.sqrt(.06))
    score, a, b, _ = compare(CASES["unequal"])
    assert score == 80 and math.isclose(a/b, 1.5)
    for value, expected in [("0", "disabled"), ("67108864", "limited"),
                            ("max", "unlimited")]:
        assert parse_limits("67108864\n"+value) == expected
    for invalid in ("", "max\n0", "67108864\n-1"):
        try:
            parse_limits(invalid)
        except ValueError:
            continue
        raise AssertionError(invalid)


def audit_manifest():
    """Read only the pinned path list. Never extract or run archive code."""
    url = "https://zenodo.org/api/records/25681477/files/tbench_error_bars_code.zip/content"
    with urllib.request.urlopen(url, timeout=30) as response:
        archive = io.BytesIO(response.read(2_000_000))
    with zipfile.ZipFile(archive) as package:
        with package.open("tbench_error_bars_code/CLEAN_TRIAL_FILES.txt") as source:
            data = source.read(5_000_000)
    if hashlib.sha256(data).hexdigest() != (
        "5174a64a3e0c64f296c929dadb5a1b159639f5e1650c122405c825e4e3fa0f90"
    ):
        raise ValueError("Unexpected trial manifest")
    jobs = defaultdict(Counter)
    for path in data.decode().splitlines():
        prefix, submission, job, trial, filename = path.rsplit("/", 4)
        task, sep, suffix = trial.rpartition("__")
        if (prefix != "submissions/terminal-bench/2.0" or filename != "result.json"
                or not (task and sep and suffix)):
            raise ValueError("Unexpected trial path")
        jobs[submission, job][task] += 1
    tasks = set(next(iter(jobs.values())))
    counts = Counter()
    for (submission, job), rows in jobs.items():
        if set(rows) != tasks or set(rows.values()) != {1}:
            raise ValueError("Different task sets or duplicate task within job")
        counts.update((submission, task) for task in rows)
    print(len({s for s, j in jobs}), "submissions,", len(jobs), "jobs,",
          len(tasks), "tasks,", sum(counts.values()), "paths")
    print("attempts per submission-task -> frequency", dict(Counter(counts.values())))
    return tasks, set(data.decode().splitlines())


def audit_tree():
    """Check result paths across the pinned dataset without fetching trial contents."""
    tasks, selected = audit_manifest()
    root = "submissions/terminal-bench/2.0"
    base = ("https://huggingface.co/api/datasets/harborframework/terminal-bench-2-leaderboard/"
            "tree/572b2614be2c0cb2527e14f5b1e4026f1072e6c1/")

    def entries(path, recursive=False):
        url = base + quote(path) + ("?recursive=true&limit=1000" if recursive else "")
        seen = set()
        while url:
            if not url.startswith(base) or url in seen:
                raise ValueError("Invalid pagination")
            seen.add(url)
            for attempt in range(4):
                try:
                    response = urllib.request.urlopen(url, timeout=45)
                    break
                except HTTPError as error:
                    if error.code not in {429, 502, 503, 504} or attempt == 3:
                        raise
                    delay = int(error.headers.get("Retry-After", "300" if error.code == 429 else "5"))
                    print("Retrying after", delay + 2, "seconds", flush=True)
                    time.sleep(delay + 2)
            with response:
                link = response.headers.get("Link", "")
                yield from json.load(response)
            match = re.search(r'<([^>]+)>;\s*rel="next"', link)
            if link and not match:
                raise ValueError("Unrecognized pagination")
            url = match.group(1) if match else None

    def results(folder):
        paths = [e["path"] for e in entries(folder, True)
                 if e["type"] == "file" and e["path"].endswith("/result.json")]
        if len(paths) != len(set(paths)):
            raise ValueError("Duplicate paths")
        return paths

    folders = [e["path"] for e in entries(root) if e["type"] == "directory"]
    if len(set(folders)) != len(folders):
        raise ValueError("Repeated submission")
    patterns = Counter()
    totals = Counter()
    skipped = Counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        for folder, paths in zip(folders, pool.map(results, folders)):
            counts = Counter()
            selected.difference_update(paths)
            for path in paths:
                parts = path.removeprefix(folder + "/").split("/")
                if len(parts) != 3:
                    skipped[len(parts)] += 1
                    continue
                task, sep, suffix = parts[1].rpartition("__")
                if not sep or not suffix or not task:
                    raise ValueError("Unknown task directory " + parts[1])
                counts[task] += 1
            pattern = tuple(sorted(Counter(counts.values()).items()))
            patterns[pattern] += 1
            totals.update(counts.values())
            if pattern != ((5, 89),) or set(counts) != tasks:
                print(folder, pattern, sorted(set(counts)-tasks)[:4], sorted(tasks-set(counts))[:4], flush=True)
    if selected:
        raise ValueError("Selected paths missing from dataset")
    print(len(folders), "folders", patterns, "counts", totals, "other depths", skipped)


def parse_limits(output):
    ram, swap = output.split()
    if ram != str(64*1024**2) or not (swap.isdecimal() or swap == "max"):
        raise ValueError("Unverified cgroup v2 limits")
    return {"0": "disabled", "max": "unlimited"}.get(swap, "limited")


def probe(image):
    if not image or image.startswith("-"):
        raise ValueError("Specify a trusted local image")
    digest = subprocess.check_output(
        ["docker", "image", "inspect", "--format", "{{.Id}}", image],
        text=True, timeout=15).strip()
    if not digest.startswith("sha256:"):
        raise ValueError("Cannot pin image")
    print(digest)
    for label, extra in [("default", []), ("disabled", ["--memory-swap=64m"])]:
        output = subprocess.check_output([
            "docker", "run", "--rm", "--pull=never", "--network=none",
            "--read-only", "--cap-drop=ALL", "--memory=64m", *extra,
            "--entrypoint=cat", digest, "/sys/fs/cgroup/memory.max",
            "/sys/fs/cgroup/memory.swap.max"], text=True, timeout=30)
        state = parse_limits(output)
        print(label, output.split(), state)
        if label == "disabled" and state != "disabled":
            raise RuntimeError("Swap restriction not confirmed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tree", action="store_true", help="audit all Hugging Face result paths online")
    parser.add_argument("--manifest", action="store_true", help="check public Zenodo trial paths online")
    parser.add_argument("--probe", metavar="LOCAL_IMAGE")
    args = parser.parse_args()
    check()
    if args.tree:
        audit_tree()
    elif args.manifest:
        audit_manifest()
    if args.probe:
        probe(args.probe)
