"""Q1. No network, API or installed packages. No writes on ordinary reruns."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import platform
from time import perf_counter
import unittest
from evaluate import analyze, SAMPLES, SEED, PRIORS
from inputs import ROOT, fingerprints, read_inputs
from method import SPACE, ASK, TEST, check
from test_q1 import Controls

RUN="2026-12-27-q1"
DEST=ROOT/"runs"/RUN


def encode(d):
    return (json.dumps(d,indent=2,sort_keys=True,allow_nan=False)+"\n").encode()


def main(record):
    check(unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls)).wasSuccessful(),
          "failed controls")
    files=fingerprints()
    for name in ("protocol.md","inputs.py","method.py","evaluate.py","run.py","test_q1.py"):
        files[name]=sha256((ROOT/name).read_bytes()).hexdigest()
    cases=read_inputs()
    if record:
        DEST.mkdir(exist_ok=False,parents=True)
        manifest=dict(id=RUN,started=datetime.now(timezone.utc).isoformat(),files=files,
            working_directory="YC",command="python -B frontier-ai-research/experiments/clarification/run.py",
            dependencies="standard library",os=platform.system(),python=platform.python_version(),
            hardware=platform.machine(),source="invented cards, independent fresh contexts on shared filesystem",
            scope="blind roles by instruction, no owner outcomes inspected before freeze. Exposure after evaluation.",
            controls="no question, uniform, direct, disagreement. Exact tie averaging.",
            null="No gain vs maximum disagreement. Advance conditions and failure rules in protocol.md.",
            metrics="per-card balanced accuracy, false acceptance and rejection, 29 unqueried cases per row",
            declared_data="16 card families, one independent synthetic owner each, constructed panels secondary",
            variants="Q1, 50% primary and 90% sensitivity, one binary answer, no abstentions or retries",
            authorship="session agents. Version, author compute and tokens unknown. No human verification.",
            cost="local CPU only, no service spend. No ML execution. Timing excludes authorship and tests.",
            seed=SEED,draws=SAMPLES,prior=PRIORS,space=len(SPACE),questions=len(ASK),tests=len(TEST))
        (DEST/"manifest.json").write_bytes(encode(manifest))
    else:
        check(json.loads((DEST/"manifest.json").read_bytes())["files"]==files,"artifact mismatch")
    start=perf_counter()
    stats,rows=analyze(cases)
    ledger="".join(json.dumps(dict(run_id=RUN,**r),sort_keys=True)+"\n" for r in rows).encode()
    elapsed=round(perf_counter()-start,4)
    if record:
        (DEST/"counts.json").write_bytes(encode(stats))
        (DEST/"attempts.jsonl").write_bytes(ledger)
        (DEST/"timing.json").write_bytes(encode(dict(seconds=elapsed)))
    check(encode(stats)==(DEST/"counts.json").read_bytes() and ledger==(DEST/"attempts.jsonl").read_bytes(),
          "result drift")
    print("Matched",len(rows),"rows,",len(SPACE),"rules in",elapsed,"seconds")
    for p in PRIORS:
        ref=stats[str(p)]["owner"]
        print("proposal mass",p,ref["totals"])
        print({key:round(v["balanced"]*100,3) for key,v in ref["means"].items()})
    print(stats["decision"])


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--record",action="store_true")
    main(parser.parse_args().record)
