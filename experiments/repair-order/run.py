"""B1 freeze from dev only, then record once. Default is offline verification."""
import argparse
import json
import platform
import sys
import time
import unittest
from datetime import datetime, timezone

from analysis import select, compare
from collect import ROOT, REV, SOURCE, digest, encode, check, load
import test_analysis

OUT = ROOT/"runs"/"2026-12-27-b1"
FILES = ("protocol.md","collect.py","analysis.py","test_analysis.py","run.py")


def pretty(item):
    return (json.dumps(item,indent=2,sort_keys=True,allow_nan=False)+"\n").encode()


def new(name,data):
    with (OUT/name).open("xb") as stream:
        stream.write(data)


def utc():
    return datetime.now(timezone.utc).isoformat()


def run(freeze=False, record=False):
    suite = unittest.defaultTestLoader.loadTestsFromModule(test_analysis)
    check(unittest.TextTestRunner().run(suite).wasSuccessful(),"failed controls")
    dev = load("dev")
    design = dict(revision=REV, source=SOURCE, files={f:digest((ROOT/f).read_bytes()) for f in FILES},
                  dev=digest(encode(dev)), dev_sha256=dev['sha256'], choice=select(dev["data"]),
                  uncertainty="10,000 trace draws with replacement, seed 2712, ranks 250 and 9750",
                  arms="development choice, confidence, candidate order, learned rank, random and ceiling",
                  limits="disjoint HotpotQA-style score rows. No new attempts, price or latency observations.",
                  command="python -B frontier-ai-research/experiments/repair-order/run.py")
    if freeze:
        OUT.mkdir(parents=True,exist_ok=True)
        new("manifest.json",pretty({**design,"created":utc(),"python":sys.version,"cpu":platform.machine()}))
        print("Development frozen",design["choice"])
        return
    frozen = json.loads((OUT/"manifest.json").read_bytes())
    check(all(frozen[k]==v for k,v in design.items()),"frozen analysis or development drift")
    test = load("test")
    check(dev["data"].keys().isdisjoint(test["data"]), "shared IDs")
    t0 = time.perf_counter()
    results, rows = compare(test["data"],design["choice"]["policy"])
    results["input"] = {"test":digest(encode(test)),"sha256":test["sha256"],"traces":len(rows)}
    artifacts = {"counts.json":pretty(results), "decisions.jsonl":b"".join(map(encode,rows))}
    elapsed = time.perf_counter()-t0
    if record:
        new("timing.json",pretty(dict(utc=utc(),seconds=elapsed,scope="comparison, bootstrap, serialize only")))
        for f,b in artifacts.items():
            new(f,b)
    else:
        for f,b in artifacts.items():
            check((OUT/f).read_bytes()==b,"drift in "+f)
    print("Recorded" if record else "Matched",len(rows),"paired decisions and aggregate output")


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument("--freeze",action="store_true")
    modes.add_argument("--record",action="store_true")
    run(**vars(parser.parse_args()))
