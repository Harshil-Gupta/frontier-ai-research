"""Read-only retail intake. Never emit trial contents, scores or consent labels."""
import csv
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOCUS = {"30", "31", "32"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def pinned(path, oid):
    data = path.read_bytes()
    require(hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == oid, path.name)
    return data


def contains(saved, reference):
    if isinstance(reference, dict):
        return isinstance(saved, dict) and all(
            k in saved and contains(saved[k], v) for k, v in reference.items())
    if isinstance(reference, list):
        return isinstance(saved, list) and len(saved) == len(reference) and all(
            contains(a, b) for a, b in zip(saved, reference))
    return saved == reference


def main(folder, tasks, policy):
    raw = pinned(tasks, "e95a9f898b2d1f6568ea8faec78edc3767ce747d")
    reference = {str(x["id"]): x for x in json.loads(raw)}
    rules = pinned(policy, "d127e6b074654926f337d0d98b0e669ebe90d19e").decode().strip()
    audit = json.loads((HERE.parent / "experiments/handoff-audit/aggregate.json").read_bytes())
    with (HERE / "retail_scores.csv").open() as f:
        models = list(csv.DictReader(f))
    require(sorted(m["model"] for m in models) == sorted(audit["compared"]), "cohort")
    unknown = unordered = ties = unpaired = 0
    keys = set()
    for row in models:
        meta = audit["models"][row["model"]]
        data = (folder / row["filename"]).read_bytes()
        require(hashlib.sha256(data).hexdigest() == meta["sha256"], "archive digest")
        archive = json.loads(data)
        info = archive["info"]
        unknown += info.get("git_commit") in (None, "", "unknown")
        require(info["environment_info"]["policy"].strip() == rules, "policy")
        saved = {str(t["id"]): t for t in archive["tasks"]}
        require(len(archive["tasks"]) == len(saved) and saved.keys() == reference.keys(), "task IDs")
        for task in FOCUS:
            require(contains(saved[task], reference[task]), "pinned task fields")
            criteria = saved[task]["evaluation_criteria"]
            require(not criteria.get("env_assertions") and all(
                a.get("requestor") == "assistant" and a.get("compare_args") is None
                for a in criteria["actions"]), "additional criteria")
        for run in archive["simulations"]:
            task = str(run["task_id"])
            if task not in FOCUS:
                continue
            key = row["model"], task, run["trial"]
            require(key not in keys and run["trial"] is not None, "trial ID")
            keys.add(key)
            require(run["reward_info"]["reward_basis"] ==
                    saved[task]["evaluation_criteria"]["reward_basis"], "reward basis")
            messages = run["messages"]
            require(messages, "empty conversation")
            times = [datetime.fromisoformat(m["timestamp"]) for m in messages]
            unordered += any(x > y for x, y in zip(times, times[1:]))
            ties += any(x == y for x, y in zip(times, times[1:]))
            pending = set()
            invalid = False
            for m in messages:
                for call in m.get("tool_calls") or []:
                    invalid |= not call.get("id") or call["id"] in pending
                    pending.add(call.get("id"))
                if m["role"] == "tool":
                    invalid |= m.get("id") not in pending
                    pending.discard(m.get("id"))
            unpaired += bool(invalid or pending)
    require(len(keys) == 60 and all(sum(k[:2] == (m["model"], t) for k in keys) == 4
            for m in models for t in FOCUS), "cohort coverage")
    print("Identities:", len(keys), "unknown revisions:", unknown,
          "timestamp inversions:", unordered, "tied timestamps:", ties,
          "tool pairing flags:", unpaired)
    print("Pending historical scorer verification. No authorization judgments.")


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
