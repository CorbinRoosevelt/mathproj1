# Literature provenance and anti-rediscovery policy

Date: 2026-12-08

## Executive correction

Several lines pursued in the independent audit are established mathematics, not new discoveries. The work should be presented as an audit/adaptation to Cipollini's specific 968-fiber computation, not as rediscovery of p-adic sigma theory or general p-adic height coefficient bounds.

The immediate research priority is to read and audit the actual companion proof
`proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md` and its referenced source routines, then identify only the precise gap not already settled there or in the literature. Do not independently rebuild standard machinery unless the package proof is absent, incorrect, or fails to cover a specific hypothesis.

## Provenance table

| Work in this project | Status in prior literature | What is specific here |
|---|---|---|
| Mazur–Tate p-adic sigma function, integrality, and multiplication/division-polynomial identities | Established. Mazur–Stein–Tate (2006), Harvey (2008), and the standard formal-group theory. | Matching the exact model/differential and routine used by this companion package. |
| Residue-disk local-height expression using sigma divided by a division polynomial | Established explicitly by Bianchi (2020), §4.1, equation (11), with the reduction-order choice of m. | Checking the hypotheses and chart pullbacks for Cipollini's particular genus-five fiber and accepted primes. |
| Coefficient losses from log of an integral unit and formal-group logarithm | Elementary consequences of the logarithm series and standard integral formal-group theory. Not a new general theorem. | Applying these bounds to the exact expression rho(T), including its constants, charts, and scalar prefactors. |
| General coefficient bound for p-adic height coordinates in geometric quadratic Chabauty | Established in Duque-Rosero–Hashimoto–Spelier (2023), Proposition 5.2, with an explicit geometry-dependent constant. | Whether Cipollini's rho is covered by that theorem after the correct coordinate scaling and constant calculation. This comparison has not been completed. |
| Exact finite-field point counts and reduction orders for (38,29), p=11,13 | Routine finite computation, not a new conceptual result. | The particular support and order tables for this fiber, as reproduced by the project checker. |
| The four alpha valuations for the two quotient generators at p=11,13 | Not computed in this project. No new result. | This is the outstanding arithmetic input, but the companion proof/archive must be inspected first to see whether it already records the values or a stronger lemma. |
| A conditional all-order proof for the particular rho expression | Not yet an unconditional result. Its ingredients are established; the current write-up is an adaptation assembled from them. | Potentially useful only if it proves a hypothesis the companion derivation does not already establish, or exposes a genuine gap. |

## Literature to treat as prior art

1. B. Mazur, W. Stein, J. Tate, *Computation of p-adic Heights and Log Convergence* (2006), especially the integral p-adic sigma construction and its computational treatment.
2. D. Harvey, *Efficient Computation of p-adic Heights* (2008), for the practical sigma-function algorithm and height conventions.
3. F. Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, Algebra & Number Theory 14 (2020), §2.1.2 and §4.1, especially equation (11), for the residue-disk sigma/division-polynomial formula.
4. J. Duque-Rosero, S. Hashimoto, P. Spelier, *Geometric quadratic Chabauty and p-adic heights*, Expositiones Mathematicae 41 (2023), Proposition 5.2, for a general coefficient lower bound on p-adic height-coordinate power series with an explicit constant.
5. Naskręcki–Verzobio, *Common valuations of division polynomials* (2025), for the pointwise division-polynomial/local-height valuation identities. These identities should not be mistaken for a coefficientwise bound on a varying analytic family without an additional argument.

## Archive-first procedure

The public GitHub repository `mrricky22/968-fibers` currently exposes exactly one root item: `968_fiber_package.zip` (90,276,716 bytes). The root contents endpoint lists no source directory; direct requests for `proofs/` and `00_COMMON/` return 404 because those paths are inside the ZIP, not repository paths. Thus the earlier statement that the proof file is not individually exposed is confirmed. This does **not** mean the ZIP's internal proof is absent.

Next work should be archive-first:

1. Obtain the exact package contents (or the specific proof/source files from the archive) and inspect `proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md` before doing further independent derivations.
2. Trace every lemma used by that proof to its source: the exact Sage/Magma routine, generator data, local chart definitions, differential normalization, and precision assertions.
3. Build a dependency map: which claims are standard citations, which are package-specific lemmas, and which are certified computations.
4. Compare the package proof to Bianchi's equation (11) and Duque-Rosero–Hashimoto–Spelier Proposition 5.2. Reuse the strongest applicable theorem directly; only prove a custom lemma where their hypotheses do not apply.
5. If the companion already contains certified alpha values or a uniform scalar lemma, audit those rather than recomputing the values from scratch.
6. Keep any independent (38,29) calculations as cross-checks, not as the primary route, unless a concrete inconsistency is found.

## Novelty assessment

No new general p-adic height or sigma-function theorem has been established in this project. The finite-field tables are fiber-specific computations. The possible original contribution is a rigorous, independently checkable bridge from established local-height and coefficient theorems to the exact rho-series and charts in Cipollini's package—or a concrete counterexample to one of its hypotheses. That contribution remains conditional and incomplete.

The prior research notes should be read in this light. In particular, docs/34 is an attempted specialized proof, not a claim that the sigma identities or logarithmic coefficient losses are new.
