"""A4. Offline review allocation on exposed aggregate strata. Read-only by default."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
import json
from math import fsum
import platform
from time import perf_counter

from collect import ROOT, REV, check, digest, stamp
from review import METHODS, BUDGETS
from run import encode
from run_tradeoff import OUT as PARENT, exact_counts
from second import joined
from tradeoff import fixed, make_menu, num
from uncertainty import hypergeom

RUN = "2026-12-27-web-a4"
OUT = ROOT / "runs" / RUN
A = ("10", "11", "01", "00")
B = ("10", "01", "11", "00")


def strata(menu, k):
    n, rate = menu["strata"].get(tuple(map(int, k)), (0, 0))
    return n, int(n * rate)


def plans(menu):
    means = defaultdict(Q)
    for order, weight in ((A, Q(3, 4)), (B, Q(1, 4))):
        left = menu["t"]
        for key in order:
            take = min(left, strata(menu, key)[0])
            means[key] += weight * take
            left -= take
        check(left == 0, "unfilled")
    fraction = means["11"] % 1
    for increment, probability in enumerate((1-fraction, fraction)):
        if probability:
            d = {k: int(v) for k, v in means.items()}
            d["11"] += increment
            d["01"] += menu["t"] - sum(d.values())
            check(all(0 <= d[k] <= strata(menu, k)[0] for k in A), "quota")
            yield d, probability


def distribution(menu):
    result = defaultdict(float)
    total = [sum(menu[k]) for k in ("p", "m")]
    remaining = menu["n"] - menu["t"]
    for d, weight in plans(menu):
        for draw in product(*(hypergeom(*strata(menu, k), d[k]) for k in A)):
            (x, a), (y, b), (z, c), (w, e) = draw
            p, m = x+y, z+w
            mass = float(weight)*a*b*c*e
            left_p, left_m = int(total[0])-p, int(total[1])-m
            for i, pi in hypergeom(remaining, left_p, menu["reserve"]):
                for j, pj in hypergeom(remaining-left_p, left_m, menu["reserve"]-i):
                    result[p+i, m+j] += mass*pi*pj
    return result


def smoke():
    # Two choices for rounding. Enumerate each individual target and reserve draw.
    bits = [(1,0,0), (1,1,0), (1,1,1), (0,1,1), (0,1,0), (0,0,1)]
    rows = [dict(auto=f, judge=j, labels=[h]) for f, j, h in bits]
    menu = make_menu(rows, 50, ("judge",))
    expected = defaultdict(Q)
    for tier, weight in (((1,2), Q(3,4)), ((3,4), Q(1,4))):
        for pick in tier:
            for (extra,) in combinations(set(range(6))-{0,pick}, 1):
                hits = [0,0]
                for i in (0,pick,extra):
                    f, _, h = bits[i]
                    hits[f] += f != h
                expected[hits[1], hits[0]] += weight/8
    actual = distribution(menu)
    check(actual.keys() == expected.keys() and
          all(abs(actual[k]-v) < 1e-10 for k,v in expected.items()), "toy enumeration")


def scenario(groups, pct, old):
    targets = [Q(0), Q(0)]
    for method in METHODS:
        if method != "disagreement":
            totals = map(sum, zip(*(exact_counts(g, method, pct) for g in groups.values())))
            targets = list(map(max, targets, totals))
    joint = {(0,0): 1.0}
    means = [Q(0), Q(0)]
    slots = 0
    for name, rows in groups.items():
        menu = make_menu(rows, pct, ("judge",))
        slots += menu["t"] + menu["reserve"]
        for order, factor in ((A, Q(3,4)), (B, Q(1,4))):
            values = fixed(menu, order)
            check(list(map(num, values)) == old["orders"]["-".join(order)]["menus"][name], "A3")
            for k, v in enumerate(values):
                means[k] += v * factor
        partial = distribution(menu)
        next_joint = defaultdict(float)
        for (p,m), a in joint.items():
            for (i,j), b in partial.items():
                next_joint[p+i,m+j] += a*b
        joint = next_joint
    check(abs(fsum(joint.values()) - 1) < 1e-10, "mass")
    for i in (0,1):
        check(abs(fsum(k[i]*v for k,v in joint.items())-means[i]) < 1e-9, "mean")
    prob = fsum(v for (p,m),v in joint.items() if p > targets[0] and m > targets[1])
    out = dict(slots=slots, rows=sum(map(len, groups.values())), targets=list(map(num,targets)),
               means=list(map(num,means)), above_both=all(a>b for a,b in zip(means,targets)),
               probability=num(prob))
    print(out)
    return out


def main(record):
    start = stamp()
    smoke()
    parent = json.loads((PARENT/"manifest.json").read_text(encoding="utf8"))
    rows = sorted(joined().values(), key=lambda r:r["key"])
    numeric = digest(encode(rows).encode())
    check(parent["source"] == REV and parent["inputs"]["numeric"] == numeric, "archive drift")
    files = list(parent["inputs"]["files"]) + ["run_mixture.py","uncertainty.py","mixture-protocol.md"]
    old = (PARENT/"counts.json").read_bytes()
    inputs = dict(numeric=numeric, files={f:digest((ROOT/f).read_bytes()) for f in files},
                  parent_counts=digest(old))
    for f, value in parent["inputs"]["files"].items():
        check(value == inputs["files"][f], "parent code changed")
    if not record:
        check(inputs == json.loads((OUT/"manifest.json").read_text(encoding="utf8"))["inputs"], "drift")
    begin = perf_counter()
    results = {"omit":{}}
    for label, archived in json.loads(old).items():
        results[label] = {}
        for pct in BUDGETS:
            ref = archived[str(pct)]
            groups = {k:[r for r in rows if r["split"]=="test" and r["group"]==k
                         and (label=="all" or r["agent"]!="GPT")] for k in ref["by_menu"]}
            print(label, pct)
            item = results[label][str(pct)] = scenario(groups, pct, ref)
            check(item["targets"] == ref["targets"] and item["slots"] == ref["slots"], "controls")
            if label=="all" and pct==20:
                for omit in groups:
                    print("omit",omit)
                    results["omit"][omit] = scenario({k:v for k,v in groups.items() if k!=omit}, pct, ref)
    elapsed = round(perf_counter()-begin,3)
    if record:
        meta = dict(id=RUN, started=start, parent=parent["id"], inputs=inputs, source=REV,
            command="python -B frontier-ai-research/experiments/web-audit/run_mixture.py",
            protocol="mixture-protocol.md", python=platform.python_version(), os=platform.system(),
            machine=platform.machine(), dependencies="standard library", elapsed_seconds=elapsed,
            method="rational expectations and floating-point enumeration, no sampling or model calls",
            scope="post hoc on exposed A2 test rows, no holdouts, exclusions and budgets per protocol",
            null="one or both expected counts do not exceed the respective cheap maximum at 20%",
            cost="local CPU, no paid services, human time unmeasured")
        OUT.mkdir(exist_ok=False, parents=True)
        (OUT/"manifest.json").write_text(encode(meta),encoding="utf8")
        (OUT/"counts.json").write_text(encode(results),encoding="utf8")
    check((OUT/"counts.json").read_text(encoding="utf8")==encode(results), "results changed")
    print("Matched", elapsed, "seconds")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--record",action="store_true")
    main(parser.parse_args().record)
