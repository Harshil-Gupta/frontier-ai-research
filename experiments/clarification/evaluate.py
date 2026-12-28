"""Q1 evaluator. The owner labeler uses sets. Predictors use pattern matching."""
from collections import defaultdict
from fractions import Fraction as Q
from math import lcm
from random import Random

from method import (ASK, TEST, OPTIONS, CONTROLS, PROPOSED, METHODS, make_plan, check)
from inputs import CODES

PANELS = ("owner","present","removed")
PRIORS = (50,90)
SCORED = METHODS+("oracle",)
SEED = 9001
SAMPLES = 10000
FIELDS = ("balanced","false_accept_rate","false_reject_rate","false_accepts","false_rejects")


def label(rules, observation):
    flags = frozenset(observation)
    return int(not any(frozenset(bad) <= flags for bad in rules))


def mean(values):
    values = list(values)
    return Q(sum(values),len(values))


def rounded(x):
    return round(float(x),8)


def show(row):
    return {f:rounded(v) for f,v in zip(FIELDS,row)}


def average(rows):
    return tuple(mean(col) for col in zip(*rows))


def measure(truth, pred):
    check(len(truth)==len(pred)==29,"case count")
    pos = sum(truth)
    neg = len(truth)-pos
    check(pos*neg>0,"missing class")
    fa = sum(p and not t for p,t in zip(pred,truth))
    fr = sum(t and not p for p,t in zip(pred,truth))
    far,frr = Q(fa,neg),Q(fr,pos)
    return 1-(far+frr)/2, far, frr, Q(fa), Q(fr)


def scenarios(candidates,owner):
    yield "owner",0,candidates,owner
    for i,h in enumerate(sorted(set(candidates)),1):
        yield "present",i,candidates,h
        yield "removed",i,[p for p in candidates if p!=h],h


def score(card,panel,index,hypotheses,direct,owner,prior,rows):
    selected,predictions = make_plan(hypotheses,direct,prior)
    truth = [label(owner,obs) for obs in TEST]
    per_query, surprising = {}, []
    for q in OPTIONS:
        reply = label(owner,q) if q else 1
        result = measure(truth,predictions[q,reply])
        per_query[q] = result
        if q and all(label(h,q)!=reply for h in hypotheses):
            surprising.append(q)
        rows.append(dict(card=card, panel=panel, trial=index, prior=prior,
                         query=q, calls=int(q is not None), hypotheses=len(hypotheses),
                         selectors=[m for m,qs in selected.items() if q in qs],
                         valid=sum(truth),invalid=len(truth)-sum(truth),
                         fa=int(result[3]),fr=int(result[4]),
                         unanimous_wrong=q in surprising))
    # Retrospective best balanced accuracy under the same one-answer updater.
    best = max(per_query[q][0] for q in ASK)
    selected["oracle"] = tuple(q for q in ASK if per_query[q][0]==best)
    perf = {m:average([per_query[q] for q in qs]) for m,qs in selected.items()}
    stats = dict(absent=int(owner not in hypotheses), wrong=len(surprising),
                 unanimous=sum(len({label(h,q) for h in hypotheses})==1 for q in ASK),
                 valid=sum(truth),invalid=len(TEST)-sum(truth))
    return perf,stats


def paired(gaps,resamples):
    scale=lcm(*(value.denominator for value in gaps))
    units=[int(v*scale) for v in gaps]
    vals=sorted(sum(units[i] for i in draw) for draw in resamples)
    lo,hi=[Q(vals[k],len(gaps)*scale) for k in (249,9749)]
    return dict(average=rounded(mean(gaps)), low=rounded(lo), high=rounded(hi),
                low_positive=lo>0, wins=sum(x>0 for x in gaps),
                ties=sum(x==0 for x in gaps), losses=sum(x<0 for x in gaps))


def analyze(panel):
    rng=Random(SEED)
    resamples=[[rng.randrange(len(CODES)) for _ in CODES] for _ in range(SAMPLES)]
    out, rows, stage = {},[],{}
    for prior in PRIORS:
        grouped=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
        stats=defaultdict(list)
        for card,(candidates,direct,owner) in panel.items():
            for name,i,pool,actual in scenarios(candidates,owner):
                perf,s=score(card,name,i,pool,direct,actual,prior,rows)
                stats[name].append(s)
                for method,v in perf.items():
                    grouped[name][card][method].append(v)
        out[str(prior)]={}
        for name in PANELS:
            cards={c:{m:average(grouped[name][c][m]) for m in SCORED} for c in CODES}
            summary={m:average([cards[c][m] for c in CODES]) for m in SCORED}
            stage[prior,name]=summary
            record=out[str(prior)][name]=dict(means={m:show(v) for m,v in summary.items()},
                by_card={c:{m:show(v) for m,v in r.items()} for c,r in cards.items()},
                instances=len(stats[name]), totals={k:sum(t[k] for t in stats[name]) for k in stats[name][0]},
                raw_errors={m:[rounded(summary[m][i]*len(cards)) for i in (3,4)] for m in SCORED})
            if name=="owner":
                record["deltas"]={m:{control:paired([cards[c][m][0]-cards[c][control][0]
                       for c in CODES],resamples) for control in CONTROLS} for m in PROPOSED}
            # Counts of query rows are expected to include the no-question policy.
            check(sum(r["prior"]==prior and r["panel"]==name for r in rows)==len(stats[name])*len(OPTIONS),
                  "ledger count")
        out[str(prior)]["equal_panel_means"]={m:show(average([stage[prior,t][m] for t in PANELS[1:]]))
                                              for m in SCORED}
    out["decision"]={}
    for m in PROPOSED:
        main=stage[50,"owner"]
        alt=stage[90,"owner"]
        best=max(main[c][0] for c in CONTROLS)
        strongest=[c for c in CONTROLS if main[c][0]==best]
        gate=dict(gain=main[m][0]-best>=Q(1,20),
                  lower=all(d["low_positive"] for d in out["50"]["owner"]["deltas"][m].values()),
                  neither_error_increased=all(main[m][i]<=main[c][i] for c in strongest for i in (1,2)),
                  sensitivity=alt[m][0]>max(alt[c][0] for c in CONTROLS))
        out["decision"][m]=dict(controls=strongest,criteria=gate,advance=all(gate.values()))
    return out,rows
