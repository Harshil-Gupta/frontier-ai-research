"""Table 2, https://arxiv.org/html/2601.18217v1. Scores in tenths of a point."""
from fractions import Fraction as F
from statistics import mean
from check_comparisons import THREE, SEVEN, NAMES

DOMAINS = ("ALFWorld","WebShop","Sokoban","SciWorld")


def changes(base, displayed):
    # Diagonal already expresses a gain. Off-diagonal cells are post-training rates.
    return [[v if i == j else v-base[j] for j,v in enumerate(row)] for i,row in enumerate(displayed)]


V1 = changes([258,344,125], [[472,152,140],[108,236,128],[205,150,360]])
V2 = changes([219,383,141,180], [[606,305,98,100],[170,287,90,138],
                                [200,340,357,130],[198,358,120,202]])
COMMON = [row[:3] for row in V2[:3]]


def ties(choices,score):
    best = max(map(score,choices))
    return [i for i in choices if score(i) == best]


def summarize(names, matrix, proxy, scale):
    n = len(matrix)
    if n < 3 or any(len(row) != n for row in matrix):
        raise ValueError("incomplete input")
    result = []
    for j in range(n):
        candidates = [i for i in range(n) if i!=j]
        choices = {"uniform":candidates, "own":ties(candidates,lambda i:matrix[i][i]),
                   "other":ties(candidates,lambda i:sum(matrix[i][k] for k in candidates if k!=i))}
        if proxy is not None:
            choices["proxy"] = ties(candidates,lambda i:proxy[i][j])
        choices["best"] = ties(candidates,lambda i:matrix[i][j])
        gains = {m:mean(F(matrix[i][j],scale) for i in selection) for m,selection in choices.items()}
        result.append(gains)
        print(names[j], ", ".join(f"{m} {'/'.join(names[i] for i in choices[m])} {float(v):+.3f}"
                                   for m,v in gains.items()))
    means = {m:mean(row[m] for row in result) for m in result[0]}
    print("mean gain, regret vs best training source")
    for name,v in means.items():
        print(name, round(float(v),4),round(float(means["best"]-v),4))
    print("negative", sum(matrix[i][j]<0 for i in range(n) for j in range(n) if i!=j), "of", n*(n-1))
    # Additional diagnostic after inspecting the table. Keep the checkpoint as an option.
    print("best if skipping allowed",round(float(mean(max(0,row["best"]) for row in result)),4))
    return means


if __name__ == "__main__":
    for tag,matrix,proxy in (("V1",V1,COMMON),("V2 common",COMMON,V1),("V2 all",V2,None)):
        print(tag)
        summarize(DOMAINS,matrix,proxy,10)
    for tag,matrix,proxy in (("3B",THREE,SEVEN),("7B",SEVEN,THREE)):
        print(tag,"first paper crosscheck")
        summarize(NAMES,matrix,proxy,100)
