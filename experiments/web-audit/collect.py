"""Obtain numeric evidence from pinned public files, with no executable downloads."""
import csv
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from io import StringIO
import json
import math
from pathlib import Path
import re
from threading import Lock
from time import monotonic, sleep
from urllib.error import URLError, HTTPError
from urllib.request import urlopen

REV = "b6d17e646009d6cb63d5dd7be78807b680693f61"
BASE = f"https://huggingface.co/datasets/McGill-NLP/agent-reward-bench/resolve/{REV}/"
ROOT = Path(__file__).resolve().parent
CACHE = ROOT.parents[1] / ".local" / "agent-reward" / REV
INDEX = CACHE / "numeric.jsonl"
AGENTS = {
    "GenericAgent-gpt-4o-2024-11-20": "GPT",
    "GenericAgent-anthropic_claude-3.7-sonnet": "Claude",
    "GenericAgent-Qwen_Qwen2.5-VL-72B-Instruct": "Qwen",
    "GenericAgent-meta-llama_Llama-3.3-70B-Instruct": "Llama",
}
LABELS = {"Successful": 1, "Unsuccessful": 0, "Unsure": None}
LOCK = Lock()
last_read = 0.0


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def stamp():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    global last_read
    check(re.fullmatch(r"[a-zA-Z0-9./_-]+", path) and ".." not in path, "unsafe filename")
    for attempt in (1, 2):
        with LOCK:
            sleep(max(0, last_read + 0.28 - monotonic()))
            last_read = monotonic()
        try:
            with urlopen(BASE + path, timeout=30) as response:
                data = response.read(2_000_001)
            check(len(data) <= 2_000_000, "unexpected file size")
            return data
        except (URLError, TimeoutError, ConnectionError) as failure:
            code = failure.code if isinstance(failure, HTTPError) else None
            with LOCK, (CACHE / "failures.jsonl").open("a", encoding="utf8") as log:
                print(json.dumps(dict(at=stamp(), attempt=attempt, key=digest(path.encode()),
                                      error=type(failure).__name__, status=code)), file=log)
            if attempt == 2 or code in (400, 401, 403, 404, 429):
                raise
            sleep(2)


def normalize(task):
    return task.replace(".resized", "").replace(".improved", "")


def plan(annotations, splits):
    lookup = {r["task_id"]: (r["benchmark"], r["split"]) for r in splits}
    check(len(lookup) == len(splits) == 351, "split coverage")
    seen = {}
    for r in annotations:
        env, name, task = (r[k] for k in ("benchmark", "model_name", "task_id"))
        group, split = lookup[normalize(task)]
        check(group == env or (env == "workarena" and group in ("workarena_l1", "workarena_l2")),
              "domain mismatch")
        check(split in ("dev", "test"), "invalid split")
        key = (group, normalize(task), AGENTS[name])
        path = f"judgments/{env}/{name}/functional/{task}.json"
        if key not in seen:
            seen[key] = dict(path=path, benchmark=env, model=name, annotation_task=task,
                             group=group, task=digest(normalize(task).encode()), agent=AGENTS[name],
                             split=split, labels=[])
        check(seen[key]["path"] == path, "collision after normalization")
        seen[key]["labels"].append(LABELS[r["trajectory_success"]])
    check(len(seen) == 1302 and len(annotations) == 1408, "annotation coverage")
    return list(seen.values())


def reduce_record(item, data):
    d = json.loads(data)
    check((d["agent"], d["benchmark"], d["judge"]) ==
          (item["model"], item["benchmark"], "functional"), "judge identity mismatch")
    meta = d["trajectory_info"]
    check(item["annotation_task"] in meta["trajectory_dir"], "unexpected trajectory")
    summary = meta["summary_info"]
    reward = summary["cum_reward"]
    check(isinstance(reward, (int, float)) and math.isfinite(reward), "invalid reward")
    check(type(summary["n_steps"]) is int and summary["n_steps"] >= 0, "invalid steps")
    check(type(meta["valid"]) is bool, "invalid status")
    seed = meta["seed"]
    check(seed is None or type(seed) is int, "invalid seed")
    goal = d["goal"]
    check(isinstance(goal, str), "unexpected goal type")
    info = {k: item[k] for k in ("group", "task", "agent", "split", "labels")}
    return dict(info, key=digest(item["path"].encode()), source=digest(data),
                seed=seed, goal=digest(goal.encode()) if goal else None,
                auto=int(reward > 0.5), valid=meta["valid"], steps=summary["n_steps"],
                error=bool(summary.get("err_msg") or summary.get("stack_trace")),
                truncated=bool(summary.get("truncated")))


def obtain(item):
    return reduce_record(item, read(item["path"]))


def records():
    if not INDEX.exists():
        return []
    return [json.loads(line) for line in INDEX.read_text(encoding="utf8").splitlines()]


def main():
    CACHE.mkdir(exist_ok=True, parents=True)
    terms = read("README.md").decode().split("## Terms of Use", 1)[1]
    (CACHE / "TERMS.txt").write_text(BASE + "README.md\n" + terms, encoding="utf8")
    tables, hashes = [], {}
    for name in ("annotations", "splits"):
        data = read(f"data/{name}.csv")
        hashes[name] = digest(data)
        tables.append(list(csv.DictReader(StringIO(data.decode("utf8")))))
    items = plan(*tables)
    existing = records()
    previous = {r["key"]: r for r in existing}
    check(len(previous) == len(existing), "duplicate cache entries")
    todo = []
    for item in items:
        key = digest(item["path"].encode())
        old = previous.pop(key, None)
        if old is None:
            todo.append(item)
        else:
            check(all(old[k] == item[k] for k in ("group", "task", "agent", "split", "labels")),
                  "changed cache identity")
    check(not previous, "unexpected cache rows")
    print(stamp(), "needed", len(todo), "table digests", hashes, flush=True)
    with INDEX.open("a", encoding="utf8") as out, ThreadPoolExecutor(4) as pool:
        for offset in range(0, len(todo), 8):
            for i, entry in enumerate(pool.map(obtain, todo[offset:offset+8]), offset+1):
                print(json.dumps(entry, sort_keys=True), file=out, flush=True)
                if i % 100 == 0:
                    print("Recorded", i, "of", len(todo), flush=True)
    check(len(records()) == len(items), "incomplete cache")
    (CACHE / "inputs.json").write_text(json.dumps(hashes, sort_keys=True), encoding="utf8")
    print(stamp(), "complete", len(items))


if __name__ == "__main__":
    main()
