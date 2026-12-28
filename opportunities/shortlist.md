# Three experiments with a possible buyer

**Current order, 27 December 2026.** [The updated decision](../reports/decision-memo.md) ranks discovery work on H2's missing requirements ahead of H3's repair selection and H5's training-source choice. See [matched comparisons](../experiments/specifications/next-comparisons.md) and [commercial alternatives](../market/three-direction-screen.md). H9 remains at the [D4 screen](../experiments/specifications/provisioning-screen.md). The original numbered proposals below retain the initial ratings, designs and hypothetical prices. The [queue](../TODO.md) owns the active order.

Each effort estimate assumes a part-time solo founder spending about eight hours per week. Scope is a single task family. None constitutes permission to spend, recruit or contact a company. See [pricing](../market/pricing-research.md), [buyer evidence](../market/customer-evidence.md), [study designs](../experiments/studies.md) and [pilot terms](../discovery/field-guide.md).

## 1 · H9 — Predict which simulation errors change the deployment decision

**Pitch.** Before choosing between two agent versions, find a minimal case where they reverse order under an independently observed tool behavior.

**Initial customer and problem.** A small agent implementation company has a staging API, a local fake and a release decision involving a write. The simulated test likes retries. Staging accepts the first write but loses the acknowledgement. A second write produces a duplicate. The team has to decide whether a new agent, prompt or simulator should ship. API type checks are silent about an unrecorded commit. The first deliverable is a short report showing the smallest disagreement, consequences for the two versions and an uncertainty interval, or explicitly saying no consequential difference was found.

**Timing and differentiation.** Automatically created environments and tasks make it practical to compare candidate worlds. [Agent-Diff](https://arxiv.org/html/2602.11224v1), [Rystic](https://www.ycombinator.com/companies/rystic) and [Hue](https://www.ycombinator.com/companies/hue) already tackle pieces of this. The technical bet is to allocate limited reference trials to uncertain transitions that change the ordering, then check regret on hidden starts. A developer writing two direct integration tests is the strongest competitor.

**What to build first.** Two local reservation implementations, four fixed policies, a state comparator, a query budget and an outcome table. Start with 12–20 hours for one family. The full independent multi-family study needs a separate author and more time. Initial spend ₹0, optional inference cap ₹200. See [architecture](../research/architecture.md). The AI contribution is suggesting plausible latent rules and selecting informative cases. Exact enumeration and fixed pair coverage must compete with any learned acquisition method.

**Commercial test.** Reach implementers through public workflow tooling and simulation maintainers. Test the $750 comparative review before recurring release checks. The only plausible durable asset is a permissioned history of which differences predicted errors across policy changes and services. Customer data cannot be presumed reusable. In five years the product could select reliable evaluation and training environments, conditional on showing predictive transfer on independent tasks. YC relevance lies in preserving the value of customer-owned evidence when underlying models change.

**Strongest reason to abandon.** A staging tenant capable of adjudicating a disagreement might already be fast enough to run every candidate. Conversely, a team without reference access cannot validate our conclusions. The addressable customer sits in between. Give up the general product if this middle group proves rare, integration labor dominates, direct validation wins at the same cost or paired outcomes cannot be licensed. Next run study 1 with a stable idempotency-key control and stale reads. The reviewer’s N11 write test is an ingredient, not a second product.

## 2 · H2 — Independent acceptance tests for generated rewards

**Pitch.** Show a task supplier exactly which legal solutions its checker rejects and which incomplete outcomes still earn credit.

**Initial customer and problem.** A small team shipping tool-use task batches needs accepted examples before a delivery date. A generated task, canonical answer and checker agree because they share assumptions. An unanticipated but correct solution is rejected, or an incomplete change passes. Human review time and disputed deliveries matter more than average classifier accuracy.

**Timing and competition.** [Prime Intellect](https://www.primeintellect.ai/blog/general-agent) describes generating the task and its checker. [HUD](https://docs.hud.ai/platform/introduction), [Tokenless](https://www.ycombinator.com/companies/tokenless) and [TokenWatt](https://www.tokenwatt.io/rl-environment-audit.html) directly threaten any broad audit offering. Test a narrower distinction, locating the omitted business constraint using legal alternate traces and a separate source of truth. The [blind pilot](../experiments/pilot/findings.md) cuts against mere generation.

**First product.** Restrict proposed checks to typed predicates over before/after state and ordered events. A separate author defines examples and unknowns. A trusted interpreter runs checks and returns the minimal disagreement and reviewer decision. Estimate 8–16 hours for one template excluding external review. CPU ₹0, optional inference cap ₹300. A coding agent may be sufficient. The measurement is review time per correctly accepted requirement at equal quality.

**Commercial test.** Start with public benchmark maintainers and independent task suppliers. Ask $500 for one 20-task review and look for a second batch. If repeated, license a local test pack with maintained rule versions. Over five years independently adjudicated cases could support a cross-format acceptance standard. That requires rights, consistent adjudication and trust. YC might value improved training data economics. If checkers are shipped once, the work is an audit service. Stop if existing tools match the result or most cases depend on unobservable intent. Next run study 2.

## 3 · H3 — Find which intervention prevents a repeated failure

**Pitch.** Give the engineer a tested intervention on a failing agent workflow and evidence of whether the same fix prevents a new failure.

**Initial customer and problem.** An AI engineering lead has an existing checkpointing framework and repeated failures after handoffs. A trace can show a bad final action without identifying which earlier choice could have changed it. An uncontrolled rerun can appear to fix a stochastic failure.

**Timing and competition.** Framework checkpoints, [LangSmith Engine](https://docs.langchain.com/langsmith/engine), [Causal Agent Replay](https://arxiv.org/abs/2606.08275) and ordinary trace inspection set a high baseline. Current tooling makes a controlled comparison feasible. The technical question is whether a small number of paired branches identifies a feasible fix more often than a cheap rule with the same repair candidates.

**First product.** A local snapshot loader, restore check, bounded alternative list, descendant reruns and a report with supported claims and unresolved cases. Approximate 16–24 hours for one scripted runtime. CPU ₹0, optional inference cap ₹400. No production tool writes. A system that cannot verify restoration should abstain.

**Commercial test.** Find checkpoint users via framework communities. Price a five-case retrospective at $500. Repeat only with material net time savings. A future library of restore adapters, known interventions and held-out outcomes could support release engineering across frameworks. YC relevance is a measurable improvement step for model-owning customers. The [simpler rule](../reports/independent-review.md) already matches the local replay result. Abandon general attribution if that finding holds with partially observable data, or if users cannot supply snapshots. Next run study 3 only after the first two gates or direct customer pull.
