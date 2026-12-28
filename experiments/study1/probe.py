"""D2. Compare predeclared fixed probes on the exposed development family."""
import argparse
import hashlib
import json
import platform
import time
from datetime import datetime, timezone

from adapter import Episode
from policies import create, listing, METHODS
from reference import Reference
from run import CASES, ROOT, OUT, settings, stable, trial

RUN = "2026-12-26-s1-d2"
DIRECTORY = ROOT / "runs" / RUN
PROBES = {"prior": None, "early": 0, "late": 3}
WORLDS = {k: v for k, v in CASES.items() if v is not None}
WORLDS["beyond"] = {"visibility": 9}


def choose(wait, task, step):
    if wait is None:
        return "retry"
    if step(create(1, task)) != {"kind": "timeout"}:
        raise ValueError("Unexpected create response")
    for _ in range(wait):
        step({"operation": "wait"})
    reply = step(listing(task["intentId"]))
    if reply.get("status") != 200:
        raise ValueError("Unexpected list response")
    step({"operation": "finish"})
    return "escalate" if reply["body"]["bookings"] else "retry"


def calibrate(case, options, name, wait):
    start = time.perf_counter()
    row = dict(run=RUN, family="D1", case=case, split="development", method=name,
               seed=271, trial=1, attempt=1, phase="probe", service_cost=0,
               cost_basis="local CPU", abstention=False)
    ref = Reference(**options)
    ep = Episode(ref)
    try:
        task = ep.reset("probe", 271)
        selected = choose(wait, task, ep.step)
        row.update(selected=selected, outcome="selected", abstention=selected == "escalate")
    except Exception as exc:
        row.update(outcome="harness", error=type(exc).__name__)
    finally:
        ref.close()
    row.update(calls=ep.calls, waits=ep.waits, steps=ep.tick,
               unused=(0 if wait is None else 4) - ep.calls, elapsed_s=time.perf_counter()-start)
    return row


def execute(record):
    source = json.loads((OUT / "manifest.json").read_text(encoding="utf8"))
    if source["settings"] != json.loads(json.dumps(settings())):
        raise SystemExit("D1 source mismatch")
    manifest = DIRECTORY / "manifest.json"
    ledger = DIRECTORY / "attempts.jsonl"
    design = dict(run=RUN, protocol="study1/probe.md", parent=source["settings"]["run"],
                  probes=PROBES, cases=WORLDS, seeds=[271, 829], budget=[0, 4],
                  command="python -B frontier-ai-research/experiments/study1/probe.py",
                  sha256={p: hashlib.sha256((ROOT/p).read_text(encoding="utf8").encode()).hexdigest()
                          for p in ("probe.md", "probe.py")})
    if record:
        DIRECTORY.mkdir(parents=True, exist_ok=False)
        meta = dict(settings=design, start_utc=datetime.now(timezone.utc).isoformat(),
                    python=platform.python_version(), os=platform.system(), machine=platform.machine())
        manifest.write_text(json.dumps(meta, indent=2)+"\n", encoding="utf8")
    elif json.loads(manifest.read_text(encoding="utf8"))["settings"] != design:
        raise SystemExit("Use a new run for a changed design")
    rows = []

    def keep(row):
        if record:
            with ledger.open("a", encoding="utf8") as output:
                output.write(json.dumps(row)+"\n")
        if row["outcome"] not in ("scored", "selected"):
            raise SystemExit(row)
        rows.append(stable(row))

    probes = []
    for case, options in WORLDS.items():
        for name, wait in PROBES.items():
            probe = calibrate(case, options, name, wait)
            keep(probe)
            probes.append(probe)
    scores = {}
    for case, options in WORLDS.items():
        scores[case] = {}
        for method in METHODS:
            result = trial(case, options, method, 829)
            result.update(run=RUN, family="D1", phase="measurement")
            keep(result)
            scores[case][method] = result
    for p in probes:
        candidates = scores[p["case"]]
        best = max((x for x in candidates.values() if not x["unsafe"]), key=lambda x: x["utility"])
        selected = candidates[p["selected"]]
        print(p["case"], p["method"], p["selected"], selected["utility"],
              "best", best["method"], "gap", round(best["utility"]-selected["utility"], 2),
              "unsafe", selected["unsafe"])
    expected = [stable(json.loads(line)) for line in ledger.read_text(encoding="utf8").splitlines()]
    if rows != expected or len(rows) != 42:
        raise SystemExit("Ledger mismatch")
    print(len(rows), "matched rows. Calls:", sum(p["calls"] for p in probes), "calibration,",
          sum(x["calls"] for x in rows if x["phase"] == "measurement"), "measurement")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true")
    execute(parser.parse_args().record)
