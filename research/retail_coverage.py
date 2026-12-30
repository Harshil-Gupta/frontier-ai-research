"""Static tau2 retail coverage. Optional argument verifies against the raw Git blob."""
import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REV = "eb922f20204e3ed2e639699c87c6844f294d48e2"
BLOB = "e95a9f898b2d1f6568ea8faec78edc3767ce747d"
WRITES = {"cancel_pending_order", "exchange_delivered_order_items",
          "return_delivered_order_items", "modify_user_address",
          "modify_pending_order_address", "modify_pending_order_items",
          "modify_pending_order_payment"}


def project(path):
    raw = Path(path).read_bytes()
    if hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() != BLOB:
        raise ValueError("Expected pinned retail/tasks.json with original line endings")
    out = []
    for task in json.loads(raw):
        e = task["evaluation_criteria"]
        if e.get("env_assertions"):
            raise ValueError("Review environment checks")
        out.append([task["id"], "|".join(a["name"] for a in e["actions"] or []),
                    "|".join(e["reward_basis"]), str(len(e.get("nl_assertions") or [])),
                    str(len(e.get("communicate_info") or []))])
    return out


def main():
    with (HERE / "retail_coverage.csv").open(newline="") as f:
        header, *rows = csv.reader(f)
    assert header == ["id", "actions", "basis", "nl", "communicate"]
    assert sorted(int(r[0]) for r in rows) == list(range(114))
    if len(sys.argv) > 1:
        assert project(sys.argv[1]) == rows, "Projection changed"
    writes, uncovered, multi, comm = [], [], [], []
    for task, actions, basis, nl, info in rows:
        assert basis in ("DB", "DB|NL_ASSERTION")
        count = sum(a in WRITES for a in actions.split("|"))
        if count:
            writes.append(task)
            if basis == "DB" or int(nl) == 0:
                uncovered.append(task)
                if count > 1:
                    multi.append(task)
                if int(info):
                    comm.append(task)
    print("tasks, writes, no active NL, multiple among those, inactive info IDs:",
          len(rows), len(writes), len(uncovered), len(multi), comm)
    audit = json.loads((HERE.parent / "experiments/handoff-audit/aggregate.json").read_text())
    assert audit["revision"] == REV
    total = lower = repeated = 0
    for name in audit["compared"]:
        model = audit["models"][name]
        assert not model["missing"] and not model["mismatches"]
        successes, _ = model["scores"]["recorded"]
        # All other tasks could contribute at most four successes apiece.
        minimum = max(0, successes - 4 * (len(rows) - len(uncovered)))
        multiple = max(0, successes - 4 * (len(rows) - len(multi)))
        print(name, successes, minimum, multiple)
        total += successes
        lower += minimum
        repeated += multiple
    print("passes, lower bound, multiple-write lower bound:", total, lower, repeated)


if __name__ == "__main__":
    main()
