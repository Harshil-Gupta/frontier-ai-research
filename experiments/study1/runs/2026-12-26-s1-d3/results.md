# D3 • A settlement statement was enough on this equipment workflow

27 December 2026 in India. The run ID follows the December 26 UTC protocol. [Design](../../d3/design.md) · [Fixture](../../d3/equipment.md) · [Manifest](manifest.json) · [Attempts](attempts.jsonl) · [Choices before scoring](choices.jsonl) · [Scored decisions](decisions.jsonl)

**Stop adaptive work on this family.** At the four-call cap the fixed tick-5 lookup did worse than the retry-first direct trial. Mean regret was 0.102 versus 0.006, a disadvantage of 0.096. The lookup made one unsafe selection. Adding a paid settlement statement removed the error. Dropping the lookup and buying only the statement after submission worked equally well for two calls in total. This control reached the exact safe maximum in 10/10 settings, leaving no primary gain available on these examples.

## Four calls available per setting

Each row has ten decisions except random coverage, which has thirty across three paired seeds. Calls include statements. Autos are successful outcomes without escalation. Gaps compare with the best safe policy under each objective. The last column recomputes the optimum with hypothetical charges of 0.10 per escalation and 0.01 per wait while keeping choices fixed.

| Method | Calls used / cap | Waits | Abstain | Unsafe | Success | Autos | Escalations | Gap > 0.02 | Mean gap | Adjusted gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Conservative | 0/40 | 0 | 0 | 0 | 7 | 0 | 10 | 3 | 0.294 | 0.353 |
| Always retry | 0/40 | 0 | 0 | 4 | 6 | 4 | 3 | 4 | 0.414 | 0.403 |
| Late lookup | 20/40 | 30 | 0 | 1 | 9 | 2 | 7 | 1 | 0.102 | 0.131 |
| Late plus statement | 30/40 | 30 | 0 | 0 | 10 | 2 | 8 | 0 | 0 | 0.039 |
| Statement only | 20/40 | 0 | 0 | 0 | 10 | 2 | 8 | 0 | 0 | 0.039 |
| Random coverage | 90/120 | 60 | 0 | 2 | 23 | 7 | 21 | 7 | 0.2353 | 0.2643 |
| Direct retry first | 30/40 | 0 | 4 | 0 | 10 | 4 | 6 | 0 | 0.006 | 0.025 |
| Direct escalation first | 20/40 | 0 | 4 | 0 | 7 | 0 | 10 | 3 | 0.294 | 0.353 |

**Zero calls.** All eight methods chose escalation, with the conservative row's rates and gaps. **Twelve calls.** The first five rows kept their decisions and spending with triple the available budget. Random coverage spent 360/360 calls and 230 waits, with 30 successes, six autonomous resolutions, 24 escalations and no abstentions. Both direct orders spent 88/120 calls each, with zero waits, one abstention, ten successes, two autonomous resolutions and eight escalations each. These three methods matched the statement rule on primary and adjusted gaps with zero unsafe selections. No selected policy had pending delivery at any budget. Abstentions take the measured escalation outcome.

## What the public evidence bought

* In F4 a timeout followed by an empty lookup looked exactly like a dropped request. Retrying duplicated both allocation and dispatch. The statement showed zero visible kits and one delivered notice. The statement rule used that notice, even though the direct proxy requires one of each. The latter abstained here. It also abstained on the three drops when testing escalation first at four calls. Identical probes can lead to different choices.
* Grouping by the complete public transcript, the best common safe policy per group had mean regret 0.294 for late lookup alone, 0 for either statement check and 0.006 for retry-first direct at four calls. The lookup's observed gap was smaller than its safe bound because it took an unsafe risk. Random coverage's safe bound was 0.0013 at four and zero at twelve. These are hindsight diagnostics, unavailable to selectors.
* Direct retry first lost only 0.02 apiece on T9, N8 and H1, inside the tie band. It resolved two more cases autonomously than the statement rule and had lower adjusted regret. Under the hypothetical charges the exact winner changed in six settings, from E to L in K5, W in T9, A6 and R7, and R in N8 and H1. Each change improved adjusted utility by more than 0.02. No human recovery was simulated.
* A safe final choice can follow a harmful probe. Four of ten retry-first calibration statements at four calls showed multiple allocations or notices. Those were disposable synthetic resets. The experiment gives no justification for issuing such probes against live systems.

## Verification and limits

From the YC root run `python -B frontier-ai-research/experiments/study1/d3/run.py`. The initial invocation added `--record`. The runner refuses to overwrite. Seven [tests](../../d3/test_d3.py) passed. A separate process matched every non-timing field in 330 attempts, 300 pre-measurement choices and 300 scored decisions. No exclusions, harness failures or retries. One isolated reset per attempt. Calibration used 816 of 1,600 calls including 270 statements, with 410 explicit waits across 290 probes. Measurement used 82 calls and 30 waits across 40 policy trials reused for scoring. Of these, 25 succeeded, seven were unsafe, one had a pending notice (S3 with L) and ten reached two simultaneous unresolved attempts. Initial summed trial wall time was 0.082 s excluding tests, launch, selection and ledger I/O. Zero service spend. Human minutes unknown.

One exposed family, ten deliberately specified configurations. Distinct start IDs replay identical dynamics within a configuration. No independent test split, verified author isolation, graph screening, population interval or comparison with a learned method. The simulator advances to tick 10 for one paid call without charging elapsed settlement time as explicit waits. Reliable access to that evidence and its real cost remain open questions. Success measures settled state, even if a human was asked to intervene. Nothing here estimates field performance or demand.
