"""Q1 structural diagnostic. Independent of owner and candidate files."""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json

from method import LETTERS, ASK, TEST, SPACE, accepts, check


def report(menu):
    groups=defaultdict(list)
    for h in SPACE:
        groups[tuple(accepts(h,item) for item in menu)].append(h)
    ambiguous=mistakes=unidentified_rules=0
    for group in groups.values():
        same=True
        for item in TEST:
            positives=sum(accepts(h,item) for h in group)
            mistakes+=min(positives,len(group)-positives)
            if 0<positives<len(group):
                same=False
        if not same:
            ambiguous+=1
            unidentified_rules+=len(group)
    return dict(questions=len(menu),answer_patterns=len(groups),ambiguous_patterns=ambiguous,
                rules_in_ambiguous_groups=unidentified_rules,unavoidable_mistakes=mistakes,
                largest_group=max(map(len,groups.values())),denominator=len(SPACE)*len(TEST))


def compute():
    pairs=tuple("".join(p) for p in combinations(LETTERS,2))
    singletons=tuple(LETTERS)
    full=singletons+pairs
    for p in pairs:
        extra=[x for x in LETTERS if x not in p]
        first=(extra[0],)
        second=tuple(sorted((extra[0],p)))
        check(first in SPACE and second in SPACE,"witness outside grammar")
        differences=[q for q in full if accepts(first,q)!=accepts(second,q)]
        check(differences==[p],"bad witness")
        triple="".join(sorted(p+extra[1]))
        check(triple in TEST and accepts(first,triple)!=accepts(second,triple),"no fresh discrepancy")
    results={name:report(menu) for name,menu in
             (("singletons",singletons),("actual",ASK),("pairs",pairs),("all",full))}
    check(results["pairs"]["answer_patterns"]==len(SPACE),"pair sufficiency")
    check(results["actual"]["ambiguous_patterns"]>0,"unexpected identification")
    results["distinct_test_signatures"]=len({tuple(accepts(h,x) for x in TEST) for h in SPACE})
    results["required_pairs"]=len(pairs)
    return results


if __name__=="__main__":
    root=Path(__file__).resolve().parent
    inputs={name:sha256((root/name).read_bytes()).hexdigest()
            for name in ("limits.py","method.py","limits.md")}
    print(json.dumps(dict(inputs=inputs,counts=compute()),sort_keys=True,indent=2))
