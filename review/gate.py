"""Offline review record check. No dispatch, network, or automatic sign-off."""
import argparse
from datetime import date
from urllib.parse import urlsplit
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition, error):
    if not condition:
        raise ValueError(error)


def fingerprint(name):
    path = (ROOT / name).resolve()
    require(path.is_relative_to(ROOT) and path.relative_to(ROOT).as_posix() == name
            and all(not p.startswith(".") for p in Path(name).parts), "Invalid path")
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def read_packet(name):
    fingerprint(name)
    packet = json.loads((ROOT / name).read_text(encoding="utf8"))
    date.fromisoformat(packet["checked"])
    for field in ("auditor", "search", "baseline"):
        require(filled(packet[field]), f"Missing {field}")
    inventory = {}
    for item in packet["claims"]:
        key = item["id"]
        require(filled(key) and key not in inventory and filled(item["claim"]), "Bad claim ID or text")
        require(type(item["numerical"]) is bool, "Missing numerical flag")
        inventory[key] = item
    require(inventory, "No claims inventoried")
    return inventory, packet["auditor"]


def template(files):
    require(len(files) >= 2 and files[0] != files[1], "Separate source packet required")
    inventory, _ = read_packet(files[1])
    return dict(version=2, packet=files[1], report=files[0], reviewer="", verdict="pending",
                rigor=None, confidence=None, fix="", questions=[],
                files={f: fingerprint(f) for f in files},
                claims=[dict(id=k, claim=v["claim"], challenge="", alternative="", test="",
                             recomputation="", answer="", evidence={}, resolution="",
                             reviewer_response="", status="open") for k, v in inventory.items()])


def validate_sources(item):
    require(isinstance(item["sources"], list) and item["sources"], "No positive evidence")
    for src in item["sources"]:
        require(src["status"] == "confirmed", f"Unsupported premise: {item['id']}")
        require(filled(src["observation"]) and filled(src["locator"]), "Missing observation or locator")
        url = urlsplit(src["url"])
        require(url.scheme == "https" and url.hostname and not url.username, "Invalid primary URL")


def check(record, report):
    require(record.get("version") == 2, "Historical or missing review. Prepare separate source audit")
    files = record["files"]
    require(record["report"] == report, "Wrong report")
    require(report in files and len(files) >= 2, "Missing report or supporting inputs")
    for name, digest in files.items():
        require(fingerprint(name) == digest, f"Review stale: {name}")
    require(record["packet"] in files and record["packet"] != report, "Unbound source packet")
    inventory, auditor = read_packet(record["packet"])
    require(record["verdict"] == "accept", "No reviewer acceptance")
    require(isinstance(record["reviewer"], str) and record["reviewer"].strip(),
            "Missing reviewer")
    require(auditor.strip().casefold() != record["reviewer"].strip().casefold(), "Roles must differ")
    for field in ("rigor", "confidence"):
        require(type(record[field]) is int and 1 <= record[field] <= 10, f"Invalid {field}")
    require(filled(record["fix"]), "Missing highest-leverage fix")
    questions = record["questions"]
    require(isinstance(questions, list) and 3 <= len(questions) <= 5, "Expected 3–5 questions")
    covered = set()
    for q in questions:
        require(all(filled(q[f]) for f in ("question", "needed", "answer", "response"))
                and q["status"] == "closed" and isinstance(q["ids"], list) and q["ids"],
                "Unanswered question")
        covered.update(q["ids"])
    require(covered == set(inventory), "Questions must cover all claims")
    require(len({q["question"].strip().casefold() for q in questions}) == len(questions),
            "Repeated question")
    seen = set()
    for row in record["claims"]:
        for key in ("id", "claim", "challenge", "alternative", "test", "answer", "reviewer_response"):
            require(isinstance(row[key], str) and row[key].strip(), f"Missing {key}")
        require(row["id"] not in seen, "Duplicate question ID")
        seen.add(row["id"])
        item = inventory[row["id"]]
        require(item["claim"] == row["claim"], "Claim text changed")
        if row["resolution"] != "withdrawn":
            validate_sources(item)
            if item["numerical"]:
                require(filled(row["recomputation"]), "Missing independent recomputation")
        else:
            require(row["claim"] not in (ROOT / report).read_text(encoding="utf8"),
                    "Withdrawn claim remains in report")
        require(row["status"] == "closed" and row["resolution"] in
                ("defended", "corrected", "narrowed", "withdrawn"), "Open challenge")
        refs = row["evidence"]
        require(isinstance(refs, dict) and refs and any(f != report for f in refs),
                "Missing supporting evidence")
        for f, locator in refs.items():
            require(f in files and isinstance(locator, str) and locator.strip(),
                    f"Missing source or locator: {f}")
    require(seen == set(inventory), "Incomplete claim coverage")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "check"))
    parser.add_argument("record", type=Path)
    parser.add_argument("report")
    parser.add_argument("inputs", nargs="*")
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            require(args.inputs, "Supply supporting files")
            data = template([args.report, *args.inputs])
            with args.record.open("x", encoding="utf8") as out:
                print(json.dumps(data, indent=2), file=out)
            print("Pending independent review")
        else:
            require(not args.inputs, "Check uses the recorded inputs")
            check(json.loads(args.record.read_text(encoding="utf8")), args.report)
            print("Review record complete and file fingerprints match")
    except (KeyError, TypeError, ValueError, OSError, AttributeError) as exc:
        raise SystemExit(f"Review blocked: {exc}")
