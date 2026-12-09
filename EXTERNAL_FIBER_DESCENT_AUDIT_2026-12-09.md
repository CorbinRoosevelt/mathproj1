# External elliptic-fiber descent audit — 2026-12-09

## Why this matters

A review of the public Lean 4 project [yachi/lean-playground](https://github.com/yachi/lean-playground) found a much larger and more developed fiber-descent program than the earlier handoff recorded. Its current `FiberList.lean` states 91 master-tuple fibers excluded unconditionally, and its `Kubert.lean` develops a fifth elliptic quotient of the genus-5 fiber curve.

This is external prior art. We inspected source files through GitHub, but have not cloned or built the project locally. Do not claim independent verification of its Lean build.

Primary source files:
- [FiberList.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/FiberList.lean)
- [FiberDescent.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/FiberDescent.lean)
- [Fiber.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/Fiber.lean)
- [FiberPairs.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/FiberPairs.lean)
- [Kubert.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/Kubert.lean)
- [DescentClass.lean](https://github.com/yachi/lean-playground/blob/main/LeanPlayground/PerfectCuboid/DescentClass.lean)

Relevant external commit for the Kubert quotient and its fiber extensions:
`ffa6333dce89e26c3100307c4eb94586c12a34b4` (2026-10-28). The project's later cuboid-specific README updates include the 91-fiber list and the third-cuboid-polynomial results.

## 1. The 91-fiber theorem and its exact scope

The external `FiberList.lean` lists 91 admissible coprime opposite-parity pairs ((m,n)), (m>n>0), and proves no perfect cuboid has two edges in ratio
[
(m^2-n^2):2mn
]
for any listed pair. Since every perfect cuboid lies on some such fiber, the theorem concludes that any hypothetical perfect cuboid must lie outside the list.

The three rank-zero Selmer-candidate fibers in our own `local_2selmer_experiment.py`,
[
(3,2),quad (4,1),quad (5,4),
]
are all already in the external list. Thus the proposed rank-zero exclusions on those examples are not new. Our squareclass computations may remain useful as independent checks, but the repository must not present these three exclusions as a new result.

The external program attacks a fiber through three pair curves:
[
y^2=x(x+U^2)(x+V^2),quad
y^2=x(x+U^2)(x+W^2),quad
y^2=x(x+V^2)(x+W^2),
]
where (U=m^2-n^2, V=2mn, W=m^2+n^2). A perfect cuboid on the fiber gives a solution to all three pair equations; any one pair descent that rules out its solution is enough to rule out that fiber.

Important scope distinction: `Fiber.lean` formalizes Peschmann's genus-3 curve and the conditional theorem assuming one of two elliptic quotient hypotheses (`E3Trivial` or `EuVLiftTrivial`). Its docstring explicitly says those hypotheses are not formalized there. By contrast, `FiberDescent.lean` and `FiberList.lean` give finite, replayable descent certificates for the listed fibers. In `FiberDescent.lean`, PARI/GP rank calculations are described as motivation for choosing a curve; the proof itself replays the finite certificate and does not assume the numerical rank calculation.

The README reports that, among 331 fibers with (mle40), 179 have at least one pair curve with rank zero and (Sha[2]=0) by PARI/GP. This is a search statistic, not a global theorem. The 91 unconditional fiber proofs are still only a finite list.

## 2. Fifth elliptic quotient (E'') and its uniform torsion obstruction

For the fiber, set
[
U=m^2-n^2,quad V=2mn,quad W=m^2+n^2.
]
The genus-5 curve underlying a perfect cuboid has a fifth elliptic quotient
[
E'':quad Y^2=(X+V^2W^2)(X+U^2W^2)(X+U^2V^2).
]
A perfect cuboid on the fiber gives a rational point with
[
X=(UVW/t)^2>0
]
and all four quantities
[
X,quad X+V^2W^2,quad X+U^2W^2,quad X+U^2V^2
]
squares. The point is therefore in (2E''(mathbb Q)).

The external `Kubert.lean` proves:
- (E'') is explicitly isomorphic to Kubert's Tate normal form with rational torsion containing (mathbb Z/2	imesmathbb Z/8).
- It lists the fifteen affine points of that subgroup.
- The only torsion points with (X>0) are (pm P_8).
- For those points,
  [
  X(P_8)+U^2V^2=(2m(m+n))^2,mn(m^2-n^2),
  ]
  and (mn(m^2-n^2)) is not a square by Fermat's right-triangle theorem.
- Therefore no torsion point with (X>0) is twice a rational point.

Consequently, if (E''(mathbb Q)) consists only of this visible torsion subgroup (equivalently rank zero, using the stated torsion information), the fiber contains no perfect cuboid. This is a uniform conditional theorem for every (m,n), not an unconditional all-fiber theorem.

The quotient (E'') is also 2-isogenous to the pair curve for ((2UV,W^2)), and the external descent uses this to exclude fibers ((19,2)) and ((31,12)). It uses (E'') itself, via the pair ((U^2,V^2)), to exclude ((14,5),(30,7),(39,38)). Those latter exclusions are made by explicit descent certificates, not by asserting rank zero of (E'').

## 3. Relation to our current experiments

- Our fibers ((3,2),(4,1),(5,4)) are already in the external 91-fiber list. The local 2-Selmer prototype is not needed to establish their exclusion.
- Our prior fibers ((80,33)) and ((94,93)) do not appear in the external 91-pair list shown in `FiberList.lean); our earlier work on them is therefore not superseded by this list, though its independent certificate status still needs review.
- The external `E''` quotient is a promising alternative curve for future fixed-fiber work. Its torsion obstruction is cleaner than the present experimental Selmer calculation, but its rank-zero hypothesis is not known uniformly.
- The external three-pair descent suggests a useful search policy: test all three pair curves, rather than commit to one elliptic curve per fiber. The rank and (Sha[2]) information can guide the search, but final exclusions should be certificate-based and independent of those numerical heuristics.

## 4. Strategic assessment

This discovery does **not** change the global obstacle: a complete proof must cover every admissible ((m,n)), and neither 91 fibers nor a density-zero theorem does that.

It does change the practical order of work:
1. Treat the external 91-fiber list as prior art and avoid duplicating its exclusions.
2. For new fibers, investigate the three pair curves and the (E'') quotient in parallel.
3. Prioritize deriving a general criterion that guarantees at least one usable pair descent, or a uniform descent on (E''), rather than expanding the old single-curve 2-Selmer prototype blindly.
4. Keep the rank-two Kummer parity project as a separate global route. Its one-odd cases reduce to the external quarter-triangle condition; its two-odd and all-odd cases remain unresolved.
5. Never infer global nonexistence from a finite fiber list or from density zero.

**Status:** the 91-fiber results and (E'') torsion lemma are external formalized prior art. We have inspected their source but not independently built the Lean project. No complete perfect-cuboid proof has been found.


## 5. Clarification: rank-zero / Sha[2] wording in the external README

There is a documentation inconsistency worth preserving rather than silently smoothing over.

- `FiberList.lean` says: “The descent can only work on a pair whose curve has rank 0 and Ш[2] = 0.”
- `FiberDescent.lean` says the PARI/GP rank computations are only the reason to expect the descent to work and that the proofs do not depend on them.
- The actual theorem signature in `Descent.lean` is `not_isSol`: it assumes positivity/coprimality, a Pythagorean difference identity, and a finite `Covered` certificate. It has no rank or Tate–Shafarevich-group hypothesis. The proof proceeds by strong descent on (|e|), using the certificate to produce a strictly smaller solution.

Accordingly, the 91 individual Lean theorems are unconditional relative to their stated integer/fiber hypotheses: the kernel-replayed finite certificate is the proof. The rank-zero and (Sha[2]=0) computations are described as search/selection criteria for finding promising pairs, not logical assumptions of `not_isSol`. The phrase in `FiberList.lean` should be understood as an informal description of the intended elliptic-curve search regime, or as imprecise documentation; it is not reflected in the theorem dependencies.

This does not mean the finite-certificate method will always find a certificate, nor that all rank-positive curves are excluded. The finite list remains finite.
