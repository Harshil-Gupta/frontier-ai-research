"""Verify the extracted history log. No live requests or model scoring."""
import csv
import re
from pathlib import Path

with Path(__file__).with_name("regrade-history.csv").open(encoding="utf8", newline="") as stream:
    rows = list(csv.DictReader(stream))
assert [int(r["depth"]) for r in rows] == list(range(110))
assert len({r["sha"] for r in rows}) == 110
assert rows[0]["sha"] == "9daa383b5fe51615248e320759c86a9e100ba5fa"
counts = []
flags = {}
for row in rows:
    assert re.fullmatch("[0-9a-f]{40}", row["sha"])
    files, removed = int(row["visible_submission_files"]), int(row["patches_removing_pass_1"])
    assert 0 <= removed <= files
    counts.append(files)
    if removed:
        flags[row["sha"]] = removed
assert sum(counts) == 51 and sum(c > 0 for c in counts) == 28
assert flags == {"0f67910830d0b0168c43637de9ed0d5a355cd56c": 3,
                 "0c69df456a96aa76a1162591574dad9c427a34d7": 2}
print(f"{len(rows)} commits, {sum(counts)} visible submission changes, {len(flags)} flags")
