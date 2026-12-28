"""Paired comparisons on published binary judgments. No model or live agent."""
from collections import Counter, defaultdict
from itertools import combinations
from math import ceil, comb
from random import Random

from collect import check

SAMPLES = 10_000
SEEDS = (271, 829, 1297)


def group_tasks(records):
    grouped = defaultdict(dict)
    for row in records:
        task = grouped[row["task"]]
        check(row["agent"] not in task, "duplicate agent/task")
        check(not task or next(iter(task.values()))["split"] == row["split"], "split mismatch")
        task[row["agent"]] = row
    return [grouped[k] for k in sorted(grouped)]


def success(row, method):
    if not row:
        return None
    return row["auto"] if method == "auto" else row["labels"][0]


def leaders(scores):
    return sorted(a for a, value in scores.items() if value == max(scores.values()))


def complete(task, agents):
    return set(task) == set(agents) and all(r["labels"][0] is not None for r in task.values())


def shared(task, key):
    values = {r[key] for r in task.values()}
    return len(values) == 1 and None not in values


def unclear(row):
    return any(value != row["labels"][0] for value in row["labels"][1:])


def tallies(tasks, agents):
    """Return denominators, success counts and exact menus. A tie has no unique winner."""
    out = {"n": len(tasks)}
    if not tasks:
        return out
    for method in ["auto", "human"]:
        scores = {a: sum(success(task[a], method) for task in tasks) for a in agents}
        out[method] = scores
        out[method + "_leaders"] = leaders(scores)
    a, b = out["auto_leaders"], out["human_leaders"]
    out["result"] = "tie" if len(a) != 1 or len(b) != 1 else "change" if a != b else "same"
    out["reversals"] = [[x, y] for x, y in combinations(agents, 2)
                        if (out["auto"][x] - out["auto"][y]) *
                           (out["human"][x] - out["human"][y]) < 0]
    return out


def bounds(tasks, agents):
    """Per-method full menu. A missing trajectory leaves both labels free."""
    result = {}
    for method in ("auto", "human"):
        ranges = {}
        for agent in agents:
            vals = Counter(success(t.get(agent), method) for t in tasks)
            ranges[agent] = [vals[1], vals[1] + vals[None]]
        secure = [a for a in agents if all(ranges[a][0] > ranges[b][1] for b in agents if a != b)]
        result[method] = dict(ranges=ranges, secure=secure)
    return result


def exact_sign(plus, minus):
    n = plus + minus
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(plus, minus) + 1)) / (2**n))


def holm(tests):
    """Adjust every test together, including uninteresting pairs."""
    high = 0.0
    for i, test in enumerate(sorted(tests, key=lambda x: x["p"])):
        high = min(1.0, max(high, test["p"] * (len(tests)-i)))
        test["holm"] = high


def paired(tasks, agents):
    pairs = []
    if not tasks:
        return pairs
    n = len(tasks)
    # Reuse the same resampled task indices for both graders and all agent pairs.
    rng = Random(9001)
    draws = [rng.choices(range(n), k=n) for _ in range(SAMPLES)]
    for a, b in combinations(agents, 2):
        out = {"pair": [a, b]}
        observed = {}
        for method in ("auto", "human"):
            obs = [success(t[a], method) - success(t[b], method) for t in tasks]
            observed[method] = obs
            wins, losses = obs.count(1), obs.count(-1)
            out[method] = dict(wins=wins, losses=losses, p=exact_sign(wins, losses))
        observed["shift"] = [y-x for x, y in zip(observed["auto"], observed["human"])]
        out["shift"] = {}
        for key, values in observed.items():
            sampled = sorted(sum(values[i] for i in draw) for draw in draws)
            out[key].update(delta=sum(values), ci95_counts=[sampled[249], sampled[9749]])
        x, y = observed["auto"], observed["human"]
        if sum(x) * sum(y) < 0:
            out["strict_after_one_removed"] = sum(
                (sum(x)-i) * (sum(y)-j) < 0 for i, j in zip(x, y))
        pairs.append(out)
    return pairs


def errors(rows):
    return dict(n=len(rows),
                auto_only=sum(r["auto"] == 1 and r["labels"][0] == 0 for r in rows),
                human_only=sum(r["auto"] == 0 and r["labels"][0] == 1 for r in rows))


def triage(rows):
    n = ceil(len(rows) / 5)
    candidates = []
    for seed in SEEDS:
        order = list(rows)
        Random(seed).shuffle(order)
        def risk(r):
            return (not (r["error"] or r["truncated"]), -r["steps"])
        candidates.append(dict(seed=seed, random=errors(order[:n]),
                               failures=errors(sorted(order, key=lambda r: r["auto"])[:n]),
                               flags=errors(sorted(order, key=risk)[:n])))
    return dict(available=errors(rows), per_seed=candidates)


def compare(rows):
    agents = sorted({r["agent"] for r in rows})
    tasks = group_tasks(rows)
    test = [t for t in tasks if next(iter(t.values()))["split"] == "test"]
    full = [t for t in tasks if complete(t, agents)]
    matched = [t for t in test if complete(t, agents)]
    same = [t for t in matched if shared(t, "goal")]
    usable = [t[a] for t in matched for a in agents]
    return dict(
        records=len(rows), agents=agents, all_tasks=len(tasks),
        test_tasks=len(test), missing_test_records=sum(len(agents)-len(t) for t in test),
        unsure_test_records=sum(r["labels"][0] is None for t in test for r in t.values()),
        error_test_records=sum(r["error"] or not r["valid"] for t in test for r in t.values()),
        primary=tallies(matched, agents), bounds=bounds(test, agents), pairs=paired(matched, agents),
        per_agent={a: errors([t[a] for t in matched]) for a in agents},
        triage=triage(usable),
        sensitivity={
            "both_splits": tallies(full, agents),
            "same_goal": tallies(same, agents),
            "same_goal_seed": tallies([t for t in same if shared(t, "seed")], agents),
            "no_disagreement": tallies([t for t in matched if not any(unclear(r) for r in t.values())], agents),
            "no_errors": tallies([t for t in matched if all(r["valid"] and not r["error"]
                                                             for r in t.values())], agents),
        })


def judge_change(group):
    result = group["primary"]
    if result.get("result") != "change":
        return result.get("result", "empty")
    same = group["sensitivity"]["same_goal"]
    pair = {result["auto_leaders"][0], result["human_leaders"][0]}
    focus = next(p for p in group["pairs"] if set(p["pair"]) == pair)
    for method in ("auto", "human"):
        leader = result[method + "_leaders"]
        if (group["bounds"][method]["secure"] != leader
                or same.get(method + "_leaders") != leader or focus[method]["holm"] >= 0.05):
            return "fragile"
    return "supported"


def analyze(rows):
    replies = Counter()
    by_group = defaultdict(list)
    for row in rows:
        by_group[row["group"]].append(row)
        for other in row["labels"][1:]:
            first = row["labels"][0]
            replies["uncertain" if None in (first, other) else
                    "agree" if first == other else "disagree"] += 1
    groups = {k: compare(rows) for k, rows in sorted(by_group.items())}
    tests = [pair[m] for g in groups.values() for pair in g["pairs"] for m in ("auto", "human")]
    holm(tests)
    for g in groups.values():
        g["decision"] = judge_change(g)
    return dict(groups=groups, secondary=dict(replies), adjusted_tests=len(tests))
