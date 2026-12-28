"""Post hoc identity diagnostic. No raw goal strings or URLs leave memory."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from io import StringIO
import json
import re

from analysis import shared, group_tasks
from collect import CACHE, check, digest, plan, read, records, stamp
from run import DIR, INPUTS, encode, fingerprints

OUTPUT = CACHE / "goal_checks.jsonl"
NAMES = ("temp_directory", "temp_and_authority", "full_id", "id_fragment",
         "id_and_clock", "id_and_timestamp")


def variations(text):
    # Preserve filenames and paths. An altered host can still change the image.
    temp = re.sub(r"/tmp/tmp[A-Za-z0-9_-]{8}/", "/tmp/<dir>/", text)
    yield temp
    yield re.sub(r"(https?://)[^/\s'\"]+/", r"\1<host>/", temp)
    # These levels are diagnostics of format only. Never assert equivalence.
    full = re.sub(r"\b[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}\b", "<id>", text)
    yield full
    short = re.sub(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]\b", "<fragment>", full)
    yield short
    yield re.sub(r"\b\d{2}:\d{2}:\d{2}\b", "<time>", short)
    yield re.sub(r"\b\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\b", "<timestamp>", short)


def extract(pair):
    path, row = pair
    data = read(path)
    check(digest(data) == row["source"], "source changed")
    goal = json.loads(data)["goal"]
    check(goal and digest(goal.encode()) == row["goal"], "invalid goal")
    return dict(key=row["key"], masks=[digest(t.encode()) for t in variations(goal)])


def collect(needed):
    tables = []
    for name, expected in INPUTS.items():
        data = read(f"data/{name}.csv")
        check(digest(data) == expected, "source table changed")
        tables.append(list(csv.DictReader(StringIO(data.decode()))))
    paths = {digest(t["path"].encode()): t["path"] for t in plan(*tables)}
    cached = rows()
    work = [(paths[k], v) for k, v in needed.items() if k not in cached]
    print(stamp(), "reading", len(work), "mismatched records", flush=True)
    with OUTPUT.open("a", encoding="utf8") as out, ThreadPoolExecutor(4) as pool:
        for pos in range(0, len(work), 8):
            for row in pool.map(extract, work[pos:pos+8]):
                print(json.dumps(row, sort_keys=True), file=out, flush=True)
    print(stamp(), "done")


def rows():
    if not OUTPUT.exists():
        return {}
    raw = [json.loads(s) for s in OUTPUT.read_text(encoding="utf8").splitlines()]
    by_key = {r["key"]: r["masks"] for r in raw}
    check(len(by_key) == len(raw), "duplicate row")
    return by_key


def main(download):
    original = records()
    manifest = json.loads((DIR / "manifest.json").read_text(encoding="utf8"))
    check(manifest["signatures"] == fingerprints(original), "A1 changed")
    mismatch = {}
    for name in sorted({r["group"] for r in original}):
        tasks = group_tasks([r for r in original if r["group"] == name and r["split"] == "test"])
        mismatch[name] = [t for t in tasks if not shared(t, "goal")]
    needed = {r["key"]: r for tasks in mismatch.values() for t in tasks for r in t.values()}
    if download:
        collect(needed)
    derived = rows()
    check(needed.keys() == derived.keys(), "collect with --fetch")
    check(all(len(v) == len(NAMES) for v in derived.values()), "mask count")
    result = {}
    for name, tasks in mismatch.items():
        counts = Counter()
        for task in tasks:
            check(shared(task, "seed"), "different seeds")
            for i, level in enumerate(NAMES):
                if len({derived[r["key"]][i] for r in task.values()}) == 1:
                    counts[level] += 1
                    break
            else:
                counts["other"] += 1
        result[name] = dict(mismatched=len(tasks), first_equal_mask=counts)
    report = dict(source=manifest["source"], records=len(derived),
                  input_hash=digest(encode(derived).encode()), groups=result)
    checked = DIR / "goal-check.json"
    if checked.exists():
        check(checked.read_text(encoding="utf8") == encode(report), "goal result changed")
    elif download:
        checked.write_text(encode(report), encoding="utf8")
    else:
        raise ValueError("missing aggregate record")
    print(encode(report))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--fetch", action="store_true")
    main(parser.parse_args().fetch)
