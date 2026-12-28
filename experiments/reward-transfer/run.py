"""R1 frozen analysis. Read-only by default. No provider requests."""
import argparse
import json
import platform
from time import perf_counter
import unittest

from analysis import DRAWS, RANDOM_SEED, SEEDS, PAIRS, analyze
from collect import ROOT, CACHE, URL, REV, RAW_SHA, digest, canonical, check, utc
from test_analysis import Controls

RUN = "2026-12-27-r1"
DEST = ROOT / "runs" / RUN
NORMAL = "f5e7541c86633f26d064383148ff0dd72e6c8bd1be1af0e55a3d119aa6eb2b4a"


def render(obj):
    return (json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+"\n").encode()


def main(record):
    start = utc()
    check(unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls)).wasSuccessful(),
          "controls failed")
    payload = CACHE.read_bytes()
    check(digest(payload)==NORMAL, "cache drift")
    data = json.loads(payload)
    check(data["sha256"]==RAW_SHA and data["url"]==URL and data["revision"]==REV,"provenance")
    files = {f:digest((ROOT/f).read_bytes()) for f in
             ("collect.py","analysis.py","test_analysis.py","run.py","protocol.md","setup.md")}
    params = dict(files=files, url=URL, raw=RAW_SHA, numeric=NORMAL, draws=DRAWS,
        random_seed=RANDOM_SEED, training_seeds=SEEDS, arms=PAIRS, upstream_rows=76032,
        model="Qwen3.5-9B", methods="Only the public training conditions, checkpoint ties go later",
        study="R1 v1, exploratory reanalysis of published aggregate effects. No blind holdout.",
        control="Orig, pass-rate filter, Clean without added tests, untrained base for reproduction",
        objective="Transfer beyond training repos, primary comparison clean_fp vs clean",
        null="No positive held-out improvement. Decision screens in protocol.md.",
        splits="100 checkpoint-selection tasks, 397 Verified and 638 Pro v2 scored",
        exclusions="As published, 3 Verified and 4 Pro absent. No local exclusions.",
        metric="Task-weighted percentage-point delta. Repo and matched-seed sensitivity.",
        ledger="Pinned source ledger only. No new attempts. Missing indices used only for counts.",
        uncertainty="Paired repository cluster and joint seed draws. No IID episode inference.",
        cost="Local CPU. Zero service spend. No model calls, no training, no new human ratings.",
        command="python -B frontier-ai-research/experiments/reward-transfer/run.py")
    if record:
        DEST.mkdir(parents=True,exist_ok=False)
        manifest=dict(id=RUN,started=start,inputs=params,python=platform.python_version(),
                      system=platform.system(),machine=platform.machine(),dependencies="standard library")
        (DEST/"manifest.json").write_bytes(render(manifest))
    else:
        frozen=json.loads((DEST/"manifest.json").read_bytes())
        check(canonical(params)==canonical(frozen["inputs"]), "manifest mismatch")
    begin = perf_counter()
    stats = analyze(data)
    seconds = round(perf_counter()-begin, 4)
    if record:
        (DEST/"counts.json").write_bytes(render(stats))
        (DEST/"timing.json").write_bytes(render(dict(seconds=seconds,finished=utc())))
    check((DEST/"counts.json").read_bytes()==render(stats), "counts mismatch")
    print("Matched",len(payload),"normalized bytes in", seconds, "analysis seconds.")
    for label,pair in stats["comparisons"].items():
        print(label,stats["decision"][label])
        for b,v in pair.items():
            omit=[g["omit_pp"] for g in v["repositories"].values()]
            print(b,"task/equal",v["pp"],v["equal_repo_pp"],"seeds",v["seed_pp"],
                  "omit repo",min(omit),max(omit),"TV",v["tv_percent"],"ranges",v["intervals_pp"])


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--record",action="store_true")
    main(parser.parse_args().record)
