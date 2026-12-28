# Q1 · What if the proposed graders agree for the wrong reason?

27 December 2026 IST. Design frozen before opening any owner or proposal output. The coordinator authored [16 fictional goals](cards.json) and the scoring procedure. Other authors began work before the freeze and received only their assigned brief, the cards and scoped instructions. This is a separate feasibility diagnostic of asking one question. It does not initiate the full H2 study or establish a market.

## Scope and separation

The stated positive goal is achieved. Each of six optional changes A–F can occur independently. A single owner policy rejects an outcome if it contains any forbidden singleton or any complete forbidden pair. Use 1–3 nonredundant patterns with at least one singleton. The empty outcome is accepted. This is a strong modeling assumption. Several real requirements could depend on timing, authority or an entirely unobserved variable.

One fresh author supplies hidden owner rules for all cards. Two other fresh authors each supply three plausible grader rules per card. The second also chooses one useful question directly from the brief before proposing rules. Duplicate proposals across authors retain their votes. No human judgments, claims of secure isolation or independent model families. There was no feedback between authors. The coordinator checks file shapes without reading choices, freezes code and fingerprints before scoring. JSON data only. No execution of generated code.

Each query asks whether to accept one specified deviation in isolation or two cyclic neighbors together. The 12 legal questions are A to F, AB, BC, CD, DE, EF and AF. Exactly one binary answer, deterministic and correct per assigned owner. Score on **all nine other pairs and all twenty triples**, never on the asked input. All policies have both valid and invalid cases in that set. The full features and reachable combinations are known to selectors. Labels remain unavailable except the one answer. The study checks transfer across combinations within a card. No training, time series, natural-language phrasing test or real users.

## Matched comparisons

Predict each unasked outcome by a shared weighted majority after dropping rules inconsistent with the single answer. Reject exact ties. Before filtering, give half the mass to the six proposals and half uniformly across all allowable rules, including those never proposed. Retain multiplicities in the first component only. This places the owner in the full hypothesis class by construction, even when missed by both authors. Sensitivity uses 90% proposal mass. The candidate-only pool may agree unanimously and still be wrong. No selector sees the owner or its cover status. Weight all exact ties among best questions equally when computing expected results. Uniform and tie averages enumerate single-question policies offline, never combine answers in a prediction.

| Selector | Rule |
|---|---|
| No question | Use the prior prediction. |
| Uniform | Average over the twelve choices. |
| Direct | Use the unaided reviewer's question from author Y. |
| Split | Maximize binary entropy among the candidate votes, equivalent to balancing the two answer counts. |
| Challenge | Among questions with greatest candidate agreement, maximize the chance under the uniform rule space that the majority is wrong. For a tied majority use rejection. |
| Expected error | Choose the query minimizing prior-weighted mistakes across the 29 evaluation inputs after conditioning on each possible reply. This uses expected ordinary error. Report balanced error separately. |

Independent outcome panel first. For a second, deliberately controlled comparison take every distinct proposed rule in turn as a hypothetical owner, with it present and with every copy removed. Match by card and rule. Average hypothetical owners within card, giving equal overall weight to the two conditions when considered together. Keep the direct query constant. This comparison is constructed from proposals and cannot confirm external transfer. As a check on which cases are identifiable, also report the best single question with retrospective access to the owner for this updater and question menu. This upper bound is optimistic and cannot guide actual selection.

## Decision and falsification

Primary question per the independent skeptic. Does intentionally challenging consensus improve balanced accuracy by at least five percentage points over ordinary maximum disagreement on independent owner cards? The null is no improvement. Report per-card valid and invalid counts, false acceptance among invalid outcomes, false rejection among valid ones, macro means, and raw expected error counts. Include direct, uniform, expected-error and zero-question controls, frequency of unanimous wrong answers and exact proposal omissions. A perfectly answered question can harm. Show the number of improved, tied and worsened cards. Random uncertainty concerns variation across invented cards only. Use 10,000 paired family resamples with replacement, seed 9001, nearest-rank 95% endpoints. No rounding before comparing methods. Selections and posterior votes use integer arithmetic.

For a follow-up require a five-point lift over the strongest of no question, uniform, direct and split on the independent owners, paired lower endpoint above zero versus each, no increase in either error rate versus that strongest control and positive lift at 90% proposal mass. Apply the same bar to expected error as a secondary candidate. No positive result justifies a product or an inference about reviewer minutes. Stop on insufficient evidence. Do not tune weights or reassign owner labels. Record all checks, failures and material limitations. Report negative results too.

## Run record

Standard-library Python, local CPU only. Prior work by the authors used the current Codex session with no external provider invoked for the study. Model version, individual author compute, decoding seeds, tokens and real review effort unavailable. Include a manifest, summary, digest, independent arithmetic tests and one aggregate row per evaluated card, owner panel, prior and question (including none), with selections and 29 scored cases in each row. No persistent environment, model episodes, deployment or external data. Preserve the initial results in a new location and compare a second clean process. Do not treat the 29 correlated outcomes or the different policies for a card as independent experimental units.
