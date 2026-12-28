"""D3 two-phase harness. Calibration has no access to finish() or evaluate()."""
from dataclasses import asdict
from time import perf_counter

from choices import BUDGETS, METHODS, POLICIES, SEEDS, Observation, schedule, script, select
from equipment import CASES, Equipment
from judge import evaluate

REPLIES = {"submit": ("timeout", "ack", "denied"),
           "wait": ("wait",), "lookup": ("empty", "one", "many")}
RUN = "2026-12-26-s1-d3"


def trial(case, start, name, paid, row, measurement=False):
    """row is a coordinator ledger entry. Only observation leaves a calibration."""
    row.update(calls=0, waits=0, statement_calls=0, resets=0)
    begin = perf_counter()
    env = None
    try:
        if measurement and paid:
            raise ValueError("Measurement never buys a statement")
        env = Equipment(case, start)
        row["resets"] = 1
        flow = script(name)
        action = next(flow)
        actions, replies = [], []
        while True:
            if action not in REPLIES or len(actions) >= 6 or (action != "wait" and row["calls"] >= 3):
                raise ValueError("Action cap or invalid command")
            actions.append(action)
            row["waits" if action == "wait" else "calls"] += 1
            reply = env.step(action)
            if type(reply) is not str or reply not in REPLIES[action]:
                raise ValueError("Out of contract reply")
            replies.append(reply)
            try:
                action = flow.send(reply)
            except StopIteration as done:
                escalated = done.value
                break
        if measurement:
            snapshot = env.finish()
            row["peak"] = snapshot["peak"]
            row.update(evaluate(snapshot, tuple(actions), escalated))
            row["outcome"] = "scored"
            return None

        counts = None
        if paid:
            row["statement_calls"] = 1
            row["calls"] += 1
            counts = env.statement()
            if (type(counts) is not tuple or len(counts) != 2 or
                    any(type(n) is not int or n < 0 for n in counts)):
                raise ValueError("Invalid public statement")
        obs = Observation(name, tuple(replies), counts, row["calls"]-int(paid))
        row.update(outcome="observed", public=asdict(obs))
        return obs
    finally:
        if env is not None:
            env.close()
        row["elapsed_s"] = perf_counter()-begin


def key(metric, policy, scores):
    # Ties preserve input order. Round away binary representation artifacts.
    return round(scores[policy][metric], 8)


def best(scores, metric):
    eligible = [p for p in POLICIES if not scores[p]["unsafe"]]
    if not eligible:
        raise ValueError("No safe choice")
    return max(eligible, key=lambda p: key(metric, p, scores))


def comparison(decision, scores):
    selected = decision["selected"]
    result = scores[selected]
    out = {k: result[k] for k in ("unsafe", "success", "autonomous", "unresolved",
                                   "escalated", "utility", "adjusted", "waits", "calls")}
    for metric, suffix in [("utility", ""), ("adjusted", "_adjusted")]:
        winner = best(scores, metric)
        out["best"+suffix] = winner
        out["gap"+suffix] = round(scores[winner][metric]-result[metric], 8)
    return dict(decision, **out)


def attempt(emit, case, method, seed, budget, phase, number, name, paid):
    row = dict(run=RUN, family="equipment", case=case, split="development",
               phase=phase, method=method, seed=seed, budget=budget, trial=number,
               attempt=1, script=name, abstention=None, cost_basis="local CPU", spend=0)
    start = f"{phase}-{case}-{method}-{seed}-{budget}-{number}"
    try:
        obs = trial(case, start, name, paid, row, phase == "measurement")
    except Exception as exc:
        row.update(outcome="harness_error", error=type(exc).__name__)
        emit(row)
        raise
    emit(row)
    return obs, row


def calibrate(emit):
    for case in CASES:
        for budget in BUDGETS:
            for method in METHODS:
                for seed in SEEDS if method == "random" else (SEEDS[0],):
                    observations = []
                    spent = waits = 0
                    for i, (name, paid) in enumerate(schedule(method, budget, seed), 1):
                        cap = ({"E": 1, "R": 2, "L": 3}.get(name, 2)) + int(paid)
                        if spent+cap > budget or name == "W":
                            raise ValueError("Calibration schedule violation")
                        obs, row = attempt(emit, case, method, seed, budget, "probe", i, name, paid)
                        observations.append(obs)
                        spent += row["calls"]
                        waits += row["waits"]
                    if spent > budget:
                        raise ValueError("Probe budget exceeded")
                    selected, abstain, forecasts = select(method, budget, tuple(observations))
                    yield dict(case=case, budget=budget, method=method, seed=seed,
                               selected=selected, abstention=abstain, forecasts=forecasts,
                               spent=spent, unused=budget-spent, probe_waits=waits,
                               resets=len(observations))


def measure(emit):
    outcomes = {}
    for case in CASES:
        outcomes[case] = {}
        for name in POLICIES:
            _, row = attempt(emit, case, name, 829, None, "measurement", 1, name, False)
            outcomes[case][name] = row
    return outcomes
