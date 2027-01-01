"""Compare selected identities only. Never certify scorer provenance."""
import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def identities(rows):
    result = {}
    seen = set()
    for r in rows:
        task = str(r["task_id"])
        uid = r["id"]
        if not isinstance(uid, str) or not uid.strip() or uid in seen:
            raise ValueError("invalid or repeated id")
        seen.add(uid)
        if task not in {"30", "31", "32"}:
            continue
        if type(r["trial"]) is not int or (task, r["trial"]) in result:
            raise ValueError("invalid or duplicate slot")
        result[task, r["trial"]] = uid
    if any(sum(k[0] == t for k in result) != 4 for t in ("30", "31", "32")):
        raise ValueError("incomplete selection")
    return result


def fingerprint(ids):
    lines = sorted(f"{task}|{trial}|{uid}" for (task, trial), uid in ids.items())
    h = 0
    for c in "\n".join(lines):
        h = (h * 257 + ord(c)) % (2**127 - 1)
    return h


def compare(original, companion):
    rows = companion["simulation_index"]
    if isinstance(rows, dict):
        rows = rows.values()
    if identities(original["simulations"]) != identities(rows):
        raise ValueError("identity difference")
    if original["info"]["git_commit"] != companion["info"]["git_commit"]:
        raise ValueError("revision conflict")
    return "IDs match only. Scorer remains unverified."


def main(folder, companions=None):
    audit = json.loads((HERE.parent / "experiments/handoff-audit/aggregate.json").read_bytes())
    with (HERE / "retail_scores.csv").open() as stream:
        cohort = list(csv.DictReader(stream))
    if len(cohort) != 5 or sorted(row["model"] for row in cohort) != sorted(audit["compared"]):
        raise ValueError("cohort")
    for row in cohort:
        model = row["model"]
        raw = (folder / row["filename"]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != audit["models"][model]["sha256"]:
            raise ValueError("archive mismatch")
        original = json.loads(raw)
        print(model, fingerprint(identities(original["simulations"])))
        if companions:
            print(compare(original, json.loads((companions / (model + ".json")).read_bytes())))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
