# External review prior-art check and correction of its proposed finite test

Date: 2026-12-08

## What the external review already says

Pith's page for Cipollini, arXiv:2609.14526v1, contains a DeepSeek-generated
machine review dated 15 September 2026. It explicitly identifies the
all-order p-adic height tail estimate as the main load-bearing vulnerability,
states the scope as 44 Proposition-5 variants plus 8 rank-one height/Kummer
rows (52 total), and names the exact companion file
`proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md`.

This means the observation "the tail bound is the critical unverified
dependency" is already public prior art. We must not claim to have newly
discovered that issue.

Important limitation: Pith explicitly says the review was not checked against
the paper by a person, did not inspect the code, and did not record what was
read. It is an independent public lead, not a mathematical verification,
human referee report, or evidence that the objection is correct.

Source:
https://pith.science/paper/2609.14526
- Lines 60-76: review provenance and limitations.
- Lines 82-103: 52-fiber objection and proposed test.
- Lines 142-148: fuller statement of the tail-bound dependency.

## Correction: checking coefficients through N=50 cannot prove an all-order bound

The Pith review proposes computing coefficients through N=50 on (38,29) and
says that if the bound holds for those coefficients, the concern is
"alleviated" for that fiber.

That inference is not valid. A finite sample can:
- find a counterexample to the claimed coefficient inequality if one occurs
  among the sampled coefficients; or
- provide regression evidence that a formula/implementation agrees with
  expected low-order values.

It cannot prove a statement quantified over every N >= 23. Nor does checking
one fiber establish a bound claimed uniformly on every accepted chart or
across all 52 uses. A proof requires a symbolic all-order majorant/recurrence,
a machine-checkable induction with explicit invariants, or another
certificate whose coverage is genuinely infinite and whose hypotheses
uniformly cover all charts.

This correction is elementary but important: do not adopt the review's N=50
suggestion as a resolution criterion. It is only a falsification test.

## Updated task decision

The exact companion proof is still the only high-value next artifact. The
task is to determine:
1. whether its statement covers all accepted charts and all 52 uses;
2. whether it proves the coefficient inequality for all degrees, not merely
   a tested truncation;
3. whether it separately certifies the finite-precision retained polynomial
   modulo p^20;
4. whether the local-height normalization and exact alpha scalar bounds are
   included among the hypotheses/conclusions.

If the proof is not available, stop. Do not replace it with another finite
coefficient experiment or another generic derivation.
