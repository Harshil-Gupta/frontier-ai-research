"""A3. Local analysis of pinned A2 counts. Default mode never writes."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
import json
import platform
from time import perf_counter
import unittest

from collect import REV, ROOT, check, digest, stamp
from review import BUDGETS, METHODS, allocation
from run import encode
from run_review import OUT as PARENT
from second import joined
from test_tradeoff import TradeoffTests
from tradeoff import FEATURES, ceiling, fixed_orders, make_menu, num

RUN = "2026-12-27-web-a3"
OUT = ROOT / "runs" / RUN
INFO = ("functional", "agent", "judge", "agent_judge")


def exact_counts(rows, method, pct):
    """Recompute A2 with rational cutoff probabilities, including the random reserve."""
    design = allocation(rows, method, pct)
    fixed, tied = map(set, (design["fixed"], design["tied"]))
    cutoff = Q(design["cutoff_slots"], len(tied))
    audit = Q(design["audit"], len(rows)-len(fixed)-design["cutoff_slots"])
    recovered = [Q(0), Q(0)]
    for i, row in enumerate(rows):
        if row["auto"] != row["labels"][0]:
            target = 1 if i in fixed else cutoff if i in tied else 0
            recovered[row["auto"]] += target + (1-target)*audit
    return tuple(reversed(recovered))


def assess(groups, pct, prior):
    counts = {name: {} for name in groups}
    for name, rows in groups.items():
        for method in METHODS:
            result = exact_counts(rows, method, pct)
            counts[name][method] = result
            old = prior[name]["expected"][str(pct)][method]
            check(all(abs(float(v)-old[k]) < 1e-7
                      for k, v in zip(("auto_only", "human_only"), result)), "A2 mismatch")
    totals = {method: tuple(map(sum, zip(*(d[method] for d in counts.values()))))
              for method in METHODS}
    cheap = [v for k, v in totals.items() if k != "disagreement"]
    p0, m0 = map(max, zip(*cheap))
    report = dict(targets=[num(p0), num(m0)], controls={k: list(map(num, v))
                  for k, v in totals.items()}, limits={})
    for name, fields in zip(INFO, FEATURES):
        menus = {g: make_menu(rows, pct, fields) for g, rows in groups.items()}
        report["limits"][name] = ceiling(list(menus.values()), p0, m0)
        if name == "judge":
            report["orders"] = fixed_orders(menus, p0, m0)
            report["classifications"] = dict(Counter(d["result"] for d in report["orders"].values()))
            report["by_menu"] = {k: dict(n=d["n"], target_slots=d["t"], reserve=d["reserve"],
                control_yields={m: list(map(num, v)) for m, v in counts[k].items()})
                for k, d in menus.items()}
            report["slots"] = sum(d["t"] + d["reserve"] for d in menus.values())
            report["reserve"] = sum(d["reserve"] for d in menus.values())
            for result in report["orders"].values():
                for component, bound in zip(("p", "m"), ("max_passes", "max_misses")):
                    check(result[component] <= report["limits"][name][bound], "order exceeds bound")
    return report


def main(record):
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TradeoffTests)
    check(unittest.TextTestRunner().run(suite).wasSuccessful(), "synthetic test failed")
    start = stamp()
    rows = sorted(joined().values(), key=lambda x: x["key"])
    parent = json.loads((PARENT / "manifest.json").read_text(encoding="utf8"))
    numeric = digest(encode(rows).encode())
    check(parent["source"] == REV and parent["signatures"]["numeric"] == numeric, "archive drift")
    old = (PARENT / "counts.json").read_bytes()
    inputs = dict(numeric=numeric, parent_counts=digest(old), files={
        f: digest((ROOT/f).read_bytes()) for f in ("tradeoff.py", "tradeoff-protocol.md",
            "run_tradeoff.py", "test_tradeoff.py", "review.py", "collect.py", "second.py", "run.py")})
    if not record:
        check(json.loads((OUT/"manifest.json").read_text(encoding="utf8"))["inputs"] == inputs,
              "source, protocol or cache changed")
    base = json.loads(old)["menus"]
    test = [r for r in rows if r["split"] == "test"]
    begin = perf_counter()
    results = {}
    for label, size in (("all", 1106), ("without_GPT", 806)):
        subset = [r for r in test if label == "all" or r["agent"] != "GPT"]
        groups = {g: [r for r in subset if r["group"] == g] for g in base[label]}
        check(sum(map(len, groups.values())) == len(subset) == size, "split drift")
        results[label] = {}
        for pct in BUDGETS:
            row = results[label][str(pct)] = assess(groups, pct, base[label])
            print(label, pct, row["slots"], row["targets"], row["classifications"],
                  [row["limits"][k]["result"] for k in INFO])
    elapsed = round(perf_counter()-begin, 3)
    dest = OUT / "counts.json"
    if record:
        meta = dict(id=RUN, started=start, parent=parent["id"], inputs=inputs, source=REV,
            command="python -B frontier-ai-research/experiments/web-audit/run_tradeoff.py",
            preparation="A1 and A2 pinned numeric caches and A2 recorded run required",
            initial="--record once", protocol="tradeoff-protocol.md", python=platform.python_version(),
            os=platform.system(), machine=platform.machine(), dependencies="standard library",
            scope="post hoc, exposed data only, no holdouts or training", method="exact fractions",
            budgets=list(BUDGETS), metrics=["expected disputed passes", "expected missed successes"],
            control="maximum of four A2 cheap methods for each direction separately",
            null="No single fixed ordering strictly beats both cheap expected yields",
            uncertainty="exact finite archive expectations, no uncertainty claim for new samples",
            exclusions="test records only, separate sensitivity without GPT", random="none",
            cost="local CPU only, no paid services, no human time measured", elapsed_seconds=elapsed)
        OUT.mkdir(exist_ok=False, parents=True)
        (OUT/"manifest.json").write_text(encode(meta), encoding="utf8")
        dest.write_text(encode(results), encoding="utf8")
    check(dest.read_text(encoding="utf8") == encode(results), "aggregate mismatch")
    print("Matched", elapsed, "seconds")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--record", action="store_true")
    main(parser.parse_args().record)
