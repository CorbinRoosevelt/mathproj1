# 49. Scope audit: uniform height tail versus the 52 applications

Date: 2026-12-08

## Novelty gate

- Prior art: Cipollini, arXiv:2609.14526v1, §3; 44 Proposition 5 variants and eight rank-one height/Kummer fibers.
- New delta: determine whether the supplied all-order proof summary certifies all 52 applications, or only the eight unconditional replacement cases.
- Value: this changes the proof status of a substantial part of the 968-fiber theorem.
- Prune if: the companion proof gives a chart-independent lemma whose hypotheses are verified for all 52 applications. Then close this issue and move to certificate-level checks.

## Primary-source findings

The arXiv HTML version states:
1. The coefficient bound is asserted on every accepted chart: v_p(coeff_N rho) >= -4 - 2 floor(log_p(N+1)).
2. Its derivation is deferred to the companion file proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md.
3. Section 3 says 44 of the final 120 fibers use variants of Proposition 5.
4. Table (14) lists eight further rank-one height/Kummer fibers.
5. Proposition 5 requires rank/torsion/Kummer/component data, complete bad-prime target sets, and exhaustive good-prime disk calculations. The tail bound underwrites the terminal congruence test.

Source: https://arxiv.org/html/2609.14526 (v1), §3, Proposition 5, Tables (10), (14).

## Supplied proof-summary coverage

The user's supplied summary gives detailed all-order and finite-precision claims for the eight rank-one fibers:
(38,29), (41,18), (64,49), (64,55), (73,64), (74,3), (92,13), (100,59).

It describes rank-one pairs B,C and exact alpha scalars; the formal differential identity and claimed coefficient bound; ordinary-prime chart families including finite, branch, zero, and infinity charts; primary and independent expansions; and the p^20 tail and terminal-state checks.

However, that summary does not explicitly enumerate the 44 Table (10) applications, identify their distinct rho-functions/chart families, or show that the same alpha-valuation and chart-integrality hypotheses hold for each one. This is a scope mismatch between the supplied summary and the paper's stated global use of the lemma. It is not evidence of a mathematical error: the full companion proof may prove a general lemma that automatically covers them.

## Exact next audit

Do not rederive the formal-group estimate. Extract from the companion proof:
1. Is the tail lemma stated for arbitrary split elliptic quotient pairs / arbitrary accepted charts, or only the eight named rank-one rows?
2. What are its explicit hypotheses on p, ordinary reduction, local model, chart parameter, alpha valuations, and formal centers?
3. For every one of the 44 Table (10) fibers, which Proposition 5 variant is used, which rho-function is tested, and where are those hypotheses verified?
4. Are finite-degree coefficient precision and the all-order tail handled separately for all those variants?
5. If the 44 variants use different functions (for example genus-three/CM bridge or direct genus-five calculation), does the same coefficient estimate apply unchanged, or is there a separate lemma?

A compact coverage matrix (fiber, variant, rho form, p, charts, alpha bound, finite precision certificate, tail lemma reference) would settle this without recomputing arithmetic.

## Decision

**Keep this path.** It has a precise potential contribution: a proof-scope audit of a load-bearing uniform lemma. It is more valuable than repeating algebra or expanding coefficient samples.

**Prune immediately** if the companion proof contains a general theorem plus a complete hypothesis table covering all 52 applications. In that case, the next worthwhile task is to audit one nontrivial Table (10) application end-to-end, not continue debating the tail-bound scope.

## Epistemic status

- Independently checked against the paper: the 44 + 8 split and the stated universal accepted-chart tail estimate.
- Supplied by the user: detailed proof summary for the eight unconditional replacement fibers.
- Not independently checked: the companion proof file itself, the exact all-52 hypothesis coverage, or the source-level certificate records.
