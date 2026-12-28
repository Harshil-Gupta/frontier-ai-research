"""R1 ingestion. Only the pinned numeric results file is requested with --fetch."""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
REV = "ecb39c8a31eb1d043cc3f1c7bfff7bb86aa89778"
RAW_SHA = "0d90262dc5b00f7d72d65492baa7c93ae8383b6dc1a05f11796577bc6a96872f"
URL = (f"https://raw.githubusercontent.com/Arist12/SWE-Gym-Verified/{REV}"
       "/experiments/results/heldout_attempts.jsonl")
CACHE = ROOT.parents[1] / ".local" / "reward-transfer" / (REV + ".json")
ARMS = ("orig", "orig_filter", "clean", "clean_fp")
RUNS = ("base",) + tuple(f"{m}_s{s}" for m in ARMS for s in (1, 2, 3))
SIZES = {"dev100": (100, 4), "v400": (397, 4), "pro": (638, 2)}
FIELDS = {"benchmark", "run", "step", "task_id", "attempt", "resolved", "language"}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(data):
    return (json.dumps(data, sort_keys=True, allow_nan=False, separators=(",", ":")) + "\n").encode()


def utc():
    return datetime.now(timezone.utc).isoformat()


def repository(benchmark, task):
    if benchmark == "pro":
        match = re.fullmatch(r"instance_([A-Za-z0-9_.-]+__[-A-Za-z0-9_.]+?)-[a-f0-9]{40}(?:-[A-Za-z0-9_.-]+)?", task)
    else:
        match = re.fullmatch(r"([A-Za-z0-9_.-]+__[-A-Za-z0-9_.]+)-[0-9]+", task)
    check(match, "unexpected repository ID format in " + benchmark)
    return match.group(1).lower()


def ingest(raw):
    groups = defaultdict(dict)
    meta = {}
    absent = 0
    for index, line in enumerate(raw.splitlines(), 1):
        x = json.loads(line)
        check(isinstance(x, dict) and set(x) == FIELDS, "schema drift at row " + str(index))
        bench, run, step, task, attempt, resolved, lang = (x[k] for k in
            ("benchmark", "run", "step", "task_id", "attempt", "resolved", "language"))
        check(bench in SIZES and run in RUNS and type(step) is int, "run metadata")
        check(step in ((0,) if run == "base" else range(10, 81, 10)), "step")
        check(isinstance(task, str) and 0 < len(task) < 256, "task ID")
        check(type(resolved) in (int, bool) and resolved in (0, 1), "invalid result")
        check(lang in (("python", "go", "js", "ts") if bench == "pro" else (None, "")), "language")
        task_key = digest(task.encode())
        if task_key not in meta:
            meta[task_key] = (bench, digest(repository(bench, task).encode()), lang or "")
        check((meta[task_key][0], meta[task_key][2]) == (bench, lang or ""), "task metadata drift")
        bucket = groups[bench, run, step, task_key]
        if attempt is None or attempt == "":
            absent += 1
            attempt = "missing" + str(len(bucket))
        else:
            check(type(attempt) is int, "index format")
        check(attempt not in bucket, "duplicate explicit attempt")
        bucket[attempt] = int(resolved)
    check(len(raw.splitlines()) == 76032 and absent == 27128, "ledger size or missing index drift")
    rows = []
    for (bench, run, step, task), values in sorted(groups.items()):
        count = SIZES[bench][1]
        check(len(values) == count, "attempts per task")
        indices = {i for i in values if type(i) is int}
        check(indices in (set(), set(range(count)), set(range(1, count+1))), "nonconsecutive attempts")
        rows.append([bench, run, step, task, sum(values.values())])
    check(len({v[1] for v in meta.values() if v[0] == "pro"}) == 11, "unexpected Pro grouping")
    return {"revision": REV, "url": URL, "sha256": digest(raw), "bytes": len(raw),
            "rows": len(raw.splitlines()), "missing": absent, "tasks": meta, "counts": rows}


def acquire():
    with urlopen(URL, timeout=45) as response:
        check(response.geturl() == URL, "redirected")
        data = response.read(24_000_001)
    check(len(data) <= 24_000_000, "unexpected size")
    check(digest(data) == RAW_SHA, "upstream bytes changed")
    return data


def describe(data):
    """Only schema shapes, never row values, repository names or scores."""
    shapes = defaultdict(set)
    for line in data.splitlines():
        row = json.loads(line)
        check(set(row).issubset(FIELDS), "additional fields")
        for field, item in row.items():
            shapes[field].add(type(item).__name__)
        if "benchmark" in row and "task_id" in row:
            b = row["benchmark"]
            check(b in SIZES, "benchmark")
            task = row["task_id"]
            shapes[b + "_id"].add(re.sub(r"[a-zA-Z0-9]+", "X", task))
    for key in sorted(shapes):
        print(key, len(shapes[key]), sorted(shapes[key])[:5])
    print(len(data.splitlines()), len(data), digest(data))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--shapes", action="store_true")
    mode.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    data = acquire()
    if args.shapes:
        describe(data)
    else:
        normalized = ingest(data)
        payload = canonical(normalized)
        if CACHE.exists():
            check(CACHE.read_bytes() == payload, "cache drift")
        else:
            CACHE.parent.mkdir(parents=True, exist_ok=True)
            with CACHE.open("xb") as out:
                out.write(payload)
        print(utc(), normalized["rows"], normalized["sha256"], digest(payload))
