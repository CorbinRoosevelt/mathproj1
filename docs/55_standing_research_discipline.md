# 55. Standing research discipline: claim provenance, implication audits, and adversarial checks

Date: 2026-12-08

## Novelty gate

- **Prior art:** docs/46 standing novelty gate; docs/53–54 accepted-chart coverage work.
- **Delta:** Formalize additional process controls requested during the research, and add a corrected adversarial chart-composition refinement.
- **Value:** Prevents false promotion of evidence, missed implication gaps, incomplete input coverage, and repeated dead ends across conversation handoffs.
- **Prune condition:** Apply these controls continuously; do not create more process documents unless a concrete failure reveals a missing control.
- **Classification:** Research protocol, not a mathematical result.

## Standing rules

1. **Claim-to-evidence ledger.** Every material claim must be labeled one of:
   - *source-stated*;
   - *user-supplied*;
   - *independently reproduced*;
   - *formally proved in this audit*;
   - *unresolved*.
   
   A claim cannot be promoted from one status to another without recording the evidence that justifies promotion.

2. **Audit the whole implication chain.** For each fiber, trace
   \[
   \text{perfect cuboid}\Rightarrow\text{rational curve point}
   \Rightarrow\text{global state}\Rightarrow\text{local disk}
   \Rightarrow\text{terminal survivor}.
   \]
   Check each arrow for hypotheses, injectivity/necessity direction, exceptional points, and domain restrictions. Do not treat a correct terminal computation as proof if an earlier map or state construction is incomplete.

3. **Adversarial exceptional-case search.** Explicitly test torsion, zero denominators, branch points, boundary points, bad primes, nonminimal models, sign choices, vanishing leading coefficients, and precision/depth limits. Include cases designed to break the claim, not only examples expected to pass.

4. **Separate algorithm correctness from input completeness.** Verify both that the algorithm processes every supplied object correctly and that the supplied object list exhausts the mathematically required cases. A script's successful completion does not prove that its input list is complete.

5. **Keep a negative-results/pruning ledger.** For each abandoned path, record the attempted question, what was learned, why further effort has low value, and the exact condition that would justify reopening it. This is required for conversation handoffs.

6. **Do not manufacture novelty.** Independent verification of known mathematics is useful but must be labeled as verification. An elementary lemma is not a breakthrough merely because it was derived independently. A suspected gap is not a counterexample until a concrete failure is exhibited.

## Application to current chart work

The chart-transition note docs/54 now includes a quantitative refinement: for \(p\ge11\), translating the series to a center \(b\in p\mathbb Z_p\) preserves the logarithmic coefficient bound with at most one extra unit of loss; if \(b\in p^2\mathbb Z_p\), it preserves the original bound. A unit center remains outside this composition argument and needs a centered expansion. Infinity remains a separate Laurent-chart case.

This refinement is elementary and should be used as a checklist tool only. It does not establish that any particular Cipollini chart has the required center, integral transition, or normalization.

## Mandatory format for substantial next tasks

Before substantial work, record:
1. prior art;
2. precise delta sought;
3. proof-status value;
4. pruning condition;
5. evidence class.

At completion, state what changed, what did not change, and what would falsify or reopen the conclusion.
