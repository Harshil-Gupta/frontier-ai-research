"""Record or verify this public reanalysis using collect.py's local numerical cache."""
from argparse import ArgumentParser
from collections import Counter
import json
import platform
from time import perf_counter
import unittest

from analysis import analyze
from collect import CACHE, REV, ROOT, check, digest, records, stamp
from test_archive import ArchiveTests

RUN = "2026-12-27-web-a1"
DIR = ROOT / "runs" / RUN
FILES = ("collect.py", "analysis.py", "test_archive.py", "protocol.md", "run.py")
INPUTS = {
    "annotations": "155be0e6530d190c14a056f0195aaafa081c2a45a36e8f72b922c9fdc6838367",
    "splits": "42bfeef886c1d7b216d31a6c8e9f7af58a6c4bd4d236df9f230e24c558c2499d",
}


def encode(data):
    return json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n"


def fingerprints(rows):
    return {
        "files": {f: digest((ROOT / f).read_bytes()) for f in FILES},
        "judgments": digest("".join(sorted(r["key"] + r["source"] for r in rows)).encode()),
        "numeric": digest(encode(sorted(rows, key=lambda r: r["key"])).encode()),
    }


def main(record):
    tests = unittest.defaultTestLoader.loadTestsFromTestCase(ArchiveTests)
    check(unittest.TextTestRunner().run(tests).wasSuccessful(), "test failure")
    rows = records()
    check(len(rows) == len({r["key"] for r in rows}) == 1302, "incomplete or duplicate input")
    check(sum(len(r["labels"]) for r in rows) == 1408, "annotation count")
    check(json.loads((CACHE / "inputs.json").read_text(encoding="utf8")) == INPUTS, "changed tables")
    check(Counter(r["group"] for r in rows) == dict(webarena=398, assistantbench=132,
          visualwebarena=300, workarena_l1=72, workarena_l2=400), "unexpected group sizes")
    signature = fingerprints(rows)
    manifest = DIR / "manifest.json"
    result = DIR / "counts.json"
    if record:
        DIR.mkdir(exist_ok=False, parents=True)
        failed = CACHE / "failures.jsonl"
        failure_log = failed.read_text(encoding="utf8").splitlines() if failed.exists() else []
        meta = dict(id=RUN, started=stamp(), spec="protocol.md", source=REV, tables=INPUTS,
                    signatures=signature, infrastructure=[json.loads(x) for x in failure_log],
                    command="python -B frontier-ai-research/experiments/web-audit/run.py",
                    preparation="python -B frontier-ai-research/experiments/web-audit/collect.py",
                    initial="add --record once", cwd="YC", spend=0, dependencies="stdlib",
                    python=platform.python_version(), os=platform.system(), machine=platform.machine(),
                    type="Descriptive analysis of published outcomes. No new trials, no blind roles.",
                    null="No strictly different unique leaders", cost="local CPU and public reads",
                    exclusions="Require all agents and determinate primary labels per task",
                    bootstrap="10000 paired task draws, seed 9001", review_seeds=[271, 829, 1297])
        manifest.write_text(encode(meta), encoding="utf8")
    else:
        check(json.loads(manifest.read_text(encoding="utf8"))["signatures"] == signature, "input drift")
    start = perf_counter()
    summary = analyze(rows)
    if record:
        result.write_text(encode(summary), encoding="utf8")
    check(result.read_text(encoding="utf8") == encode(summary), "summary mismatch")
    print("All counts match in", round(perf_counter()-start, 3), "seconds")
    print("secondary labels", summary["secondary"], "tests", summary["adjusted_tests"])
    for group, g in summary["groups"].items():
        print(group, g["decision"], g["primary"])


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--record", action="store_true")
    main(parser.parse_args().record)
