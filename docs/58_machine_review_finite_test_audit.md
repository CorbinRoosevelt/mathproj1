# 58. Audit of the public machine review: finite tests do not settle an all-order bound

Date: 2026-12-08

## Novelty gate

- **Prior art:** the Pith machine review of arXiv:2609.14526v1, especially its “What would settle it” proposal; docs/46 and docs/55.
- **Delta:** Evaluate the review's suggested \(N\le50\) coefficient test against the actual logical form of the tail claim, and classify the review's evidentiary status.
- **Value:** Prevents finite corroboration from being mistaken for an all-order proof; improves the adversarial test protocol.
- **Prune condition:** Do not spend further effort evaluating the review as if it were a human referee report. Reopen only if a person supplies a mathematically checked critique or the author responds with verifiable proof material.
- **Classification:** independent logical audit of a machine-generated review; not a new theorem about the Cipollini proof.

## What the review says

Public page:
https://pith.science/paper/2609.14526

The review identifies the stated coefficient bound
\[
v_p(a_N)\ge -4-2\lfloor\log_p(N+1)\rfloor
\]
as load-bearing and notes that the paper defers its derivation to
\`proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md\`.

It suggests reconstructing the expansion for (38,29), checking coefficients through a finite cutoff such as \(N=50\), and says that if the bound holds through those coefficients the concern is alleviated for that fiber.

The page itself explicitly says:
- the review was written by a machine;
- no person has reviewed the paper on that page;
- the objections were not checked against the paper;
- the full text, figures, references, and code were not all checked by the page's later abstract-classification subsystem.

Thus it is a useful pointer to the load-bearing issue, not independent mathematical verification.

## Logical correction: finite tests are one-sided

A coefficient test through \(N=50\) has asymmetric evidentiary force:

- If an exact coefficient violates the proposed inequality, it is a **counterexample** to the all-order bound (assuming the coefficient and valuation are computed exactly in the intended chart/normalization).
- If every coefficient through \(N=50\) satisfies it, that is **finite corroboration only**. It does not imply the inequality for \(N>50\), and does not prove a uniform estimate across other primes, fibers, or charts.
- A proof for all \(N\) requires an all-order argument: a recurrence with controlled valuation, a formal-series majorant, a differential equation plus initial precision bounds, a sigma-function estimate, or another theorem whose hypotheses are checked in the actual chart.

The review's proposed test is still useful as a falsification screen and as a debugging tool for a reconstructed derivation. Its positive outcome cannot settle the concern.

## Improved test taxonomy

Every proposed experiment should be labeled:

1. **Falsification-capable:** one failure can refute a universal claim; success does not prove it.
2. **Finite corroboration:** adds confidence or catches implementation errors but has no universal force.
3. **Completeness certificate:** establishes coverage of all inputs/indices under explicit hypotheses.
4. **All-order proof:** proves the infinite family of inequalities by a valid general argument.

The \(N\le50\) experiment is categories 1 and 2, not 3 or 4.

## Consequence for our research strategy

The best use of a representative fiber such as (38,29) is not merely to compute more coefficients. It is to:
- reconstruct one difficult chart exactly;
- derive a recurrence or majorant valid for arbitrary degree;
- use finite exact coefficients as adversarial checks of that derivation;
- independently verify the recurrence's initial data, normalization, and valuation propagation.

If the reconstruction stalls at a finite sample, change methods or abstraction level. Do not keep increasing the cutoff and call the result stronger proof.

## Status

- **Independently checked:** the logical distinction between a finite coefficient test and an all-order theorem.
- **Source-stated:** the review's own limitations and proposed finite test.
- **Unresolved:** correctness of the companion all-order derivation.
- **Not claimed:** that the tail estimate is false, or that the review's central objection is a human referee finding.
