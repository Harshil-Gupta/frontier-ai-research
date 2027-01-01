"""Offline comparison of submission metadata. No trajectory content."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).parent
REFS = [
    "17e07b1da2bbc0cadfddeea36412686e0604127b",
    "a1e85084a3960281cb06997594133e8f39ea42a7",
    "fc0055dc4e0a316c3f83133267fbd6faaa770992",
    "eb922f20204e3ed2e639699c87c6844f294d48e2"
]


def compare(data, cohort):
    if [s["ref"] for s in data] != REFS:
        raise ValueError("Unexpected snapshot sequence")
    baseline = {}
    for index, snapshot in enumerate(data):
        rows = snapshot["records"]
        if len(rows) != 5 or {r["file"] for r in rows} != set(cohort):
            raise ValueError("Incomplete cohort")
        for row in rows:
            expected = cohort[row["file"]]
            if not row["path"].startswith("web/leaderboard/public/submissions/" + expected["model"] + "_sierra_"):
                raise ValueError("Wrong model")
            if row["version"] != ("0.2.1-dev" if index < 2 else "1.0.1"):
                raise ValueError("Version mismatch")
            if index < 2 and row["banking_note"] is not None:
                raise ValueError("Earlier banking note")
            if index >= 2 and not (row["banking_note"] or "").startswith("banking_knowledge re-graded"):
                raise ValueError("Missing regrade note")
            if any(row["retail"][f"pass_{k}"] != float(expected[f"p{k}"]) for k in range(1, 5)):
                raise ValueError("Published score mismatch")
            pair = row["path"], row["retail"]
            if baseline.setdefault(row["file"], pair) != pair:
                raise ValueError("Changed path or retail results")
    return len(baseline)


if __name__ == "__main__":
    with (ROOT / "retail_scores.csv").open() as stream:
        cohort = {r["filename"]: r for r in csv.DictReader(stream)}
    data = json.loads((ROOT / "retail-versions.json").read_bytes())
    print(compare(data, cohort), "matched submissions across", len(data), "snapshots")
