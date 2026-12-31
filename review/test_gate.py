import json
import unittest
from copy import deepcopy
from gate import ROOT, check, template, validate_sources


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads((ROOT / "review/aegis.json").read_text(encoding="utf8"))
        self.report = self.record["report"]

    def test_complete(self):
        check(self.record, self.report)

    def test_pending_or_legacy(self):
        for record in (template([self.report, self.record["packet"]]), {}):
            with self.assertRaises(ValueError):
                check(record, self.report)

    def test_sources(self):
        claim = json.loads((ROOT / self.record["packet"]).read_text(encoding="utf8"))["claims"][0]
        for key, value in (("status", "unverified"), ("status", "contradicted"),
                           ("url", "no link"), ("observation", ""), ("locator", "")):
            row = deepcopy(claim)
            row["sources"][0][key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                validate_sources(row)
        with self.assertRaises(ValueError):
            validate_sources({"sources": []})

    def test_review(self):
        for key, bad in (("reviewer", "/root/source_auditor"), ("verdict", "revise"),
                         ("claims", self.record["claims"][:-1]), ("rigor", 11),
                         ("confidence", True), ("questions", []), ("fix", "")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                check({**self.record, key: bad}, self.report)
        for group, key, bad in (("claims", "answer", ""), ("claims", "claim", "changed"),
                                ("claims", "recomputation", ""), ("claims", "evidence", {}),
                                ("claims", "alternative", ""), ("claims", "reviewer_response", ""),
                                ("questions", "ids", ["C2"]), ("questions", "status", "open"),
                                ("questions", "answer", ""), ("claims", "status", "open")):
            copy = deepcopy(self.record)
            copy[group][0][key] = bad
            with self.subTest(group=group, key=key), self.assertRaises(ValueError):
                check(copy, self.report)

    def test_changes(self):
        for name in self.record["files"]:
            with self.assertRaises(ValueError):
                check(dict(self.record, files={**self.record["files"], name: "stale"}), self.report)
        with self.assertRaises(ValueError):
            check(self.record, self.record["packet"])
