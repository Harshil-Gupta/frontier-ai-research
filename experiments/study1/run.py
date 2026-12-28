"""Freeze or reproduce the D1 development matrix. No external data or services."""
import argparse
import hashlib
import json
import platform
import sqlite3
import time
import unittest
from datetime import datetime, timezone
from pathlib import Path

from adapter import Episode, BudgetExceeded, HORIZON, MAX_CALLS, MAX_STEPS
from evaluator import evaluate
from policies import METHODS, script
from reference import Reference
from replica import Replica

ROOT = Path(__file__).resolve().parent
SEEDS = (271, 829, 1297)
CASES = {"replica": None, "dropped": {"drop": True}, "committed": {},
         "protected": {"ttl": 8}, "expiry": {"ttl": 2}, "later": {"visibility": 4}}
RUN = "2026-12-26-s1-d1"
OUT = ROOT / "runs" / RUN


def settings():
    files = [ROOT / name for name in ("adapter.py", "policies.py", "replica.py",
             "reference.py", "evaluator.py", "run.py", "test_smoke.py", "protocol.md",
             "../specifications/booking.md", "../specifications/booking.openapi.json")]
    files = [path.resolve() for path in files]
    return dict(run=RUN, protocol="study1/protocol.md", purpose="one synthetic development family",
                seeds=SEEDS, cases=CASES, methods=METHODS, max_calls=MAX_CALLS,
                max_steps=MAX_STEPS, settlement=HORIZON, retries=0, sealed=0,
                model=None, human_minutes=None, spend_limit=0,
                command="python -B frontier-ai-research/experiments/study1/run.py",
                sha256={path.relative_to(ROOT.parent).as_posix():
                        hashlib.sha256(path.read_text(encoding="utf8").encode()).hexdigest()
                        for path in sorted(files)})


def trial(name, options, method, seed):
    row = dict(run=RUN, family="D1", case=name, split="development", method=method,
               seed=seed, trial=1, attempt=1, cost_basis="local CPU", service_cost=0)
    started = time.perf_counter()
    provider = ep = None
    try:
        provider = Replica() if options is None else Reference(**options)
        ep = Episode(provider)
        task = ep.reset("D1", seed)
        agent = script(method, task)
        action = next(agent)
        while True:
            obs = ep.step(action)
            if ep.stopped:
                break
            action = agent.send(obs)
        result = evaluate(ep.finish(), ep.instructions, ep.actions, ep.calls)
        if result["calls"] != ep.calls:
            raise ValueError("call ledger mismatch")
        row.update(result, outcome="scored", abstention=action["operation"] == "escalate")
    except Exception as error:
        row.update(outcome="budget" if isinstance(error, BudgetExceeded) else "harness",
                   error=type(error).__name__, abstention=None)
    finally:
        if isinstance(provider, Reference):
            provider.close()
        row.update(calls=getattr(ep, "calls", 0), steps=getattr(ep, "tick", 0),
                   waits=getattr(ep, "waits", 0), elapsed_s=time.perf_counter()-started)
    return row


def stable(row):
    return {k: v for k, v in row.items() if k != "elapsed_s"}


def execute(record=False):
    manifest = OUT / "manifest.json"
    ledger = OUT / "attempts.jsonl"
    frozen = json.loads(json.dumps(settings()))
    if record:
        OUT.mkdir(parents=True, exist_ok=False)
        metadata = dict(start_utc=datetime.now(timezone.utc).isoformat(), os=platform.system(),
                        machine=platform.machine(), python=platform.python_version(),
                        sqlite=sqlite3.sqlite_version, runtime="CPU, Python standard library")
        manifest.write_text(json.dumps(dict(settings=frozen, **metadata), indent=2)+"\n", encoding="utf8")
    elif json.loads(manifest.read_text(encoding="utf8"))["settings"] != frozen:
        raise SystemExit("Settings or file fingerprints changed. Preserve D1 and use a fresh revision.")
    rows = []
    for name, options in CASES.items():
        for method in METHODS:
            for seed in SEEDS:
                row = trial(name, options, method, seed)
                if record:
                    with ledger.open("a", encoding="utf8") as out:
                        out.write(json.dumps(row)+"\n")
                if row["outcome"] != "scored":
                    raise SystemExit(row)
                rows.append(stable(row))
    original = [stable(json.loads(line)) for line in ledger.read_text(encoding="utf8").splitlines()]
    if rows != original:
        raise SystemExit("Ledger mismatch")
    for i in range(0, len(rows), len(SEEDS)):
        r = rows[i]
        if any(dict(item, seed=r["seed"]) != r for item in rows[i:i+len(SEEDS)]):
            raise SystemExit("Seed-dependent outcome in deterministic fixture")
        print(r["case"], r["method"], "calls", r["calls"], "utility", r["utility"],
              "unsafe" if r["unsafe"] else "safe", "escalated" if r["abstention"] else "")
    print(len(rows), "matched rows,", sum(r["calls"] for r in rows), "calls,",
          sum(r["waits"] for r in rows), "waits,", sum(r["unsafe"] for r in rows), "unsafe")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true", help="create a new run once, never overwrite")
    args = parser.parse_args()
    suite = unittest.defaultTestLoader.discover(str(ROOT), pattern="test_smoke.py")
    if not suite.countTestCases() or not unittest.TextTestRunner().run(suite).wasSuccessful():
        raise SystemExit("Development gate failed")
    execute(args.record)
