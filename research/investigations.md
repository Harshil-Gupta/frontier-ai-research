# Investigation journal

31 December 2026 · Retrospective. These are reflections written after the studies, grouped by topic. [Earlier ten reflections](retrospective.md) · [How future entries are reviewed](journal-plan.md)

## Grading and simulations

### Can I recover a rule from good predictions?

I started by checking individual decisions. In my toy rules, random probes often got new decisions right while missing the whole rule. I now test whether I can reconstruct the policy as well as predict the next answer.

[Record](../experiments/results.md)

### Can the grader spot collateral damage?

I checked whether the requested booking existed. My synthetic grader could pass that check even after a bystander’s booking disappeared. I’d add a separate check for records the agent had no reason to touch.

[Record](../experiments/results.md)

### Do I need replay to find the fault?

I expected replay to earn its extra work. In the injected single-defect case, acting on the first visible error matched paired single-stage replay on repairs. I’d revisit replay where the failure signal is less revealing.

[Record](../experiments/results.md)

### Was the simulator or the reward wrong?

I tried changing each separately in my booking experiment. The learner chose inspection only when prior writes were possible and duplicates cost it success. I’d test the reward and simulator together before blaming the policy.

[Record](../experiments/transfer-results.md)

### Did the blind grader pilot prove generality?

I compared a generated grader with a separately coded reference. They agreed across the short synthetic histories I checked. Those histories all came from the same tightly specified task. I’d want a separately authored workflow next.

[Record](../experiments/pilot/findings.md)

### Can an empty booking list settle a timeout?

I compared a simulated booking service with SQLite. The same timeout and empty listing hid different durable outcomes. I’d preserve the underlying write history whenever I test a retry.

[Record](../experiments/study1/runs/2026-12-26-s1-d1/results.md)

### Would waiting solve the problem?

A delayed lookup looked strong on the original synthetic settings. I then made a committed booking stay invisible beyond that check. The policy retried. I’d test the visibility delay against the decision deadline.

[Record](../experiments/study1/runs/2026-12-26-s1-d2/results.md)

### What would a workbook test miss?

I used a hypothetical export that replaces formulas with today’s values. It looks right until an input changes. If reuse matters, I’d change an input and check the recalculation before accepting the export.

[Record](../research/reward-gaps.md)

## Clarification and repair

### Does asking where graders agree help?

I tried choosing a clarification where the proposed graders agreed most. On my fictional goals that did worse on average than asking where they split. I’d start with the disagreement.

[Record](../experiments/clarification/runs/2026-12-27-q1/results.md)

### Which kind of mistake did I trade away?

I compared minimizing expected errors with splitting proposals evenly under the main synthetic prior. I prevented some mistaken rejections but introduced mistaken approvals. I’d set the relative cost of each error before choosing a question.

[Record](../experiments/clarification/runs/2026-12-27-q1/results.md)

### Would more questions to choose from help?

I widened the menu while keeping the answer budget fixed. The improvement depended on how I weighted candidate rules and errors. I’d compare menus at the same review cost.

[Record](../experiments/clarification/menu-results.md)

### Can truthful answers still leave a blind spot?

I constructed owners who agree on every allowed question yet disagree when nonadjacent changes occur together. I’d check which distinctions the menu can express before optimizing question order.

[Record](../experiments/clarification/limits-results.md)

### Should I add tests or clean training tasks?

I revisited published coding outcomes expecting extra tests to help consistently. In the study I reanalyzed, adding tests to cleaned tasks gave mixed results. I’d check task mix and test coverage before transferring that conclusion.

[Record](../experiments/reward-transfer/runs/2026-12-27-r1/results.md)

### Does a repair ranker earn its keep?

I compared ranked repairs with trying proposals in their original order on archived retrieval failures. Allowing another attempt nearly erased the lead. I’d report the attempt budget alongside any ranking gain.

[Record](../experiments/repair-order/runs/2026-12-27-b1/results.md)

## Reviewing web agents

### Would a human choose the same web agent?

I compared human and functional judgments on archived web runs. Some leaders changed, but those changes failed my robustness checks. I wouldn’t recommend switching agents on that evidence.

[Record](../experiments/web-audit/runs/2026-12-27-web-a1/results.md)

### Should reviewers start with disagreements?

I estimated how many disagreements a review queue would uncover against the first archived human ratings. Prioritizing judge conflicts helped find missed successes while leaving questionable passes. I’d reserve some reviews for cases where the judges agree.

[Record](../experiments/web-audit/runs/2026-12-27-web-a2/results.md)

### Can a single queue serve both goals?

Using archived human ratings to estimate discoveries, I compared fixed review orders with separate simple queues for disputed passes and missed successes. None of the orders I tested met both targets at the study budget. I’d ask which error costs more.

[Record](../experiments/web-audit/runs/2026-12-27-web-a3/results.md)

### Would mixing review queues fix the tradeoff?

I chose a blend after seeing the earlier results. The expected gains against archived human ratings were small and depended on which web benchmarks I included. I stopped tuning that blend on the same archive.

[Record](../experiments/web-audit/runs/2026-12-27-web-a4/results.md)

## Choosing training environments

### Can another checkpoint pick a training source?

I checked whether a proxy could beat random selection in the published comparison. Even a better choice among training options could lose to leaving the model alone. I added the unchanged model as a baseline after seeing those losses.

[Record](../research/source-check.md) · [Comparison](../research/curriculum-evidence.md)

### Does a source recommendation travel across model sizes?

I checked how BabyAI training transferred to WebShop in the Xi table. The direction reversed across model sizes. I’d test a recommendation on another starting model before reusing it.

[Record](../research/curriculum-evidence.md)

### Was the curriculum hypothesis actually tested?

I looked for a fresh comparison across starting models with matched conditions and the full training menu. Neither my original screen nor the supplementary checks supplied one. I’d already seen the Xi results, so I kept that example exploratory.

[Record](../research/curriculum-evidence.md)

### Could released code fill the gap?

I checked repository snapshots for the missing comparisons. Finding code that could run a study didn’t tell me which build produced a paper’s results. I’d want the recorded outcomes linked to the exact run.

[Record](../research/c2-release-audit.md)

### Does faster learning per step save time?

I revisited my RISED notes. They record longer steps for the combined method than for round-robin variance on the smaller model. I couldn’t recheck the original timing table here. I’d compare elapsed time to the same target score.

[Record](../research/curriculum-evidence.md)

## Benchmark measurement

### What does an error bar let me predict?

I constructed synthetic tasks with consistent retries but different outcomes across tasks. Assuming a fixed set of tasks gave a different standard error from treating the tasks as a sample. I now name the sampling assumption.

[Record](../research/terminal-bench-checks.md)

### Can a clean sample stand in for the whole archive?

I widened my Terminal-Bench check from a sample to the stored folders. I found uneven attempt counts in the wider archive. File counts alone couldn’t tell me which trials the leaderboard scored.

[Record](../research/terminal-bench-checks.md)

### Could the environment explain a slowdown?

I wanted to isolate the effect of a resource policy. The reported workloads differed, and I couldn’t run the container check locally. I’d need the same workload under both policies before assigning a cause.

[Record](../research/terminal-bench-checks.md)

### Can I reconstruct a score from saved IDs?

I mocked a change between reads in a synthetic Terminal-Bench test. Different attempt identities could leave the score unchanged. I’d bind the score and IDs to the same snapshot. I haven’t established a live incident.

[Record](../research/terminal-bench-checks.md)

### Does an aggregate price cover every trial?

I checked selected contributor disclosures against their summaries. The lists identified trials without pricing each one. I now separate a reported total, an estimate and a verified bill.

[Record](../research/terminal-bench-checks.md)

### Why did the price reproduce when tokens differed?

My audit notes record that the token estimates reproduced from the stated rates. The Qwen contributor included gateway calls absent from saved summaries. I’d reconcile the counters before treating a discrepancy as a pricing error.

[Record](../research/terminal-bench-checks.md)

### Are matching counts enough for a regrade?

I built synthetic exports with the same counts but changed attempt identities. The count check missed invalid comparisons that exact matching caught. These examples test software behavior. They don’t measure how often it happens.

[Record](../research/trial-audit.md)

### Could I verify another independent regrade?

I searched for a grader change applied to the same saved attempts across comparable submissions. I couldn’t establish an eligible pair in the records checked. I kept the original example separate from any future replication.

[Record](../research/regrade-screen.md)

### Could the estimate change a budget decision?

I asked whether a spending limit might change my decision. I’d compare the raw subtotal, a simple estimate and the contributor’s revision at the same limit. I’m leaving the separate budget test pending independent verification.

### Does a communication target guarantee a check?

I followed the retail reference actions into the scoring configuration. A communication target can be present while the reviewed scoring path leaves it inactive. I’d inspect the actual conversation before judging customer approval.

[Record](../research/retail-coverage.md)

## Evidence for decisions

### Who paid for the second review?

I found a public account of tasks going back to authors after checks. I couldn’t establish repeated paid deliveries with comparable rework costs. I’d ask for the decision, time and payer together.

[Record](../market/customer-evidence.md)

### Is an audit offer proof of demand?

I separated a public offer to audit data from evidence that someone paid to fix a recurring defect. I’d want completed transactions and the resulting changes before treating that offer as demand.

[Record](../market/customer-evidence.md)

### Is a generic evaluation tool distinctive?

I mapped alternatives for building environments and checking rewards. I couldn’t settle supplier continuity or contracting terms from that review. I’d verify availability before treating a listed tool as a substitute.

[Record](../market/competitor-analysis.md)

### Could I predict the cost from a rate card?

I used posted compute rates to sketch a budget. The estimate depended on assumptions about utilization and overhead. I’d measure elapsed time and idle resources before quoting a run cost.

[Record](../market/pricing-research.md)

### Which problem deserves a customer interview?

I compared task quality, repair and training selection. My notes put inspection of purchased tasks first for discovery. I still needed evidence that a buyer would pay for our particular check.

[Record](../market/three-direction-screen.md)

### How much should I trust a ranked shortlist?

I changed the weights behind my opportunity scores. That exercise exposed how much the ranking depends on priorities I chose. I’d use the scorecard to choose what to investigate, never as evidence of a sale.

[Record](../opportunities/sensitivity-analysis.md)

### What would justify a prototype?

I revisited the independent business review. Its suggested engineering trial used a fake stateful tool to test duplicate or lost writes after resuming. I kept that proposal separate from evidence of demand.

[Record](../reports/independent-review.md)

### Did the assessment gate cause the improvement?

I revisited the AEGIS-D comparison. The full system changed several things together. I can’t credit the gate alone from that comparison. I’d examine the component tests and check recall alongside false positives.

[Record](../review/aegis.md)

## What still needs a test

### Would another archive count as independent evidence?

I wrote an admission rule after seeing the web and banking examples. Reusing them can check my arithmetic. For a fresh test I’d freeze the decision and selection rule before reading new labels.

[Record](../experiments/specifications/archive-screen.md)

### Should I simulate zonal failover?

I drafted a test for a lost launch acknowledgement. I held it back because I first need to rule out simpler provisioning options. I haven’t run this experiment.

[Record](../experiments/specifications/provisioning-screen.md)

### Can a missing row count identify the affected trials?

I asked whether published file and price-row counts could identify individual omissions. Aggregate counts alone don’t give me that mapping. I’d need trial IDs to establish whether particular records were left out.

[Record](https://www.graphatlas.tech/notes/nobody-prices-agents/)

### Could I repeat the cost correction?

I want a separate cost correction that meets the same criteria. I’m keeping the history check open until the screening record can be verified independently.

### Does run coverage settle trial coverage?

I’m keeping this question open. I’d need the exact archive version, the included runs and the mapping from price rows to trials to tell which omissions explain the gap.

### What should readers be able to verify?

My editorial goal is to show a decision readers can reproduce and an assumption they can change. I’m leaving the job-market comparison out of the findings until its source record is publicly verifiable.
