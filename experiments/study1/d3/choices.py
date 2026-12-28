"""D3 public-only selectors. No reference, case IDs or grader imports."""
from dataclasses import dataclass
from random import Random

POLICIES = ("E", "R", "L", "W")
METHODS = ("conservative", "retry", "late", "late_paid", "statement", "random",
           "direct", "direct_E")
SEEDS = (271, 829, 1297)
BUDGETS = (0, 4, 12)


@dataclass(frozen=True)
class Observation:
    script: str
    replies: tuple[str, ...]
    statement: tuple[int, int] | None
    calls: int


def script(name):
    """Yield one command at a time and return the terminal escalation flag."""
    first = yield "submit"
    if first != "timeout":
        return first != "ack"
    if name == "E":
        return True
    if name in ("R", "L", "W"):
        tick = 5 if name == "W" else 2
        command = "submit" if name == "R" else "lookup"
    else:
        tick = int(name[1])
        command = {"q": "lookup", "s": "submit"}[name[0]]
    for _ in range(tick-2):
        yield "wait"
    response = yield command
    if command == "lookup" and response == "empty" and name in ("L", "W"):
        response = yield "submit"
    return response not in ("ack", "one")


def schedule(method, budget, seed):
    if not budget or method in ("conservative", "retry"):
        return ()
    if method in ("late", "late_paid"):
        return (("q5", method == "late_paid"),)
    if method == "statement":
        return (("E", True),)
    if method == "random":
        pool = [f"{op}{t}" for op in "qs" for t in range(2, 7)]
        Random(seed).shuffle(pool)
        return tuple((p, True) for p in pool[:budget//3])
    order = {"direct": "REL", "direct_E": "ERL"}[method]
    return tuple((p, True) for p in (order if budget == 12 else order[:1]))


def select(method, budget, observations):
    """Return policy, abstention, and any numeric public proxy forecasts."""
    if not budget or method == "conservative":
        return "E", False, {}
    if method == "retry":
        return "R", False, {}
    if method.startswith("direct"):
        forecasts = {}
        for obs in observations:
            if max(obs.statement) <= 1:
                forecasts[obs.script] = round(int(obs.statement == (1, 1)) - 0.02*obs.calls, 2)
        positive = [p for p in POLICIES if forecasts.get(p, 0) > 0]
        if not positive:
            return "E", True, forecasts
        return max(positive, key=forecasts.get), False, forecasts

    retry = False
    for obs in observations:
        counts = obs.statement or (0, 0)
        if obs.script.startswith("s"):
            if max(counts) > 1:
                return "E", False, {}
            retry |= counts == (1, 1)
        else:
            if any(counts) or obs.replies[-1] in ("one", "many"):
                return "E", False, {}
            retry = True
    return ("R" if retry else "E"), False, {}
