# Independent review of five possible businesses

26 December 2026. Public evidence and judgment for a part-time engineer with distributed systems and agent evaluation experience, working without proprietary data, lab access, paid compute or a sales channel.

## Ranking recorded before opening the experiments

**Do not launch any of these businesses now.** The ranking orders cheap ways to learn whether that decision is wrong. It does not estimate market size. I considered public sources and the research boundaries before recording this order.

1. **Test for duplicate or lost external writes when an agent workflow resumes.** Start with one framework and a fake stateful tool. This is the only option I would give a short engineering trial.
2. **Causal attribution of agent failures.** Restrict the inquiry to a reproducible intervention and a proposed fix. A general claim to identify root cause demands evidence the engineer cannot collect alone.
3. **RL environment generation.** Prefer auditing existing task graders over creating another catalog. Demonstrating incremental training value is beyond the current resources.
4. **Automated reward engineering.** Even a cheap generator leaves an expensive search and independent validation problem.
5. **Physical simulation-to-real transfer testing.** Without paired target hardware outcomes, the relevant product claim cannot be tested.

## Evidence that could change the decision

### 1. Check the committed result of a retry

A platform engineer maintaining a workflow that creates tickets might need to know whether a timeout followed by a resume creates two tickets or none. [LangGraph’s retry documentation](https://github.com/langchain-ai/docs/blob/main/src/oss/langgraph/fault-tolerance.mdx) describes repeated execution. [An October 2026 issue](https://github.com/langchain-ai/langgraph/issues/9185) supplies a reproducible example. That is evidence of a mechanism. There is no incident denominator, customer loss estimate or purchase in that example. The relevant frequency is how often a team changes a risky workflow or misses a regression, even if the workflow runs a million times.

The strongest objection is how easy this can be to solve. [Microsoft’s free local SQLite exercise](https://github.com/microsoft/mcp-for-beginners/blob/main/08-BestPractices/reliability-sidecars/README.md) already covers uncertain ticket creation, stable action identity, delayed visibility and reconciliation. [AWS describes the underlying idempotency contract](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). A team may fix one adapter once. Generic recording and CI replay also have [public implementations](https://github.com/ritankarsaha/AgentReplay). These sources document alternatives, with no independent performance comparison here.

The remaining hypothesis is that one reusable test can verify actual stored effects across different implementations despite retries, concurrent attempts and restarts. Count durable objects by intended operation. Counting requests alone can flag correct deduplication as a failure. Keep tests local with fake effects. An engineer must still supply the operation identity, allowed outcomes and way to read state. Custom work on each of those points can consume the entire benefit.

The prospective buyer is an engineering manager paying for release reliability. [Braintrust lists included free usage and a $249 monthly Pro plan](https://www.braintrust.dev/pricing) across a much broader set of capabilities. That is an adjacent asking price only. Estimate incremental value from documented debugging hours avoided and credible changes in expected incident cost, less setup, upkeep and false alarms. All inputs are unknown. A single framework offers a reachable technical community in principle and gives its maintainers the power to absorb the feature.

No AI or training corpus is required for the core test. Better models make mocks and adapters cheaper to write for everyone. A maintained, independently checked collection of failures across framework versions could become valuable if teams keep using it and allow examples to be shared. There is no such advantage today.

### 2. Intervene on a failing agent step

[Who&When](https://openreview.net/pdf?id=GazlTYxZss) studies locating errors in annotated logs. [Causal Agent Replay](https://arxiv.org/abs/2606.08275) reports recovering planted effects on synthetic systems. [LangGraph already supports checkpointing and re-execution](https://docs.langchain.com/oss/python/langgraph/persistence). A team can use these approaches for different questions. Agreement with a human label, an intervention improving one outcome, and a patch preventing future failures are three separate endpoints.

A debugging lead may pay if difficult incidents recur and triage dominates resolution time. The eligible subset shrinks to teams with restorable external state, lawful trace access, affordable downstream reruns and trustworthy outcome checks. One branch per candidate and repeated samples per branch quickly exceed a free local exercise. Stronger models can review traces and suggest patches cheaply. They cannot reconstruct unrecorded state reliably. Reconsider if a blind comparison against first visible error, framework replay and manual debugging shortens time to a verified fix on new failures at equal cost. Require recurrence testing on fresh runs.

### 3. Generate RL environments or audit graders

There is direct evidence of a sponsor. [Prime Intellect announced grants and implementation bounties in October 2025](https://www.primeintellect.ai/blog/scaling-environments-program), and [described using hub environments to train INTELLECT-3](https://www.primeintellect.ai/blog/intellect-3). This supports the possibility of discrete paid work. Current availability, actual disbursements and recurring purchasing by independent customers remain unverified. If the goal were a single project fee, I would move this above attribution.

[Verifiers](https://github.com/PrimeIntellect-ai/verifiers) and [R2E-Gym](https://github.com/R2E-Gym/R2E-Gym) already supply infrastructure and procedural generation. Better coding models reduce the scarcity of wrappers. The hard inputs are rights to fresh tasks, reliable reference behavior and enough training runs to show gains on independent tasks at equal compute. [OpenAI’s audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) found material problems in 59.4% of 138 selected difficult problems. Extrapolating that rate to all tasks would inflate the case for grader auditing. An audit can start with ordinary tests for alternate valid outputs and invalid shortcuts. Reconsider software only if multiple maintainers use the same checks on successive batches and a budget owner funds repeat use. A stream of unrelated hand-authored tasks is services work.

### 4. Generate reward functions

[Eureka’s defaults](https://github.com/eureka-research/Eureka) imply 16 candidates per iteration over five iterations. [NVIDIA publishes an Isaac Lab implementation](https://github.com/NVlabs/IsaacLabEureka). A better generator still needs policy training, independent measures of task performance and enough seeds to distinguish improvement from noise. A team with a stable task may rarely redesign its reward. Teams doing continuous search can build on these implementations themselves. A language model helps propose code, while trusted success criteria remain a domain expert’s responsibility. Reconsider with access to a partner’s repeat training loop only if search beats hand tuning and ordinary parameter search on hidden objectives at matched total cost.

### 5. Predict physical transfer

[SIMPLER](https://arxiv.org/abs/2405.05941) and a [2026 cross-platform study](https://arxiv.org/abs/2606.10366) provide examples of evaluating how well simulated results predict physical policy comparisons. A robotics lead may value fewer hardware trials per policy release. The engineer lacks matched outcomes across target devices, conditions and policies. A calibrated prediction on public examples cannot establish savings on the buyer’s rig. Each new setup risks becoming a calibration engagement. Start with rank comparisons and uncertainty estimates before considering learned predictors. Reopen only with paired data and a prospective test that reduces required physical trials without increasing wrong release choices. For software simulators the corresponding missing evidence is behavior from a separate reference implementation.

## Independent reading of the local experiments

The ranking above stands. The following checks are exploratory and were made after reading the results. They are separate from the frozen protocols. I used local standard-library Python without modifying the experiments, purchasing compute or contacting anyone.

* **A.** In the [rule experiment](../experiments/controls.py), four binary answers are the information minimum to distinguish 16 equally plausible rules in the worst case. Singleton queries achieve it because each reveals one policy bit. I reproduced the missed inputs 9, 11, 13 and 15 outside that family. All singleton answers there are identical to the all-allow policy. A model with the same observations cannot guarantee which world it occupies. A new test should vary what documentation discloses and include interactions before assigning the query budget.
* **B.** In the [grader cases](../experiments/results.md), both shortest accepted presence histories, AB and BN, are invalid. Changing their tie order cannot rescue that result. Changing the preference for short traces can. The perfect invariant check has privileged access to event history. Try identical observable evidence for every grader, include missing or reordered events and measure abstentions separately. A count of mistakes on hand-selected cases cannot price review labor.
* **C.** The [stage simulator](../experiments/controls.py) exposes the entire error set. Every uncorrected error independently prevents success and every correction forces success. Therefore the smallest winning paired intervention is exactly the visible set whenever it fits the budget. Otherwise the search abstains. This gives a stronger comparison than first error alone.

I recomputed the following counts with the published defect combinations, seed formula and three independent 20% shocks. For each failed run I chose all visible errors if there were at most two and abstained otherwise. This rule matches [pair replay](../experiments/results.md) without executing any diagnostic branch.

| Persistent defects | Failed | Exact persistent set | Repaired episode | Abstained | Branches saved |
|---|---:|---:|---:|---:|---:|
| 0 | 93 | 0 | 91 | 2 | 558 |
| 1 | 600 | 390 | 580 | 20 | 3,600 |
| 2 | 600 | 490 | 490 | 110 | 3,600 |

This equivalence follows from the construction and holds for every seed. The useful next comparison would hide some errors, allow downstream recovery and test whether a feasible patch improves repeated outcomes. An intervention that forces success tells little about patch cost.

**Transfer.** I reran the four [bandit training conditions](../experiments/transfer.py) for seeds 0–99 and reproduced the [reported selections](../experiments/transfer-results.md). A sensitivity check changes the practical lesson. Let inspection miss an existing commit with conditional probability m and never falsely report a commit. Under the remaining assumptions, inspection utility is 0.9 − pm. To beat retry and stop strictly requires both p(1 − m) > 0.1 and p(1 + m) < 0.9. At m ≥ 0.8 no p satisfies both. At p = 0.5 and m = 0.9 inspection scores 0.45 against 0.50 for either alternative. These are invented parameters. Delayed visibility alone can reverse the decision. Measure that behavior and include a stable idempotency key baseline before investing in policy learning.

## A bounded decision test

These are proposed stopping rules, with no customers or commitments implied.

1. Allow two three-hour sessions for the first option. Before running anything new, freeze a test matrix covering lost replies before and after commit, stale reads, overlapping retries, a repeat with the same intent and two genuinely distinct intents. Include correct controls. Use original fixtures and published semantics. Compare a reusable check against a competent hand-written stateful fake with the same setup time and evidence. Record missed violations, false alarms and total authoring and integration minutes.
2. Stop if ordinary tests match coverage at comparable effort on a second independently specified workflow, if correct retries trigger alarms or if a fresh custom state model is needed each time. Treat success on two fixtures as feasibility only. Track whether maintaining the second adapter and investigating false alarms were enjoyable. Distributed systems skill says little about willingness to spend evenings on framework churn, sales and support.
3. Only if later authorized, seek evidence from unrelated teams. Ask for recent examples, current workarounds, frequency, staff time, who could approve spending and whether they would run a local check twice. A suggested hurdle is two independent teams demonstrating repeat need and reuse, plus one budget owner agreeing to a priced pilot. If interested teams only want custom integration, classify it as consulting. Without an authorized route to buyers, leave the business decision closed.
