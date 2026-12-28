"""B1. Read just the two evaluation files from the public, pinned dataset."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
REV = "4763e012fd18234383a0e04592e969f009e8adef"
CACHE = ROOT.parents[1] / ".local" / "repair-order" / REV
SOURCE = ("https://huggingface.co/datasets/Eyerf/agentblackbox-rag-repair-outcomes/resolve/"
          + REV + "/evals/qwen3_8b_pairwise_lora_eval_v2_train10k_r32_e3_logodds/repair_scores/")
EXPECTED = {"dev": (818649, 477, 2149, 1200), "test": (808040, 476, 2122, 1213)}
FIELDS = set("candidate_rank label_resolved_failure pairwise_num_comparisons rank repair_confidence "
             "repair_id repair_type row_id score_candidate_rank score_pairwise score_repair_confidence "
             "trace_id".split())


def check(condition, why):
    if not condition:
        raise ValueError(why)


def digest(content):
    return hashlib.sha256(content).hexdigest()


def encode(item):
    return (json.dumps(item, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode()


def unique(pairs):
    check(len(dict(pairs)) == len(pairs), "duplicate key")
    return dict(pairs)


def ingest(raw, split):
    size, expected, rows, positives = EXPECTED[split]
    check(len(raw) == size, "size")
    result, ids = {}, set()
    for line in raw.splitlines():
        item = json.loads(line, object_pairs_hook=unique)
        check(set(item) == FIELDS, "evaluation row schema")
        code = digest(item["trace_id"].encode())
        rid = digest(item["row_id"].encode())
        check(rid not in ids, "duplicate row")
        ids.add(rid)
        kind = item["repair_type"]
        check(re.fullmatch(r"[a-zA-Z0-9_ -]{1,90}", kind), "unexpected type vocabulary")
        p, r, y = item["candidate_rank"], item["rank"], item["label_resolved_failure"]
        conf, score = item["repair_confidence"], item["score_pairwise"]
        check(type(p) in (int, float) and math.isfinite(p) and p == int(p), "proposal rank")
        check(type(r) is int and type(y) is bool, "learned rank and label")
        check(all(type(t) in (int,float) and math.isfinite(t) for t in (conf, score)), "scores")
        result.setdefault(code, []).append([int(p), r, kind, conf, score, int(y)])
    check((len(result),len(ids)) == (expected,rows), "denominators")
    check(sum(v[-1] for group in result.values() for v in group) == positives, "positives")
    for group in result.values():
        group.sort()
        check(len(set(v[0] for v in group)) == len(group), "non-unique proposal rank")
        ordered = sorted(group, key=lambda v:v[1])
        check([v[1] for v in ordered] == list(range(1,len(group)+1)), "rank coverage")
        check(all(a[4] >= b[4] for a,b in zip(ordered,ordered[1:])), "score/rank conflict")
    return {"source": SOURCE+split+".jsonl", "sha256":digest(raw), "data":result}


def load(split):
    path = CACHE / (split+".json")
    saved = json.loads(path.read_bytes(), object_pairs_hook=unique)
    check(saved["source"] == SOURCE+split+".jsonl", "wrong source")
    return saved


def fetch(split):
    path = CACHE / (split+".json")
    if not path.exists():
        with urlopen(SOURCE+split+".jsonl", timeout=30) as response:
            check(response.status==200 and response.url.startswith("https://"), "HTTP status")
            raw = response.read(EXPECTED[split][0]+1)
        item = ingest(raw, split)
        CACHE.mkdir(exist_ok=True, parents=True)
        with path.open("xb") as f:
            f.write(encode(item))
    item = load(split)
    print(split, len(item["data"]), "traces. Raw SHA256", item["sha256"], "cache", digest(encode(item)))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--fetch", required=True, choices=tuple(EXPECTED))
    fetch(p.parse_args().fetch)
