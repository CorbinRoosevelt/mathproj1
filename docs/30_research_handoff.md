---
title: "Perfect Cuboid Research — Clean Continuity Handoff"
subtitle: "Research state, mathematical map, evidence levels, and next actions"
date: "8 December 2026"
---

# Purpose

This document is intended to seed a fresh ChatGPT research conversation. It is a navigation aid, not a proof and not a substitute for checking the live repository. The perfect cuboid problem remains open: no example is known, and nonexistence has not been proved.

**Important notation policy for this handoff:** mathematical expressions are written as plain-text code blocks, not TeX. This is deliberate: the previous PDF build failed because Pandoc interpreted TeX fragments in prose as math mode. Keep future edits in this plain-text style unless the PDF pipeline is separately tested with a dedicated math renderer.

# Current-state orientation (read this before the chronological route notes)

This section is the compact entry point for a new research session. The detailed source of truth is
`docs/20_status.md`; this handoff is a map, not a replacement for its proofs and qualifications.
The global perfect-cuboid problem remains open: no perfect cuboid is known, and this repository
does not prove nonexistence.

## The project's central framework

The foundational verification in `docs/01_verification_report.md` rebuilds the arithmetic funnel
from the prior handoff, including the Q(i) twist-class dictionary, local-solvability stage,
Fermat layer, level-2 descent, mirror certificate, and symbolic Kummer-class calculation for
E_s[8]. It also audits the non-isogeny theorem and the unramified rational-curve reduction.
The current status document formulates the central geometric/arithmetic viewpoint as a parameter
surface B built from compatible 8-torsion/Kummer data. Do not mistake the extensive verified
reductions for a solution of the remaining rational-point problem.

The current status document distinguishes:
- **Proved/independently checked statements:** the exact claims and scope are listed in
  `docs/20_status.md` and supported by `docs/01_verification_report.md` and numbered source notes.
- **Conditional route:** Lang's conjecture together with the Stoll–Testa/Kani Q7.5 statement gives
  a finiteness route, but the condition is not established here and this route does not decide
  existence.
- **Unconditional bottleneck identified by the current approach:** finiteness is reformulated as
  a uniform bound on the prime support of the twist class (SC). This is a diagnosis/reformulation,
  not a theorem that every conceivable proof must pass through SC.
- **Finite computations and bounded-family exclusions:** valuable evidence and certified
  exclusions where documented, but not a uniform theorem for all parameters.

## Major current result: the auxiliary genus-five curve

Do not resume from the older, abbreviated genus-five summary later in this handoff without first
reading `docs/20_status.md` and `docs/26_finite_length_routes.md`, especially §§2.11–2.48.
The current documented structure includes:

- A corrected order-four translation lift and reciprocal lift, yielding the D8 × C2 symmetry
  and a five-elliptic decomposition of the genus-five Jacobian.
- A rational diagonal model with an elementary-abelian sign subgroup, five rational branch values,
  ten rational conics, and a rational 2-isogeny kernel isomorphic to (Z/2)^5.
- Explicit normalized étale double-cover models for all 31 nonzero kernel classes, and a
  biquadratic extension containing the quartic étale algebras in the Stoll covering construction.
- A generic function-field rank-zero result for the genus-five Jacobian over Q(r) and Q(i)(r).
  This is **not** a bound on every rational specialization: specialized fibers can acquire rank.
- A non-branch rational point has non-torsion projection to E1, forcing a specialization rank
  jump of at least two in the stated setting. This does **not** establish the rank-nine threshold
  or exclude a cuboid.
- One representative Stoll Case-1 cover meets its generic rank threshold; a representative
  Case-2 cover fails it generically. Other Selmer cosets and uniform specialization control remain
  unresolved. The per-fiber Dem'yanenko–Manin alternative is also fiber-dependent.

These are structural and generic arithmetic advances, not a global nonexistence proof. Preserve
the distinction between function-field generic rank, specialized rational rank, and geometric
rank; the status document explains the different claims.

## Other active elliptic-curve work and literature boundary

The pair quotients and fifth quotient E_B are useful but must not be counted as independent rank
factors when they are isogenous. Cipollini's preprint already uses E_B for rank-zero exclusions
on two fibers; the eight terminal rank-one height/Kummer fibers do not report E_B's rank.
The eight E_* terminal fibers and their possible 2-Selmer/rank certificates remain a targeted
open audit. See `docs/26` §§2.40–2.48 and `docs/02_literature.md`.

The congruent-number-curve connection and common-positive-twist rigidity are recorded in
`docs/29_quarter_triangle_external_audit.md`. The common-twist theorem removes a shared
squareclass under its hypotheses; it does not rule out independently twisted equations.
The quarter/Gaussian norm identity checked so far is redundant, while the
conjugated/unconjugated Gaussian comparison remains open.

## Required read-in order for a fresh assistant

Follow `docs/27_research_operating_system.md` rather than treating this handoff as the whole
project. Begin with its **Quick start: how to conduct the next research session** and
**The search principles that matter most here**; use its full decision loop and detailed
protocol when choosing and developing a direction. The prescribed order is:

1. `docs/20_status.md` — current mathematical state, qualifications, and bottlenecks.
2. `docs/27_research_operating_system.md` — research method and decision loop.
3. `docs/16_failure_modes_filter.md` — tested failure mechanisms; not a blacklist.
4. `docs/28_route_map.md` — conservative map of literature and routes.
5. `docs/29_quarter_triangle_external_audit.md` — current external Lean/congruent-curve lead.
6. `docs/17_idea_ledger.md` — prior predictions, outcomes, and retrospectives.
7. `docs/01_verification_report.md`, `docs/26_finite_length_routes.md`, and the relevant
   numbered derivations, scripts, tests, and primary literature for the proposed task.

Read `README.md` for the computational architecture and dependencies. In particular, the
Python funnel, scripts, and tests are part of the research record, not merely ancillary files.
Do not claim a computation, Lean theorem, build, or CI check succeeded unless its reproducible
artifact and successful run are actually present. The external Lean repository is a research lead,
not a dependency or a locally verified build of this project.

## Immediate research priorities

1. Revalidate branch head, working tree, recent commits, workflow runs, scripts, and primary-source
   versions before relying on this snapshot.
2. Continue the finite-length question: seek a genuinely uniform compression, rather than a
   growing list of individually excluded fibers.
3. Audit Cipollini's companion scripts to determine exactly whether the eight terminal
   height/Kummer computations already include E_B information.
4. Establish rigorous rank/2-Selmer upper-bound certificates for the eight E_* terminal fibers,
   while checking isogeny and Kummer dependence.
5. Continue the Stoll covering-collection arithmetic only with explicit attention to the
   surviving Selmer classes and the uniform-specialization gap.
6. Formalize the fourth pair-descent map only after stating all hypotheses, degeneracies, and
   the exact strengthening it would provide; it is not a new independent elliptic factor.
7. Revisit the Gaussian route only for a genuinely new invariant, not the already-redundant
   norm identity.

For every next result, label whether it is a proof, a formalized source claim, a successful Lean
build, CI evidence, a finite computation, a conditional theorem, or a conjectural strategy.
Record exact hypotheses and the remaining gap. Never promote a generic result to a uniform
specialization theorem.

# 1. The problem and base parametrization

Find positive integers a,b,c,x,y,z,w satisfying:

```text
a^2 + b^2 = x^2
a^2 + c^2 = y^2
b^2 + c^2 = z^2
a^2 + b^2 + c^2 = w^2
```

A standard primitive Pythagorean parametrization is:

```text
U = m^2 - n^2
V = 2mn
W = m^2 + n^2
gcd(m,n) = 1
m,n have opposite parity
U^2 + V^2 = W^2
```

The project studies rational/integer parameters T for which T^2+U^2, T^2+V^2, and T^2+W^2 are squares, together with related squareclass, twist, elliptic-curve, and height conditions. These are tools for organizing constraints, not a solution.

# 2. Repository and live-state instructions

- Repository: https://github.com/CorbinRoosevelt/mathproj1
- Working branch: `ccr-92cf07cd-v02ct4`
- The handoff source is `docs/30_research_handoff.md`.
- Recheck the live branch head, recent commits, open issues/PRs, and workflow runs before relying on any snapshot below.

Read these project documents first:

1. `docs/20_status.md`
2. `docs/26_finite_length_routes.md`
3. `docs/27_research_operating_system.md`
4. `docs/28_route_map.md`
5. `docs/29_quarter_triangle_external_audit.md`
6. `docs/17_idea_ledger.md`

Do not assume this list is exhaustive. Search the repository, archives, and companion scripts by equations, curve models, parameter pairs, and explicit map formulas—not only by project title.

## Evidence standards

Keep these categories separate:

- Mathematical proof, with exact hypotheses.
- Lean source code.
- Successful local Lean build.
- Successful CI run, including which job and commit.
- Finite computation, with reproducible script/certificate.
- Literature and novelty audit.

None of these automatically implies the others. A source scan is not a build. A finite search is not a uniform theorem. An isogeny is not a new independent rank factor. A workflow failure in documentation generation is not evidence of a Lean compilation failure.

# 3. Elliptic curves and the fifth quotient

The project studies pair curves for (U,V), (U,W), and (V,W), along with models E_A and E_B. Do not count these as independent rank contributions without checking isogenies and the actual Jacobian decomposition.

The fifth quotient is:

```text
E_B: Y^2 = R(R + U^4)(R + V^4)
```

It is 2-isogenous to:

```text
E_*: y^2 = x(x + (2UV)^2)(x + W^4)
```

Set A=2UV and B=W^2. Then E_* has the form:

```text
y^2 = x(x + A^2)(x + B^2)
```

Isogenous elliptic curves over Q have the same Mordell-Weil rank. E_* is an alternative model of E_B, not an independent rank factor.

## Eight terminal fibers and E_* parameters

The following parameter values were tabulated in the project. Their E_* / E_B ranks were not certified in the audited state summarized here. Do not infer ranks from these numbers.

| (m,n) | A = 2UV | B = W^2 |
|---|---:|---:|
| (38,29) | 2,658,024 | 5,221,225 |
| (41,18) | 4,005,864 | 4,020,025 |
| (64,49) | 21,262,080 | 42,211,009 |
| (64,55) | 15,079,680 | 50,708,641 |
| (73,64) | 23,042,304 | 88,830,625 |
| (74,3) | 4,854,696 | 30,085,225 |
| (92,13) | 39,683,280 | 74,528,689 |
| (100,59) | 153,848,400 | 181,737,361 |

**Highest-value immediate computation:** obtain rigorous rank or 2-Selmer upper-bound certificates for these eight E_* curves. Rank zero would exclude a fiber. A proven rank-one upper bound may yield an additional scalar height equation. A mere rank lower bound or a point found on the curve does not exclude a fiber. Save scripts and independently checkable certificates.

# 4. Uniform fourth pair-descent map

Suppose rational quantities satisfy:

```text
R^2 = M^2 + U^2 e^2
S^2 = M^2 + V^2 e^2
H^2 = M^2 + W^2 e^2
W^2 = U^2 + V^2
```

Define:

```text
M* = U V W^2 e^2
e* = M H
R* = U V (2M^2 + W^2 e^2)
H* = W^2 R S
```

Then the derived identities are:

```text
(M*)^2 + (2UV)^2 (e*)^2 = (R*)^2
(M*)^2 + W^4 (e*)^2 = (H*)^2
```

The second identity follows from:

```text
R^2 S^2
 = (M^2 + U^2 e^2)(M^2 + V^2 e^2)
 = M^2 H^2 + U^2 V^2 e^4
```

This gives a uniform rational-solution implication to the pair (2UV,W^2), subject to precise nondegeneracy hypotheses. It is an algebraic descent target. Since the corresponding elliptic curve is isogenous to E_B, do not present it as an independent elliptic rank factor.

Next proof obligations:
- Formalize the map in Lean with exact hypotheses.
- Handle zero and degenerate cases explicitly.
- Prove both identities, not merely test examples.
- Add tests for the eight terminal parameter pairs.
- Determine whether the image condition genuinely strengthens the known descent.

# 5. Divisors and heights

In the genus-five model under discussion, the three pair maps and E_A pull back elliptic origins to D_infinity, while the fifth quotient pulls its origin back to D_zero. The function divisor is:

```text
div(T) = D_zero - D_infinity
```

Thus D_zero and D_infinity are linearly equivalent. Compatible global height functions differ by bounded terms.

Under the local Weil-function convention lambda_div(f),v = -log|f|_v, the fifth-versus-pair local correction is:

```text
-log|T(P)|_v + O_v(1)
```

This is a height bridge, not automatically an independent p-adic equation. The key next obligation is to construct the actual height/Kummer state and prove that the new condition is independent of existing ones rather than a reformulation.

For every proposed transformation, audit: symmetry, dimension/genus, rank, torsion, local conditions, squareclasses, heights, Kummer maps, and whether the map is invertible, finite-to-one, a quotient, an isogeny, or only a reparameterization.

# 6. Common twist rigidity

The external TwistRigidity work gives a rational descent statement: a common positive rational squareclass shared by four sums of a rational triple must be trivial.

A project corollary is:

If U^2+V^2=W^2 and T^2+U^2, T^2+V^2, and T^2+W^2 all lie in one positive rational squareclass k, then k is trivial.

Scope limitations:
- This does not show that independently twisted equations have trivial twists.
- It does not bound the relevant elliptic ranks.
- It does not exclude rational points on the untwisted genus-five curve.
- Inspect the exact Lean theorem and hypotheses before relying on it.

External Lean repository: https://github.com/yachi/lean-playground

Previously inspected snapshot: commit `fa9f1abf44db835b54667120a3c545a7eb2c30e7`.

Relevant files:
- `LeanPlayground/PerfectCuboid/FiberList.lean`
- `LeanPlayground/PerfectCuboid/Kubert.lean`
- `LeanPlayground/PerfectCuboid/TwistRigidity.lean`
- `LeanPlayground/PerfectCuboid/TwistTwo.lean`
- `LeanPlayground/PerfectCuboid/QuarterCharacters.lean`

No sorry/admit/axiom was found in the two inspected files TwistRigidity.lean and TwistTwo.lean. That source scan does not establish a successful build of the external repository. The commits adding the 91-fiber list and fifth-quotient isogeny had cancelled CI runs; later runs did not rebuild unchanged files. Treat this as source-level/manual audit, not CI-certified theorem, unless reverified.

# 7. Finite-fiber data and literature checkpoints

The external README reports 91 finite fiber exclusions:
- 41 via (V,W)
- 21 via (U,W)
- 24 via (U,V)
- 2 via the fifth quotient's isogenous pair (2UV,W^2)
- 3 via the fifth quotient itself

It also reports PARI/GP rank zero for the Kubert/fifth quotient on 112 of 331 Pythagorean fibers with m <= 40. These are finite computations/exclusions, not a uniform theorem. Overlap with Cipollini's 968 fibers has not been independently audited.

Direct fifth-quotient cases listed externally: (m,n)=(14,5), (30,7), (39,38).

Isogenous pair cases: (19,2) and (31,12), with respective (2UV,W^2) values:
- (54264,133225)
- (1215696,1221025)

Cipollini preprint: https://arxiv.org/abs/2609.14526

The previously inspected version explicitly uses E_B for rank-zero exclusions at (m,n)=(80,33) and (94,93), with higher 2-isogeny descent, torsion checks, and a 3-adic valuation argument. This corrects an earlier mistaken impression that the fifth quotient was absent from terminal exclusions.

Eight rank-one height/Kummer fibers displayed in the paper:

```text
(38,29), (41,18), (64,49), (64,55),
(73,64), (74,3), (92,13), (100,59)
```

The displayed rank-one table does not state the E_B rank on these eight. Inspect the paper's companion scripts and determine exactly what “full-five 2-descent” includes before counting any fifth-quotient Kummer information as new. Avoid double-counting.

# 8. Quarter-triangle / Gaussian route audit

A checked identity is:

```text
W1 = (e+a)(g+e)(d+a)(g+d)
2W1 = (de+ag)(a+d+e+g)^2
```

In the quarter case, de+ag=2 k1 m^2, hence:

```text
W1 = k1 m^2 (a+d+e+g)^2
```

This squareclass consequence follows from elementary identities already in the setup; it is not an independent obstruction. Gaussian factorization remains a useful encoding, but the norm calculation recovers existing relations.

The conjugated/unconjugated Gaussian-product comparison remains unresolved. Do not discard the whole Gaussian route; only the checked norm/squareclass consequence has been shown redundant.

# 9. Route status and remaining work

| Route | Established in the audited notes | Still open |
|---|---|---|
| Pair elliptic quotients | Useful maps and finite rank-zero exclusions | Uniform control of all fibers; verify independence |
| Fifth quotient E_B | Explicit model and 2-isogenous pair model | Rank/Selmer certificates on eight terminal fibers; determine whether prior descent already includes it |
| Fourth pair descent | Uniform algebraic identities | Lean formalization, exact hypotheses, terminal tests, genuine-strength assessment |
| Heights/divisors | Divisor relation and bounded global height bridge | Independent Kummer/height condition, not another coordinate description |
| Common twist rigidity | Common positive rational squareclass is trivial under stated setup | Broader independently twisted setting and global obstruction |
| Quarter/Gaussian | Exact norm identity and audit of one redundant consequence | New invariant from conjugated/unconjugated products |
| Finite fiber tables | Reported external finite exclusions/computations | Independently verify certificates and overlap; derive uniform finite reduction |

# 10. Prioritized next actions

1. Revalidate the live state: branch head, docs, commits, issues/PRs, archives, companion scripts, and CI.
2. Diagnose the eight E_* curves. Prioritize rigorous rank-zero or 2-Selmer upper-bound certificates; preserve scripts and certificates.
3. Inspect Cipollini's companion scripts. Establish whether “full-five 2-descent” already contains E_B Kummer conditions.
4. Audit overlap between the 91 external exclusions and Cipollini's 968 fibers.
5. Formalize the fourth pair map in Lean, including all nondegeneracy hypotheses and zero cases.
6. Compare the actual E_B/E_* height and Kummer data against the existing two rank-one height equations. Test independence explicitly.
7. Seek a uniform finite reduction: a theorem reducing all possible cuboids to a finite certified set, not an indefinitely growing list of individually eliminated parameters.
8. Revisit Gaussian work only if a new invariant can be extracted. The checked norm consequence is redundant, but the conjugated/unconjugated comparison remains open.

# 11. Research operating rules

For every claimed result, record:
- Exact hypotheses.
- Proof source.
- Lean formalization status.
- Exact successful build/CI status and commit.
- Computational certificate and reproducibility.
- Literature/prior-art status.
- Remaining gap.

For every transformation, ask what it preserves and what it reduces. A useful transformation should remove a real obstruction: fewer independent variables, lower genus/rank, a stronger invariant, a smaller certified search, a usable descent, or a stronger theorem.

Keep small falsifiable checkpoints. Re-derive identities; check signs, conjugations, and degenerate cases. Computation is an error detector, not a proof. Avoid infinite case-by-case strategies when a finite-length theorem may exist. Do not optimize one productivity metric at the expense of mathematical judgment. Do not discard a route unless its exact family and hypotheses have been rigorously shown impossible.

# 12. Useful links

- Main repository: https://github.com/CorbinRoosevelt/mathproj1
- Working branch: https://github.com/CorbinRoosevelt/mathproj1/tree/ccr-92cf07cd-v02ct4
- Finite-length routes: https://github.com/CorbinRoosevelt/mathproj1/blob/ccr-92cf07cd-v02ct4/docs/26_finite_length_routes.md
- Research operating system: https://github.com/CorbinRoosevelt/mathproj1/blob/ccr-92cf07cd-v02ct4/docs/27_research_operating_system.md
- Route map: https://github.com/CorbinRoosevelt/mathproj1/blob/ccr-92cf07cd-v02ct4/docs/28_route_map.md
- Quarter-triangle audit: https://github.com/CorbinRoosevelt/mathproj1/blob/ccr-92cf07cd-v02ct4/docs/29_quarter_triangle_external_audit.md
- External Lean repository: https://github.com/yachi/lean-playground
- Cipollini preprint: https://arxiv.org/abs/2609.14526

---

**Handoff principle:** inherit the repository's evidence, not the previous assistant's confidence. Recheck mathematics, archives, code, and CI before extending any claim.


# 13. Dec 8, 2026 snapshot supplement: central formulation and global frontier

This supplement makes several high-value facts explicit for a fresh assistant. It does not replace the detailed derivations in the linked source files. Treat `docs/20_status.md`, `docs/26_finite_length_routes.md`, and the numbered proofs as authoritative when checking any claim.

## 13.1 Central Q(i) / compatible 8-torsion formulation

The foundational arithmetic setup is not merely the Pythagorean parametrization in §1. The current project formulation is:

- A perfect cuboid is equivalent to a parameter s in the Gaussian rational field Q(i), away from the nine excluded mirror loci, for which the Kummer classes of s, s squared plus 1, and s squared minus 1 agree with the corresponding classes for the complex conjugate of s.
- Equivalently, the associated Legendre curves (E_s) and `\bar E_s`, each with full rational 4-torsion, have compatible 8-torsion: `E_s[8]\cong\bar E_s[8]` with the specified compatibility.
- The parameter surface is `B\cong(X(8)\times X(8))/\Delta(\mathbb Z/2)^3`, a simply connected surface of general type with `q=0`.

The exact definitions, excluded loci, and equivalence proof are in `docs/01_verification_report.md` and the numbered source notes; do not reconstruct them from this summary alone. The current status records Theorem D (non-isogeny of `E_s` and `\bar E_s`), the isogeny-locus and unramified-rational-curve reductions, and the level-8 trace-depth result. These are substantial reductions, not a solution of the rational-point problem.

## 13.2 The actual global bottleneck: twist-prime support

The current status identifies unconditional finiteness with the condition called SC: a uniform upper bound on the prime support of the twist class. This is a reformulation/diagnosis of the obstruction in the current framework, **not** a theorem that every possible proof must establish SC.

The twist dictionary in the status notes places the support of the relevant class among primes dividing the specified gcd expression (see `docs/20_status.md`, “Twist dictionary”). The research target is to bound that support uniformly from above. Per-twist, per-(S), per-group, fixed-factorization, and fixed-fiber finiteness do not suffice when the data defining those sets can grow with the putative cuboid.

The conditional finiteness route is separate: Lang's conjecture together with Stoll–Testa Q7.5 / Kani's modular-or-cuspidal statement would give finiteness, but the needed condition is not proved here and this route does not decide existence. The finite Q7.5 reduction on the rational surface is a side problem, not a cuboid-existence decision.

## 13.3 Genus-five route: precise rank distinctions and latest arithmetic

The genus-five auxiliary curve (C_T) has the documented five-elliptic decomposition
```
J(C_T) ~_Q E_A × E_1 × E_1^(-1) × E_2 × E_2^(-1).
```
The rational 2-isogeny kernel has structure `(\mathbb Z/2)^5`; its ten rational conic classes generate it, and all 31 nonzero kernel classes have explicit normalized étale double-cover models. The quartic étale algebras in the Stoll construction lie in the single biquadratic extension `\mathbb Q(i,\sqrt\kappa)` per parameter.

The later function-field calculation is stronger and more nuanced than simply saying “generic rank zero”:
- `\operatorname{rk}E_j(\mathbb Q(r))=\operatorname{rk}E_j^{(-1)}(\mathbb Q(r))=0` for (j=1,2).
- The (E_A) elliptic surface has geometric Mordell–Weil rank zero by the recorded Shioda–Tate calculation.
- Consequently `\operatorname{rk}J(C_T)(\mathbb Q(r))=\operatorname{rk}J(C_T)(\mathbb Q(i)(r))=0`.
- The full geometric rank over `\overline{\mathbb Q}(r)` is nevertheless eight. Do not conflate arithmetic generic rank with geometric generic rank.

A non-branch rational point with 0 < r < 1 has non-torsion projection to E1, forcing at least a two-unit specialization rank jump over Q(i). This does not establish the rank-nine threshold needed for the Dem'yanenko–Manin alternative, does not bound all specialized ranks, and does not exclude a cuboid.

For the Stoll covering collection, the representative Case-2 cover fails the strict generic rank-`<4` condition; the (P_0)-normalized Case-1 cover meets it with generic rank two, but other Selmer cosets remain unranked. Even successful per-fiber Chabauty or Dem'yanenko–Manin computations are not a global argument without uniform specialization/height control. Full derivations and qualifications: `docs/26_finite_length_routes.md`, especially §§2.18–2.48.

## 13.4 Master-tuple / finite-length literature frontier

The finite-length audit in `docs/26_finite_length_routes.md` records a structural master-tuple representation for every primitive Euler brick (Peschmann, arXiv:2604.28072v1, Theorem 2.4), and a global conjectural obstruction E1 in the resulting master-tuple variables. E1 would rule out all cuboids if proved, but remains conjectural; checking finite data or each fixed fiber is not enough. The audit also records exact gcd refinements of the two Gaussian representations, while explicitly declining novelty claims.

Cipollini, arXiv:2609.14526, claims bounded-family elimination through the 968 master-tuple fibers with m <= 100, but its load-bearing p-adic height-sieve tail estimate is deferred to a companion proof file and requires independent audit. Even if correct, it leaves m >= 101. Do not present this as a global nonexistence result.

The multivariate Chebyshev test has one independent real-geometric compatibility equation, not three: the three body-diagonal triangle equations collapse to (a^2+b^2+c^2=g^2). The prime-power monic-polynomial mechanism therefore does not directly generalize to multiple prime factors. A useful extension would need a new arithmetic divisibility/height argument giving uniform denominator, prime-support, or height control.

## 13.5 Congruent-number configuration and common-twist cleanup

The current Dec 8 status records an equivalence between a positive configuration on a congruent-number curve and a rational perfect cuboid, with the converse attributed to Paulsen–West, Proposition 3.1 (as cited by Asiryan, arXiv:2610.10643v1). The external Lean source `TwistRigidity.lean` supplies an elementary descent for triviality of a **common** positive rational squareclass under its stated four-sum hypotheses. This removes a common-twist bookkeeping condition in the congruent-number passage.

Scope is essential: it does not trivialize three independently chosen twists, prove a rank bound, or rule out rational points on the genus-five curve. The external source snapshot previously inspected is commit `fa9f1abf44db835b54667120a3c545a7eb2c30e7`; a source scan finding no `sorry`/`admit`/`axiom` is not evidence of a successful Lean build or CI run. See `docs/29_quarter_triangle_external_audit.md` and the external repository for exact statements and proof status.

## 13.6 Recommended first-session decision

Do not begin by extending a finite list of excluded fibers. First revalidate the live branch, source versions, companion scripts, and CI. Then choose a task that could change the global bottleneck:

1. Audit the companion proof/scripts for Cipollini's 968-fiber tail estimate and the exact role of the fifth quotient.
2. Test whether the master-tuple E1 formulation admits a uniform height/discriminant or prime-support bound.
3. Continue Stoll arithmetic only if it attacks the surviving Selmer classes **and** has a credible uniform-specialization mechanism.
4. Keep the eight (E_*/E_B) terminal fibers as a bounded, independently checkable subtask, not as the main global strategy.
5. Preserve the distinction between proved theorem, source-level Lean formalization, successful build/CI, finite computation, conditional implication, and conjecture.

The project's actual global bottleneck is uniform compression of unbounded arithmetic data. Any proposed route should state exactly which unbounded quantity it controls and why the control is uniform.

## 13.7 A second, distinct genus-five curve: the master Pythagorean fiber

**Do not conflate the two genus-five curves.** The curve C_T in §§2.11–2.37 is the auxiliary order-four Kummer cover used in the Stoll/Chabauty analysis. The curve C_{U,V,W} in §§2.38–2.48 is the master Pythagorean fiber used in Cipollini's height/Kummer sieve. They are different constructions, with different maps, elliptic factors, and rank statements.

For a primitive Pythagorean triple U,V,W, the master fiber is:
```
C_{U,V,W}: y_U^2=T^2+U^2,
             y_V^2=T^2+V^2,
             y_W^2=T^2+W^2.
```
Its Jacobian has five elliptic quotient factors:
```
J(C_{U,V,W}) ~_Q E_UV × E_UW × E_VW × E_A × E_B,
E_ij: y^2=x(x+d_i^2)(x+d_j^2),
E_A:  y^2=(x+U^2)(x+V^2)(x+W^2),
E_B:  y^2=x(x+U^4)(x+V^4).
```
The fifth factor E_B is the elliptic quotient of the genus-two triple branch. It is 2-isogenous to:
```
E_*: y^2=x(x+(2UV)^2)(x+W^4).
```
This is an alternate model of the same rank, not a sixth independent factor.

**Generic rank facts and the pointwise rank-five obstruction.** The current audit records:
- E_A has generic rank one over Q(t), with a known non-torsion section.
- E_UV has generic rank zero over Q(t), although its geometric rank is two.
- E_UW, E_VW, and E_B have geometric generic rank zero by Shioda–Tate.
- Hence J(C_{U,V,W}) has arithmetic generic rank one over Q(t), rank two over Q(i)(t), and geometric generic rank four.

A nondegenerate rational point with T>0 forces positive rank on all five specialized factors. For the three pair factors, the point is 2-divisible and the published order-eight criterion plus Fermat's descent rules out torsion. The fifth projection to E_B is 2-divisible and non-torsion by the exact C2 × C8 torsion analysis; equivalently, the isogenous E_* projection is non-torsion. The E_A factor has a known non-torsion point on every primitive fiber, independently of whether the candidate's own projection is torsion.

The resulting uniform conditional statement is:
```
If C_{U,V,W}(Q) has a point with T>0, then
rank J(C_{U,V,W})(Q) >= 5 = genus(C_{U,V,W}).
```
Thus classical Chabauty–Coleman on the full genus-five Jacobian cannot exclude a fiber that actually contains a candidate. This does not rule out elliptic Chabauty, quadratic Chabauty, covering methods, or p-adic height sieves. The strategic opportunity is simultaneous specialization rank jumps in four generically rank-zero factors; whether the five p-adic height constraints are independent is open. Full proof and prior-art caveats: docs/26_finite_length_routes.md §2.44 and docs/28_route_map.md.

## 13.8 Fifth quotient, fourth pair descent, and height dependence

The fifth quotient is not merely a theoretical model. Cipollini explicitly uses E_B for rank-zero exclusions at (m,n)=(80,33) and (94,93). The eight rows
```
(38,29), (41,18), (64,49), (64,55),
(73,64), (74,3), (92,13), (100,59)
```
remain the target for rigorous E_B/E_* rank or 2-Selmer upper bounds. Their ranks were not certified in the audited project state. The companion scripts must be checked before counting a fifth Kummer condition as independent of the existing full-five descent.

The fourth square-distance map is explicit: a nondegenerate solution for (U,V,W) produces one for (2UV,W^2). This is the square-distance form of the 2-isogeny to E_*, so it is a useful additional pair-curve attack but not an independent elliptic rank factor. See §4 and docs/26 §§2.46–2.47 for formulas and degeneracy obligations.

All five elliptic maps pull back the identity divisors to linearly equivalent divisors: four to D_infinity, and E_B to D_0, with
```
div(T) = D_0 - D_infinity.
```
Consequently the five pulled-back height functions differ by bounded terms on a fixed fiber. The local correction for the fifth-versus-pair comparison is minus log absolute value of T(P), plus O_v(1). This makes the fifth map eligible for the height framework, but it does not automatically create an independent p-adic equation. One needs a certified rank-one specialization and a genuine independence argument; no uniform height constant in the triple parameters is known.

## 13.9 Cipollini tail estimate: what is audited and what is not

Cipollini's 968-fiber continuation is a bounded-family result (in addition to Peschmann's 1,072-fiber master-tuple reduction, under the papers' accounting); it does not settle fibers with larger parameters. The p-adic height-sieve tail estimate is load-bearing and must not be accepted or rejected by slogan.

The later audit sharpens the status:
- For the specific fiber (m,n)=(71,64), a local-analytic derivation of the all-order coefficient bound has been checked against Bianchi–Padurariu's published local expansion argument. An independent public audit repository reports rebuilt ranks, generators, saturation, height coefficients, local charts, Kummer states, and disk certificates. We inspected its method note and logs but did not rerun its Sage computations, and it has not had specialist review.
- The same-point logic coupling Kummer classes, bad-prime height targets, and good-prime residue disks has been audited for that fiber. The conditions are computed from one point and one sign lift, not from unrelated supersets.
- The geometric local-ramification argument is uniform for admissible Pythagorean triples. A simple sufficient condition at a good ordinary prime p >= 11 is:
```
v_p(alpha_UV) >= -4 and v_p(alpha_A) >= -4.
```
If these valuations hold, the Bianchi–Padurariu coefficient estimate gives the required degree-22 truncation modulo p^20. This is a conditional uniform lemma; it has not been verified for every fiber/prime in Cipollini's package.
- The companion archive has a reproducibility issue: closure manifests for (87,40) and (99,28) were reported missing. This is a rerunability defect pending repair, not proof that the claimed exclusions are false.

The audit therefore supports a substantial single-fiber case study and isolates a uniform sufficient condition, but it does not independently certify the full 968-fiber theorem or its tail estimate on every fiber. Details: docs/26 §§2.38–2.41; independent case-study repository: https://github.com/ProjectThreefold/cuboid-71-64-audit; Cipollini companion package: https://github.com/mrricky22/968-fibers; reported missing-manifest issue: https://github.com/mrricky22/968-fibers/issues/1.

## 13.10 Foundational funnel: exact bounded frontier and code map

The foundational computation is a separate branch of the project from the genus-five rank/height work. docs/01_verification_report.md records a from-scratch rebuild using PARI/GP 2.15.4 via cypari2, eclib/mwrank, SymPy, and the repository's own local-solvability code. Its reported funnel for c_j <= 60 is:
- 1,705 locally soluble twist classes;
- 1,201 killed by the Fermat layer;
- 420 killed by level-2 descent (empty Selmer set);
- 72 killed by the mirror certificate;
- 12 open classes/orbits remain.

The 12 listed open representatives/orbits are:
```
17/15 orbit:
(1,17,15), (2,15,17), (15,34,1),
(17,30,2), (30,1,34), (34,2,30)
35/37 orbit:
(3,35,37), (6,37,35)
41 orbit:
(5,41,1), (10,1,41), (41,2,10)
remaining:
(59,41,31)
```
The extra mirror exclusion (33,41,23) is explicitly flagged in docs/01 as needing an independent check. The symbolic Kummer description of E_s[8] is proved for all parameters in the report. The non-isogeny theorem is treated as proved in docs/10 and independently verified in docs/12; the latter's final addenda close the earlier intermediate caveats. The unramified rational-curve result is in docs/03; docs/12 says its numerical/arithmetic inputs were checked, while some group-theoretic steps were re-read rather than independently reconstructed. Keep that verification boundary visible.

The executable architecture is:
- cuboid/: arithmetic in Q(i), local solvability, Fermat layer, level-2 descent, mirror certificate.
- scripts/run_funnel.py: full twist-class funnel; results/funnel60.json is the documented c_j <= 60 record.
- scripts/level8_centralizer.py, scripts/kummer8_symbolic.py, scripts/degree_one_curves.py: structural/symbolic checks.
- scripts/verify/: independent verification scripts for theorems and inputs.
- tests/: local solver vs brute force and point/layer consistency.
- results/: JSON and compressed shell-search records. Large result files are data artifacts; inspect their generating scripts and metadata before interpreting them.

Rebuild the documented funnel only when needed (README estimates about 15 minutes at bound 60):
```
PYTHONPATH=. python3 scripts/run_funnel.py 60 results/funnel60.json
```
Run `python3 tests/test_local.py` for the local square/solvability checks. The end-to-end point/layer consistency script is `python3 tests/test_points_consistency.py [B]` (default B=30); it reads the committed `results/funnel60.json`, so it is not a self-contained test of a newly generated funnel.

README lists PARI/GP + cypari2, eclib/mwrank, and SymPy, and says to run with PYTHONPATH=. There is no pinned Python requirements/lock file in the current tree. The Lean project in this repository is only a minimal Mathlib scaffold (Mathproj/Basic.lean, Mathproj.lean); the external yachi/lean-playground is a separate research lead and has not been independently built in this project. Do not conflate external Lean source review with a local Lean build or CI pass.

## 13.11 Status hierarchy, historical corrections, and how to read this handoff

Use this order when sources appear to conflict:
1. docs/20_status.md is the current summary, but inspect the detailed derivation it cites.
2. docs/26_finite_length_routes.md contains the latest genus-five/master-fiber calculations and corrections; it includes explicit withdrawals of earlier false claims.
3. docs/12_theoremD_verification.md contains later addenda that supersede its own earlier interim verdicts and close the stated Theorem D verification inputs.
4. docs/01_verification_report.md is foundational, but its initial discussion predates later addenda; read its final addenda and cross-check docs/12.
5. docs/27_research_operating_system.md, docs/28_route_map.md, and docs/29_quarter_triangle_external_audit.md preserve method, literature, and external-source caveats.
6. docs/02_literature.md, docs/16_failure_modes_filter.md, and docs/17_idea_ledger.md preserve prior art, failed mechanisms, and research history.

Important status boundaries:
- The perfect-cuboid problem remains open; no example or nonexistence proof is established.
- The current framework's SC statement concerns a uniform upper bound on twist-prime support. It is a diagnosis/reformulation for the methods surveyed, not a theorem that every conceivable proof must pass through SC.
- The Lang + Stoll–Testa/Kani Q7.5 route is conditional and does not decide existence.
- Function-field generic rank, geometric generic rank, and specialized rational rank are different quantities. Specialization can jump.
- A Lean source scan is not a successful build; a successful build is not automatically CI evidence; finite computations are not uniform theorems.
- External papers' claims, external code, and this repository's independent checks must be labelled separately.
- The external congruent-number/quarter-triangle project is a distinct but relevant route. Asiryan's published rank-at-least-two theorem is stated unconditionally in the paper; the external Lean repository's alternative Kummer branch still has an open QuarterFree hypothesis. Do not confuse the paper's theorem with that incomplete formalization.

**Snapshot and reading rule.** This handoff is a navigation document, not a substitute for the source proofs. Sections 13.1–13.12 are the current-state supplement and take precedence over older chronological route summaries in §§1–12 if wording differs. For a new session, read this document first, then follow the read-in order in §2 and inspect the source files relevant to the chosen claim. Revalidate the branch head and CI before making new assertions.

## 13.12 Congruent-number rank, quarter triangles, and the open compatibility condition

The external congruent-number branch is a separate route, but it is important prior art and should not be rediscovered. Asiryan's published theorem (arXiv:2610.10643v1) states unconditionally that the three points associated to any positive cuboid configuration on a congruent-number curve generate a subgroup of rank at least two. This is a necessary condition, not an exclusion of rank-two configurations. The converse between positive configurations and rational cuboids is attributed to Paulsen–West, Proposition 3.1.

The external Lean repository has a separate Kummer/2-descent route. Its rank-one reduction leaves a QuarterFree hypothesis open; that incomplete formalization is not the proof of Asiryan's unconditional published theorem. The same external project proves the quarter-triangle parametrization: for coprime opposite-parity m>n>0, a Pythagorean triangle is a quarter triangle exactly when m, m-n, and m+n are all squares. The explicit example (49,1200,1201) shows quarter triangles exist in general.

For a cuboid, the three derived Pythagorean triples are:
```
(ag, bc, de), (bg, ac, df), (cg, ab, ef).
```
The exact gcd profile and coupled Kummer equations are in docs/29 §§3.1–3.5. A useful rank-one configuration compatibility is:
```
t1*t2 + t1*t3 + t2*t3 = 1,
Z = (1 - t1*t2)/(t1+t2) must be a rational square.
```
In the T3-quarter orientation, the parameters are:
```
t1 = (m1-n1)/(m1+n1),
t2 = n2/m2,
t3 = ((r-s)/(r+s))^2.
```
The resulting explicit Z expression is in docs/29 §3.6. A bounded search found nine parameter matches satisfying the earlier pairwise conditions, but none of their four distinct Z values was a rational square. This is finite diagnostic evidence only: the search does not bound the unrestricted parameters and is not a theorem.

The exact gcd audit also proves that all three derived triangles cannot simultaneously be quarter triangles: their square conditions would force abcg to be a square, contradicting that the associated congruent number is not a square. This does not rule out the rank-one pattern, which currently forces at least one quarter condition, not all three. The open target “no derived triangle of a perfect cuboid is a quarter triangle” (Theorem K in the external project) remains open; do not claim it is necessary for every possible cuboid proof.

The type-A-box / Sharipov third-polynomial correspondence in docs/29 §4 is a nearby but distinct Diophantine branch. It is an equivalence with an auxiliary face-box problem, not a perfect-cuboid exclusion; existence of type-A boxes remains open. Likewise, the checked quarter/Gaussian norm identity in docs/29 §5 is redundant, while the conjugated-versus-unconjugated Gaussian product comparison remains unresolved.

External source and formalization caveats: https://github.com/yachi/lean-playground. The external Lean repository has not been independently built in this project. Read docs/29 in full before extending this route; it contains the exact formulas, counterexamples to overly weak conditions, and the current task list.
