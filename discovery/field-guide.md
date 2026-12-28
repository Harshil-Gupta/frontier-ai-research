# Discovery guide · drafts only

## First conversation for the reward study · 27 December 2026 IST

**Unsent.** Start with the post-training or data quality lead at a lab that already buys executable tasks directly. Ask to include the person responsible for accepting that delivery. A supplier with replacement liability is a second interview, with separate economics. [Reflection](https://reflection.ai/documents/beam-model-tech-report.pdf#page=38) is a public example of the workflow. [Delphik](https://posttrain.dev/acceptance-test) describes a reseller model. Neither is a verified prospect or an authorized contact. Find smaller teams with the same observable workflow before relying on lab distribution. Use [these alternatives](../market/three-direction-screen.md) to prepare. Avoid naming products or proposing a solution during the first account.

**Opening draft.** “I'm researching how teams decide whether a batch of executable training tasks is ready to use. Could you walk me through the last batch your team reviewed and what you did with it? Aggregate counts are enough. I don't need task text, source code, customer details or model traces.”

1. What did the last two **comparable** batches contain? How many items were offered, sampled, delivered, checked, initially accepted, later returned, replaced and finally paid for? Ask about an uneventful batch as well. Keep units unique. A replacement may preserve payment.
2. Reconstruct the most recent disagreement after normal review. What did the written requirement say at the time? Which alternative outcome exposed it? Was the problem setup, a missing observation, a missing obligation, an unfair rejection, changed scope or merely a difficulty mismatch? Who settled it, using what independent evidence?
3. What did the existing checks, independent reviewer and reference implementation already catch? What slipped through? Which step actually changed a purchase, payment, training run or release? Record a non-event if none changed.
4. Whose time and compute were consumed **after** the existing review, including replacement, re-review and interruption? What was credited back? Were there similar losses on other batches? Obtain ranges if exact amounts are unavailable. Avoid counting a delayed invoice as a lost sale.
5. When did you last pay separately for inspection? What was included, in which unit, who signed and what happened on renewal? If it was bundled with sourcing, ask who else could have done the work. What prevents data from leaving the lab?
6. For a future comparison, who could predeclare the costs of passing bad work, rejecting good work, deferring and requesting clarification? Can an independent reviewer assess outcomes without seeing which method selected them? Keep decisions and raw data on their side.

**Record one aggregate row per batch** in [customer evidence](../market/customer-evidence.md) only when authorized. Log role, period, task unit, check coverage, disjoint final dispositions, post-review defects by cause, replacements, payer, labor and compute, avoided-loss bounds, independent adjudicator, alternative, evidence quality and commercial stage. Unknown counts stay unknown. A proposed price, quote, signed order, receipt and renewal are different events.

**Manual pilot design, no offer made.** One workflow and one closed batch. The owner keeps raw cases. Freeze the incumbent review and loss weights. Have the owner compare it with one targeted question and a direct reviewer question on the same decisions. Deliver a short discrepancy report, rejected explanations, reviewer minutes and a break-even calculation. See [the matched comparison](../experiments/specifications/next-comparisons.md). Hypothetical flat fee of $500 for the first bounded review is a test of willingness to pay, not a market rate. Under a 20-task cap, avoiding two incremental losses would need to save more than $250 each plus internal costs. Stop at two hours of founder review for the feasibility pass, record incomplete coverage and make no accuracy claim from this sample. No free data ingestion, product build or delivery commitment.

**Stop.** If there is no recurring avoidable loss, current review already resolves the issue, the only likely payer gets inspection included, or no independent decision can be checked, do not proceed to a pilot. A separate budget and repeated value beyond the best cheap check are essential for a standalone product. Track whether the founder enjoys reviewing contested tasks and negotiating acceptance rules as carefully as model behavior.

## P3 qualification · 27 December 2026

Start with a platform engineer responsible for a provisioning controller, an agent evaluation owner and a browser test maintainer. These are role hypotheses. [Public signals](../market/customer-evidence.md) establish no buying intent. No messages sent.

1. Walk through the last release where a passing test led to a different result in staging. Which version won in each environment? What was the independent outcome check?
2. How many releases in the last quarter exposed this decision? How many changed the chosen version? Count uneventful releases too.
3. For provisioning, what required an explicit zone and a deadline? How did a same-scope retry, readiness check, managed controller or waiting for confirmation perform?
4. What did a direct rerun cost in setup, isolation, service time, cleanup and engineering minutes? Could you have run every candidate? Which evidence arrived too late?
5. Who owned the fix and who approved the last testing expense? Would a synthetic description and aggregate counts be permissible? Do not request logs, credentials or private records.

Record a counterexample if direct testing won. Record grader errors separately from changed agent behavior. Preserve the [founder gate](../reports/decision-memo.md) of two independent teams with recurring pain and a funded second run before considering a product. Outreach requires explicit authorization.

No outreach, submissions or offers have been made. This is an internal list for future use after explicit authorization. No guessed contacts. A company's public work establishes relevance only. Some are competitors whose engineers may favor internal development. Do not count them as qualified leads.

## Eighteen public discovery candidates

| Focus | Organization and public basis | Person to learn from and question |
|---|---|---|
| H9 | [Sierra](https://sierra.ai/uk/blog/simulations-the-secret-behind-every-great-agent) | Agent QA lead. Which simulated result most recently failed to predict staging? |
| H9 | [Intercom](https://www.intercom.com/help/en/articles/15899411-fin-evals-explained) | Fin evaluation engineer. How are regression cases chosen? |
| H9 | [Browserbase](https://www.browserbase.com/blog/browserenv) | Environment engineer. Which tasks are cheaper to test directly? |
| H9 | [Rystic](https://www.ycombinator.com/companies/rystic) | Simulator maintainer. How are replicas kept current? |
| H9 | [Vapi](https://docs.vapi.ai/test/voice-testing) | Voice evaluation lead. What happens when tool outcomes disagree with conversations? |
| H9 | [ORO AI](https://www.ycombinator.com/companies/oro-ai) | Simulation lead. How is transfer measured beyond the environment? |
| H2 | [Mercor](https://www.mercor.com/blog/introducing-apex-agents-1-1/) | Benchmark lead. How much review preceded the last revision? |
| H2 | [Klavis AI](https://www.ycombinator.com/companies/klavis-ai) | Task QA lead. What disqualifies a delivered task? |
| H2 | [Prime Intellect](https://www.primeintellect.ai/blog/general-agent) | Post-training engineer. How are alternatives tested beyond the gold path? |
| H2 | [Scale AI](https://scale.com/blog/rl-environments) | Environment program lead. What work repeats across deliveries? |
| H2 | [Polymath](https://www.ycombinator.com/companies/polymath) | SWE environment engineer. How are solutions with different implementations handled? |
| H2 | [OuterSignal](https://jobs.ashbyhq.com/outersignal/9db359aa-5baf-4e83-b10e-91c63cb15b6d) | Applied AI lead. How are partly checkable enrichment results reviewed? |
| H3 | [Decagon](https://decagon.ai/blog/duetbench) | Agent data scientist. How is diagnosis separated from repair? |
| H3 | [Hue](https://www.ycombinator.com/companies/hue) | Replay engineer. Which parts of state cannot be reconstructed? |
| H3 | [Agnost](https://www.ycombinator.com/companies/agnost-ai) | Evaluation engineer. Which fixes stop working on new trajectories? |
| H3 | [LangChain](https://docs.langchain.com/langsmith/engine) | Agent tooling PM. Which recommendations are hardest to verify? |
| H3 | [LiveKit](https://docs.livekit.io/testing/simulations/) | Agent testing engineer. What changes when replaying audio versus text? |
| H3 | [Evident Machines](https://www.ycombinator.com/companies/evident-machines) | Simulation engineer. What evidence distinguishes a bad plan from a bad measurement? |

Prioritize small implementers and independent environment authors over frontier organizations. Look in public issues and discussions for [τ²-bench](https://github.com/sierra-research/tau2-bench), [Prime Verifiers](https://github.com/PrimeIntellect-ai/verifiers), [LangGraph](https://github.com/langchain-ai/langgraph), [BrowserGym](https://github.com/ServiceNow/BrowserGym) and [Hacker News](https://news.ycombinator.com/). Use these for learning about existing work. No promotional posting or filing issues as sales pitches.

## A 25-minute conversation

1. Ask about the most recent release, batch or failure. What decision did it change? Which version was involved? Ask for one opposite example that went smoothly.
2. Walk the workflow backward from final acceptance. Who owned each step? What evidence settled the decision? What happened when people disagreed?
3. Count occurrences and total opportunities during the last month. Separate engineering time, compute, waiting and rework. Who paid for the current tool or fix? Ask what they stopped using and why.
4. What did the team build internally? What cheaper option did they decline? Which issue was fixed permanently? Obtain a denominator before using a vivid story.
5. Request an approved synthetic reconstruction or customer-run comparison. Do not request sensitive traces or credentials. Record who can authorize a trial, existing decision date and test of success.

Record date, role, trigger, incident and count, denominator, current process, paid alternative, measurable loss, counterexample, rights to material, evidence access, decision maker, price offered, objections and repeat use. Keep notes separate from public experiments. Report only authorized aggregate evidence.

## Three unsent introductions

**H9.** “I’m studying cases where simulation and staging disagree about which agent version to ship. Could you walk me through your last release comparison, including a time both tests agreed? I can work from an invented example. I’m interested in how your team resolved the decision and what that check cost.”

**H2.** “I’m investigating how task authors catch valid solutions their graders reject. Could you describe the last disputed task in a batch, what the reviewer changed and how long it took? An abstract example is enough.”

**H3.** “I’m comparing ways to locate a failure in a multi-step agent. Could you walk me through the last case where the initial trace pointed to the wrong step, or one where a simple rerun settled it? I’d like to understand how the fix was verified.”

## Bounded pilot proposals

All prices in US dollars are experimental asks, not observed willingness to pay. Agree acceptance criteria and a local data boundary first.

| Study | Deliverable and trial price | Continue only if | Stop if |
|---|---|---|---|
| H9 | $750 for one workflow, three historical version comparisons and one prospectively sealed comparison. Deliver the disagreement, affected decision and minimum reproducer. | Two teams show repeated costly conflicts and one funds another run. | Direct staging is cheaper, ranking is stable or every adapter is bespoke. |
| H2 | $500 per 20 task checks, blinded alternatives, disagreements, deferred rules and reviewer time. | A buyer confirms extra material errors or at least 25% less review time at equal accepted quality, then supplies another batch. | Normal reviewer catches the same issues or authors cannot adjudicate. |
| H3 | $500 for up to five reproducible incidents with an existing checkpoint. Compare time to a held-out verified repair. | Two teams supply repeatable failures, one pays, and diagnosis time falls at least 25% including setup. | No restorable snapshots, no saving over trace review or incorrect blame on healthy controls. |

For a first month choose only H9. Seek six qualified conversations, two independent examples, one approved local comparison and one budget discussion tied to a real decision. Five priced offers without a commitment reject this offer in this segment. Silence first challenges the channel. If no contact is authorized, mark the entire gate pending.
