"""Generate synthetic routing test vectors. No arbitrary input or model-authored code."""
import argparse
from dataclasses import dataclass, replace
import hashlib
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import uuid

from .__main__ import read_env
from .experiment import run_trial
from .provider import Config, FreeLLMProvider

ROOT = Path(__file__).resolve().parents[1]
MODEL = "groq:openai/gpt-oss-120b"
TASK = "route-fixtures"
IDS = ["demo:alpha", "demo:org/beta", "mock:series/v2/test", "test:a:b", "demo:a-1.0"]
PROMPT = ("Return only a JSON array of strings. Replace only the first colon in each "
          "synthetic model ID with a slash, preserving order and all other characters. "
          + json.dumps(IDS))


@dataclass(frozen=True)
class Fixture:
    category: str
    prompt: str
    expected: tuple


# Human-authored engineering diagnostics only. No caller input or study labels.
TASKS = {
    TASK: Fixture("synthetic-fixtures", PROMPT, tuple(x.replace(":", "/", 1) for x in IDS)),
    "classify": Fixture("classification",
        "Return only a JSON array of strings, one per synthetic review in order. "
        "Use KEEP for approved, FIX for changes required, WAIT for no ruling yet. "
        "1. Hold off until the examiner returns. 2. Good to ship as submitted. "
        "3. Send it back for a correction before we sign off.",
        ("WAIT", "KEEP", "FIX")),
    "extract": Fixture("log-extraction",
        "Return only a JSON array of strings with the final active ticket ID for each "
        "invented log in order. 1. R-83 took over from R-91. 2. K-14 was superseded "
        "by K-72. 3. We kept M-32 and discarded M-29.",
        ("R-83", "K-72", "M-32")),
    "normalize": Fixture("label-normalization",
        "Map these synthetic duration labels into canonical ISO 8601 duration strings "
        "using hours and minutes only, omitting zero fields. Return only a JSON array "
        "of strings in order. 1. a quarter of an hour 2. an hour and a half "
        "3. a couple of hours",
        ("PT15M", "PT1H30M", "PT2H")),
}
BATCH = ("classify", "extract", "normalize")
ALLOWED = frozenset({"synthetic-fixtures", "classification", "log-extraction", "label-normalization"})


def eligible(task):
    return (isinstance(task, str) and task in TASKS and TASKS[task].category in ALLOWED
            and 0 < len(TASKS[task].prompt.encode()) <= 1024)


def score(answer, task=TASK):
    try:
        values = json.loads(answer)
    except (ValueError, RecursionError):
        return 0, "fail"
    return (1, "pass") if values == list(TASKS[task].expected) else (0, "fail")


def execute(root=ROOT, factory=FreeLLMProvider, *, task=TASK, parent=None):
    if not eligible(task):
        raise ValueError("Unsupported worker task")
    fixture = TASKS[task]
    messages = [{"role": "user", "content": fixture.prompt}]
    digest = hashlib.sha256(json.dumps(messages, sort_keys=True).encode()).hexdigest()
    directory = root / ".local" / "freellm-worker"
    directory.mkdir(parents=True, exist_ok=True)
    run = uuid.uuid4().hex
    if parent is None:
        parent = uuid.uuid4().hex
    if uuid.UUID(hex=parent).hex != parent:
        raise ValueError("Expected opaque parent ID")
    contract = dict(parent_task_id=parent, category=fixture.category,
                    reason="authorized synthetic integration diagnostic",
                    objective_ref=f"{task}/v1", template_version="v1",
                    schema={"type": "array", "items": {"type": "string"},
                            "minItems": len(fixture.expected), "maxItems": len(fixture.expected)},
                    validation_method="exact ordered match to frozen expected values",
                    max_tokens=512, token_parameter="max_tokens", temperature=0.0,
                    timeout_seconds=10, max_retries=0, fallback_allowed=False,
                    requested_model=MODEL, requested_provider="groq", input_sha256=digest,
                    adapter_version="3", input_origin="synthetic")
    with (directory / (run + ".jsonl")).open("x", encoding="utf8") as log:
        def record(**fields):
            row = dict(id=run, utc=datetime.now(timezone.utc).isoformat(), task=task,
                       pin=MODEL, **(contract | fields))
            log.write(json.dumps(row, allow_nan=False) + "\n")
            log.flush()
            os.fsync(log.fileno())
            return row

        record(event="started")
        result = dict(outcome="invalid_configuration", reward=None, attempts=[], latency_ms=None,
                      output_sha256=None, usage=None, response_model=None, routed_via=None,
                      routing_verified=False)
        try:
            cfg = Config.from_env(read_env(root / ".env", inherit=False))
            if not cfg.allow_fallback and cfg.base_url == Config.base_url:
                provider = factory(replace(cfg, model=MODEL, max_retries=0, timeout=min(cfg.timeout, 10)))
                result = run_trial(provider, messages,
                                   origin="synthetic", run_id=run, case_id=task,
                                   fixture_revision="v1", method="fixture-generation",
                                   trial=1, scorer=lambda answer: score(answer, task), max_tokens=512)
        except (OSError, ValueError, OverflowError):
            pass
        except Exception:
            result["outcome"] = "worker_error"
        decision = {"pass": "accepted", "fail": "rejected"}.get(result["outcome"], "failed")
        last = (result["attempts"] or [{}])[-1]
        failure = None if decision == "accepted" else (
            "validation_failed" if decision == "rejected" else result["outcome"])
        return record(event="finished", decision=decision, cost=None,
                      actual_provider=(result["routed_via"] or "").partition("/")[0] or None,
                      retry_count=max(0, len(result["attempts"]) - 1),
                      fallback_attempts=last.get("fallback_attempts"),
                      validation_result={1: "pass", 0: "fail"}.get(result["reward"], "unscored"),
                      error_class=failure, escalation_reason=failure, **result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=[*TASKS, "batch"])
    parser.add_argument("--confirm-synthetic", required=True, action="store_true")
    args = parser.parse_args()
    try:
        parent = uuid.uuid4().hex
        for task in BATCH if args.task == "batch" else (args.task,):
            row = execute(task=task, parent=parent)
            print(json.dumps(row), flush=True)
            if row["decision"] != "accepted":
                return 1
    except OSError:
        print('{"status":"audit_unavailable"}')
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
