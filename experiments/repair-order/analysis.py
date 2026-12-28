"""Selectors never get the final (outcome) column. Use integer counts for pairing."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
from collect import check


def orders(public, policy):
    """Indices in candidate order. The persisted model rank breaks score ties."""
    ids = sorted(range(len(public)), key=lambda i:public[i][0])
    if policy == "generator":
        return ids
    if policy == "learned":
        return sorted(ids, key=lambda i:public[i][1])
    if policy == "confidence":
        return sorted(ids, key=lambda i:-public[i][3])
    check(policy.startswith("types:"), "invalid comparator")
    chosen = []
    for wanted in policy[6:].split(","):
        for i in ids:
            if i not in chosen and public[i][2] == wanted:
                chosen.append(i)
                break
    return chosen+[i for i in ids if i not in chosen]


def outcome(rows, policy, cap):
    idx = orders([r[:-1] for r in rows], policy)
    check(sorted(idx) == list(range(len(rows))), "permutation")
    for attempt, index in enumerate(idx[:cap],1):
        if rows[index][-1]:
            return 1,attempt
    return 0,min(cap,len(rows))


def select(dev):
    types = sorted({v[2] for rows in dev.values() for v in rows})
    names = ["generator", "confidence"]
    for length in (1,2):
        names += ["types:"+",".join(p) for p in product(types, repeat=length)]
    def performance(name):
        hits, steps = zip(*(outcome(r,name,2) for r in dev.values()))
        return -sum(hits),sum(steps),name
    ranked = sorted(map(performance,names))
    minus_hits, steps, name = ranked[0]
    return dict(policy=name, hits=-minus_hits, steps=steps, trace_count=len(dev), options=len(ranked),
                joint_ties=sum(row[:2]==ranked[0][:2] for row in ranked))


def random_control(n,k,limit):
    """Uniform permutation sampled without replacement. Count expected stops."""
    draws = min(n,limit)
    miss = lambda d: F(comb(n-k,d),comb(n,d))
    return 1-miss(draws),sum(miss(i) for i in range(draws))


def paired(diff):
    n = len(diff)
    wins, losses = diff.count(1),diff.count(-1)
    d = wins+losses
    p = min(F(1),F(2*sum(comb(d,i) for i in range(min(wins,losses)+1)),2**d))
    rng = Random(2712)
    draws = sorted(sum(rng.choices(diff,k=n)) for _ in range(10000))
    return dict(wins=wins, losses=losses, ties=n-d, exact_p=float(p),
                gain_pp=100*sum(diff)/n, low_pp=100*draws[249]/n, high_pp=100*draws[9749]/n)


def compare(test, policy):
    summaries = {}
    ledger = []
    names = {"generator":"generator","confidence":"confidence","cheap":policy,"learned":"learned"}
    for key, rows in sorted(test.items()):
        k = sum(v[-1] for v in rows)
        record = {"id":key[:16], "first_type":rows[0][2],"size":len(rows),"possible":k}
        for cap in (1,2):
            record[str(cap)] = {name:outcome(rows,selector,cap) for name,selector in names.items()}
        ledger.append(record)
    n = len(test)
    check(n == len(set(r['id'] for r in ledger)), "hash prefix collision")
    ceiling = sum(r['possible']>0 for r in ledger)
    summaries['strata'] = dict(empty=n-ceiling, mixed=sum(0<r['possible']<r['size'] for r in ledger),
                              all_positive=sum(r['size']==r['possible'] for r in ledger))
    summaries['first_type_counts'] = dict(Counter(r['first_type'] for r in ledger))
    summaries['ceiling'] = ceiling
    for cap in ('1','2'):
        per = [r[cap] for r in ledger]
        stats = {}
        for name in names:
            hits, attempts = zip(*(r[name] for r in per))
            stats[name] = dict(hits=sum(hits), attempts=sum(attempts), rate=sum(hits)/n,
                               conditional=sum(hits)/ceiling,mean=sum(attempts)/n)
        uniform = [random_control(r['size'],r['possible'],int(cap)) for r in ledger]
        stats['random'] = dict(hits=float(sum(r[0] for r in uniform)),
                               attempts=float(sum(r[1] for r in uniform)))
        diff = [r['learned'][0]-r['cheap'][0] for r in per]
        omitted = {}
        for label in sorted(summaries['first_type_counts']):
            keep = [d for row,d in zip(ledger,diff) if row["first_type"]!=label]
            omitted[label] = 100*sum(keep)/len(keep) if keep else None
        stats['omissions_pp'] = omitted
        stats['paired'] = paired(diff)
        stats['headroom_pp'] = 100*(ceiling-stats['cheap']['hits'])/n
        stats['saved_per_trace'] = (stats['cheap']['attempts']-stats['learned']['attempts'])/n
        summaries[cap] = stats
    return summaries, ledger
