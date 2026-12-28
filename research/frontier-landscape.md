# Where the frontier matters for a founder

26 December 2026. These are research judgments. Sources document mechanisms and selected findings. They do not establish a product gap.

**27 December update.** See [missing reward obligations](reward-gaps.md), [repair selection](repair-evidence.md) and [transfer across training domains](curriculum-evidence.md). The [updated research questions](../reports/decision-memo.md) narrow the five initial questions below. Rechecked [YC Requests for Startups](https://www.ycombinator.com/rfs) on 27 December. Winter 2027 remains the displayed latest batch. An invitation to work on model ownership does not establish a budget for third-party acceptance reviews.

## What is established, and what is still difficult?

| Maturity | Mechanism | Consequence |
|---|---|---|
| Routine when specified | Run a resettable toy database, check an explicit invariant, compile tests, enumerate a small policy class. [Local evidence](../experiments/pilot/findings.md) | A generator that produces a plausible checker is easy to demonstrate. |
| Partly solved | [Prime Intellect](https://www.primeintellect.ai/blog/general-agent) generates databases, actions, tasks, solutions and checks. [MetaEnv](https://arxiv.org/html/2612.17495v1) reports training gains across four benchmarks. | Generating useful practice can work despite imperfect replication. Compete on the decision the customer needs to make. |
| Partly solved | [Agent-Diff](https://arxiv.org/html/2602.11224v1) grades state changes and tests exercised requests, explicitly excluding some hidden effects such as notifications from scope. | Valid for the stated task. A real deployment may care about extra effects a benchmark excludes. |
| Open research | Predict whether a policy change that appears better in simulation wins on unseen reference transitions, actors and hidden state. [Human comparison](https://arxiv.org/abs/2603.11245) | Distinguish per-step realism, training utility and policy ranking. They need different tests. |
| Commercially plausible gap | Provide evidence that a specific proposed deployment is favored only because of a simulator or verifier assumption. | No buyer or repeated demand established. Cheap direct staging is the decisive substitute. |
| Technically useful, weak standalone case | Generic failure narrative, schema stub, prompt optimizer, replay viewer or universal memory store. | Platforms and open-source components cover large pieces. A meaningful outcome and adoption channel are missing. |
| Next 3–5 years, conjecture | Shared resources among agents, changing task distributions and harder-to-compare benchmark revisions. | Test N8 and N9 only after seeing real coordination or versioning costs. Better agents may shrink the failure tail. |

### Five questions worth sustained research

1. Which limited reference queries best predict that the simulator ranks two policies in the wrong order? Compare direct reference trials with equal total calls.
2. When a generated environment and its generated grader agree, which independent change to requirements, states or event histories detects a shared mistake at lowest reviewer cost?
3. Can we distinguish root-cause localization from the benefit of an extra attempt or more powerful repair, holding the candidate set, compute and observations fixed?
4. Does training on diverse **incorrect** environments sometimes improve downstream performance more than high-fidelity replicas at equal cost? Randomize diversity and fidelity separately. This could invalidate the need for precision in training while preserving it for release tests.
5. How much drift or partial observability can a release decision tolerate before a responsible system should defer? Calibrate confidence on later policies, unseen users and a second backend. Include actual costs of deferral.

## Where YC fits

The [live Requests for Startups](https://www.ycombinator.com/rfs) showed Winter 2027. Its model-ownership theme supports portable workflows, evaluation and customer control. Its specialist-model thesis asks for legitimate data access and measurable compute and quality advantages. Disconnected deployments add support obligations. Writing quality depends on taste, illustrating the boundary of deterministic rewards. Expert augmentation is a better near-term test of utility than training ambition. Municipal work, government benefits, physical financing, space, manufacturing and data-center supply require access outside the initial plan.

The [historical index](https://github.com/hoodaSaurabh/yc-requests-for-startups) records the progression from smaller models and open software in 2024 to agent developer tools, voice and multi-agent infrastructure in 2025, then training tools, services and API upkeep in 2026. Historical titles are secondary evidence. The [directory](https://www.ycombinator.com/companies) was inspected via its [readable RL listings](https://www.ycombinator.com/companies/industry/reinforcement-learning) and company profiles. Existing entrants make unoccupied-market claims untenable.

## Reconciliation of apparently contradictory studies

An environment can teach planning patterns even if some real API details are wrong. A release test must preserve the behavior relevant to the choice at hand. A checker can be exact for intentionally restricted postconditions and blind to a real user's expectations. A counterfactual can identify an action that would have rescued one episode without identifying the persistent defect. These distinctions explain why favorable learning papers, poor real-user agreement and the [negative replay control](../experiments/results.md) coexist.

The strongest candidate for a founder advantage is choosing observables, perturbations and baselines that can invalidate an impressive demo. The public work and local exercises do not establish an exclusive technical advantage. Repeated independent implementation and contact with people responsible for release mistakes would test whether this founder has one.
