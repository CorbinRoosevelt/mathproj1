# Literature supplement: congruent-character constraints, rational-cuboid parametrizations, and adjacent geometries

**Date:** 2026-12-09  
**Branch:** `research/internet-update-2026-12-09`  
**Scope:** additional literature mined from the Top–Yui bibliography and recent papers. The perfect rational cuboid remains open.

## 1. Paulsen–West: three Heron-angle congruent numbers

William Paulsen and Graham West, **“On perfect cuboids and CN-elliptic curves,”** *Houston Journal of Mathematics* 48(2) (2022), 227–240.

The journal abstract states a necessary condition: if a perfect cuboid exists, its derived cuboid has all three Heron angles associated with the same congruent number. The authors also state that no perfect cuboid can correspond to a congruent number whose elliptic curve has rank 1, and report checking higher-rank congruent numbers up to 7500.

### Connection to this repository

This is directly adjacent to our three-derived-triangle framework, but it is not the same invariant until the definitions are explicitly matched. We should:
1. Recover their Heron-angle construction and exact CN-elliptic curve.
2. Express the three angles in our (t_1,t_2,t_3) coordinates.
3. Determine whether their common congruent number is exactly (N=\operatorname{sf}(ABCD/2)), a twist of it, or a different square class.
4. Translate their rank-one exclusion into our common-area and Selmer-character notation.
5. Compare their three-character conditions with the Beauville character classes and the M-13 product identity.

The paper's reported finite computation through congruent numbers 7500 is bounded evidence only. It cannot exclude a perfect cuboid whose associated congruent number lies outside the tested range, nor higher-rank cases in general.

## 2. Tou (2025): modern parameterization of rational cuboids

Erik R. Tou, **“Parameterizations for Rational Cuboids and Pyramids,”** *Mathematics Magazine* (published online 29 September 2025), DOI [10.1080/0025570X.2025.2540251](https://doi.org/10.1080/0025570X.2025.2540251).

The article surveys classical rational-cuboid parameterizations and combines them with a modern elliptic-curve approach, then generalizes to Euler pyramids. Here “rational cuboid” means rational edges and face diagonals; the body diagonal is not part of the defining condition.

### Connection to this repository

This is most relevant to the Euler-brick/master-tuple layer:
- compare Tou's parameter variables with the two primitive Pythagorean parameter pairs in our master tuple;
- identify whether the elliptic curve is the same residual curve appearing after the two-face-diagonal normalization;
- compare the generated families against Colman's iterative quartic and Saunderson/Euler families;
- extract the exact exceptional divisors and degeneracies where a rational parameterization fails to be one-to-one;
- determine whether imposing the final body-diagonal square condition is precisely our E1 condition or a different twist/cover.

Do not cite Tou as a parameterization of perfect cuboids: the body diagonal is not required in the rational-cuboid definition.

## 3. MacLeod: almost-cuboids and parallelepipeds

Allan J. MacLeod, **“Computation of Perfect ‘Almost-Cuboids’,”** *Glasnik Matematicki* 48(1) (2013), 23–29, DOI [10.3336/gm.48.1.02](https://doi.org/10.3336/gm.48.1.02).

This paper studies parallelepipeds with four rectangular faces and rational lengths/diagonals, using elliptic curves and descent. It is a neighboring geometry rather than the orthogonal rectangular-box problem. It is useful as a source of elliptic descent and computational techniques, but no conclusion transfers without an explicit specialization to the orthogonal case.

The paper's reference list points back to Bremner's quartic surface, Leech's *The rational cuboid revisited*, van Luijk's thesis, and Sawyer–Reiter's existence result for perfect parallelepipeds. This provides a useful citation chain for the neighboring parallelepiped literature.

## 4. Sawyer–Reiter: a warning about changing the geometry

J. F. Sawyer and C. A. Reiter, **“Perfect parallelepipeds exist,”** *Mathematics of Computation* 80 (2011), 1037–1040.

A parallelepiped is not generally a rectangular box: its edge vectors need not be mutually perpendicular. The existence of perfect parallelepipeds therefore does not settle the perfect-cuboid problem. The useful connection is methodological—simultaneous rationality of a large set of metric quantities can sometimes be organized through elliptic curves—while the metric constraints differ.

## 5. Re-reading Top–Yui with strict model labels

Top and Yui, **“Congruent number problems and their variants,”** MSRI Publications 44 (2008), 613–640, DOI [10.1017/9781139049801.020], is more than a general survey. Its Section 6 gives the full seven-coordinate projective surface and separates two six-coordinate semi-perfect variants:

- one retains both face diagonals adjacent to a chosen edge and the body diagonal, while relaxing the remaining face diagonal;
- the other retains all three face diagonals but relaxes the body diagonal.

For the first variant, the survey gives a birational transformation to a surface with equation
\[
u^2=(s^2t^2+1)(s^2+t^2),
\]
and then to elliptic/K3 models. For the second variant, it records Euler's one-parameter family and Bremner's quartic surface with elliptic pencils.

This suggests a concrete organizational and mathematical discipline: every K3/Kummer model should be tagged by the exact coordinate that has been relaxed. The two semi-perfect models are not interchangeable, and neither is the full seven-coordinate surface.

Top–Yui also gives a useful classical Chabauty reminder: for a genus-(g) curve over a number field, the standard rank condition (operatorname{rank}J(K)<g) yields finiteness, with effective bounds in suitable good-reduction settings. This is relevant to our genus-5 lifts only if we can compute the Jacobian rank and satisfy the field/reduction hypotheses; merely identifying genus 5 is not enough.

## 6. New crosswalk tasks

1. **Paulsen–West ↔ M-13 / Beauville characters.** Prove or disprove equality of their common CN invariant with (N). This is the most direct new bridge.
2. **Tou ↔ master tuple.** Rewrite their rational-cuboid elliptic parameterization in primitive Euclid coordinates and compare the final body-diagonal condition with E1.
3. **Tou ↔ Colman.** Determine whether their elliptic family is birational/isogenous to Colman's quartic pencil or merely shares a rational parameter locus.
4. **Top–Yui semi-perfect model ↔ our K3s.** Produce explicit function-field maps, or record non-equivalence. Keep each relaxed coordinate in the label.
5. **MacLeod ↔ product-only descent.** Identify which elliptic descent calculations survive when the parallelepiped is specialized to an orthogonal box.
6. **Sawyer–Reiter ↔ metric degeneration.** Treat perfect parallelepipeds as a contrast family; determine whether orthogonality cuts out a special subvariety with a useful arithmetic description.

## 7. Evidence labels

- Paulsen–West is a peer-reviewed article; the accessible journal abstract supports the necessary-condition and bounded rank-search summary. Full formula-level comparison remains to be done.
- Tou is a peer-reviewed Mathematics Magazine article; the accessible publisher abstract supports the parameterization/elliptic-curve scope. Full parameter formulas and reference list need direct extraction.
- MacLeod and Sawyer–Reiter are peer-reviewed adjacent-geometry papers.
- No new global nonexistence claim follows from these sources.


## Primary-source literature synthesis (2026-12-10)

The detailed note LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md reads Peschmann's genus-three descent, bounded master-tuple fibers and exponent-one blocker paper; Sharipov's multisymmetric S3 identities; Top–Yui's semi-perfect K3/Kummer models; Tou's elliptic rational-cuboid parameterizations; and Ramsden–Sharipov's 2-/3-descent. It identifies the new task of pulling back the three elliptic 2-descent functions to the six gcd-atom divisors, and an S3-equivariant version of the minimal F2 decoder.
