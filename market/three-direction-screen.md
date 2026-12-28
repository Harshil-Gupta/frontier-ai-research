# Who would pay for better task checks, agent repairs or training environments?

27 December 2026 IST · Commercial review under the [two-session brief](../COORDINATION.md) · Started at 21:26 IST in an unclaimed file.

## Which decision merits further investigation?

**Start with A, on the lab side of a data purchase. Hold off on building any of the three products.** A supplier reports a signed procurement and inspection contract after showing defects that survived an earlier review. B has the strongest evidence of staff time. C has evidence of spending on the tasks themselves. I found no disclosed payment for any of the three as a standalone service.

| Direction | Likely decision maker | Strongest evidence | Reason to hold |
|---|---|---|---|
| A · Find missing reward requirements | Lab procurement lead accepting a batch, or supplier quality lead facing replacements | Delphik reports a contract covering both sourcing and inspection. | A separate audit budget and supplier losses from missing checks remain unverified. |
| B · Select a repair that works on fresh cases | Engineering lead deciding which fix to merge | Box invested engineering time. Retool reports resolving a live issue with an existing tool. | Current tools propose repairs. Buyers control the unseen cases needed to prove prevention. |
| C · Select training environments for transfer | Post-training lead choosing where to spend the next training budget | Reflection bought tasks and built its own generation pipeline. | The lab can run a small comparison. No separate purchase of a transfer prediction was documented. |

**How to read this.** Sources and listed prices checked 27 December 2026. Dates next to sources identify publication or update dates. All other links use the review date. Prices retain the seller’s $ units without conversion. They are offers. Free software still requires staff, infrastructure and sometimes inference. Buyer roles are inferred from the [existing evidence](customer-evidence.md) and the accounts below.

## A · Who bears the cost when a verifier misses a requirement?

**Contract reported by the seller.** In a [27 Nov 2026 announcement in Korean](https://kr.linkedin.com/posts/jongwon-park-247692147_%EC%B2%AB-%EA%B3%A0%EA%B0%9D-%EC%86%8C%EC%8B%9D%EC%9D%84-%EC%A0%84%ED%95%A9%EB%8B%88%EB%8B%A4-%EB%B2%95%EC%9D%B8%EC%9D%84-%EC%84%B8%EC%9A%B4-%EC%A7%80-%ED%95%9C-%EB%8B%AC-%EB%A7%8C%EC%97%90-%EA%B5%AD%EA%B0%80%EB%8C%80%ED%91%9C-ai-%EB%8C%80%EA%B8%B0%EC%97%85%EA%B3%BC-activity-7532022097011851265-KxMM), Delphik’s founder says a supplier had cleared samples internally. Delphik found material problems, demonstrated them to a lab and won a contract for sourcing and inspection. [Delphik’s site](https://posttrain.dev) describes a Korean lab engagement and pricing by finding. Count this as **one account**. The buyer is unnamed. The contract terms, payment, renewal and specific defect types are unknown. The post does not establish that these defects involved missing requirements.

**Who pays.** [Delphik’s vendor terms](https://posttrain.dev/acceptance-test) describe sample review, a per-task resale license and a second check on delivery. The supplier fixes or replaces severe defects within an agreed window. The reseller pays the supplier, which pays no inspection fee in this channel. The [inspection manual in Korean](https://posttrain.dev/acceptance-test/manual) checks whether tests enforce instructions and calls for three runs each of the reference solution and an empty submission.

**Does a supplier lose accepted tasks?** The reported defects survived supplier review at the sample stage. I found no record linking that event to a buyer rejecting delivered units, reversing an earlier acceptance or withholding payment. A replacement may cost labor while preserving the full fee.

| Stage | Other evidence | What it cannot establish |
|---|---|---|
| Before delivery | [Turing](https://www.turing.com/case-study/building-production-grade-web-environments-and-verifier-backed-tasks-for-computer-use-agent-rl-training) reports delivering 500+ web tasks across 100+ templates after manual checks and difficulty testing. It revised or replaced easy tasks. | The customer is unnamed. Pre-delivery changes do not measure buyer rejection. |
| After publication | [Mercor’s 8 Sep 2026 update](https://www.mercor.com/blog/introducing-apex-agents-1-1/) describes withholding or removing scores after a rubric credited answers that listed competing possibilities. | A provider changed its evaluation. No task payment or outside auditor is mentioned. |
| At the lab | [Reflection’s Beam report, pp. 33 and 38–39](https://reflection.ai/documents/beam-model-tech-report.pdf#page=38) describes expert review, repeated agent runs, vendor feedback and removing tasks after discovering shortcuts. | The pool mixed sources. No removal can be traced here to a particular paid delivery. This is the same lab as in C. |

[AuraOne](https://auraone.ai/resources/blog/inside-the-rl-task-factory-release-quality-gates) already checks an unchanged state, a valid solution and a plausible wrong answer. Its [15 Oct 2026 example](https://auraone.ai/resources/blog/three-rates-we-never-mix) of 95 accepted tasks out of 100 is illustrative. Internal yield, model success and buyer acceptance each have different denominators.

### What a second review must beat

* [Plumbline](https://plumblinegrader.com/pricing) lists $40 per coding task with a $1,500 minimum per batch, or a $1,500 pilot covering up to 25 runnable tasks in one family at one revision. A free sample covers up to 20 eligible public coding tasks. [Tool-use audits](https://plumblinegrader.com/agent-environments) are quoted individually in early access. Browser work is a scoped pilot.
* [Horizon](https://www.horizonanalyticslabs.com/solutions/dataset-vendors) quotes a sample audit and scopes fixes and retesting separately. Its [client page](https://www.horizonanalyticslabs.com/work) documents adjacent work without naming an audit buyer.
* **Cheapest check.** Have a second reviewer map each requirement to an assertion. Test doing nothing, one valid alternative and a result missing one required effect. [falsepass](https://pypi.org/project/falsepass/) supplies open-source checks for false passes and failures under Apache-2.0. [Terminal-Bench-Science](https://github.com/harbor-framework/terminal-bench-science/blob/main/REVIEWING.md) already combines automated checks with domain, technical and final approval. This is a public workflow example. Private review hours are unknown. The supplier can reuse tests across templates and ask the owner to resolve unstated intent.

**Cost test, illustrative.** At Plumbline’s $1,500 coding pilot price, preventing two extra costly defects beyond current checks requires $750 of avoided cost each to break even. Five require $300 each. Add internal review and investigation time. Count only the cost borne by the payer. The lab can count wasted runs and review labor. The supplier can count replacement labor or lost contribution. Do not count a fully paid correction as lost revenue.

**Reject A** if existing checks catch the same consequential defects more cheaply, or if procurement already covers inspection and no buyer would fund a second opinion. Drop the supplier pitch if routine corrections cost less than checking every batch.

## B · Does the proposed repair prevent the next incident?

**Operator decision.** [Box Engineering’s 18 Dec 2026 account](https://blog.box.com/hidden-bottleneck-agent-development-quality-your-feedback-loop) describes hours spent reproducing failures. At one point four of ten engineers worked on evaluation. In about a week the team compared at least three designs in roughly ten experiments and chose to load skills as needed. It kept unseen production cases separate and caught regressions before launch. The staffing figure covers the whole evaluation effort.

**Adoption reported by a supplier.** [Box](https://www.braintrust.dev/customers/box) used Braintrust for datasets and built an isolated runner. [Retool](https://www.braintrust.dev/customers/retool) describes using Loop to trace false completion reports to missing tool definitions and resolving the problem within hours. The team investigates recurring errors weekly. Neither account gives a contract value or compares alternative edits on fresh incidents.

| Substitute | What a team gets | Price or cost boundary |
|---|---|---|
| [Braintrust Loop](https://docs.braintrust.dev/loop) | Inspect traces, propose a change and regression test, and open a pull request with repository permissions. | [Pro](https://www.braintrust.dev/pricing) lists $249/month, including 100 credits, 5 GB processed and 50,000 scores. Extra credits cost $1 each. Data and scores have separate overages. No fixed repair price is listed. |
| [LangSmith Engine](https://www.langchain.com/langsmith/engine) | Group failures, draft and check prompt or code edits and watch for recurrences. [Harmonic’s account in the 13 May 2026 launch](https://www.langchain.com/blog/introducing-langsmith-engine) describes hours of investigation saved. | [Plus](https://www.langchain.com/pricing) lists $39/seat/month with 10,000 base traces per month. Engine usage is metered in LangChain Standard Units at $1 per unit. No price per prevented incident. |
| Existing tests and open source | [LangGraph](https://github.com/langchain-ai/langgraph) can [branch from a saved state](https://docs.langchain.com/oss/python/langgraph/use-time-travel). [GEPA](https://github.com/gepa-ai/gepa) can propose changes using evaluator feedback and a validation set. Both list MIT licenses. | New downstream calls consume resources and can return different results. A checkpoint alone cannot rewind an outside service. |

**Cheapest check.** Replay the incident unchanged, try the smallest edit suggested by the trace, then compare both versions on later similar cases and healthy cases. At Retool the first check could verify that every promised tool is registered. Teams have the data and control deployment. [Netflix Engineering’s 26 Oct 2026 account](https://netflixtechblog.com/making-failure-diagnosis-reliable-with-pensive-ai-6b0811a1c015) describes using Braintrust tracing alongside archived inputs, internal rules and checks before and after deployment.

**Reject B** if failures rarely recur, a replay cannot reproduce the incident, or the existing tool and a regression test protect just as many new cases. Count engineer minutes, rerun cost and any new regressions. A shorter investigation does not establish prevention.

## C · Will a different training mix improve unfamiliar work?

**Buyer decision.** For the [16 Oct 2026 Beam release](https://reflection.ai/blog/beam-is-available), [Reflection reports buying tasks](https://reflection.ai/documents/beam-model-tech-report.pdf#page=33). It found vendor tasks expensive, filtered open collections and built a synthetic pipeline to meet volume and difficulty needs. It reviewed runs after each round. The amount, reviewer hours and any separate selection fee are unknown.

**Vendor account.** [AfterQuery’s 2 Jul 2026 account](https://www.afterquery.com/blog/how-afterquery-helped-nvidia-hill-climb-gdpval) describes NVIDIA choosing office tasks that resembled its target work. Matching task structure is an existing alternative. The report discloses no price for predicting performance on a different task family.

### What the lab can buy or do itself

* [TokenWatt’s 30 Nov 2026 offer](https://www.tokenwatt.io/rl-environment-audit.html) covers a model-specific audit with eight attempts per task, generation cost per 1,000 attempts and an optional short training run with held-out evaluation. The service is quoted. The published $18.75 covers compute for a public audit of three environments with two models.
* [Snorkel](https://snorkel.ai/data-development/) bundles difficulty tiers and evaluation subsets with data. [TalkingData’s Chinese catalog](https://www.talkingdata.com/rl-environment.html) offers environment packages, tasks by project and rollouts by GPU-hour. The Delphik announcement above also describes screening with a lab’s model. None establishes a separate payment for predicting transfer.
* **Cheapest check.** Use existing runs to filter broken or saturated tasks. If the choice still matters, compare a simple difficulty mix with the current mix at equal training cost on a separate target workload. [Verifiers](https://github.com/PrimeIntellect-ai/verifiers) (MIT) supports sampling, while [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) (Apache-2.0) supports [weighted training sources and a separate evaluation split](https://github.com/PrimeIntellect-ai/prime-rl/blob/main/docs/configuration.md#environments). The lab already controls its checkpoint, target cases and training budget.

**Price check.** [OpenReward’s OpenSWE listing](https://openreward.ai/GeneralReasoning/OpenSWE) quotes $0.000078 per active second for the environment and sandbox, or $0.0234 for five minutes before inference, training and review. It now lists 3,215 exclusions from 8,876 curated tasks, including nine network-related exclusions. Its verification subtotals still sum to 5,670 instead of the listed 5,661 retained, and it describes both samples and a full sweep. I could not reconcile coverage. These are technical exclusions from an open collection. They cannot measure supplier losses.

**Reject C** if the team can run a direct trial more cheaply, would pick the same mix regardless, or sees no improvement over a simple mix on new work at comparable total cost. Better scores on the training tasks alone are insufficient.

## Handoff to the lead · completed 27 December 2026, 21:44 IST

**Strongest counterargument.** The lab may have bought access to suppliers and a replacement process. Inspection may be included in that relationship. Even a real contract for the bundle leaves a standalone checker without a buyer.

**Next commercial action, pending outreach authorization.** Use the [unsent discovery guide](../discovery/field-guide.md) with a lab that already sources tasks directly. Ask for aggregate counts from its last two comparable batches after supplier review. Separate omitted checks from setup failures and difficulty changes. Record returns, replacements, final paid units, staff hours, wasted runs and who paid. Ask which decision an outside review would have changed and who could approve it separately. Stop if there is no repeated avoidable cost or independent budget. Two batches can screen for a repeat problem. They cannot establish its prevalence.

**Scope and limits.** No overlap in this file. The [lead](../COORDINATION.md) owns technical work and shared trackers. All 36 public source pages were read through web retrieval. Several blocked direct scripted reads. The Korean and Chinese summaries are paraphrases. No buyer interviews, independent invoice checks, external workers, service trials, spending, outreach or publication.
