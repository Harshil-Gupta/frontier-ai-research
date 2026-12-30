"""Compare two grading exports offline. Run without arguments for invented cases."""
import argparse
from collections import Counter
import csv
from itertools import combinations
import json
from pathlib import Path


FIELDS = ("version", "agent", "config", "task", "trial_id", "outcome")


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if sorted(reader.fieldnames or []) != sorted(FIELDS):
            raise ValueError(f"{path.name}: expected exactly {','.join(FIELDS)}")
        return list(reader)


def index(rows, side):
    if not rows:
        raise ValueError(f"{side}: empty export")
    seen, grades, counts, versions = set(), {}, Counter(), set()
    duplicates = []
    for number, row in enumerate(rows, 1):
        if set(row) != set(FIELDS) or any(not isinstance(v, str) or not v.strip()
                                          or v != v.strip() for v in row.values()):
            raise ValueError(f"{side}: invalid or missing field in record {number}")
        version, agent, config, task, trial, outcome = (row[k] for k in FIELDS)
        if outcome not in ("0", "1"):
            raise ValueError(f"{side}: expected binary outcome in record {number}")
        versions.add(version)
        key = agent, config, task, trial
        identity = agent, config, trial
        counts[key[:3]] += 1
        if identity in seen:
            duplicates.append(key)
        seen.add(identity)
        grades[key] = int(outcome)
    if len(versions) != 1:
        raise ValueError(f"{side}: mixed versions")
    return versions.pop(), grades, counts, sorted(duplicates)


def rank(agents, before, after):
    def top(scores):
        high = max(scores.values())
        return [a for a in agents if scores[a] == high]

    old, new = top(before), top(after)
    if old == new:
        change = "unchanged"
    elif len(old) == len(new) == 1:
        change = "strict reversal"
    else:
        change = "tie changed"
    pairs = {"reversed": [], "tie_created": [], "tie_broken": []}
    for a, b in combinations(agents, 2):
        x, y = before[a] - before[b], after[a] - after[b]
        if x * y < 0:
            pairs["reversed"].append([a, b])
        elif x and not y:
            pairs["tie_created"].append([a, b])
        elif y and not x:
            pairs["tie_broken"].append([a, b])
    return dict(before_passes=before, after_passes=after, before_leaders=old,
                after_leaders=new, leader_change=change, pairs=pairs)


def compare(before, after):
    v1, left, counts, dup1 = index(before, "before")
    v2, right, other, dup2 = index(after, "after")
    if v1 == v2:
        raise ValueError("Use distinct snapshot versions")
    missing = sorted(left.keys() - right.keys())
    added = sorted(right.keys() - left.keys())
    report = dict(versions=[v1, v2], count_match=counts == other,
                  rows=[len(before), len(after)], duplicates_before=dup1,
                  duplicates_after=dup2, missing=missing, added=added, eligible=False)
    if dup1 or dup2 or missing or added:
        return dict(report, reason="duplicate or unmatched attempts")

    groups = {}
    for (agent, config, task), n in counts.items():
        groups.setdefault(config, {}).setdefault(agent, {})[task] = n
    changes = [dict(key=k, before=left[k], after=right[k])
               for k in sorted(left) if left[k] != right[k]]
    report["changed"] = changes
    totals = [Counter(), Counter()]
    for scores, total in zip((left, right), totals):
        for (agent, config, _, _), value in scores.items():
            total[config, agent] += value
    rankings = {}
    for config, grid in sorted(groups.items()):
        agents = sorted(grid)
        reference = grid[agents[0]]
        if len(agents) < 2 or any(grid[a] != reference for a in agents):
            return dict(report, reason=f"need two or more agents with matched task coverage in {config}")
        # Counts are comparable exactly because the agents share each task denominator.
        scores = [{a: total[config, a] for a in agents} for total in totals]
        rankings[config] = dict(trials_per_agent=sum(reference.values()),
                                task_counts=reference, **rank(agents, *scores))
    return dict(report, eligible=True, rankings=rankings)


def examples():
    """Two tasks per agent. Reuse local IDs across agents, never within one agent."""
    before = [dict(zip(FIELDS, ("v1", a, "standard", "book" if i < 2 else "cancel",
                                str(i + 1), grade)))
              for a, grades in (("A", "1110"), ("B", "1010"))
              for i, grade in enumerate(grades)]
    after = [dict(r, version="v2") for r in before]

    def edit(changes):
        return [dict(row, **changes.get(i, {})) for i, row in enumerate(after)]

    return before, {
        "Unchanged": after,
        "Shuffled": after[::-1],
        "Replaced ID": edit({3: {"trial_id": "9"}}),
        "Duplicate ID": edit({3: {"trial_id": "3"}}),
        "Missing row": after[:-1],
        "IDs moved between tasks": edit({0: {"trial_id": "3"}, 2: {"trial_id": "1"}}),
        "Tie created": edit({5: {"outcome": "1"}}),
        "Leader reversed": edit({2: {"outcome": "0"}, 5: {"outcome": "1"}}),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="before.csv after.csv")
    args = parser.parse_args()
    if not args.files:
        before, cases = examples()
        for name, after in cases.items():
            result = compare(before, after)
            change = (result["rankings"]["standard"]["leader_change"]
                      if result["eligible"] else "blocked")
            print(f"{name:26} counts={'match' if result['count_match'] else 'differ':6}  {change}")
        return 0
    if len(args.files) != 2:
        parser.error("supply two CSV files or no arguments")
    try:
        result = compare(*map(read_csv, args.files))
    except (ValueError, OSError, csv.Error) as exc:
        print(json.dumps({"eligible": False, "error": str(exc)}))
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["eligible"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
