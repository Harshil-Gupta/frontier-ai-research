import itertools
import random
import unittest

from review import allocation, estimate, expected, issue, menu_scores, precision, ranking, sample
from second import verdict
from uncertainty import combine, recovered, summarize


def fixture():
    return [dict(agent=a, task=str(t), split="test", auto=f, judge=j, labels=[h],
                 error=False, truncated=False, steps=t+1)
            for t, pairs in enumerate([[(1, 0, 0), (0, 0, 1)], [(0, 1, 1), (1, 1, 1)],
                                       [(1, 0, 1), (0, 0, 1)]])
            for a, (f, j, h) in zip(("A", "B"), pairs)]


class ReviewTests(unittest.TestCase):
    def test_parse(self):
        self.assertIsNone(verdict(None))
        self.assertIsNone(verdict({"choices": []}))
        for text, expected_value in (("<success>Successful</success>", 1),
                                     ("<success> NO </success>", 0),
                                     ("<success>Unclear</success>", None),
                                     ("invalid", None)):
            self.assertEqual(verdict({"choices": [{"message": {"content": text}}]}), expected_value)

    def test_uniform_and_full(self):
        rows = fixture()
        self.assertEqual(precision(rows, "auto"), dict(tp=2, fp=1, fn=3))
        self.assertEqual(precision(rows, "judge"), dict(tp=2, tn=1, fn=3))
        for method in ("passes", "failures", "uniform", "flags", "disagreement"):
            d = allocation(rows, method, 100)
            self.assertEqual(d["probs"], [1]*6)
            self.assertEqual(sample(d, random.Random(5)), list(range(6)))
        x = expected(rows, "uniform", 20)
        self.assertEqual(x["budget"], 2)
        self.assertEqual(x["human_only"], 1.0)
        self.assertAlmostEqual(x["auto_only"], 1/3)
        self.assertEqual(ranking(rows)["human"], ["B"])

    def test_probabilities_by_enumeration(self):
        rows = fixture()
        base = menu_scores(rows, "auto")
        human = menu_scores(rows, "human")
        for method in ("disagreement", "flags", "passes", "uniform", "failures"):
            design = allocation(rows, method, 50)
            sets = []
            for tie in itertools.combinations(design["tied"], design["cutoff_slots"]):
                fixed = set(design["fixed"]) | set(tie)
                for extra in itertools.combinations(set(range(len(rows)))-fixed, design["audit"]):
                    sets.append(fixed | set(extra))
            for i, p in enumerate(design["probs"]):
                self.assertAlmostEqual(p, sum(i in s for s in sets) / len(sets))
            for target in ("auto_only", "human_only", "agree"):
                flags = [issue(row) == target for row in rows]
                distribution = recovered(design, flags)
                counts = [sum(flags[i] for i in s) for s in sets]
                self.assertEqual(set(distribution), set(counts))
                for value, p in distribution.items():
                    self.assertAlmostEqual(p, counts.count(value)/len(sets))
            estimates = [estimate(rows, base, s, design["probs"], True) for s in sets]
            for a in human:
                self.assertAlmostEqual(sum(totals[a] for totals in estimates)/len(sets), human[a])

    def test_combined(self):
        half = {0: 0.5, 1: 0.5}
        self.assertEqual(summarize(combine([half, half])),
                         dict(mean=1, central95=[0, 2], p_zero=0.25))

    def test_no_label_leakage(self):
        rows = fixture()
        for m in ("disagreement", "flags", "passes", "uniform", "failures"):
            self.assertEqual(allocation(rows, m, 40),
                             allocation([dict(r, labels=[None]) for r in rows], m, 40))
        self.assertEqual(issue(dict(rows[0], labels=[None])), "unknown")
        self.assertEqual(ranking([dict(r, judge=None) for r in rows]), {"tasks": 0})


if __name__ == "__main__":
    unittest.main()
