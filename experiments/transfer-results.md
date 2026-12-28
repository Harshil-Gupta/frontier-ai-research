# A policy that learns the wrong lesson

[Pre-run design](TRANSFER_PROTOCOL.md) · [Code](transfer.py). 26 December 2026, CPython 3.13.5 on Windows. Run `python -B frontier-ai-research/experiments/transfer.py`. Two matching runs, zero external spend. Each run has 4 × 100 × 300 = 120,000 one-step training episodes. No neural network, external tools or calls to a real calendar.

**Why do this?** An appointment request times out. The simulator determines whether a retry can duplicate a booking. The reward determines whether the learner cares. A policy that wins during training can lose under a different reference distribution. A one-state bandit is enough to show when this happens.

| Training simulator | Training reward | Chosen action across 100 seeds | Reference success at p = 0.5 | Duplicate probability | Net utility |
|---|---|---|---:|---:|---:|
| No prior commit | Any booking | 100 retry | 0.50 | 0.50 | 0.50 |
| No prior commit | Exactly one | 100 retry | 0.50 | 0.50 | 0.50 |
| 50% prior commit | Any booking | 100 retry | 0.50 | 0.50 | 0.50 |
| 50% prior commit | Exactly one | 100 inspect | 1.00 | 0 | 0.90 |

The reference values are analytic expectations for the learned actions. The 50% reference is a matched check for the richer simulator, not unseen. At unseen p = 0.25, the two actions score 0.75 and 0.90 in net utility. At p = 0.05, retry **wins** 0.95 to 0.90. Seed SD is zero in every cell because every seed chose the same action within a training condition. That gives no information about uncertainty in the deployed commit rate.

| True probability of prior commit | 0 | .05 | .25 | .5 | .75 | .95 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Regret of retry | 0 | 0 | .15 | .40 | .65 | .90 | 1 |
| Regret of inspect | .10 | .05 | 0 | 0 | 0 | .05 | .10 |

**The strongest baseline needs no learning.** Expected utilities are 1−p for retry, p for stop and 0.9 for inspection. If p is known, choose the maximum. At p between .1 and .9, inspection wins strictly. Otherwise the cost can reverse the ranking. When p is unknown, inspection has the lowest worst-case regret across the assumed range. A reliable idempotency key can remove the conflict entirely.

This is a deliberately constructed interaction. Perfect inspection, independent resets, asymmetric costs, one extra write and tie order are assumptions. A real implementation must also handle stale reads, concurrent requests, retry semantics and authorization. No evidence yet that learning beats an engineer, or that customers will pay for a general solution. The research target is predicting **which policy comparisons change** before an expensive run.
