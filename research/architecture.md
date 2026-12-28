# Minimal architecture for the transfer study

## Boundary

Reuse an existing evaluator or agent through a file interface. Distinguish observed events, hidden domain state and evaluator-only information. The researcher can access a synthetic reference. The generator cannot read held-out state or receive test labels. Keep policy selection and judgment physically separate for a blind study.

1. **Inputs.** JSON Lines for scenario manifest, operation contract, observations, candidate policies, clock and seed. Record origin, use permissions, revision, environment build and split at task-family level.
2. **Reference.** CPython, SQLite transactions and an event ledger with independent operation, intent and receipt IDs. Reset from a pristine copy. Separate a committed write from its reply, visibility time and notification. Bound duplicate suppression by the declared idempotency scope.
3. **Simulator.** Independently authored pure transitions with an explicit clock and pending queue. Optional proposals in a fixed declarative language. Validate schemas, action bounds and types before execution. No generated Python execution in a product.
4. **Runner.** A policy receives only the public observation and returns a typed action. Maintain a time budget and a bounded step count. Give each run its own local store. Supply one random stream per exogenous event so a branch that consumes an extra draw cannot shift unrelated outcomes. Store release version and model parameters.
5. **Comparison.** Use common eligible starting states with independent reserved groups. Reconcile durable objects by intent and compare approval order and downstream effects. If reference evidence is missing, defer. Estimate utility and pairwise ranking differences under a fixed call budget. Isolate the single intervention that changes a decision and rerun the entire branch.
6. **Output.** A plain report with matched cases, unresolved outcomes, false alarms, cost, seeds, confidence interval and the minimal disagreement. No production writes. The customer retains artifacts.

## Add a dependency only for a measured bottleneck

An optional [FreeLLMAPI loopback adapter](../inference/README.md) uses the standard library and remains disabled by default. It is reserved for prospective authorized public/synthetic inference, not a replacement for the fixed offline environment or policy implementations. Strict routing and attempt records are required for controlled comparisons.

| Choice | Trigger |
|---|---|
| Python standard library, SQLite and JSON | Sufficient for serial studies and existing controls. Independent implementations are more valuable than a common framework. |
| TypeScript and Node | Add only to drive an existing TypeScript tool under test. Use JSON input/output so Python and Node never need identical orchestrators. |
| Gymnasium or Prime Verifiers | Add an adapter if an external training pipeline requires reset/step or task/reward conventions. Do not reimplement the pipeline. |
| PyTorch, Transformers | Needed only for a local neural baseline. Start with deterministic rules. Use PEFT and TRL only after a held-out learning gap survives retrieval, prompted revisions and SFT. |
| vLLM or SGLang | Only if local profiling shows batched rollouts dominate. Neither is assumed to run on this Windows machine. |
| Mastra, LangGraph, OpenAI Agents SDK | Consume exported histories or a documented checkpoint only when a partner already uses that runtime. No runtime needed for the first comparison. |
| Docker | Optional pinned local dependency packaging for a second service. An ordinary container is not sufficient trust for arbitrary unreviewed code. |
| OpenTelemetry | Optional mapping from spans when a team can also provide durable outcomes. Spans alone do not reconstruct external state. |
| FastAPI, Postgres, Redis | Respectively only for a remote runner, concurrent durable writes or measured queue pressure. None needed in the offline experiment. |

A credible commercialization path is a customer-run CLI, then a maintained versioned adapter and repeat report, then optional team-managed historical comparison. Avoid hosted data aggregation, broad permissions, billing, dashboards and distributed training until recurring demand justifies each. Benchmark licensing and customer reuse rights are separate checks before any commercial redistribution.
