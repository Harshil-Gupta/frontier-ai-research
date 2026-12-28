"""Record once, otherwise reproduce the development comparison without writing."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import sqlite3
import unittest

from choices import BUDGETS, METHODS, POLICIES, SEEDS, schedule
from equipment import CASES
from experiment import RUN, calibrate, comparison, measure
from test_d3 import Contracts

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "runs" / RUN
COMMAND = "python -B frontier-ai-research/experiments/study1/d3/run.py"


def encode(obj):
    return json.dumps(obj, sort_keys=True, allow_nan=False)


def manifest():
    files = ("design.md", "equipment.md", "equipment.py", "judge.py", "choices.py",
             "experiment.py", "run.py", "test_d3.py")
    return dict(
        run=RUN, utc=datetime.now(timezone.utc).isoformat(), protocol="study 1 D3 design.md",
        objective="Compare tick-5 check to retry-first direct at 4 calls",
        null="No mean regret reduction", stop="Simple safe mean gap below 0.05 or any audit failure",
        cwd="YC", verify=COMMAND, record=COMMAND+" --record",
        sha256={f: hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files},
        system=platform.system(), machine=platform.machine(), python=platform.python_version(),
        sqlite=sqlite3.sqlite_version, dependencies="stdlib only", model=None,
        inputs="One invented equipment family, all exposed development, no split or graph screening",
        authors="Separate roles described in design, prior authorship unverified. Coordinator reviewed all.",
        cases=CASES, seeds=SEEDS, randomness="random schedules only, paired by seed",
        budgets=BUDGETS, policies=POLICIES, methods=METHODS, action_ticks=6,
        operational_cap=3, statement_cost=1, settlement=10,
        metric="Best safe utility minus selected utility including unsafe. Exact ties in policy order.",
        utility="Timely safe completion minus min(0.2, 0.02 per call). Sensitivity subtracts 0.10 per escalation and 0.01 per wait.",
        analysis="Equal cases, seeds within case. Inclusive 0.02 tie band. No family interval.",
        abstain="E", failures="Stop, no retries or exclusions", review="Clean process comparison",
        spend_cap=0, human_minutes=None)


def check(condition, context):
    if not condition:
        raise ValueError(context)


def decision_key(row):
    return tuple(row[k] for k in ("case", "budget", "method", "seed"))


def audit(choices, attempts):
    expected = {(c, b, m, s) for c in CASES for b in BUDGETS for m in METHODS
                for s in (SEEDS if m == "random" else SEEDS[:1])}
    probes = defaultdict(list)
    for row in attempts:
        check(row["outcome"] == "observed" and row["resets"] == 1, "Incomplete probe")
        probes[decision_key(row)].append(row)
    transcripts = {}
    for choice in choices:
        key = decision_key(choice)
        expected.remove(key)
        _, budget, method, seed = key
        rows = probes.pop(key, [])
        plan = schedule(method, budget, seed)
        check(len(rows) == len(plan) == choice["resets"], key)
        for i, (row, (script, paid)) in enumerate(zip(rows, plan), 1):
            obs = row["public"]
            check(row["trial"] == i and row["script"] == obs["script"] == script != "W", key)
            check(row["statement_calls"] == paid == (obs["statement"] is not None), key)
            check(row["waits"] == obs["replies"].count("wait") and
                  row["calls"] - paid == obs["calls"] == len(obs["replies"]) - row["waits"], key)
        check(sum(r["calls"] for r in rows) == choice["spent"] == budget-choice["unused"]
              and choice["unused"] >= 0, key)
        check(sum(r["waits"] for r in rows) == choice["probe_waits"], key)
        check(choice["selected"] in POLICIES and (budget or choice["selected"] == "E"), key)
        transcripts[key] = encode([r["public"] for r in rows])
    check(not expected and not probes, "Missing decisions or orphan probes")
    return transcripts


def summarize(decisions, transcripts, outcomes):
    print("budget method n spent resets waits abstain unsafe success auto escalated pending "
          "gap>.02 mean-gap adjusted-gap groups safe-floor")
    for budget in BUDGETS:
        for method in METHODS:
            rows = [d for d in decisions if d["budget"] == budget and d["method"] == method]
            groups = defaultdict(list)
            for d in rows:
                groups[transcripts[decision_key(d)]].append(d)
            # Within each identical transcript a safe rule can choose only one common policy.
            floor = 0
            for group in groups.values():
                check(len({d["selected"] for d in group}) == 1, "Inconsistent choice")
                possible = []
                for p in POLICIES:
                    if all(not outcomes[d["case"]][p]["unsafe"] for d in group):
                        possible.append(sum(outcomes[d["case"]][d["best"]]["utility"]
                                            - outcomes[d["case"]][p]["utility"] for d in group))
                floor += min(possible)
            counts = [sum(d[k] for d in rows) for k in
                      ("spent", "resets", "probe_waits", "abstention", "unsafe", "success",
                       "autonomous", "escalated", "unresolved")]
            gaps = [round(sum(d[k] for d in rows)/len(rows), 6) for k in ("gap", "gap_adjusted")]
            print(budget, method, len(rows), *counts, sum(d["gap"] > .02 for d in rows),
                  *gaps, len(groups), round(floor/len(rows), 6))


def main(record):
    info = json.loads(encode(manifest()))
    path = OUT / "manifest.json"
    if record:
        OUT.mkdir(exist_ok=False)
        path.write_text(json.dumps(info, indent=2)+"\n", encoding="utf8")
    else:
        frozen = json.loads(path.read_text(encoding="utf8"))
        check(info["sha256"] == frozen["sha256"], "Changed inputs, use a new revision")
    tests = unittest.defaultTestLoader.loadTestsFromTestCase(Contracts)
    check(unittest.TextTestRunner().run(tests).wasSuccessful(), "Contract failure")
    ledgers = {"attempts": [], "choices": [], "decisions": []}

    def emit(name, row):
        ledgers[name].append(row)
        if record:
            with (OUT / (name+".jsonl")).open("a", encoding="utf8") as f:
                print(encode(row), file=f)

    def log(row):
        emit("attempts", row)

    for decision in calibrate(log):
        emit("choices", decision)
    attempts = ledgers["attempts"]
    transcripts = audit(ledgers["choices"], attempts)
    split = len(attempts)
    outcomes = measure(log)
    measured = attempts[split:]
    check(len(measured) == len(CASES)*len(POLICIES) and
          {(r["case"], r["script"]) for r in measured} == {(c,p) for c in CASES for p in POLICIES}
          and all(r["outcome"] == "scored" and r["resets"] == 1 and not r["statement_calls"]
                  for r in measured), "Measurement mismatch")
    for decision in ledgers["choices"]:
        emit("decisions", comparison(decision, outcomes[decision["case"]]))
    for name, rows in ledgers.items():
        saved = (OUT / (name+".jsonl")).read_text(encoding="utf8").splitlines()
        check(len(rows) == len(saved), name)
        for i, (row, line) in enumerate(zip(rows, saved), 1):
            prior, current = json.loads(line), json.loads(encode(row))
            if name == "attempts":
                for entry in (prior, current):
                    check(entry.pop("elapsed_s") >= 0, "Bad timing")
            check(encode(prior) == encode(current), (name, i))
        print(name, len(rows), "matched")
    for label, rows in [("probe", attempts[:split]), ("measurement", measured)]:
        print(label, len(rows), {k: sum(r[k] for r in rows) for k in
                                 ("calls", "statement_calls", "waits", "elapsed_s")})
    summarize(ledgers["decisions"], transcripts, outcomes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    main(parser.parse_args().record)
