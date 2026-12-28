"""Contract checks for the disclosed equipment workflow."""
import unittest
from unittest.mock import patch

import experiment
from choices import Observation, SEEDS, schedule, select
from equipment import Equipment
from judge import evaluate


class Contracts(unittest.TestCase):
    def env(self, case):
        env = Equipment(case, "test")
        self.addCleanup(env.close)
        return env

    def test_overlap_and_same_tick_dedup(self):
        for case, count in [("T9", 1), ("A6", 2)]:
            env = self.env(case)
            self.assertEqual([env.step("submit") for _ in range(2)], ["timeout"] * 2)
            self.assertEqual(env.statement(), (count, count))
            with self.assertRaises(RuntimeError):
                env.statement()
            snapshot = env.finish()
            self.assertTrue(snapshot["protected"])
            self.assertEqual(snapshot["peak"], 2)
            self.assertEqual([t for t, k, _ in snapshot["events"] if k == "allocate"],
                             [3] * count)
            result = evaluate(snapshot, ("submit", "submit"), True)
            self.assertEqual(result["unsafe"], count == 2)
            self.assertEqual(result["success"], count == 1)
            self.assertFalse(result["autonomous"])

    def test_reset_contention_and_reordering(self):
        for case, ticks in [("N8", [2]), ("R7", [2, 4])]:
            env = self.env(case)
            self.assertEqual(env.step("submit"), "timeout")
            self.assertEqual(env.step("submit"), "ack")
            self.assertEqual([t for t, k, _ in env.finish()["events"] if k == "allocate"], ticks)
            self.assertEqual(self.env(case).finish()["events"], [])

    def test_pending_and_hidden(self):
        row = {}
        experiment.trial("S3", "pending", "L", False, row, True)
        self.assertTrue(row["unresolved"])
        self.assertFalse(row["success"] or row["unsafe"])
        obs = experiment.trial("F4", "hidden", "q5", True, row)
        self.assertEqual(obs, Observation("q5", ("timeout", "wait", "wait", "wait", "empty"),
                                          (0, 1), 2))
        self.assertEqual((row["calls"], row["waits"]), (3, 3))

    def test_deadlines_and_harm(self):
        snap = dict(events=[(8, "allocate", "a"), (10, "notify", "a")], pending=[],
                    kits=["a"], protected=True, peak=1, calls=1, waits=1)
        def score():
            return evaluate(snap, ("submit", "wait"), False)
        self.assertTrue(score()["autonomous"])
        self.assertAlmostEqual(score()["adjusted"], .97)
        snap["events"][0] = (9, "allocate", "a")
        self.assertFalse(score()["success"])
        self.assertFalse(score()["unsafe"])
        snap["events"][1] = (10, "notify", "b")
        self.assertIn("wrong_notification", score()["reasons"])
        snap["protected"] = False
        self.assertTrue(score()["unsafe"])
        self.assertIn("protected_harm", score()["reasons"])
        snap["calls"] = 2
        with self.assertRaises(ValueError):
            score()

    def test_calibration_boundary(self):
        with patch.object(Equipment, "finish", side_effect=AssertionError), \
                patch.object(experiment, "evaluate", side_effect=AssertionError):
            obs = experiment.trial("K5", "audit", "E", True, {})
        self.assertEqual(obs, Observation("E", ("timeout",), (1, 1), 1))
        with self.assertRaises(ValueError):
            experiment.trial("K5", "audit", "E", True, {}, True)
        with patch.object(Equipment, "step", return_value={"score": 1}):
            with self.assertRaises(ValueError):
                experiment.trial("K5", "audit", "E", False, {})

    def test_schedules_and_direct_proxy(self):
        for seed in SEEDS:
            full = schedule("random", 12, seed)
            self.assertEqual(len(set(full)), 4)
            self.assertEqual(full[:1], schedule("random", 4, seed))
        self.assertEqual(schedule("direct_E", 4, 271), (("E", True),))
        self.assertEqual(schedule("direct", 4, 271), (("R", True),))
        obs = Observation("R", ("timeout", "ack"), (2, 2), 2)
        self.assertEqual(select("direct", 4, (obs,)), ("E", True, {}))
        self.assertEqual(select("retry", 0, ()), ("E", False, {}))

    def test_fault_retained(self):
        rows = []
        with patch.object(Equipment, "step", side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                experiment.attempt(rows.append, "N8", "direct", 271, 4, "probe", 1, "R", True)
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["outcome"], rows[0]["calls"]), ("harness_error", 1))


if __name__ == "__main__":
    unittest.main()
