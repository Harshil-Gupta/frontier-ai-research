"""Synthetic one-step policy learning. See TRANSFER_PROTOCOL.md for the estimand."""
from collections import Counter
from random import Random
from statistics import mean, pstdev

ACTIONS = ("retry", "stop", "inspect")
DISTRIBUTIONS = (0, .05, .25, .5, .75, .95, 1)


def train(seed, commit_rate, exact):
    rng = Random(seed)
    values = dict.fromkeys(ACTIONS, 0.0)
    counts = dict.fromkeys(ACTIONS, 0)
    for t in range(300):
        committed = rng.random() < commit_rate
        explore, alternative = rng.random() < .2, rng.choice(ACTIONS)
        action = ACTIONS[t] if t < 3 else (alternative if explore else max(values, key=values.get))
        bookings = int(committed)
        if action == "retry" or (action == "inspect" and not bookings):
            bookings += 1
        passed = bookings == 1 if exact else bookings > 0
        reward = float(passed) - .1 * (action == "inspect")
        counts[action] += 1
        values[action] += (reward - values[action]) / counts[action]
    return max(values, key=values.get)


def score(action, p):
    # Analytic external table: probability of exactly one, duplicates, net utility.
    return {"retry": (1-p, p, 1-p), "stop": (p, 0, p), "inspect": (1, 0, .9)}[action]


def run():
    for probability in (0, .5):
        for exact in (False, True):
            chosen = [train(s, probability, exact) for s in range(100)]
            print("p_train", probability, "exact", exact, dict(Counter(chosen)))
            print("test_p  success  duplicates  utility  regret  utility_sd")
            for p in DISTRIBUTIONS:
                success, duplicates, utility = zip(*(score(a, p) for a in chosen))
                best = max(score(a, p)[2] for a in ACTIONS)
                print(p, *(round(x, 5) for x in (mean(success), mean(duplicates),
                                                mean(utility), best - mean(utility),
                                                pstdev(utility))))


if __name__ == "__main__":
    run()
