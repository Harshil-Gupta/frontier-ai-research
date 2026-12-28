"""Finite-archive variation from randomized queue ties and reserved review slots."""
from collections import defaultdict
from math import comb, fsum

from collect import check


def hypergeom(population, successes, draws):
    denominator = comb(population, draws)
    for k in range(max(0, draws - population + successes), min(draws, successes) + 1):
        yield k, comb(successes, k) * comb(population - successes, draws - k) / denominator


def recovered(design, matches):
    """Condition on targeted hits. The remaining audit is a uniform draw."""
    fixed = sum(matches[i] for i in design["fixed"])
    tied = sum(matches[i] for i in design["tied"])
    total = sum(matches)
    k = design["cutoff_slots"]
    n = design["n"] - len(design["fixed"]) - k
    out = defaultdict(float)
    for hits, p in hypergeom(len(design["tied"]), tied, k):
        for extra, q in hypergeom(n, total - fixed - hits, design["audit"]):
            out[fixed + hits + extra] += p * q
    return dict(out)


def combine(parts):
    # Menu randomizations are independent in this calculation.
    joint = {0: 1.0}
    for dist in parts:
        merged = defaultdict(float)
        for i, p in joint.items():
            for j, q in dist.items():
                merged[i + j] += p * q
        joint = dict(merged)
    return joint


def summarize(dist):
    check(abs(fsum(dist.values()) - 1) < 1e-10, "invalid sampling mass")

    def quantile(probability):
        cdf = 0
        for x in sorted(dist):
            cdf += dist[x]
            if cdf >= probability:
                return x
        raise ValueError("unreachable quantile")

    return dict(mean=round(fsum(x*p for x, p in dist.items()), 8),
                central95=[quantile(0.025), quantile(0.975)],
                p_zero=round(dist.get(0, 0), 10))
