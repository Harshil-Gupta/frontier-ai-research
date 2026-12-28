import unittest
from run import DATA, choose, evaluate, parse, F


class Checks(unittest.TestCase):
    def setUp(self):
        self.lines = DATA.read_text().splitlines()
        self.data = parse(self.lines)

    def test_invalid_inputs(self):
        for rows in (self.lines[:-1], self.lines + self.lines[-1:],
                     [*self.lines[:-1], self.lines[-1].replace("77.0", "101.0")],
                     [*self.lines[:-1], self.lines[-1].replace("77.0", "")],
                     [*self.lines[:-1], self.lines[-1].replace("77.0", "70.0")]):
            with self.assertRaises(ValueError):
                parse(rows)

    def test_ties(self):
        self.assertEqual(choose([1, 5, 5]), (1, 2))
        self.data["GRPO"][:3] = [443, 45, 11]
        _, _, _, score, _, _ = next(evaluate(self.data))
        self.assertEqual(score["gain"], score["uniform"])

    def test_unchanged_checkpoint(self):
        rows = list(evaluate(self.data))
        self.assertEqual(len(rows), 10)
        name, target, policy, score, best, _ = rows[5]
        self.assertEqual((name, target), ("DAPO", "Web"))
        self.assertEqual(best, 0)
        self.assertEqual(score["gain"], F(-52, 10))
        self.assertEqual(policy["gain"], (2,))

    def test_counts(self):
        rows = list(evaluate(self.data))
        self.assertEqual(sum(len(r[5]) for r in rows), 30)
        self.assertEqual(sum(v < 0 for r in rows for v in r[5]), 13)
        self.assertEqual(sum(r[3]["gain"] for r in rows), F(-51, 10))
        self.assertEqual(sum(r[3]["uniform"] for r in rows), F(164, 30))
