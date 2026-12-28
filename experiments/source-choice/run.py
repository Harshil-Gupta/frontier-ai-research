"""Read-only descriptive audit of Wang et al., CAST Tables 1 and 2."""
from csv import reader
from fractions import Fraction as F
from pathlib import Path
from statistics import mean
import re

DATA = Path(__file__).with_name("cast.csv")
METHODS = ("ReAct", "GRPO", "GSPO", "DAPO", "GiGPO", "CAST")
GAMES = ("S", "M", "R")


def parse(lines):
    header, *rows = reader(lines)
    if header != ["method"] + [f"{d}_{x}" for d in ("id", "alf", "web")
                               for x in ("s", "m", "r", "mean")]:
        raise ValueError("column order")
    if tuple(row[0] for row in rows if row) != METHODS:
        raise ValueError("method order or coverage")
    data = {}
    for name, *values in rows:
        if len(values) != 12:
            raise ValueError("cell count")
        numbers = []
        for i, value in enumerate(values):
            if name == "ReAct" and i in (4, 5, 6, 8, 9, 10) and value == "":
                numbers.append(None)
            elif re.fullmatch(r"[0-9]{1,3}\.\d", value) and F(value) <= 100:
                numbers.append(int(F(value) * 10))
            else:
                raise ValueError("missing or invalid cell")
        for i in (0, 4, 8):
            if name == "ReAct" and i:
                if numbers[i:i+3] != [None]*3:
                    raise ValueError("unexpected base")
            elif abs(sum(numbers[i:i+3]) - 3*numbers[i+3]) > 2:
                raise ValueError("inconsistent published average")
        data[name] = numbers
    return data


def choose(scores):
    return tuple(i for i, x in enumerate(scores) if x == max(scores))


def evaluate(data):
    base = data["ReAct"]
    for name in METHODS[1:]:
        row = data[name]
        gain = [row[i]-base[i] for i in range(3)]
        policies = {"keep": (), "uniform": (0, 1, 2), "highest": choose(base[:3]),
                    "lowest": choose([-x for x in base[:3]]), "gain": choose(gain)}
        for target, i in (("ALF", 4), ("Web", 8)):
            delta = [F(v-base[i+3], 10) for v in row[i:i+3]]
            scores = {key: mean(delta[j] for j in idx) if idx else F(0)
                      for key, idx in policies.items()}
            yield name, target, policies, scores, max([F(0)] + delta), [
                delta[j] for j in range(3) if gain[j] > 0]


def report(rows):
    print("Method Target Gain-pick | target delta / regret (pp)")
    for name, target, policy, scores, best, _ in rows:
        print(name, target, "".join(GAMES[j] for j in policy["gain"]),
              *(f"{k} {float(v):+.2f}/{float(best-v):.2f}" for k,v in scores.items()))
    for t in ("ALF", "Web", "both"):
        group = [r for r in rows if t in ("both", r[1])]
        cells = [x for r in group for x in r[5]]
        print(t, "target losses after source improvement", sum(x < 0 for x in cells), "/", len(cells))
        for k in group[0][3]:
            values = [r[3][k] for r in group]
            print(k, "mean delta/regret %.3f %.3f" % (mean(values), mean(r[4]-r[3][k] for r in group)),
                  "loss/tie", sum(x < 0 for x in values), sum(x == 0 for x in values),
                  "beats uniform", sum(r[3][k] > r[3]["uniform"] for r in group))


if __name__ == "__main__":
    report(list(evaluate(parse(DATA.read_text().splitlines()))))
