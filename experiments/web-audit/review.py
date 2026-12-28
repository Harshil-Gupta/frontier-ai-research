"""Fixed-budget selective review. Read only public judgments, no training or inference."""
from collections import Counter, defaultdict
from math import ceil, fsum
from random import Random

from analysis import analyze, group_tasks, leaders, bounds
from collect import check
from uncertainty import recovered, combine, summarize

METHODS = ("uniform", "failures", "passes", "flags", "disagreement")
BUDGETS = (10, 20, 40)
DRAWS = 1000


def priority(row, method):
    # This is the entire input to prioritization. No labels or release outcomes.
    if method == "uniform":
        return 0
    if method == "passes":
        return 1 - row["auto"]
    if method == "failures":
        return row["auto"]
    if method == "flags":
        return not (row["error"] or row["truncated"]), -row["steps"]
    if method == "disagreement":
        if row["judge"] is None:
            return 1
        return 0 if row["judge"] != row["auto"] else 2
    raise ValueError(method)


def allocation(rows, method, pct):
    n = len(rows)
    check(n > 0 and 0 < pct <= 100, "bad budget")
    budget = ceil(pct*n/100)
    random_slots = ceil(budget/5)
    targeted = budget - random_slots
    strata = defaultdict(list)
    for i, r in enumerate(rows):
        strata[priority(r, method)].append(i)
    # The targeted section consists of all better tiers and a sample from the cutoff tier.
    fixed, tied = [], []
    for tier in sorted(strata):
        if len(fixed) + len(strata[tier]) > targeted:
            tied = strata[tier]
            break
        fixed.extend(strata[tier])
    k = targeted - len(fixed)
    check(0 <= k < len(tied), "bad cutoff")
    audit = random_slots / (n-targeted)
    probs = [audit] * n
    for i in fixed:
        probs[i] = 1.0
    for i in tied:
        probs[i] = k/len(tied) + (1-k/len(tied))*audit
    check(abs(fsum(probs)-budget) < 1e-8 and min(probs) > 0, "bad inclusion")
    return dict(n=n, budget=budget, audit=random_slots, fixed=fixed, tied=tied,
                cutoff_slots=k, probs=probs)


def sample(design, rng):
    selected = set(design["fixed"])
    selected.update(rng.sample(design["tied"], design["cutoff_slots"]))
    remaining = [i for i in range(design["n"]) if i not in selected]
    selected.update(rng.sample(remaining, design["audit"]))
    return sorted(selected)


def issue(row):
    label = row["labels"][0]
    if label is None:
        return "unknown"
    if label == row["auto"]:
        return "agree"
    return "human_only" if label else "auto_only"


def expected(rows, method, pct):
    design = allocation(rows, method, pct)
    hit = defaultdict(list)
    for row, prob in zip(rows, design["probs"]):
        hit[issue(row)].append(prob)
    out = {k: round(fsum(hit[k]), 8) for k in ("auto_only", "human_only", "unknown", "agree")}
    return dict(budget=design["budget"], audit=design["audit"], **out)


def menu_scores(rows, name):
    totals = Counter()
    for r in rows:
        totals[r["agent"]] += r[name] if name != "human" else r["labels"][0]
    return dict(totals)


def estimate(rows, base, selected, probs, weighted):
    # Recover total successes as original functional total plus reviewed residuals.
    residuals = defaultdict(list)
    for i in selected:
        r = rows[i]
        diff = r["labels"][0] - r["auto"]
        residuals[r["agent"]].append(diff / probs[i] if weighted else diff)
    return {a: round(score + fsum(residuals[a]), 10) for a, score in base.items()}


def ranking(rows):
    agents = sorted({r["agent"] for r in rows})
    tasks = [t for t in group_tasks(rows) if len(t) == len(agents)
             and all(r["judge"] is not None and r["labels"][0] is not None for r in t.values())]
    if not tasks:
        return {"tasks": 0}
    shared = [t[a] for t in tasks for a in agents]
    scores = {key: menu_scores(shared, key) for key in ("auto", "human", "judge")}
    human = leaders(scores["human"])
    versions = {}
    for method in METHODS:
        design = allocation(shared, method, 20)
        rng = Random(9001)
        outcomes = {"naive": Counter(), "weighted": Counter()}
        for _ in range(DRAWS):
            selected = sample(design, rng)
            for mode, stats in outcomes.items():
                totals = estimate(shared, scores["auto"], selected, design["probs"], mode == "weighted")
                top = leaders(totals)
                if any(x < 0 or x > len(tasks) for x in totals.values()):
                    stats["outside"] += 1
                if len(top) > 1:
                    stats["tie"] += 1
                elif len(human) == 1 and top == human:
                    stats["correct"] += 1
                elif top[0] in human:
                    stats["one_of_tied"] += 1
                else:
                    stats["wrong"] += 1
                if top == human:
                    stats["exact_set"] += 1
        versions[method] = outcomes
    return dict(tasks=len(tasks), budget=design["budget"], scores=scores, human=human, draws=versions)


def precision(rows, key):
    c = Counter()
    for r in rows:
        h, score = r["labels"][0], r[key]
        if h is None or score is None:
            c["unscored"] += 1
        elif h == score:
            c["tp" if h else "tn"] += 1
        else:
            c["fp" if score else "fn"] += 1
    return dict(c)


def review_group(rows):
    verdicts = Counter(issue(r) for r in rows)
    priority_class = Counter(issue(r) for r in rows if priority(r, "disagreement") == 0)
    estimates = {str(p): {m: expected(rows, m, p) for m in METHODS} for p in BUDGETS}
    costs = [r["price"] for r in rows if r["price"] is not None]
    return dict(n=len(rows), known_prices=len(costs), archived_price=sum_round(costs),
                available=verdicts, disagree=priority_class, expected=estimates,
                human_vs_native=precision(rows, "auto"), human_vs_judge=precision(rows, "judge"),
                selection=ranking(rows))


def sum_round(values):
    return round(fsum(values), 8)


def sampling_ranges(groups):
    results = {}
    for pct in BUDGETS:
        results[str(pct)] = table = {}
        for method in METHODS:
            table[method] = details = {}
            parts = defaultdict(list)
            for name, rows in groups.items():
                design = allocation(rows, method, pct)
                checks = expected(rows, method, pct)
                details[name] = {}
                for event in ("auto_only", "human_only", "total"):
                    target = ("auto_only", "human_only") if event == "total" else (event,)
                    dist = recovered(design, [issue(r) in target for r in rows])
                    stats = summarize(dist)
                    check(abs(stats["mean"] - sum(checks[k] for k in target)) < 1e-6,
                          "sampling distribution disagrees with inclusion probabilities")
                    details[name][event] = stats
                    parts[event].append(dist)
            details["combined"] = {k: summarize(combine(ds)) for k, ds in parts.items()}
    return results


def review(rows):
    rows = sorted(rows, key=lambda r: r["key"])
    test = [r for r in rows if r["split"] == "test"]
    check(len(test) == 1106, "test split changed")
    groups = sorted({r["group"] for r in test})
    menus, variation = {}, {}
    for label in ("all", "without_GPT"):
        subset = [r for r in test if label == "all" or r["agent"] != "GPT"]
        by_menu = {g: [r for r in subset if r["group"] == g] for g in groups}
        menus[label] = {g: review_group(rows_g) for g, rows_g in by_menu.items()}
        variation[label] = sampling_ranges(by_menu)

    # Reuse the paired analysis only on tasks complete for the second judge.
    # Separately retain all records, including undecided judgments, for missing-label bounds.
    model_rows = [dict(r, auto=r["judge"]) for r in rows]
    usable, full_bounds = [], {}
    for g in groups:
        items = [r for r in model_rows if r["group"] == g]
        agents = sorted({r["agent"] for r in items})
        full_bounds[g] = bounds(group_tasks([r for r in items if r["split"] == "test"]), agents)
        for task in group_tasks(items):
            if all(r["auto"] is not None for r in task.values()):
                usable.extend(task.values())
    paired = analyze(usable)
    for g, data in paired["groups"].items():
        data["bounds"] = full_bounds[g]
        if data["decision"] == "supported" and any(
                full_bounds[g][m]["secure"] != data["primary"][m+"_leaders"] for m in ("human", "auto")):
            data["decision"] = "fragile"
        # A1's triage controls use functional scores, not model scores.
        del data["triage"]
    return dict(menus=menus, paired=paired, variation=variation,
                test_native=precision(test, "auto"), test_judge=precision(test, "judge"),
                archived_price=sum_round(r["price"] for r in rows if r["price"] is not None),
                all_unparsed=sum(r["judge"] is None for r in rows),
                test_unparsed=sum(r["judge"] is None for r in test))
