"""Post hoc cost analysis on Q1. Run with Python 3.10+ and -B."""
from fractions import Fraction as F
from itertools import combinations

from inputs import read_inputs, fingerprints
from method import ASK, LETTERS, SPACE, TEST, accepts, check, make_plan
from evaluate import label

WIDE = tuple(LETTERS) + tuple(''.join(p) for p in combinations(LETTERS, 2))
TARGET = tuple(s for s in TEST if len(s) == 3)
EVERY = (None,) + WIDE
NAMES = ('none', 'direct', 'uniform', 'uniform+', 'split', 'split+', 'risk', 'risk+')


def votes(rules):
    """Mass of accepting rules for each target conditional on each possible reply."""
    rows = {(q, b): [0] * (len(TARGET) + 1) for q in EVERY for b in (0, 1)}
    for rule in rules:
        accepted = [i for i, t in enumerate(TARGET, 1) if accepts(rule, t)]
        for q in EVERY:
            r = rows[q, int(q is None or accepts(rule, q))]
            r[0] += 1
            for i in accepted:
                r[i] += 1
    return rows


FULL = votes(SPACE)


def choose(panel, direct, prior, price):
    counts = votes(panel)
    total = 100 * len(SPACE) * len(panel)
    split, risk, decoder = {}, {}, {}
    for q in EVERY:
        loss, mass = 0, 0
        for reply in (0, 1):
            if q is None and not reply:
                continue
            key = q, reply
            n, *ys = [prior*len(SPACE)*a + (100-prior)*len(panel)*b
                      for a, b in zip(counts[key], FULL[key])]
            check(n > 0 and all(0 <= y <= n for y in ys), "invalid posterior")
            mass += n
            decoder[key] = tuple(price*(n-y) < y for y in ys)
            loss += sum(min(y, price*(n-y)) for y in ys)
        check(mass == total, "reply probability")
        risk[q] = loss
        split[q] = abs(len(panel) - 2*counts[q, 1][0])

    def minimize(menu, values):
        minimum = min(values[q] for q in menu)
        return tuple(q for q in menu if values[q] == minimum)

    options = ((None,), (direct,), ASK, WIDE, minimize(ASK, split), minimize(WIDE, split),
               minimize(ASK, risk), minimize(WIDE, risk))
    check(risk[options[-1][0]] <= risk[options[-2][0]] <= risk[None], "Bayes inequality")
    if price == 1:
        original, labels = make_plan(panel, direct, prior)
        check(original['split'] == options[4], "Q1 split")
        for key, decisions in labels.items():
            check(tuple(d for d, x in zip(decisions, TEST) if len(x) == 3) == decoder[key],
                  "Q1 decoder mismatch")
    return dict(zip(NAMES, options)), decoder


def measure(rows, prior, price):
    outcomes = {name: [] for name in NAMES}
    extra = {name: F(0) for name in NAMES}
    for panel, direct, owner in rows.values():
        options, decoder = choose(panel, direct, prior, price)
        truth = tuple(label(owner, item) for item in TARGET)
        costs = {}
        for q in EVERY:
            prediction = decoder[q, label(owner, q) if q else 1]
            fa = sum(p and not t for p, t in zip(prediction, truth))
            fr = sum(t and not p for p, t in zip(prediction, truth))
            costs[q] = fa, fr, price*fa + fr
        for name, queries in options.items():
            n = len(queries)
            extra[name] += F(sum(q is not None and q not in ASK for q in queries), n)
            outcomes[name].append(tuple(F(sum(costs[q][i] for q in queries), n) for i in range(3)))
    totals = {name: tuple(map(sum, zip(*items))) for name, items in outcomes.items()}
    for name in NAMES:
        fa, fr, cost = totals[name]
        check(price*fa+fr == cost, "cost accounting")
        margin = (totals['none'][2]-cost)/len(rows)
        print(f"{name:10} {float(fa):7.3f} {float(fr):7.3f} {float(cost):8.3f}"
              f" {float(extra[name]/len(rows)):7.3f} {float(margin):8.3f}")
    for method, control in [('risk+', 'risk'), ('risk+', 'split+'), ('risk+', 'none')]:
        diff = [a[2]-b[2] for a,b in zip(outcomes[method], outcomes[control])]
        check(sum(diff) == totals[method][2]-totals[control][2], "pairing")
        print(method, 'vs', control, 'W/T/L', sum(d<0 for d in diff), diff.count(0), sum(d>0 for d in diff))
    return totals


def main():
    rows = read_inputs()
    check(len(TARGET)==20 and len(WIDE)==21 and not set(TARGET).intersection(WIDE), "overlap")
    check(all(label(rule, item) == accepts(rule, item) for item in WIDE+TARGET for rule in SPACE),
          "two interpreters disagree")
    print(fingerprints())
    valid = sum(label(owner, s) for _,_,owner in rows.values() for s in TARGET)
    print('valid/invalid', valid, len(rows)*len(TARGET)-valid)
    for prior in (50,90):
        previous = None
        for price in (1,4,16):
            print("prior, cost", prior, price, "  FA      FR      loss    new%/100 margin")
            totals = measure(rows, prior, price)
            if previous:
                for name in NAMES[:6]:
                    check(previous[name][0]>=totals[name][0] and previous[name][1]<=totals[name][1],
                          "fixed selector costs must be monotone")
            previous = totals


if __name__ == "__main__":
    main()
