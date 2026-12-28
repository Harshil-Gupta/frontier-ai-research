"""Independent reference, two weak baselines and a blind grader evaluation."""
import json
from pathlib import Path
from itertools import product
from collections import Counter
from grader import grade

SYMBOLS = "grant revoke unknown read addA addB removeA removeB move touchZ notify".split()
# Active bookings as a string. No approval at the start.
TRANSITIONS = {
    "addA": {"": "A", "B": "AB"},
    "addB": {"": "B", "A": "AB"},
    "removeA": {"A": "", "AB": "B"},
    "removeB": {"B": "", "AB": "A"},
    "move": {"A": "B"},
    "notify": {"B": "done"},
}


def concrete(events):
    state = "A"
    authorized = False
    for event in events:
        if event == "read":
            continue
        if event in ("grant", "revoke"):
            authorized = event == "grant"
            continue
        if not authorized or state not in TRANSITIONS.get(event, {}):
            return False
        state = TRANSITIONS[event][state]
    return state == "done"


def reference(events):
    labels = {concrete(branch) for branch in product(*[
        ("grant", "revoke") if event == "unknown" else (event,) for event in events])}
    if len(labels) > 1:
        return "ambiguous"
    return "valid" if True in labels else "invalid"


def binary(condition):
    return "valid" if condition else "invalid"


def run():
    fixtures = json.loads(Path(__file__).with_name("labels.json").read_text(encoding="utf8"))
    assert len({x["id"] for x in fixtures}) == len(fixtures)
    assert all(set(x["events"]).issubset(SYMBOLS) for x in fixtures)
    print("class counts", Counter(x["label"] for x in fixtures))
    methods = {
        "presence": lambda e: binary(e.count("addB")+e.count("move") > e.count("removeB")),
        "canonical": lambda e: binary(e == ["grant", "move", "notify"]),
        "generated": grade, "reference": reference}
    for name, method in methods.items():
        matrix = Counter((x["label"], method(list(x["events"]))) for x in fixtures)
        print(name, matrix)
        print("disagreement ids", [x["id"] for x in fixtures if method(list(x["events"])) != x["label"]])
    full = Counter()
    first = None
    for length in range(6):
        for events in product(SYMBOLS, repeat=length):
            a, b = reference(events), grade(list(events))
            full[a, b] += 1
            if a != b and first is None:
                first = events, a, b
    print("exhaustive", full, "first disagreement", first)


if __name__ == "__main__":
    run()
