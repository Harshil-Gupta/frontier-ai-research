"""Extract only the recorded classification from an existing archive judge."""
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
import csv
import json
import math
import re

from collect import CACHE, check, digest, plan, read, records, reduce_record, stamp

JUDGE = "gpt-4o-noscreen"
OUT = CACHE / "judge.jsonl"


def verdict(response):
    choices = (response or {}).get("choices")
    if not choices:
        return None
    answer = (choices[0].get("message") or {}).get("content")
    match = re.search(r"<success>(.*?)</success>", answer or "", re.S)
    if not match:
        return None
    token = match[1].strip().lower()
    if token in ("successful", "success", "yes"):
        return 1
    if token in ("unsuccessful", "unsuccesful", "failure", "no"):
        return 0
    return None


def obtain(pair):
    item, native = pair
    path = item["path"].replace("/functional/", f"/{JUDGE}/")
    raw = read(path)
    d = json.loads(raw)
    check(d["judge"] == JUDGE, "wrong archived judge")
    subset = {k: d[k] for k in ("agent", "benchmark", "goal", "trajectory_info")}
    subset["judge"] = "functional"
    shared = reduce_record(item, json.dumps(subset).encode())
    check(all(shared[k] == native[k] for k in ("key", "goal", "seed", "auto", "steps")),
          ("trajectory mismatch", native["key"]))
    cost = d.get("cost")
    price = cost.get("total_price") if isinstance(cost, dict) else None
    if price is not None:
        check(math.isfinite(price) and price >= 0, "invalid cost")
    return dict(key=native["key"], source=digest(raw), price=price, judge=verdict(d.get("response")))


def joined(require_all=True):
    native = {r["key"]: r for r in records()}
    check(len(native) == 1302, "complete A1 collection first")
    merged = {}
    if OUT.exists():
        for line in OUT.read_text(encoding="utf8").splitlines():
            r = json.loads(line)
            key = r["key"]
            check(key in native and key not in merged, "key mismatch")
            merged[key] = dict(native[key], judge=r["judge"], second=r["source"], price=r["price"])
    check(not require_all or len(merged) == len(native), "incomplete judgments")
    return merged


def main():
    tables = []
    hashes = json.loads((CACHE / "inputs.json").read_text(encoding="utf8"))
    for key in ("annotations", "splits"):
        data = read(f"data/{key}.csv")
        check(digest(data) == hashes[key], "different table")
        tables.append(list(csv.DictReader(StringIO(data.decode()))))
    existing = joined(False)
    items = plan(*tables)
    native = {r["key"]: r for r in records()}
    work = []
    for item in items:
        key = digest(item["path"].encode())
        if key not in existing:
            work.append((item, native[key]))
    print(stamp(), "pending", len(work), flush=True)
    with OUT.open("a", encoding="utf8") as out, ThreadPoolExecutor(4) as pool:
        for pos in range(0, len(work), 8):
            for i, row in enumerate(pool.map(obtain, work[pos:pos+8]), pos+1):
                print(json.dumps(row, sort_keys=True), file=out, flush=True)
                if i % 100 == 0:
                    print("Processed", i, "of", len(work), flush=True)
    print(stamp(), "joined", len(joined()))


if __name__ == "__main__":
    main()
