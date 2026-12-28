"""Read published synthetic JSON only. No benchmark or model code is imported."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
from urllib.request import urlopen

REV = "eb922f20204e3ed2e639699c87c6844f294d48e2"
META = f"https://raw.githubusercontent.com/sierra-research/tau2-bench/{REV}/web/leaderboard/public/submissions"
DATA = "https://sierra-tau-bench-public.s3.amazonaws.com/submissions"
SUBMISSIONS = {
    "02-26": ["claude-opus-4-5", "claude-sonnet-4-5", "gpt-5-2", "gpt-5-2-none"],
    "03-02": ["gemini-3-flash", "gemini-3-pro", "glm-5-think", "qwen3.5-397b-a17b-think"],
}
TASKS = {"10", "12", "26", "50"}
RULES = ("recorded", "marker", "all_missing")


def require(ok, context):
    if not ok:
        raise ValueError(context)


def read(url):
    with urlopen(url, timeout=60) as response:
        data = response.read(70_000_001)
    require(len(data) <= 70_000_000, url)
    return json.loads(data), sha256(data).hexdigest()


def classify(messages):
    ids = set()
    for message in messages:
        if message["role"] == "assistant":
            for call in message.get("tool_calls") or ():
                if call["name"] == "transfer_to_human_agents" and call.get("id"):
                    ids.add(call["id"])
        if (message["role"] == "tool" and message.get("id") in ids
                and message.get("error") is False and message["content"] == "Transfer successful"):
            return "confirmed"
    last = messages[-1]
    if last["role"] == "user":
        for label in ("TRANSFER", "STOP"):
            if "###" + label + "###" in (last.get("content") or ""):
                return label
    return "other"


def count(rows):
    seen = set()
    tasks = Counter()
    missing = Counter()
    reasons = Counter()
    passes = {rule: Counter() for rule in RULES}
    flagged = {task: Counter() for task in sorted(TASKS)}
    for row in rows:
        task = str(row["task_id"])
        key = (task, row["trial"])
        require(key not in seen, key)
        seen.add(key)
        tasks[task] += 1
        if row["reward_info"] is None:
            missing[task] += 1
            reasons[row["termination_reason"]] += 1
            continue
        reward = row["reward_info"]["reward"]
        require(reward in (0, 1), key)
        if not reward:
            continue
        passes["recorded"][task] += 1
        if task in TASKS:
            label = classify(row["messages"])
            flagged[task][label] += 1
            if label == "TRANSFER":
                continue
            if label != "confirmed":
                passes["marker"][task] += 1
                continue
        passes["marker"][task] += 1
        passes["all_missing"][task] += 1
    require(len(tasks) == 114 and set(tasks.values()) == {4} and TASKS <= tasks.keys(), "coverage")
    scores = {rule: [sum(c.values()), sum(n == 4 for n in c.values())] for rule, c in passes.items()}
    upper = {rule: [sum(c.values()) + sum(missing.values()),
                    sum(c[t] + missing[t] == 4 for t in tasks)] for rule, c in passes.items()}
    return set(tasks), {"scores": scores, "handoffs": flagged, "missing": reasons, "upper": upper}


def pairs(models, rule, metric):
    result = {"reversed": [], "tie_broken": [], "tie_created": []}
    for a, b in combinations(sorted(models), 2):
        def delta(r):
            return models[a]["scores"][r][metric] - models[b]["scores"][r][metric]
        x, y = delta("recorded"), delta(rule)
        if x*y < 0:
            result["reversed"].append([a, b])
        elif x == 0 and y:
            result["tie_broken"].append([a, b])
        elif x and y == 0:
            result["tie_created"].append([a, b])
    return result


def archive(item):
    date, name = item
    directory = f"{name}_sierra_2026-{date}"
    meta, _ = read(f"{META}/{directory}/submission.json")
    filename = meta["trajectory_files"]["retail"]
    require(re.fullmatch(r"[a-zA-Z0-9_.-]+\.json", filename), directory)
    url = f"{DATA}/{directory}/trajectories/{filename}"
    data, digest = read(url)
    tasks, info = count(data["simulations"])
    print(name, info["scores"], info["missing"], meta["results"]["retail"]["pass_1"],
          meta["results"]["retail"]["pass_4"], flush=True)
    return name, tasks, dict(info, url=url, sha256=digest), meta["results"]["retail"]


def main():
    models = {}
    common = None
    items = [(date, name) for date, names in SUBMISSIONS.items() for name in names]
    with ThreadPoolExecutor(3) as pool:
        for name, tasks, info, published_scores in pool.map(archive, items):
            require(common is None or common == tasks, name)
            common = tasks
            scores = info["scores"]["recorded"]
            info["published"] = {}
            info["mismatches"] = []
            for k, n, total in zip((1, 4), scores, (456, 114)):
                published = published_scores[f"pass_{k}"]
                info["published"][f"pass_{k}"] = published
                if abs(100*n/total - published) > .00501:
                    info["mismatches"].append(k)
            require(not info["mismatches"] or info["missing"], name)
            models[name] = info
    complete = {k: v for k, v in models.items() if not v["missing"]}
    require(len(complete) >= 2, "Insufficient complete submissions")
    comparisons = {rule: {key: pairs(complete, rule, i) for i, key in enumerate(("pass1", "pass4"))}
                   for rule in RULES[1:]}
    report = dict(revision=REV, models=models, compared=sorted(complete), comparisons=comparisons)
    path = Path(__file__).with_name("aggregate.json")
    if path.exists():
        require(json.loads(path.read_text(encoding="utf8")) == report, "archive or aggregate drift")
        print("Matched all input hashes and aggregate counts")
    else:
        with path.open("x", encoding="utf8") as f:
            print(json.dumps(report, indent=2, sort_keys=True), file=f)
    print(comparisons)


if __name__ == "__main__":
    main()
