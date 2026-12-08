---
title: "Perfect Cuboid Research — Continuity Handoff"
subtitle: "State of work, mathematical map, verification status, and next actions"
date: "8 December 2026"
---

# Purpose and instructions to the next research session

This document is a continuity handoff for a new ChatGPT conversation. It is a map into the repository, not a substitute for checking the repository. The perfect cuboid problem is **not solved**. Treat every claim below as provisional until checked against the linked source, proof, computation, and current CI state.

**First actions for the next session**

1. Read the repository at the current branch head, not just this PDF. Start with `docs/20_status.md`, `docs/26_finite_length_routes.md`, `docs/27_research_operating_system.md`, `docs/28_route_map.md`, `docs/29_quarter_triangle_external_audit.md`, and `docs/17_idea_ledger.md`.
2. Inspect recent commits, open issues/PRs, workflow runs, source archives, and companion scripts before proposing a “new” idea. Search by equations, curve models, parameter pairs, and map formulas, not only by project title.
3. Challenge this handoff and prior assistant conclusions. Re-derive identities and signs; look for hidden assumptions, degenerate cases, duplicate arguments, and overlooked prior art.
4. Keep the distinctions explicit: (a) mathematical proof, (b) Lean source, (c) successful Lean build, (d) CI result, (e) finite computation, and (f) literature novelty. None implies all the others.
5. Do not declare a route dead unless the exact family and hypotheses are proved impossible. Preserve unresolved variants in the idea ledger.

# 1. The problem

A perfect cuboid would be a rectangular box with integer edges, face diagonals, and space diagonal. Find positive integers (a,b,c,x,y,z,w) satisfying

$$
a^2+b^2=x^2,\
a^2+c^2=y^2,\
b^2+c^2=z^2,\
a^2+b^2+c^2=w^2.
$$

No perfect cuboid is known, and nonexistence has not been proved. Do not present computational searches or partial descent results as a solution.

A standard primitive Pythagorean parametrization is

$$
U=m^2-n^2,\\quad V=2mn,\\quad W=m^2+n^2,
$$

with (gcd(m,n)=1) and (m,n) of opposite parity. It gives (U^2+V^2=W^2). Several project routes study rational/integer (T) for which (T^2+U^2), (T^2+V^2), and (T^2+W^2) are squares, or satisfy related squareclass/twist conditions. The associated curve and its elliptic quotients are a way to organize constraints, not a proof by themselves.

# 2. Current repository state

- Repository: https://github.com/CorbinRoosevelt/mathproj1
- Working branch: `ccr-92cf07cd-v02ct4`
- Branch head checked on 8 Dec 2026: `63ee41d7a235e5f34bf6de6a12d18222b1d77fac`
- Latest commit: [Tabulate double-angle curves for terminal height fibers](https://github.com/CorbinRoosevelt/mathproj1/commit/63ee41d7a235e5f34bf6de6a12d18222b1d77fac)

## CI status at that head

The push-triggered **Lean Action CI run 48163577253 failed**. The Lean build step itself completed successfully. The failure occurred in `leanprover-community/docgen-action@v1`: multiple `srcUri.github` targets failed with `resource exhausted (error code: 12, not enough memory)`. This is a documentation-generation resource failure, not evidence that the Lean source failed to compile. Equally, do not call the whole workflow green. Recheck the latest run before making any current CI claim.

# 3. Main repository documents

Read these in conjunction, and check their latest contents:

- `docs/20_status.md` — current project status and consolidated claims.
- `docs/26_finite_length_routes.md` — detailed finite-length route work; §2.45 onward contains the fifth quotient, double-angle pair model, height/divisor discussion, common-twist rigidity, fourth pair-descent map, and terminal curve table.
- `docs/27_research_operating_system.md` — research methodology, audits, bottleneck checks, and safeguards against circular reformulations.
- `docs/28_route_map.md` — route overview and external finite-fiber data.
- `docs/29_quarter_triangle_external_audit.md` — quarter-character/Gaussian audit and twist rigidity.
- `docs/17_idea_ledger.md` — dated idea ledger; preserve unresolved ideas and negative results here.

Earlier documents contain substantial relevant history; use the repository index and links rather than assuming the six files above are exhaustive.

# 4. Elliptic-curve and quotient framework

The project has studied elliptic maps/factors associated with the pairs ((U,V)), ((U,W)), and ((V,W)), as well as two further models commonly denoted (E_A) and (E_B). These maps should not be counted as independent rank factors without checking isogenies and the actual Jacobian decomposition.

The fifth quotient is

$$
E_B:\\quad Y^2=R(R+U^4)(R+V^4).
$$

It is 2-isogenous to the pair-curve model

$$
E_*:\\quad y^2=x\bigl(x+(2UV)^2\bigr)(x+W^4).
$$

Writing (A=2UV), (B=W^2), this is (y^2=x(x+A^2)(x+B^2)). Isogenous elliptic curves over (mathbb Q) have the same Mordell–Weil rank. Thus a pair-curve rank computation may inform (E_B), but the isogenous model is not an additional independent rank contribution.

## Eight terminal fibers: explicit (E_*) parameters

These are the exact ((A,B)=(2UV,W^2)) values tabulated in the latest project commit. **Their ranks have not been certified in the audited state described here.** Do not infer rank from the table.

| ((m,n)) | (A=2UV) | (B=W^2) |
|---|---:|---:|
| (38,29) | 2,658,024 | 5,221,225 |
| (41,18) | 4,005,864 | 4,020,025 |
| (64,49) | 21,262,080 | 42,211,009 |
| (64,55) | 15,079,680 | 50,708,641 |
| (73,64) | 23,042,304 | 88,830,625 |
| (74,3) | 4,854,696 | 30,085,225 |
| (92,13) | 39,683,280 | 74,528,689 |
| (100,59) | 153,848,400 | 181,737,361 |

**Highest-value immediate test:** certify ranks or at least rigorous 2-Selmer upper bounds for these eight (E_*) curves. Rank zero would exclude a fiber. A proven rank-one upper bound might yield an additional scalar height equation. A mere point/rank lower bound does not exclude anything. Use independently checkable descent certificates where possible.

# 5. Fifth quotient, descent, and height facts

The fifth quotient and its isogenous pair model provide a bridge to existing pair-curve machinery. They do not automatically provide a new independent obstruction.

A uniform fourth pair-descent identity has been derived. Suppose

$$
R^2=M^2+U^2e^2,\\quad
S^2=M^2+V^2e^2,\\quad
H^2=M^2+W^2e^2,\\quad W^2=U^2+V^2.
$$

Set

$$
M^*=UVW^2e^2,\\quad e^*=MH,
$$
$$
R^*=UV(2M^2+W^2e^2),\\quad H^*=W^2RS.
$$

Then

$$
(M^*)^2+(2UV)^2(e^*)^2=(R^*)^2,
$$
$$
(M^*)^2+W^4(e^*)^2=(H^*)^2.
$$

The second identity uses

$$
R^2S^2=(M^2+U^2e^2)(M^2+V^2e^2)
      =M^2H^2+U^2V^2e^4.
$$

This gives a uniform rational-solution implication to the pair ((2UV,W^2)), subject to precise nondegeneracy hypotheses. It is an algebraic descent target, but because its elliptic curve is isogenous to (E_B), it must not be sold as an independent elliptic rank factor. Formalize the map in Lean, state all hypotheses, handle zero/degenerate cases, and test the eight terminal pairs.

## Divisors and heights

In the genus-five model under discussion, the three pair maps and (E_A) pull back elliptic origins to (D_\infty), while the fifth quotient pulls back its origin to (D_0). The function divisor is

$$
\\operatorname{div}(T)=D_0-D_\infty,
$$

so (D_0) and (D_\infty) are linearly equivalent. Compatible global height functions therefore differ by bounded terms. Under the local Weil-function convention (lambda_{\mathrm{div}(f),v}=-\log|f|_v), the fifth-versus-pair local correction is

$$
-\log|T(P)|_v+O_v(1).
$$

This is a height bridge, not automatically an independent (p)-adic equation. The next proof obligation is to construct the actual height/Kummer state and prove that the new condition is independent of existing ones, rather than a reformulation.

# 6. Common twist rigidity

The external `TwistRigidity` work gives a rational descent statement: a common positive rational squareclass shared by four sums of a rational triple must be trivial. A project corollary is:

If (U^2+V^2=W^2) and (T^2+U^2), (T^2+V^2), (T^2+W^2) all lie in one positive rational squareclass (k), then (k) is trivial.

Scope matters. This does **not** show that independently twisted equations have trivial twists, bound the relevant elliptic ranks, or exclude rational points on the untwisted genus-five curve. Inspect the exact Lean theorem and hypotheses before relying on it.

# 7. Quarter-triangle / Gaussian route audit

A checked identity is

$$
W_1=(e+a)(g+e)(d+a)(g+d),
$$
$$
2W_1=(de+ag)(a+d+e+g)^2.
$$

In the quarter case (de+ag=2k_1m^2), hence

$$
W_1=k_1m^2(a+d+e+g)^2.
$$

Therefore this squareclass consequence follows from elementary identities already in the setup; it is not an independent obstruction. Gaussian factorization remains a useful encoding, but the norm calculation recovers existing relations. The conjugated/unconjugated Gaussian-product comparison remains unresolved. Do not discard the whole Gaussian route; only the checked norm/squareclass consequence has been shown redundant.

# 8. External work and prior-art checkpoints

## Lean playground

External repository: https://github.com/yachi/lean-playground

Snapshot previously inspected: commit `fa9f1abf44db835b54667120a3c545a7eb2c30e7`.

Relevant files:

- `LeanPlayground/PerfectCuboid/FiberList.lean`
- `LeanPlayground/PerfectCuboid/Kubert.lean`
- `LeanPlayground/PerfectCuboid/TwistRigidity.lean`
- `LeanPlayground/PerfectCuboid/TwistTwo.lean`
- `LeanPlayground/PerfectCuboid/QuarterCharacters.lean`

No `sorry`, `admit`, or `axiom` was found in the two inspected files `TwistRigidity.lean` and `TwistTwo.lean`. That source scan does not establish a successful build of the external repository. The commits adding the 91-fiber list and fifth-quotient isogeny had cancelled CI runs; later runs did not rebuild unchanged files. Treat this as source-level/manual audit, not CI-certified theorem, unless reverified.

The external README reports 91 finite fiber exclusions: 41 via ((V,W)), 21 via ((U,W)), 24 via ((U,V)), 2 via the fifth quotient's isogenous pair ((2UV,W^2)), and 3 via the fifth quotient itself. It also reports PARI/GP rank zero for Kubert/fifth quotient on 112 of 331 Pythagorean fibers with (m\leq40). These are finite computations/exclusions, not a uniform theorem. Overlap with Cipollini's 968 fibers has not been independently audited.

Direct fifth-quotient cases listed externally: ((m,n)=(14,5),(30,7),(39,38)). Isogenous pair cases: ((19,2),(31,12)), with ((2UV,W^2)=(54264,133225)) and ((1215696,1221025)).

## Cipollini paper

Preprint: https://arxiv.org/abs/2609.14526

The previously inspected version explicitly uses (E_B) for rank-zero exclusions at ((m,n)=(80,33)) and ((94,93)), with higher 2-isogeny descent, torsion checks, and a 3-adic valuation argument. This corrects an earlier mistaken impression that the fifth quotient was absent from terminal exclusions.

Eight rank-one height/Kummer fibers displayed in the paper:

$$
(38,29),(41,18),(64,49),(64,55),
(73,64),(74,3),(92,13),(100,59).
$$

The displayed rank-one table does not state the (E_B) rank on these eight. Inspect the paper's companion scripts and determine exactly what “full-five 2-descent” includes before counting any fifth-quotient Kummer information as new. Do not double-count.

# 9. Research routes: what has and has not been achieved

| Route | What is established in the audited notes | What remains |
|---|---|---|
| Pair elliptic quotients | Useful maps and finite rank-zero exclusions | Uniform control of all fibers; verify independence |
| Fifth quotient (E_B) | Explicit model and 2-isogenous pair model | Rank/Selmer certificates on eight terminal fibers; determine whether prior descent already includes it |
| Fourth pair descent | Uniform algebraic identities | Lean formalization with exact hypotheses; test terminal cases; assess genuine strength |
| Heights/divisors | Divisor relation and bounded global height bridge | Independent Kummer/height condition, not just another coordinate description |
| Common twist rigidity | Common positive rational squareclass is trivial under stated setup | Broader independently twisted setting and connection to global obstruction |
| Quarter/Gaussian | Exact norm identity and audit of one redundant squareclass consequence | A genuinely new invariant from conjugated/unconjugated products |
| Finite fiber tables | Reported external finite exclusions/computations | Independently verify certificates and overlap; derive uniform finite reduction |

# 10. Prioritized next actions

1. **Revalidate the live state.** Check branch head, docs, commit history, issues/PRs, archives, and CI. The branch may have advanced since the snapshot in this handoff.
2. **Diagnose the eight (E_*) curves.** Compute/certify rank and 2-Selmer upper bounds, prioritize rank zero, and save reproducible certificates/scripts.
3. **Inspect Cipollini companion scripts.** Establish whether the “full-five 2-descent” already contains (E_B) Kummer conditions. Audit the overlap between the 91 external exclusions and Cipollini's 968 fibers.
4. **Formalize the fourth pair map.** Include all nondegeneracy hypotheses, prove both identities, and add examples for the eight terminal parameter pairs.
5. **Compare height/Kummer data.** Write the actual linear forms, local conditions, and Kummer maps for (E_B/E_*) next to the existing two rank-one height equations. Test independence explicitly.
6. **Seek a uniform finite reduction.** The goal is a theorem reducing all possible cuboids to a finite certified set, not a growing list of individually eliminated parameters.
7. **Revisit Gaussian work only with a new invariant.** The checked norm consequence is redundant; a new route must produce information not implied by the existing relations.

# 11. Method safeguards

For every claimed result, record: exact hypotheses; proof source; Lean formalization status; exact successful build/CI status; computational certificate and reproducibility; literature/prior-art status; remaining gap.

For every transformation, ask what it preserves: dimension/genus, rational-point correspondence, rank, torsion, local conditions, squareclasses, symmetries, and heights. State whether it is invertible, finite-to-one, a quotient, an isogeny, or merely a reparameterization. A transformation is useful only if it removes a real obstruction: fewer independent variables, lower genus/rank, a stronger invariant, a smaller certified search, a usable descent, or a stronger theorem.

Keep small falsifiable checkpoints. Re-derive identities and check signs, conjugations, and degenerate cases. Computation is an error detector, not a proof. Avoid infinite case-by-case strategies when a finite-length theorem may exist. Do not optimize a single productivity metric at the expense of mathematical judgment.

# 12. Useful links

- Main repository: https://github.com/CorbinRoosevelt/mathproj1
- Working branch: https://github.com/CorbinRoosevelt/mathproj1/tree/ccr-92cf07cd-v02ct4
- Latest commit at handoff: https://github.com/CorbinRoosevelt/mathproj1/commit/63ee41d7a235e5f34bf6de6a12d18222b1d77fac
- Detailed finite-length routes: https://github.com/CorbinRoosevelt/mathproj1/blob/ccr-92cf07cd-v02ct4/docs/26_finite_length_routes.md
- Route map: https://github.com/CorbinRoosevelt/mathproj1/blob/ccr-92cf07cd-v02ct4/docs/28_route_map.md
- Quarter-triangle audit: https://github.com/CorbinRoosevelt/mathproj1/blob/ccr-92cf07cd-v02ct4/docs/29_quarter_triangle_external_audit.md
- External Lean repository: https://github.com/yachi/lean-playground
- Cipollini preprint: https://arxiv.org/abs/2609.14526

---

**Handoff principle:** inherit the repository's evidence, not the previous assistant's confidence. Recheck the mathematics, archives, code, and CI before extending any claim.
