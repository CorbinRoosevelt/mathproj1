# Main-branch cross-theorem audit: the six-leg / half-angle quotient has squareclass 2

**Date:** 2026-12-11  
**Type:** cross-theorem scan result; no new M-number.  
**Status:** exact hand-proved identity for every hypothetical primitive positive perfect cuboid with integral face and body diagonals. The identity is real; its apparent novelty is a false positive because it is an immediate corollary of existing theorems M-76 and M-161 (and is also implied by M-142/M-175). It is not an independent obstruction.

## 1. Scope of the scan and the question

I reviewed the active main-branch M-claim ledger (127 active claim records, spanning the early consolidated families M-75–M-81 and the later numbered claims through M-176), the legacy M-01–M-54 component map, the main-branch cross-theorem scan, and representative source notes across the physical-atom, derived-triangle/half-angle, matching-leg, nine-hypotenuse, nine-area, and eighteen-object families. The purpose was to look for a relationship that had not merely been noticed within the latest M-number sequence.

One cross-era pair stood out:

- **M-76**, an early derived-triangle/congruent-number result, gives the product of the three positive half-angle parameters the squareclass of the cuboid invariant (N=\operatorname{sf}(ABCD/2)).
- **M-161**, a later matching-leg product result, gives an exact integer formula for the product of the six normalized matching-triangle legs in terms of (A,B,C,D) and the six physical gcd atoms.

This suggests the question:

> **Question.** After dividing the product of the six normalized matching-triangle legs by the product of the three half-angle parameters, what squareclass remains? Is it still the cuboid invariant (N), or does the factor (2) from the half-angle normalization survive?

## 2. Answer

The factor (2) survives, and all dependence on (N) and the six physical gcd atoms cancels:
[
\boxed{\left[\frac{\mathcal L_6}{t_1t_2t_3}\right]=[2]
\quad\text{in }\mathbb Q_{>0}^{*}/\mathbb Q_{>0}^{*2}.}
\tag{1}
]
Equivalently, there is a positive rational number (r) such that
[
\boxed{\mathcal L_6=2(t_1t_2t_3)r^2.}
\tag{2}
]
In particular, the quotient is never a rational square.

## 3. Proof from M-76 and M-161

Let
[
P=uveq_Aq_Bq_C,\qquad N=\operatorname{sf}(ABCD/2),
]
and let \(\mathcal L_6\) be the product of the six normalized matching-triangle legs.

M-161 proves the exact formula
[
\mathcal L_6=\frac{(ABCD)^3}{P^4}.
\tag{3}
]
Since \(P^4\) is a rational square and every squareclass has exponent two,
[
[\mathcal L_6]=[(ABCD)^3]=[ABCD]=[2N].
\tag{4}
]
Here \([ABCD]=[2N]\) because \(N\) is the squarefree part of \(ABCD/2\).

M-76 proves
[
[t_1t_2t_3]=[N].
\tag{5}
]
Dividing (4) by (5) gives (1). This proof uses no E1, Kummer-target, Smith-rank, or eighteen-triangle hypothesis beyond the common hypothetical-perfect-cuboid setting of M-76 and M-161. \(\square\)

## 4. Independent cross-check through the area network

The same result follows from the already-recorded M-175 crosswalk and M-142 area product:

- M-175 gives \([\mathcal L_6/(\Pi_A t_1t_2t_3)]=[DEFG]\).
- M-142 gives \([\Pi_A]=[2DEFG]\), since \(\Pi_A=2DEFGW^2\).

Multiplying these squareclasses again yields
[
[\mathcal L_6/(t_1t_2t_3)]=[2].
]
Thus the direct M-76/M-161 derivation and the later M-142/M-175 derivation agree. This is a useful consistency check across the early and late theorem layers.

The relation is also compatible with M-162: M-162 compares the six-leg product with the *nine-hypotenuse* product after dividing by the half-angle product, and obtains \([2DZ]\). The present identity removes the nine-hypotenuse factor and is not the same quotient.

## 5. Is the pattern new, or a false positive?

It is a **real exact identity but a false positive for theorem-level novelty**.

The identity is not separately stated in the crosswalks inspected, but it is forced immediately by M-76 and M-161. The later M-142/M-175 pair independently implies it. No additional arithmetic input, local compatibility, or descent is gained. Accordingly:

- no new M-number is warranted;
- the existing M-76 and M-161 proofs remain the sources of the result;
- this note records the omitted normalization relation and the independent cross-check;
- the nontriviality of \([2]\) says only that this particular rational quotient is not a square. It does not contradict any cuboid condition.

## 6. Literature search

The targeted web search asked whether perfect-cuboid or congruent-number literature explicitly identifies the quotient of the six normalized matching-triangle legs by the product of the three derived-triangle half-angle parameters as twice a rational square, or states the equivalent squareclass identity (1).

The search returned adjacent but not equivalent material:

- Paulsen–West's congruent-number construction and Asiryan's half-angle/rank framework concern the three positive cuboid points and the invariant \(N\), not the normalized six-matching-leg product.
- Leech's *A Remark on Rational Cuboids* studies simultaneous quadratic conditions and derived rational cuboids, but not this six-leg/half-angle quotient.
- Roberts' perfect-cuboid constraints and Plick's modulo-125 divisibility theorem concern segment divisibility and congruence restrictions, not the normalized matching triangles and their quotient by the half-angle product.
- The recent AMRAL common-hypotenuse work concerns Gaussian-prime support and bounded body-diagonal searches, not this quotient.

**No equivalent published formula was located in this targeted search.** This is not a priority claim: the identity is already an elementary consequence of the repository's M-76 and M-161, and the literature search was not exhaustive across MathSciNet/zbMATH, dissertations, or multilingual sources.

Relevant search results: Leech's 1981 paper, Roberts' 2010 article, and the AMRAL common-hypotenuse search paper.

## 7. Proof boundary and research consequence

- **Proved:** \([\mathcal L_6/(t_1t_2t_3)]=[2]\) under the shared hypothetical primitive-perfect-cuboid hypotheses.
- **Not proved:** any new restriction on \(A,B,C,D\), the six atoms, or the half-angle parameters beyond M-76/M-161.
- **Not implied:** E1, a perfect-cuboid construction, or perfect-cuboid nonexistence.
- **Disposition:** record as a cross-theorem normalization audit, not a new theorem or obstruction.

## 8. Crosslinks

- M-76: `CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md`.
- M-161: `SIX_LEG_NINE_HYPOTENUSE_PRODUCT_SQUARECLASS_BRIDGE_2026-12-11.md`.
- M-142: `NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md`.
- M-175: `HALF_ANGLE_NINE_AREA_SIX_LEG_CANCELLATION_2026-12-11.md`.
- M-162: `CONGRUENT_PRODUCT_SIX_LEG_NINE_HYPOTENUSE_SQUARECLASS_SEPARATION_2026-12-11.md`.
