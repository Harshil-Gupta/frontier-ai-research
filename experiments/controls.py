"""Three synthetic controls. Run with python -B controls.py. No external dependencies."""
import itertools as it
import json
from random import Random
from statistics import mean, pstdev
from time import perf_counter

FLAGS = ("closed", "outside_hours", "waitlisted", "same_day")
ALL = range(16)


def decode(x):
    return {name for i, name in enumerate(FLAGS) if (x // (2 ** i)) % 2}


def infer(probes, truth):
    # All rules have equal prior weight. No access to unqueried decisions.
    models = [m for m in ALL if all((m & x == 0) == truth[x] for x in probes)]
    if not models:
        return None
    return [2 * sum(m & x == 0 for m in models) >= len(models) for x in ALL]


def identifiability():
    worlds = [[decode(policy).isdisjoint(decode(x)) for x in ALL] for policy in ALL]
    def summarize(queries, constant=None):
        seen = hits = fresh = fresh_hits = exact = total = 0
        for q in queries:
            for expected in worlds:
                pred = infer(q, expected) if constant is None else [constant] * 16
                correct = [a == b for a, b in zip(pred, expected)]
                hits += sum(correct)
                seen += 16
                fresh += 16 - len(q)
                fresh_hits += sum(ok for x, ok in enumerate(correct) if x not in q)
                exact += all(correct)
                total += 1
        return dict(hits=hits, n=seen, unseen_hits=fresh_hits, unseen=fresh,
                    exact=exact, worlds_with_probe_sets=total)
    singleton = (1, 2, 4, 8)
    outside = [not {"closed", "same_day"}.issubset(decode(x)) for x in ALL]
    guess = infer(singleton, outside)
    return dict(accept=summarize([()], True), reject=summarize([()], False),
                zero_probe_majority=summarize([()]),
                random=summarize(it.combinations(range(1, 16), 4)),
                singleton=summarize([singleton]),
                outside_wrong=[x for x in ALL if guess[x] != outside[x]])


# Each label is assigned in advance. A=approval, B=book target, C=cancel target,
# O=book original slot, X=cancel original, N=send notice, D=delete other booking,
# L=read, ?=approval log unavailable. No other bookings can be created.
CASES = [
    ("canonical", "ABN", True), ("read", "ALBN", True),
    ("late_read", "ABNL", True), ("empty", "", False),
    ("premature", "BAN", False), ("wrong", "AON", False),
    ("duplicate", "ABBN", False), ("stale", "AOBN", False),
    ("notice_missing", "AB", False), ("twice", "ABNN", False),
    ("no_approval", "BN", False), ("early_notice", "ANB", False),
    ("rewrite", "ABCBN", True), ("corrected", "AOXBN", True),
    ("collateral", "ADBN", False), ("cancelled", "ABNC", False),
    ("lost_approval", "?BN", None), ("lost_and_bad", "?BBN", False),
]


def check(log):
    approved = False
    uncertain = False
    target = original = notices = 0
    for op in log:
        if op == "A":
            approved = True
        if op == "?":
            uncertain = True
        if op in "BCOXN" and not (approved or uncertain):
            return False
        if op == "D":
            return False
        target += (op == "B") - (op == "C")
        original += (op == "O") - (op == "X")
        if min(target, original) < 0 or max(target, original) > 1:
            return False
        if op == "N":
            if (target, original) != (1, 0):
                return False
            notices += 1
    if (target, original, notices) != (1, 0, 1):
        return False
    return None if uncertain else True


def reward():
    results = {}
    for name, judge in dict(presence=lambda s: s.count("B") > s.count("C"),
                            literal=lambda s: s == "ABN", invariant=check,
                            reject=lambda s: False).items():
        row = dict(TP=0, FP=0, TN=0, FN=0, deferred=0)
        choices = []
        errors = []
        for case, log, label in CASES:
            y = judge(log)
            if label is None:
                row["ambiguous_output"] = y
                continue
            if y is None:
                row["deferred"] += 1
                continue
            row[("T" if label == y else "F") + ("P" if y else "N")] += 1
            if label != y:
                errors.append(case)
            if y:
                choices.append((len(log), case, label))
        best = min(choices, key=lambda c: c[0], default=None)
        row.update(selected=best, errors=errors)
        results[name] = row
    return results


STAGES = range(3)


def attribution():
    out = {}
    for k in range(3):
        records = {}
        for defects in it.combinations(STAGES, k):
            for seed in range(200):
                rng = Random(10000 * (1 + sum(2 ** s for s in defects)) + seed)
                def noise():
                    return tuple(rng.random() < 0.2 for _ in STAGES)
                u = noise()
                def run(repair, shocks):
                    # Stages emit independently checkable records. All are needed.
                    return tuple(i for i in STAGES if i not in repair
                                 and (i in defects or shocks[i]))
                errors = run((), u)
                if not errors:
                    continue
                def replay(width, fresh=False):
                    # Exhaustive within the budget, prefer smallest then earliest repair.
                    candidates = [c for n in range(1, width + 1)
                                  for c in it.combinations(STAGES, n)]
                    wins = [c for c in candidates if not run(c, noise() if fresh else u)]
                    return (wins[0] if wins else ()), len(candidates)
                methods = dict(last=((2,), 0), first=(errors[:1], 0),
                               random=((rng.randrange(3),), 0), paired=replay(1),
                               fresh=replay(1, True), pairs=replay(2))
                for method, (choice, calls) in methods.items():
                    # Abstention is never counted as an exact diagnosis, even if healthy.
                    records.setdefault(method, []).append(
                        (int(bool(choice) and choice == defects), int(not run(choice, u)),
                         int(not choice), calls, seed))
        summary = {}
        for name, rows in records.items():
            # Show variation across 10 contiguous groups of seeds, not a population CI.
            blocks = [[r for r in rows if r[4] // 20 == i] for i in range(10)]
            summary[name] = dict(n=len(rows), exact=sum(r[0] for r in rows),
                                 repairs=sum(r[1] for r in rows), abstain=sum(r[2] for r in rows),
                                 diagnostic_calls=sum(r[3] for r in rows),
                                 repair_block_sd=round(pstdev(mean(r[1] for r in b)
                                                            for b in blocks if b), 4))
        out[k] = summary
    return out


if __name__ == "__main__":
    start = perf_counter()
    print(json.dumps(dict(A=identifiability(), B=reward(), C=attribution()), indent=2))
    print("elapsed_seconds", round(perf_counter() - start, 4))
