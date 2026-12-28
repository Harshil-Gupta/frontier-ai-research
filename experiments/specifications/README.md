# Specification index

**28 December 2026 · C2.** The [eligibility screen](c2-evidence-screen.md) closed with [20 descriptive comparisons](../../research/curriculum-evidence.md). No study protocol or scoring authorized. Preserve [C1](../source-choice/protocol.md) and [comparison C](next-comparisons.md) requirements for any future panel.

**27 December 2026 · Start with [the next decision tests](next-comparisons.md).** Section A addresses post-review acceptance of training tasks. B asks whether another attempt is cheaper than diagnosing a fix. C compares training sources against keeping the checkpoint. New evidence is required before a full study. The bounded analyses use [R1](../reward-transfer/protocol.md), [Q1](../clarification/protocol.md), [the identifiability question](../clarification/limits.md), [the menu comparison](../clarification/menu-study.md), [B1](../repair-order/protocol.md) and [the cross-domain screen](../../research/source-check.md). Consult [the experiment register](../README.md) for measured outputs and read-only commands.

For the completed exploratory archive series see [ranking A1](../web-audit/protocol.md), [review A2](../web-audit/review-protocol.md), [ordering A3](../web-audit/tradeoff-protocol.md) and [split A4](../web-audit/mixture-protocol.md). Use the [independent evidence screen](archive-screen.md) before considering another dataset.

The [D4 provisioning screen](provisioning-screen.md) records a conditional development proposal and the evidence required to reopen implementation. No change to the full-study protocol.

Read [experiment instructions](../AGENTS.md) first. This directory contains design contracts. The [experiment register](../README.md) identifies what has actually run. All three full studies are prospective.

| Task | Authority | Supplement |
|---|---|---|
| All future runs | [Shared procedure in studies.md](../studies.md) for seeds, split discipline, model settings and inference | [Run records](run-record.md) for artifacts, exclusions, checks and handoff |
| Study 1 · H9 × H1 | [Study 1 in studies.md](../studies.md) for hypothesis, budgets, metrics and thresholds | [Coordinator and evaluation spec](transfer-study.md) and [public booking description](booking.md) with [OpenAPI schema](booking.openapi.json) |
| Study 2 · H2 | [Study 2 in studies.md](../studies.md) for comparison and stopping rule | [Reward evaluation spec](reward-study.md) |
| Study 3 · H3 | [Study 3 in studies.md](../studies.md) for interventions and decision criteria | [Attribution spec](attribution-study.md) |
| Tool choices | [Minimal architecture](../../research/architecture.md) | [Costs and resource scenarios](../../market/pricing-research.md) |

For optional model-backed methods, use the [inference adapter](../../inference/README.md) and the run-record extension below. This adds no new study or authorization to transmit held-out inputs.

## Which files can an author see?

The coordinator reads all design docs. For an independent author, send a self-contained public brief and only the files permitted by that study. Do not give a blind contributor the project history, other authors’ work or sealed outcomes. A local directory is an organizational boundary only. When isolation cannot be maintained, explicitly downgrade the finding to exploratory.

The public interface is a synthetic example for internal study. It has not been published. If a spec and the controlling protocol conflict, document the conflict and resolve it before running the affected comparison. Preserve earlier revisions once results exist.
