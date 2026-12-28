"""Offline verification of accepted v1 synthetic batches, with no credential access."""
import argparse
import hashlib
import json
import uuid

from .worker import BATCH, MODEL, ROOT, TASKS


def verify(parent, root=ROOT):
    if uuid.UUID(hex=parent).hex != parent:
        raise ValueError("Invalid parent")
    found = {}
    for path in (root / ".local" / "freellm-worker").glob("*.jsonl"):
        lines = path.read_text(encoding="utf8").splitlines()
        if not lines or json.loads(lines[0]).get("parent_task_id") != parent:
            continue
        start, end = map(json.loads, lines)
        name = start["task"]
        if name not in BATCH or name in found:
            raise ValueError("Unexpected or duplicate task")
        fixture = TASKS[name]
        messages = [{"role": "user", "content": fixture.prompt}]
        fingerprint = hashlib.sha256(json.dumps(messages, sort_keys=True).encode()).hexdigest()
        # These recorded answers used compact JSON. Other whitespace needs manual review.
        output = json.dumps(fixture.expected, separators=(",", ":")).encode()
        attempt, = end["attempts"]
        if not (start["event"] == "started" and end["event"] == "finished"
                and end["parent_task_id"] == parent and end["task"] == name
                and start["id"] == end["id"] == path.stem
                and end["category"] == fixture.category and end["template_version"] == "v1"
                and start["input_sha256"] == end["input_sha256"] == fingerprint
                and end["output_sha256"] == hashlib.sha256(output).hexdigest()
                and end["requested_model"] == MODEL and end["routing_verified"]
                and end["routed_via"] == attempt["routed_via"] == MODEL.replace(":", "/", 1)
                and end["response_model"] == attempt["response_model"] == MODEL.split(":", 1)[1]
                and attempt["http_status"] == 200 and not end["fallback_allowed"]
                and attempt["fallback_attempts"] == 0 and not attempt["fallback_trail_present"]
                and not attempt["fallback_detail_present"] and end["retry_count"] == 0
                and end["decision"] == "accepted" and end["reward"] == 1
                and end["validation_result"] == "pass"):
            raise ValueError("Batch evidence mismatch")
        found[name] = end
    if set(found) != set(BATCH):
        raise ValueError("Incomplete batch")
    return found


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent")
    rows = verify(parser.parse_args().parent)
    print("Verified", len(rows), "synthetic tasks")
    for key in ("discovery", "completion"):
        print(key, round(sum((r["discovery"] if key == "discovery" else r)["latency_ms"]
                             for r in rows.values()), 3), "ms")
    for key in ("total_tokens", "reasoning_tokens"):
        counts = [r["usage"][key] for r in rows.values()]
        print(key, sum(counts) if None not in counts else "unknown")
