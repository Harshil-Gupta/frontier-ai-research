# A3 · No fixed order met both review targets

27 December 2026 · [Protocol and proof](../../tradeoff-protocol.md) · [All orders, thresholds, menu yields and bounds](counts.json) · [Manifest](manifest.json) · [Code](../../tradeoff.py) · [A2 inputs and terms](../2026-12-27-web-a2/results.md)

**Question.** Can a single priority order recover as many disputed passes (P) as the strongest cheap queue for P, while finding at least as many missed successes (M) as the strongest cheap queue for M? P is functional pass and human rejection. M is the reverse. These are separate targets. A single cheap method need not attain both. A human label can be disputed too.

At the 20% budget, 223 of 1,106 records receive review across five menus, including 47 uniform reserve draws. Each two-bit code is functional verdict followed by archived judge verdict, with 1 for pass. Draw uniformly within a tier. No current calls, automatic classifier training or use of the human label at selection time.

| Order or comparator | Expected P of 32 | Expected M of 130 |
|---|---:|---:|
| Cheap passes first | 24.21 | 10.37 |
| Cheap failures first | 1.62 | 31.21 |
| A2 conflicts first, random ties | 10.56 | 66.11 |
| 10 → 01 → 11 → 00 | 18.71 | 60.57 |
| 01 → 10 → 11 → 00 | 8.26 | 70.27 |
| 10 → 11 → 01 → 00 | 27.00 | 23.14 |

Among orders meeting M, the most P was 18.71. Among orders meeting P, the most M was 23.14. The result held for all 24 orders at 10%, 20% and 40%, both with and without the GPT agent. For example, without GPT at 20%, prioritizing 10 then 01 finds 14.62 P and 39.20 M against targets of 19.35 and 19.52. The second judge remains GPT-4o in that sensitivity. In the full sample, switching the first two conflict tiers leaves both yields unchanged on three menus. On WebArena alone expected P falls from 8.45 to 0.85 as M rises from 22.46 to 28.86.

## Could a different allocation work in principle?

Give each menu planner perfect knowledge of historical stratum rates. Permit fixed quotas, including randomized mixes, while drawing uniformly within strata. Keep A2's audit reserve. The columns optimize different objectives under a constraint. They cannot be added together as a joint outcome.

| Available grouping beyond menu and functional verdict | Best P with M ≥ 31.208… | Best M with P ≥ 24.213… |
|---|---:|---:|
| None | 1.62 | 11.31 |
| Agent identity | 20.60 | 26.25 |
| Judge | 25.79 | 37.98 |
| Agent and judge | 30.10 | 55.50 |

At 10% and 20% only the groupings with judge information allow strict gains in both directions, including after removing GPT. At 40%, passes first already recovers every disputed pass, so a strict gain is impossible. These bounds exclude adaptive reviewer feedback, task features and individual IDs. Learning rates on fresh tasks and paying for the extra judge could erase any advantage. The [split follow-up](../2026-12-27-web-a4/results.md) tests the distinction between ordering and quotas.

## Record

Run `python -B frontier-ai-research/experiments/web-audit/run_tradeoff.py` from YC after [offline preparation](../../AGENTS.md). Five synthetic tests include exhaustive tiny allocations. Rational calculations checked against independent weighted-sum maxima and the earlier A2 counts. First analysis 0.400 s excluding tests and cache preparation, no service costs. Finite expectations, no population uncertainty estimate. No episodes, attempts file, humans or new labels. A2 was exposed before this analysis. The manifest was saved with the initial aggregate, so no blind registration claim applies.
