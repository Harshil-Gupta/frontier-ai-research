"""Statistical analysis of public evaluation counts. No network, ML or inference dependencies."""
from collections import defaultdict
from fractions import Fraction as Q
from math import ceil
from random import Random

from collect import check, RUNS, SIZES

PAIRS = (("clean_fp", "clean"), ("clean", "orig"), ("clean", "orig_filter"), ("orig_filter", "orig"))
DRAWS = 10000
RANDOM_SEED = 271
SEEDS = (1, 2, 3)
TABLE_2 = {"base": (57.2, 53.8), "orig": (60.2, 53.5), "orig_filter": (61.3, 51.4),
           "clean": (62.6, 56.2), "clean_fp": (62.6, 57.3)}


def pp(x):
    return round(float(x * 100), 6)


def chosen(by_step):
    """Equal sample size per dev checkpoint. Ties go to the later step."""
    return max((sum(values.values()), step) for step, values in by_step.items())[1]


def parse(data):
    tasks = data["tasks"]
    bins = defaultdict(lambda: defaultdict(dict))
    expected = {b: {k for k, x in tasks.items() if x[0] == b} for b in SIZES}
    check(expected["dev100"].isdisjoint(expected["v400"]), "dev/test overlap")
    for b, (size, _) in SIZES.items():
        check(len(expected[b]) == size, "task count " + b)
    for b, run, step, key, count in data["counts"]:
        dest = bins[b, run][step]
        check(key not in dest and key in expected[b], "duplicate or mismatched task")
        check(type(count) is int and 0 <= count <= SIZES[b][1], "count outside range")
        dest[key] = count
    check(set(bins) == {(b, r) for r in RUNS for b in SIZES}, "run drift")
    results, records, rows = {}, {}, 0
    for run in RUNS:
        dev = bins["dev100", run]
        check(set(dev) == ({0} if run == "base" else set(range(10, 81, 10))), "checkpoint grid")
        step = chosen(dev)
        records[run] = dict(selected=step, dev_passes={str(k):sum(v.values()) for k,v in dev.items()})
        for b, (_, size) in SIZES.items():
            group = bins[b, run]
            if b != "dev100":
                check(set(group) == {step}, "held-out checkpoint not selected on dev")
            for values in group.values():
                check(set(values) == expected[b], "task mismatch")
                rows += len(values)*size
            results[b, run] = group[step]
            records[run][b] = dict(passes=sum(group[step].values()), attempts=len(group[step])*size)
    check(rows == data["rows"] == 76032 and data["missing"] == 27128, "incomplete ledger")
    return results, records


def verify_table(results):
    scores = {}
    for arm, reference in TABLE_2.items():
        runs = ("base",) if arm == "base" else tuple(arm + "_s" + str(i) for i in SEEDS)
        scores[arm] = {}
        for b, target in zip(("v400","pro"), reference):
            n,k = SIZES[b]
            counts = [sum(results[b, r].values()) for r in runs]
            score = Q(sum(counts), n*k*len(counts))
            check(abs(score*100-Q(str(target))) <= Q(1,20), "Table 2 mismatch in " + arm + "/" + b)
            scores[arm][b] = dict(successes=counts, denominator_per_run=n*k, mean=pp(score))
    return scores


def tipping(weights, values):
    """Minimum total variation to reach a tie. Fraction arithmetic throughout."""
    check(sum(weights) == 1 and all(w >= 0 for w in weights) and len(weights)==len(values), "weights")
    delta = sum(w*v for w,v in zip(weights, values))
    if delta == 0:
        return Q(0)
    if delta < 0:
        return tipping(weights, [-v for v in values])
    worst = min(values)
    if worst > 0:
        return None
    moved = Q(0)
    for strength, capacity in sorted(zip(values, weights), reverse=True):
        if strength <= worst:
            break
        amount = min(capacity, delta / (strength - worst))
        moved += amount
        delta -= amount * (strength - worst)
        if delta == 0:
            return moved
    raise ArithmeticError("infeasible tie")


def draws(rng, n, times=DRAWS):
    return [([rng.randrange(n) for _ in range(n)], [rng.randrange(3) for _ in SEEDS])
            for _ in range(times)]


def resample(clusters, draws_by_repo):
    """Cluster holds [attempts per seed, difference in pass counts for each seed]."""
    repo, both = [], []
    for picks, seeds in draws_by_repo:
        den = a = b = c = 0
        for i in picks:
            size, x, y, z = clusters[i]
            den += size
            a += x
            b += y
            c += z
        repo.append((a+b+c) / (3*den))
        v = (a,b,c)
        both.append(sum(v[s] for s in seeds) / (3*den))
    def bounds(series):
        series.sort()
        return [pp(series[ceil(len(series)*q/1000)-1]) for q in (25,975)]
    return {"repositories": bounds(repo), "repositories_and_seeds": bounds(both)}


def contrast(data, results, b, arm, baseline, repos, samples):
    n,k = SIZES[b]
    tasks = data["tasks"]
    keys = sorted(results[b,"base"])
    def vector(arm, key):
        return [results[b, f"{arm}_s{s}"][key] for s in SEEDS]
    left, right = {}, {}
    for key in keys:
        left[key] = vector(arm, key)
        right[key] = vector(baseline, key)

    def group(group_keys):
        size = len(group_keys)*k
        diff = [sum(left[x][s]-right[x][s] for x in group_keys) for s in range(3)]
        return (size, *diff)

    clusters = [group([key for key in keys if tasks[key][1] == r]) for r in repos]
    delta = [Q(sum(c[1:]), 3*c[0]) for c in clusters]
    weights = [Q(c[0], n*k) for c in clusters]
    weighted = sum(d*w for d,w in zip(delta,weights))
    by_seed = [Q(total,n*k) for total in group(keys)[1:]]
    check(weighted == sum(by_seed)/3, "independent mean")
    without_repo = [(weighted-w*d)/(1-w) for d,w in zip(delta,weights)]
    without_seed = [(3*weighted-x)/2 for x in by_seed]
    equal = sum(delta)/len(delta)
    shift = tipping(weights,delta)
    intervals = resample(clusters, samples)
    raw = {}
    for num, name in enumerate(repos, 1):
        size, *diffs = clusters[num-1]
        raw[f"R{num:02}"] = dict(n=size//k, pass_differences=diffs,
                                 pp=pp(delta[num-1]), omit_pp=pp(without_repo[num-1]))
    langs = {}
    if b=="pro":
        for language in ("python","go","js","ts"):
            examples = [x for x in keys if tasks[x][2] == language]
            size,*diffs = group(examples)
            check(size > 0, "missing language")
            langs[language] = dict(tasks=len(examples), pp=pp(Q(sum(diffs), 3*size)))
    def secondary(predicate):
        a,c = [sum(predicate(t) for key in keys for t in scores[key]) for scores in (left,right)]
        return dict(left=a, right=c, of=3*n, pp=pp(Q(a-c,3*n)))
    robust = min([weighted,equal]+without_repo+without_seed) > 0
    strict = robust and min(by_seed)>0 and all(bounds[0]>0 for bounds in intervals.values())
    return dict(pp=pp(weighted), equal_repo_pp=pp(equal), seed_pp=list(map(pp,by_seed)),
                omit_seed_pp=list(map(pp,without_seed)), repositories=raw, languages=langs,
                tv_percent=None if shift is None else pp(shift), intervals_pp=intervals,
                any_pass=secondary(lambda t: t>0), all_pass=secondary(lambda t: t==k),
                positive_mix=robust, priority=strict)


def analyze(data):
    results, records = parse(data)
    stats = dict(records=records, means=verify_table(results), comparisons={}, decision={})
    rng = Random(RANDOM_SEED)
    for b in ("v400","pro"):
        repos = sorted({repo for bench,repo,_ in data["tasks"].values() if bench==b})
        check(len(repos)>1 and (b!="pro" or len(repos)==11), "repository grouping")
        samples = draws(rng,len(repos))
        for arm,base in PAIRS:
            key = arm + "_vs_" + base
            stats["comparisons"].setdefault(key, {})[b] = contrast(data, results, b, arm, base, repos, samples)
    for key, pair in stats["comparisons"].items():
        stats["decision"][key] = {k:all(d[k] for d in pair.values()) for k in ("positive_mix","priority")}
    return stats
