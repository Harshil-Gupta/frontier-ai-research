"""Synthetic contract checks. Run with python -B research/test_trial_audit.py."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from trial_audit import compare, examples, read_csv


HERE = Path(__file__).resolve().parent


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.before, self.cases = examples()
        self.after = self.cases["Unchanged"]

    def test_control_and_order(self):
        unchanged = compare(self.before, self.after)
        self.assertEqual(unchanged, compare(self.before, self.cases["Shuffled"]))
        self.assertTrue(unchanged["eligible"])
        self.assertEqual(unchanged["changed"], [])
        self.assertEqual(unchanged["rankings"]["standard"]["leader_change"], "unchanged")

    def test_bad_membership(self):
        for name in ("Replaced ID", "Duplicate ID", "Missing row", "IDs moved between tasks"):
            with self.subTest(name=name):
                report = compare(self.before, self.cases[name])
                self.assertEqual(report["count_match"], name != "Missing row")
                self.assertFalse(report["eligible"])
                self.assertNotIn("rankings", report)
                self.assertTrue(report["missing"])
                self.assertEqual(bool(report["duplicates_after"]), name == "Duplicate ID")
        replaced = compare(self.before, self.cases["Replaced ID"])
        self.assertEqual(replaced["added"], [("A", "standard", "cancel", "9")])
        self.assertEqual(replaced["missing"], [("A", "standard", "cancel", "4")])

    def test_duplicate_in_both_is_invalid(self):
        result = compare(self.before * 2, self.after * 2)
        self.assertFalse(result["eligible"])
        self.assertEqual(len(result["duplicates_before"]), 8)
        self.assertEqual(len(result["duplicates_after"]), 8)

    def test_ties_in_both_directions(self):
        tied = self.cases["Tie created"]
        for left, right, key in [(self.before, tied, "tie_created"),
                                 (tied, self.before, "tie_broken")]:
            report = compare(left, right)
            rank = report["rankings"]["standard"]
            self.assertEqual(rank["leader_change"], "tie changed")
            self.assertEqual(rank["pairs"][key], [["A", "B"]])
            self.assertEqual(rank["pairs"]["reversed"], [])

    def test_reversal_from_csv(self):
        before, after = [read_csv(HERE / f"trials-{s}.csv") for s in ("before", "after")]
        self.assertEqual((before, after), (self.before, self.cases["Leader reversed"]))
        report = compare(before, after)
        self.assertEqual(len(report["changed"]), 2)
        rank = report["rankings"]["standard"]
        self.assertEqual(rank["before_passes"], {"A": 3, "B": 2})
        self.assertEqual(rank["after_passes"], {"A": 2, "B": 3})
        self.assertEqual(rank["pairs"]["reversed"], [["A", "B"]])
        self.assertEqual(rank["leader_change"], "strict reversal")

    def test_regrades_can_cancel(self):
        after = [r.copy() for r in self.after]
        after[0]["outcome"], after[3]["outcome"] = "0", "1"
        report = compare(self.before, after)
        self.assertEqual(len(report["changed"]), 2)
        self.assertEqual(report["rankings"]["standard"]["leader_change"], "unchanged")

    def test_no_cross_config_ranking(self):
        def other(rows):
            return [dict(r, config="other") for r in rows]
        report = compare(self.before + other(self.before),
                         self.after + other(self.cases["Leader reversed"]))
        self.assertEqual(report["rankings"]["other"]["after_leaders"], ["B"])
        self.assertEqual(report["rankings"]["standard"]["after_leaders"], ["A"])
        self.assertFalse(compare(self.before, other(self.after))["eligible"])

    def test_unbalanced_in_both_snapshots(self):
        for n in (4, 7):
            report = compare(self.before[:n], self.after[:n])
            self.assertTrue(report["count_match"])
            self.assertFalse(report["eligible"])
            self.assertNotIn("rankings", report)

    def test_reject_invalid_fields(self):
        for key, value in (("version", "other"), ("trial_id", " "), ("agent", ""),
                           ("task", None), ("config", "standard "), ("outcome", "0.5")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                compare(self.before, [dict(self.after[0], **{key: value})] + self.after[1:])
        for invalid in ([], self.before):
            with self.assertRaises(ValueError):
                compare(self.before, invalid)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "after.csv"
            lines = (HERE / "trials-after.csv").read_text().splitlines()
            for code, rows in [(0, lines), (1, lines[:-1]), (2, ["bad,header"]),
                               (2, [lines[0] + ",agent", lines[1] + ",A"])]:
                path.write_text("\n".join(rows), encoding="utf8")
                process = subprocess.run([sys.executable, "-B", str(HERE / "trial_audit.py"),
                                          str(HERE / "trials-before.csv"), str(path)],
                                         text=True, capture_output=True)
                self.assertEqual(process.returncode, code, process.stderr)
                self.assertEqual("rankings" in json.loads(process.stdout), code == 0)


if __name__ == "__main__":
    unittest.main()
