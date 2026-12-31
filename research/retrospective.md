# What changed my mind about agent reliability

31 December 2026 · Retrospective on earlier experiments and published benchmark results.

## When should I retry a booking?

I started with a timeout. If I retry, I might book twice. If I check first, I pay for a read. In my booking model, retries always succeed, duplicates are possible and no late writes arrive. I compared expected utility. A perfect check cost 0.10 utility units. When the first request had a 25% chance of already succeeding, checking won 0.90 to 0.75. At 5%, retrying won 0.95 to 0.90. I now ask how often a timeout hides a successful write before recommending a retry policy.

[Evidence](../experiments/transfer-results.md)

## What if the check is wrong?

I had given the agent a perfect booking lookup. When I let it miss an existing booking, the recommendation changed again. At a 25% initial success probability and a check cost of 0.10, missing 60% of existing bookings makes checking and retrying tie. That is a threshold in my model. I still need an observed miss rate to use it on a real service.

[Evidence](../research/stale-reads.md)

## When I stopped adding complexity

I first counted ten successes in ten synthetic equipment settings. Submitting a request and reading its settlement statement left no gap on the study’s primary score. Then I looked at who finished the work. Only two cases finished autonomously. Eight required escalation. I stopped adding complexity to this test because the main score had no room to improve. When I charged for escalation and waiting, retrying first had a smaller average gap, 0.025 versus 0.039.

[Evidence](../experiments/study1/runs/2026-12-26-s1-d3/results.md)

## Can a grader change which agent I would choose?

I thought a scoring correction might change the winner. My retail handoff sensitivity test for passing all four attempts broke a tie but kept the leader. In the three banking submissions marked terminal that I compared, regrading moved Gemini 3 Flash ahead of Claude Sonnet 4.5 on single attempts. Sonnet still led on the share of tasks passed four times out of four. Several fixes shipped together, so I can’t say which one moved the ranking.

[Banking](../experiments/handoff-audit/banking.md) · [Retail](../experiments/handoff-audit/results.md)

## Does the biggest training gain transfer?

I expected the game where a model improved most to be a good training choice. In my reanalysis of the CAST scores I transcribed for one starting model, that rule beat uniform choice in six of ten comparisons across five methods and two targets. Yet its average target score fell 0.51 percentage points below the starting model. Uniform choice gained 0.55. I only knew the gains after training. I now compare the size of the losses as well as how often a rule wins.

[Evidence](../experiments/source-choice/results.md)

## The backup choice explained the whole lead

I initially read Gym-V as encouraging evidence for choosing the training game with the highest starting score. I excluded each target game from training and averaged score changes equally across four targets. My reanalysis gave that rule +12.75 versus +12.15 for uniform choice. A fixed Sokoban rule with a random backup scored +12.45. The entire 0.30 advantage over that rule came from one target. Picking Minesweeper as the backup after seeing the results erased the gap. I’d need to choose the backup in advance and test across different starting models.

[Evidence](../research/curriculum-evidence.md)

## Did diagnosis actually improve the repair?

I wanted to know if diagnosing a failure before editing an agent was worth the extra work. In the studies I reviewed, I couldn’t establish that a targeted patch beat both direct repair and a simple rule on fresh long tasks at equal total cost. I’d start with direct repair and count the cost of diagnosis and validation in the comparison.

[Evidence](../research/repair-evidence.md)

## What changed when I counted the missing costs?

I first got $3.00 per success for one Terminal-Bench submission. The contributor estimated 73 missing costs and the figure rose to $3.71. Both calculations used the same 200 successes in 330 trials. I now want to see how many attempts have a recorded cost before comparing agents. The revised total is an estimate, and I haven’t verified an invoice.

[Evidence](../research/terminal-bench-checks.md)

## What a tied score hid

I initially focused on a tie. GPT-5.2 and Gemini 3 Flash each passed 59 retail tasks four times. Then I counted tasks they missed every time. GPT-5.2 missed four and Gemini missed ten. Across five submissions, 254 of 570 model–task pairs had both passes and failures. The published scores tell me how often results varied. They don’t tell me which tasks overlapped or why outcomes changed.

[Evidence](../research/retail-reliability.md)

## What my challenger caught

I initially treated the retail task mapping as settled. The saved audit records a common set of 114 tasks but omits the full list. I fixed the recorded pass counts for tasks 10, 12, 26 and 50. If the archived tasks match the pinned definitions, 887–1,299 of 1,800 passes fall on 68 tasks with reference updates and no active language check under the ALL scoring path I reviewed. That range measures what needs review. I don’t know how often an agent acted without permission.

[Evidence](../research/retail-reliability.md) · [Archive checks](../experiments/handoff-audit/audit.py) · [Saved aggregate](../experiments/handoff-audit/aggregate.json)
