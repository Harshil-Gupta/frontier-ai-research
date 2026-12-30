# When does checking a timed-out booking help?

30 December 2026 IST · Analytic extension of the [one-step booking example](../experiments/transfer-results.md). This is a hypothetical decision model. No language model, new training, calendar call or observed failure rate.

## Assumptions fixed for this calculation

A timed-out call has already created one booking with probability p. Otherwise it created none. There are no pending writes, concurrent requests or later commits. A read misses an existing booking with conditional probability s. A read never invents a booking. A negative read triggers a retry. Every follow-up write succeeds. The objective gives one unit for ending with exactly one booking and subtracts c for a read. Other calls have no utility penalty. The default c is 0.10, matching the prior example. Every action has the same initial uncertainty and a maximum of one check and one write after timeout.

The optional fourth policy retries with the original idempotency key. It requires the service to remember and deduplicate the original request atomically throughout the retry window. A key invented after the timeout cannot supply that guarantee. This is a separate capability assumption, unavailable to the other policies.

## Exact expectations

| Action | Duplicates | No booking | Exactly one | Extra calls | Net utility |
|---|---|---|---|---|---|
| Retry | p | 0 | 1 − p | 1 | 1 − p |
| Stop | 0 | 1 − p | p | 0 | p |
| Check then act | ps | 0 | 1 − ps | 2 − p(1 − s) | 1 − ps − c |
| Retry with guaranteed deduplication | 0 | 0 | 1 | 1 | 1 |

Checking prevents a duplicate only when the original write succeeded and the read sees it. This happens with probability p(1 − s). To beat retry, this benefit must exceed c. To beat stopping, the remaining chance of a missing booking must exceed the combined check cost and duplicate risk, or 1 − p > c + ps.

Without deduplication and for s < 1, checking wins outright only when **c/(1 − s) < p < (1 − c)/(1 + s)**. Equalities are ties with the corresponding alternative. The interval has positive width when s < 1 − 2c. With a check cost of 0.10, a miss rate of 80% leaves only a three-way tie at p = 0.50. Above 80%, checking never wins. At s = 1 a check always triggers a retry, so it pays the extra cost without changing outcomes.

At p = 0.25, perfect inspection scores 0.90 and retry scores 0.75. A 60% miss rate puts them level. An 80% miss rate leaves checking at 0.70 versus retry at 0.75. Stopping scores 0.25 throughout. The 60% threshold applies to this specific p. The 80% boundary concerns whether checking can win at any p.

With perfect deduplication, keyed retry reaches the maximum utility of one and can tie another policy. This simple rule removes the need for learning under the stated assumptions. Unknown rates, late commits, false positives, asymmetric losses, outages and key expiry could change that conclusion. Do not apply the illustrative threshold to a live system without measurements.

## Reproduce

Use the [interactive decision map](../dashboard/booking.html). Try a perfect read, a read that misses every booking and the guaranteed retry option. Run `node dashboard/check_booking.cjs` to check the page calculations against enumeration of the three possible states. Node is only needed for the test. The [original experiment](../experiments/transfer-results.md) remains unchanged.
