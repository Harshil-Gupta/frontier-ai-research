"""Finite-archive upper bounds for fixed quotas, with exact supporting-line checks."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import ceil

from collect import check

# First digit is the functional verdict. Second digit is the model verdict.
CODES = ("00", "01", "10", "11")
FEATURES = ((), ("agent",), ("judge",), ("agent", "judge"))


def make_menu(rows, pct, features):
    n = len(rows)
    slots = ceil(n * pct / 100)
    reserve = ceil(slots / 5)
    t = slots - reserve
    audit = Q(reserve, n-t)
    pool = defaultdict(list)
    for r in rows:
        check(r["labels"][0] in (0, 1) and r["judge"] in (0, 1), "incomplete verdicts")
        key = (r["auto"],) + tuple(r[f] for f in features)
        pool[key].append(r["auto"] != r["labels"][0])
    strata = {k: (len(values), Q(sum(values), len(values))) for k, values in pool.items()}
    rates = [[], []]
    for k, (count, value) in strata.items():
        rates[k[0]].extend([value] * count)
    fail, passed = [sorted(r, reverse=True) for r in rates]
    return dict(n=n, t=t, reserve=reserve, a=audit, p=passed, m=fail, strata=strata)


def frontier(menus):
    x = y = Q(0)
    slopes = []
    for d in menus:
        p, m, a, t = (d[k] for k in ("p", "m", "a", "t"))
        first = max(0, t-len(m))
        last = min(t, len(p))
        x += a*sum(p) + (1-a)*sum(p[:first])
        y += a*sum(m) + (1-a)*sum(m[:t-first])
        for i in range(first, last):
            gain, loss = (1-a) * p[i], (1-a) * m[t-i-1]
            if gain:
                slopes.append((loss/gain, gain, loss))
    points = [(x, y)]
    # Stable sort preserves within-menu order for equal slopes.
    for slope, gain, loss in sorted(slopes, key=lambda z: z[0]):
        x += gain
        y -= loss
        points.append((x, y))
    return points


def support(menus, wp, wm):
    """Maximum weighted score by directly filling each menu's slots."""
    value = Q(0)
    for d in menus:
        scores = []
        for key, (count, rate) in d["strata"].items():
            scores.extend([rate*(wp if key[0] else wm)] * count)
        value += d["a"]*sum(scores) + (1-d["a"])*sum(sorted(scores, reverse=True)[:d["t"]])
    return value


def verify(menus, points):
    check(points[0][1] == support(menus, 0, 1), "incorrect maximum misses")
    check(points[-1][0] == support(menus, 1, 0), "incorrect maximum passes")
    seen = {}
    for (x, y), (xx, yy) in zip(points, points[1:]):
        check(xx > x and yy <= y, "invalid frontier")
        cost = (y-yy)/(xx-x)
        if cost not in seen:
            seen[cost] = support(menus, cost, 1)
        check(x*cost + y == xx*cost + yy == seen[cost], "line does not support all allocations")
    return len(seen)


def constrained(points, minimum_y):
    """Maximize x for a lower bound on y. The boundary may include flat segments."""
    x, y = points[0]
    if y < minimum_y:
        return None
    for xx, yy in points[1:]:
        if yy < minimum_y:
            return x + (xx-x)*(y-minimum_y)/(y-yy)
        x, y = xx, yy
    return x


def feasible(p_at_m, m_at_p, target_p, target_m):
    if p_at_m is None or m_at_p is None or p_at_m < target_p or m_at_p < target_m:
        return "impossible"
    if p_at_m > target_p and m_at_p > target_m:
        return "strict"
    return "equal_or_one_strict"


def num(value):
    return None if value is None else round(float(value), 8)


def ceiling(menus, p0, m0):
    points = frontier(menus)
    lines = verify(menus, points)
    p = constrained(points, m0)
    m = constrained([(y, x) for x, y in reversed(points)], p0)
    return dict(max_passes_at_misses=num(p), max_misses_at_passes=num(m),
                pass_gap=num(p-p0) if p is not None else None,
                miss_gap=num(m-m0) if m is not None else None,
                result=feasible(p, m, p0, m0), lines=lines,
                max_passes=num(points[-1][0]), max_misses=num(points[0][1]))


def fixed(menu, order):
    """Strict priority between four codes. Ties within a code are uniform."""
    left = menu["t"]
    hits = [Q(0), Q(0)]
    for tier in order:
        f, j = int(tier[0]), int(tier[1])
        count, rate = menu["strata"].get((f, j), (0, 0))
        slots = min(count, left)
        hits[f] += (menu["a"] * count + (1-menu["a"]) * slots) * rate
        left -= slots
    check(not left, "bad fixed order")
    return hits[1], hits[0]


def fixed_orders(menus, p0, m0):
    output = {}
    for order in permutations(CODES):
        by_menu = {name: fixed(m, order) for name, m in menus.items()}
        p, m = (sum(values) for values in zip(*by_menu.values()))
        output["-".join(order)] = dict(p=num(p), m=num(m), total=num(p+m),
                                      result=feasible(p, m, p0, m0),
                                      menus={k: list(map(num, v)) for k, v in by_menu.items()})
    return output
