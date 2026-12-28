"""Verify a second fixed judge and selective review of functional classifications."""
from argparse import ArgumentParser
import json
import platform
from time import perf_counter
import unittest

from collect import CACHE, REV, ROOT, check, digest, records, stamp
from review import review
from run import DIR, encode, fingerprints
from second import JUDGE, joined
from test_archive import ArchiveTests
from test_review import ReviewTests

RUN = "2026-12-27-web-a2"
OUT = ROOT / "runs" / RUN


def main(record):
    suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(cls)
                               for cls in (ArchiveTests, ReviewTests))
    check(unittest.TextTestRunner().run(suite).wasSuccessful(), "test failure")
    base = json.loads((DIR / "manifest.json").read_text(encoding="utf8"))
    check(base["signatures"] == fingerprints(records()), "A1 inputs changed")
    rows = list(joined().values())
    files = ("review-protocol.md", "run_review.py", "second.py", "review.py",
             "uncertainty.py", "test_review.py")
    signature = dict(files={f: digest((ROOT/f).read_bytes()) for f in files},
                     numeric=digest(encode(sorted(rows, key=lambda r: r["key"])).encode()),
                     judgments=digest("".join(sorted(r["key"]+r["second"] for r in rows)).encode()))
    manifest = OUT / "manifest.json"
    result = OUT / "counts.json"
    if record:
        OUT.mkdir(exist_ok=False, parents=True)
        failed = CACHE / "failures.jsonl"
        log = failed.read_text(encoding="utf8").splitlines() if failed.exists() else []
        meta = dict(id=RUN, parent=base["id"], started=stamp(), spec="review-protocol.md",
                    source=REV, judge=JUDGE, signatures=signature,
                    acquisition_errors=[json.loads(x) for x in log], cwd="YC",
                    command="python -B frontier-ai-research/experiments/web-audit/run_review.py",
                    preparation="after A1 run python -B frontier-ai-research/experiments/web-audit/second.py",
                    initial="add --record once", dependencies="stdlib", python=platform.python_version(),
                    os=platform.system(), machine=platform.machine(), spend=0,
                    null="No improvement over simple queues on both disagreement directions",
                    metrics="reviewed functional disagreements and recovered human leader",
                    random="seed 9001, 1000 draws per queue, 10000 bootstrap resamples per pair",
                    variation="central 95% of randomized review yields on the fixed data, independent menus",
                    inputs="A1 tables, terms, 1302 paired verdicts. All primary test labels for review.",
                    separation="Public archive, no new adjudication or unexposed cases. No customer data.",
                    controls="Functional passes, failures, uniform, flags. Budget and tie rules in spec.",
                    omissions="No live attempts. Retain aggregates and local numeric fingerprints only.",
                    cost="count human slots. Archived judge prices are historical metadata only.",
                    exposure="All public, selected judge using published F1. No blind outcomes.")
        manifest.write_text(encode(meta), encoding="utf8")
    else:
        check(json.loads(manifest.read_text(encoding="utf8"))["signatures"] == signature, "input drift")
    begin = perf_counter()
    data = review(rows)
    if record:
        result.write_text(encode(data), encoding="utf8")
    check(result.read_text(encoding="utf8") == encode(data), "aggregate mismatch")
    print("All counts match in", round(perf_counter()-begin, 3), "seconds")
    print("Unparsed", data["all_unparsed"], "test", data["test_unparsed"])
    print("Test:", data["test_native"], data["test_judge"])
    for name, g in data["paired"]["groups"].items():
        print(name, g["decision"], g["primary"])


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--record", action="store_true")
    main(parser.parse_args().record)
