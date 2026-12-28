# Designing evidence for a reward · 26 December 2026

## Split the claim into observable parts

Let s₀ be initial state, h the time-ordered history of actions, approvals and events, and s₁ the reconciled state after a defined waiting window. The agent sees a subset. A checker can inspect a privileged record only when authorized. Start with three decisions, accept, reject or defer. A broken evaluation harness is a fourth state, infrastructure error. Never silently convert that error to model failure.

| Claim | Test that would support it | Where to withhold judgment |
|---|---|---|
| Correct persistent effect | Compare primary keys, row multiplicity, units, scope and unrelated records in a transaction snapshot. Check delta against s₀. | A desired row already existed, the wrong tenant was queried or replication is delayed. |
| Valid state transition | Exercise a reference reducer and integration tests. Assert invariants after each transition as well as the final constraint. | The only evidence is the agent’s own account of what happened. |
| Permission or approval | Bind an explicit prior approval to resource, operation, principal, expiry and version. Require it before writes. | Missing audit history, changed user intent or authority inferred from phrasing. |
| External tool completion | Record a durable receipt and independent read-back after the settlement window. A timeout may indicate an unknown outcome. | No supported read-back, ambiguous identity or untestable downstream handoff. |
| Multiple legal solutions | Validate constraints and side effects. Supply alternative valid action orders and harmless no-ops. | An exact trace is appropriate only when the process itself is prescribed. |
| Partial progress | Keep a separate vector of milestones, evidence quality, cost and time. Bound shaping, remove repeated credit and check for loops. | Never let enough cheap milestones compensate for a forbidden effect. |
| Long horizon | Check allowed prefixes, durable checkpoints, delayed events and postconditions after recovery. | A later repair can hide an irreversible earlier breach. |
| Human quality | Independent bilingual or domain reviewers rate ambiguity, empathy and clarity, separated from objective task completion. | Unresolved disagreement goes to adjudication. A fluent transcript cannot establish a write. |

One reasonable objective is lexicographic. First require all hard constraints, then compare task success, then minimize cost conditional on success. Publish each component. Scalar penalties can be traded away by optimization. A partially observed condition should prompt an additional observation or human review. Track abstention by task type to prevent a system from looking reliable by discarding hard cases.

## When the verifier is the suspect

[VerifierBench](https://arxiv.org/html/2610.28679v2) includes alternative valid answers and hidden negatives across six benchmarks. Restrictive generated checks are a major failure in that study. [Envil](https://cdn.patronus.ai/site/papers/Envil.pdf) reports substantial precision limitations for automated audit on its task set. Its [dataset](https://huggingface.co/datasets/PatronusAI/envil) illustrates infrastructure failure confused with task failure. These results concern different tasks and metrics. Neither measures an applied agent team’s defect rate.

1. Give the independent reviewer the task and allowed observable states before revealing the generated checker. Record ambiguities and alternative completions. Separate authors and data sources where possible. Different model names alone do not create independent labels.
2. Verify initial state fails where a change is required and the reference path passes. Include valid alternative paths, partial completions, duplicated effects, time shifts, stale reads and unrelated mutations. If the task is already satisfied, legitimate inaction may be optimal.
3. Test the simulator × checker factorial. Re-run candidate policies in a separately instantiated reference, scoring both worlds with the same independent rubric. A factual trace cannot supply responses for an action never taken.
4. Report false acceptance per truly invalid case, false rejection per valid case, unresolved cases, cost per confirmed disagreement and decisions reversed. Audit samples of both agreements and disagreements. For probabilistic graders calibrate with independent human labels on held-out families, reliability plots, Brier score, category-specific thresholds and agreement between reviewers. Retest after policy optimization.
5. Use a language judge for large-scale triage, rubric decomposition or semantic comparisons with independent evidence. Mask model identity, randomize order, force an independent solution where possible and maintain human checks on a fixed random stream. [A self-judging study](https://arxiv.org/abs/2607.05904) finds increased judge acceptance without corresponding accuracy in one math setting. Cross-model agreement is weak evidence if the same mistaken assumption is shared. [Anthropic’s guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) covers complementary code, model and human graders.

## Causal attribution

Define the question before replay. For a reachable state s, compare the probability of the independently defined outcome after intervening on decision t versus a factual rerun, conditional on the same observed prefix. Draw exogenous events once per paired trial, preserve unaffected branches, regenerate every changed descendant and report paired intervals. Repeat with independent randomness. An intervention unlike any feasible alternative estimates rescue by an oracle. It does not establish that another policy could have selected it.

Measure snapshot restoration on an unchanged branch first, including clock, external responses, hidden caches, retrieval corpus, queues, model versions and user state. [C3](https://arxiv.org/abs/2603.06859) explains when shared context can be the state. [A reporting-standard proposal](https://arxiv.org/abs/2611.05650) highlights the case where this is unmeasured. If restoring the prefix already changes behavior, stop at a sensitivity analysis. Incomplete logs can leave two incompatible causal stories observationally equivalent.

Compare last action, earliest invalid transition, trace judge, frozen random position with identical repair generation, and branch selection. Track intervention success, exact planted defect set, false attribution on healthy episodes, transfer to new failures and marginal gain per extra call. Test pairs because two individually insufficient changes can interact. [Causal Agent Replay](https://arxiv.org/abs/2606.08275) reports synthetic recovery. [Credit Without Ground Truth](https://arxiv.org/abs/2608.19760) leaves improvement over a matched random selector unresolved in a small comparison. Both can be true. Neither establishes a universal root-cause oracle.
