"""Emit only provenance and structural checks, never trial IDs or outcomes."""
import csv
import json
import sys
from hashlib import sha256
from pathlib import Path
from retail_companions import HERE, compare

FIELDS = {"evaluation_type", "eval_type", "communicate_scoring",
          "semantic_communicate", "elicitation_scoring_version"}


def unique(pairs):
    d = dict(pairs)
    if len(d) != len(pairs):
        raise ValueError("duplicate JSON key")
    return d


def inventory(originals, companions):
    audit = json.loads((HERE.parent / "experiments/handoff-audit/aggregate.json").read_bytes())
    with (HERE / "retail_scores.csv").open() as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 5 or sorted(r["model"] for r in rows) != sorted(audit["compared"]):
        raise ValueError("cohort mismatch")
    for row in rows:
        model = row["model"]
        ref = audit["models"][model]
        raw = (originals / row["filename"]).read_bytes()
        if sha256(raw).hexdigest() != ref["sha256"]:
            raise ValueError("original changed")
        data = (companions / (model + ".json")).read_bytes()
        a, b = (json.loads(buf, object_pairs_hook=unique) for buf in (raw, data))
        compare(a, b)
        runs = b["simulation_index"]
        if not isinstance(runs, list):
            raise ValueError("unexpected index format")
        selected = [r for r in runs if str(r["task_id"]) in {"30", "31", "32"}]
        yield dict(model=model, original=ref["url"], original_sha256=ref["sha256"],
                   companion=ref["url"].rsplit("/", 1)[0] + "/retail/results.json",
                   companion_sha256=sha256(data).hexdigest(), rows=len(runs),
                   matched=len(selected), revision=b["info"]["git_commit"],
                   info_fields=sorted(FIELDS.intersection(b["info"])),
                   row_fields=sorted(set().union(*(FIELDS.intersection(r) for r in runs))))


if __name__ == "__main__":
    print(json.dumps(list(inventory(*map(Path, sys.argv[1:]))), indent=2))
