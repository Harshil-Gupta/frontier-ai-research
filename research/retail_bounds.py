"""Offline bounds. Optional folder contains original, unmodified Sierra archives."""
import csv
import hashlib
import json
import sys
from collections import Counter
from decimal import Decimal
from math import comb
from pathlib import Path
from retail_coverage import HERE, REV, WRITES


def histogram(row):
    counts = [0] * 5
    for k in range(4, 0, -1):
        denom = 114 * comb(4, k)
        score = Decimal(row[f"p{k}"])
        candidates = [n for n in range(denom + 1)
                      if abs(100*n - score*denom) <= Decimal("0.005")*denom]
        if len(candidates) != 1:
            raise ValueError("Ambiguous or impossible score")
        counts[k] = candidates[0] - sum(comb(j, k)*counts[j] for j in range(k+1, 5))
    counts[0] = 114 - sum(counts)
    if min(counts) < 0:
        raise ValueError("Inconsistent scores")
    return counts


def bounds(pool, fixed, group):
    known = sum(v for t, v in fixed.items() if t in group)
    size = len(group - fixed.keys())
    return known + sum(pool[:size]), known + sum(sorted(pool, reverse=True)[:size])


def verify(path, model, counts, fixed):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != model["sha256"]:
        raise ValueError(f"Archive digest mismatch: {path.name}")
    trials = {}
    for r in json.loads(raw)["simulations"]:
        key = str(r["task_id"]), r["trial"]
        if key in trials or r["reward_info"]["reward"] not in (0, 1):
            raise ValueError("Duplicate or incomplete trial")
        trials[key] = r
    totals = Counter()
    for (task, _), r in trials.items():
        totals[task] += int(r["reward_info"]["reward"])
    if (Counter(t for t, _ in trials) != Counter({str(i): 4 for i in range(114)})
            or [list(totals.values()).count(i) for i in range(5)] != counts
            or any(totals[t] != n for t, n in fixed.items())):
        raise ValueError("Archive disagrees with stored results")
    return trials


def main(folder=None):
    audit = json.loads((HERE.parent / "experiments/handoff-audit/aggregate.json").read_text())
    with (HERE / "retail_scores.csv").open() as f:
        scores = list(csv.DictReader(f))
    if audit["revision"] != REV or [s["model"] for s in scores] != audit["compared"]:
        raise ValueError("Cohort changed")
    with (HERE / "retail_coverage.csv").open() as f:
        writes = {r["id"]: sum(a in WRITES for a in r["actions"].split("|"))
                  for r in csv.DictReader(f) if r["nl"] == "0"
                  and r["basis"] in ("DB", "DB|NL_ASSERTION")}
    groups = [{t for t, w in writes.items() if w >= n} for n in (1, 2)]
    groups.append({"30", "31", "32"})
    if [len(g) for g in groups] != [68, 29, 3] or not groups[2] <= groups[1]:
        raise ValueError("Task groups changed")
    slots = ["model,task,slot_ordinal,archive_trial_id,archive_status,consent"]
    results = []
    for row in scores:
        name = row["model"]
        m = audit["models"][name]
        counts = histogram(row)
        pool = [i for i, num in enumerate(counts) for _ in range(num)]
        if (row["version"] != "1.0.1" or m["url"].split("/")[-1] != row["filename"]
                or m["missing"] or m["mismatches"]
                or [sum(pool), counts[4]] != m["scores"]["recorded"]):
            raise ValueError(name)
        fixed = {t: sum(labels.values()) for t, labels in m["handoffs"].items()}
        for n in fixed.values():
            pool.remove(n)
        ranges = [bounds(pool, fixed, g) for g in groups]
        results.append(counts + [n for pair in ranges for n in pair])
        print(name, counts, ranges)
        trials = verify(folder / row["filename"], m, counts, fixed) if folder else None
        for task in sorted(groups[2]):
            ids = sorted(i for t, i in trials if t == task) if trials else [""]*4
            for ordinal, trial in enumerate(ids, 1):
                status = "hash_verified" if trials else "unavailable"
                slots.append(f"{name},{task},{ordinal},{trial},{status},unknown")
    print("Total", list(map(sum, zip(*results))))
    content = "\n".join(slots) + "\n"
    if folder:
        print(content, end="")
    else:
        target = HERE / "retail_slots.csv"
        if len(slots) != 61 or target.read_text() != content:
            raise ValueError("Check slot register")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
