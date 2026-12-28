"""Synthetic checks of the quota and strict ordering calculations, without any archive."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from unittest import TestCase, main

from tradeoff import (CODES, FEATURES, ceiling, constrained, feasible, fixed, frontier,
                      make_menu, verify)


def toy(values):
    return [dict(auto=int(f), judge=int(j), agent=a, labels=[int(h)])
            for f, j, a, h in values.split()]


def choices(d):
    """All quota vectors. Compute yield by hand from two disjoint slices per tier."""
    entries = list(d["strata"].items())
    for counts in product(*(range(n+1) for _, (n, _) in entries)):
        if sum(counts) == d["t"]:
            totals = [0, 0]
            for k, ((f, *_), (n, rate)) in zip(counts, entries):
                totals[f] += rate*k + rate*(n-k)*Q(d["reserve"], d["n"]-d["t"])
            yield totals[1], totals[0]


def brute(points, minimum):
    """Mixtures of at most two complete plans suffice for a single expectation bound."""
    possible = [x for x, y in points if y >= minimum]
    for (x, y), (s, t) in combinations(points, 2):
        if min(y, t) < minimum < max(y, t):
            possible.append(x+(s-x)*(minimum-y)/(t-y))
    return max(possible, default=None)


class TradeoffTests(TestCase):
    def test_quota_hull(self):
        groups = [toy("00a0 00a1 10b0 10b1 11b0 01a1"),
                  toy("11c1 10c1 11c0 00a1 01b0")]
        for features in FEATURES:
            menus = [make_menu(rows, 50, features) for rows in groups]
            points = set((a+c, b+d) for (a, b), (c, d) in
                         product(*(choices(m) for m in menus)))
            curve = frontier(menus)
            verify(menus, curve)
            for boundary, plans in [(curve, points),
                                    ([(y, x) for x, y in reversed(curve)],
                                     {(y, x) for x, y in points})]:
                levels = sorted({y for x, y in plans})
                for goal in [0, 9, *levels, *((a+b)/2 for a, b in zip(levels, levels[1:]))]:
                    self.assertEqual(constrained(boundary, goal), brute(plans, goal))

    def test_fixed_order_by_individual_draws(self):
        rows = toy("11a0 11a1 11b0 00a1 01a0 10b1")
        menu = make_menu(rows, 50, ("judge",))
        for order in permutations(CODES):
            def rank(i):
                return order.index(str(rows[i]["auto"])+str(rows[i]["judge"]))
            # Enumerate every consistent targeted set and every possible reserve item.
            draws = []
            for pair in combinations(range(len(rows)), 2):
                rest = set(range(len(rows))) - set(pair)
                if max(map(rank, pair)) > min(map(rank, rest)):
                    continue
                for k in rest:
                    draws.append([sum(rows[i]["auto"] == f != rows[i]["labels"][0]
                                      for i in (*pair, k)) for f in (1, 0)])
            expected = tuple(Q(sum(col), len(draws)) for col in zip(*draws))
            self.assertEqual(fixed(menu, order), expected)

    def test_zero_gains_and_flat_edges(self):
        for flags in ("11a1 10a1 00b0", "11a0 10a0 01b0", "00a1 01b1 01b1"):
            d = make_menu(toy(flags), 70, ("judge",))
            boundary = frontier([d])
            verify([d], boundary)
            self.assertEqual(ceiling([d], 0, 0)["result"], "equal_or_one_strict")
            self.assertEqual(ceiling([d], 4, 4)["result"], "impossible")

    def test_random_only_and_unknown(self):
        menu = make_menu(toy("10a0 00a1 00b1"), 10, ("judge",))
        self.assertEqual(frontier([menu]), [(Q(1, 3), Q(2, 3))])
        with self.assertRaises(ValueError):
            make_menu([dict(auto=1, labels=[None], judge=0)], 20, ())

    def test_meeting_vs_beating(self):
        self.assertEqual(feasible(2, 1, 1, 1), "equal_or_one_strict")
        self.assertEqual(feasible(2, 2, 1, 1), "strict")
        self.assertEqual(feasible(Q(9, 10), 2, 1, 1), "impossible")


if __name__ == "__main__":
    main()
