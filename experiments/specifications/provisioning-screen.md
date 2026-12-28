# D4 proposal · Should we simulate zonal failover?

27 December 2026. **Unrun. Implementation on hold.** This feasibility screen complements [study 1](../studies.md). It consumes no evaluation starts. No cloud access or live actions. [Evidence and alternatives](../../reports/decision-memo.md).

## Entry decision

Require one documented workload with all three conditions together.

1. A job requires exactly one worker, an explicit zone or subnet and a readiness deadline. Missing the deadline has a measurable consequence.
2. A launch acknowledgement may be lost and current public observations can be inconclusive until after the latest useful failover. A caller can try another zone. Establish why a regional request, [EC2 Fleet targeting one instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instant-fleet.html), a managed controller or safe deferral cannot meet the requirement.
3. A distinct, affordable observation can resolve enough uncertainty to affect a choice between policies. Specify which roles can obtain it and what an empty result means.

**Screen outcome.** No reviewed source met all three. The [AWS incident](https://aws.amazon.com/message/101925/) establishes loss of readiness. [Harbor #4270](https://github.com/harbor-framework/harbor/issues/4270) describes a setup deadline but its first launch was acknowledged. A retry of the original launch and a new trial after verified teardown require different identities. Correct that distinction with a regression test before evaluating any selector. Neither example demonstrates that agents need to change zones on an ambiguous write.

## Reason to stop even if failover is required

Consider two invented starts. Both show a timeout, an empty token lookup and no readiness signal by the last useful switching time. In A the first launch was dropped. In B it committed and will become ready before the deadline. Assume a second zone would always accept a launch in time and that no other action can rescue A. Switching can meet the deadline in A and duplicates the launch in B. A policy seeing only this prefix must choose the same action distribution in both. If it switches with probability p, duplicate risk in B is p and missed-deadline risk in A is 1 − p. Zero duplicate risk forces deferral on this pair.

This argument assumes the same calibration history too. If paired observations from other starts reveal a stable difference, test that source of information separately. A repeat in the same zone that can still rescue A invalidates the example. Run that control first. Never encode the constructed pair as independent evidence.

## Conditional development protocol

If the entry decision changes, freeze a new [run record](run-record.md) before authoring outputs. Work entirely offline. Use an invented worker service with separate launch, visibility, health, application readiness and termination events. Keep pending events after the action window. Draw delays from independently specified streams for placement and health. Include negative controls for immediate visibility, same-scope deduplication, explicit rejection and a fresh intent after confirmed teardown. No delay distribution here is an AWS estimate.

* Separate reference, replica, policy and evaluation authors. Start with fresh development graphs and paired starts using 271, 829 and 1297. Share no D1–D3 cases or hidden planner. No blind evaluation until roles and graph checks pass.
* Before execution freeze a deadline, final settlement horizon, action and wait cap, visibility rules, reset cost and acceptable evidence for an explicit rejection. Keep two starts with identical early observations as a leakage check. Include new starts with different dynamics within a family so replaying one start cannot solve the family by construction.
* Compare conservative deferral, retry with unchanged scope and token, fixed token polling with backoff and a bounded failover policy. Include a separate managed-placement control wherever valid. Count all retries, polls, readiness checks and audit queries. Escalation cannot manufacture completion. Keep simulated unsafe branches confined to the fixture.
* Use identical disjoint calibration starts and public fields for fixed coverage, random probes and direct trials at 0/4/12 total calls per family. At zero use deferral. Truncated trials still cost calls and cannot claim success. Report unused calls. No free statement or final score. Test the best fixed control before adding adaptive selection.
* Measure exactly one ready worker by deadline. Flag any extra launch for the same intent even if cleaned up. Separate unverified readiness, pending work, escalation, autonomous success and infrastructure failure. Preserve the parent utility and safety exclusion. Report cost by requests, elapsed time, reset and cleanup, engineering minutes and duplicate effects during calibration separately.
* Stop if the same evidence cannot distinguish relevant cases, if safe fixed controls leave less than 0.05 mean regret, or if direct trials match at equal cost. Retain the full study's interval and safety gates for any later independent work. No claims from the constructed example.
