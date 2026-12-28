"""Q1 selectors. Only public inputs and proposals are available here."""
from collections import Counter
from itertools import combinations, product

LETTERS = "ABCDEF"
ASK = tuple(LETTERS) + ("AB","BC","CD","DE","EF","AF")
TEST = tuple("".join(items) for size in (2,3) for items in combinations(LETTERS,size)
             if "".join(items) not in ASK)
OPTIONS = (None,) + ASK
CONTROLS = ("none","uniform","direct","split")
PROPOSED = ("challenge","expected")
METHODS = CONTROLS + PROPOSED


def check(ok, message):
    if not ok:
        raise ValueError(message)


def rulespace():
    for size in (1,2,3):
        for forbidden in combinations(LETTERS,size):
            pairs = ["".join(p) for p in combinations(LETTERS,2) if not set(p).intersection(forbidden)]
            for count in range(4-size):
                for extra in combinations(pairs,count):
                    yield tuple(sorted(forbidden+extra))


def accepts(rule, observation):
    return not any(all(letter in observation for letter in pattern) for pattern in rule)


def probabilities(hypotheses):
    # Integer counts. Each row gives mass, then mass voting accept at each test point.
    counts = {(q, reply): [0]*(len(TEST)+1) for q,reply in product(OPTIONS,(0,1))}
    for h, multiplicity in Counter(hypotheses).items():
        good = [0] + [i for i,x in enumerate(TEST,1) if accepts(h,x)]
        for q in OPTIONS:
            row = counts[q, q is None or accepts(h,q)]
            for i in good:
                row[i] += multiplicity
    return counts


SPACE = tuple(rulespace())
FULL = probabilities(SPACE)


def tied(scores):
    return tuple(q for q, value in scores.items() if value==max(scores.values()))


def make_plan(proposals, direct, prior):
    """Returns legal query choices and predictions for both replies before owner access."""
    n = len(proposals)
    votes = probabilities(proposals)
    check(n and direct in ASK and prior in (50,90), "invalid input")
    # Integer weights with a shared implicit denominator 100*n*len(SPACE).
    x,y = prior*len(SPACE), (100-prior)*n
    predictions, split, challenge, risk = {}, {}, {}, {}
    for q in OPTIONS:
        loss = 0
        for reply in (0,1):
            row = [x*a + y*b for a,b in zip(votes[q,reply], FULL[q,reply])]
            total = row[0]
            if q is None and reply==0:
                continue
            check(total > 0, "impossible reply")
            predictions[q,reply] = tuple(2*f>total for f in row[1:])
            loss += sum(min(f,total-f) for f in row[1:])
        if q is None:
            continue
        yes = votes[q,1][0]
        split[q] = min(yes,n-yes)
        challenge[q] = (abs(2*yes-n),FULL[q,int(2*yes<=n)][0])
        risk[q] = -loss
    picks = dict(none=(None,), uniform=ASK, direct=(direct,), split=tied(split),
                 challenge=tied(challenge), expected=tied(risk))
    return picks,predictions
