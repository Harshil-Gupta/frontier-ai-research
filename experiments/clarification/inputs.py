"""Validate independent, data-only inputs without reporting their content."""
from hashlib import sha256
from pathlib import Path
import json
from method import ASK, SPACE, TEST, check

ROOT = Path(__file__).resolve().parent
FILES = ("cards.json", "candidates-x.json", "candidates-y.json", "owner.json")
CODES = [f"C{n:02}" for n in range(1,17)]


def unique(items):
    check(len(dict(items))==len(items),"non-unique JSON field")
    return dict(items)


def rule(raw):
    check(type(raw) is list and all(type(x) is str for x in raw), "invalid rule type")
    r = tuple(sorted(raw))
    check(r in SPACE, "invalid pattern")
    return r


def proposals(raw):
    check(type(raw) is list and len(raw)==3, "three alternatives required")
    result = [rule(r) for r in raw]
    check(len(set(result))==3, "duplicate proposal in one source")
    return result


def read_inputs():
    cards, x, y, owners = [json.loads((ROOT/f).read_bytes(), object_pairs_hook=unique) for f in FILES]
    check([card["id"] for card in cards]==CODES and len({c["goal"] for c in cards})==16,"goals")
    check(all(len(set(c["flags"]))==len(c["flags"])==6 for c in cards), "flags")
    check(all(sorted(data)==CODES for data in (x,y,owners)), "card IDs")
    panel = {}
    for k in CODES:
        check(set(y[k])=={"ask","rules"} and y[k]["ask"] in ASK, "question format")
        panel[k]=(proposals(x[k])+proposals(y[k]["rules"]),y[k]["ask"],rule(owners[k]))
    return panel


def fingerprints():
    return {f:sha256((ROOT/f).read_bytes()).hexdigest() for f in FILES}


if __name__=="__main__":
    print("Valid cards:",len(read_inputs()),"observations per answer:",len(TEST))
    print(fingerprints())
