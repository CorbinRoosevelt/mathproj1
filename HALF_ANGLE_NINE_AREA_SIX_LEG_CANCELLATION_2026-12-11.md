# Half-angle cancellation against the nine-area / six-leg quotient

**Date:** 2026-12-11  
**Type:** cross-family squareclass audit; no new M-number.  
**Status:** exact hand-proved corollary of M-76 and M-175 for every hypothetical primitive positive perfect cuboid with integral face and body diagonals. The apparent pattern is real, but it is a repackaging of established product identities, not an independent obstruction.

## 1. Pattern noticed across the full theorem sequence

The early congruent-number layer and the later area/matching-leg layer carry the same squareclass (N), but the repository had not explicitly cancelled them against one another:

- **M-76** (built from the early derived-triangle results) gives
  [
  [t_1t_2t_3]=[N],qquad N=operatorname{sf}(ABCD/2),
    ]
  where
  [
  t_1=rac{AD}{EF+BC},quad
  t_2=rac{BD}{EG+AC},quad
  t_3=rac{CD}{FG+AB}.
  ]
- **M-175** (built from M-83, M-142, M-161 and the nine-network valuation theorems) gives
  [
  [L_6/Pi_A]=[NPDZ],
  ]
  where (L_6) is the product of the six normalized matching-triangle legs,
  (Pi_A) is the product of the nine primitive triangle areas,
  (P=uveq_Aq_Bq_C), and (Z=EFG/P).

This suggests the question:

> **Question.** If the common congruent-number squareclass is removed from the M-175 quotient by dividing by the product (t_1t_2t_3), what squareclass remains? Does it simplify to a geometric product involving only the face and body diagonals?

## 2. Answer: exact cancellation to the four-diagonal product

All squareclasses below are in (mathbb Q_{>0}^{*}/mathbb Q_{>0}^{*2}). By M-76 and M-175,
[
egin{aligned}
left[rac{L_6}{Pi_A,t_1t_2t_3}ight]
&=left[rac{L_6}{Pi_A}ight],[t_1t_2t_3]^{-1}\
&=[NPDZ],[N]^{-1}\
&=[PDZ].
end{aligned}
]
But (Z=EFG/P), so (PZ=EFG) exactly. Therefore
[
oxed{left[rac{L_6}{Pi_A,t_1t_2t_3}ight]=[DEFG].}
	ag{1}
]

Thus the answer to the question is yes: after cancelling the shared congruent-number invariant, the residual class is precisely the product of the three face diagonals and the body diagonal.

This is not a new independent theorem about the existence of a cuboid. It is a clean cross-family normalization identity: the early three-point congruent-number datum and the later six-leg/nine-area datum have the same (N)-component, and their quotient removes it exactly.

## 3. Independent algebra check (no reliance on squareclass bookkeeping alone)

The source product identities give
[
L_6=rac{(ABCD)^3}{P^4},qquad
Pi_A=2DEFG,W^2,qquad
PZ=EFG
]
for the integer (W) of M-142. The M-76 identity says
[
t_1t_2t_3=N,r^2
]
for some positive rational (r). Hence
[
rac{L_6}{Pi_A t_1t_2t_3}
=
rac{(ABCD)^3}
{2D(EFG)P^4W^2,N r^2}.
]
Its squareclass is
[
[2ABCDcdot D P Z],[N]^{-1}
=[NPDZ],[N]^{-1}
=[DEFG],
]
which agrees with (1). The factor (2) is already absorbed in (N=operatorname{sf}(ABCD/2)); no extra factor of (2) survives.

## 4. Is this a real pattern or a false positive?

It is a **real exact pattern**, for a simple reason: both source theorems use the identical invariant (N=operatorname{sf}(ABCD/2)), and the residual (PZ) is not merely square-equivalent to (EFG); it equals (EFG) as an integer.

The potential false positive would be to infer that the quotient in (1) is itself a square, or that (DEFG) must be a square. Neither follows. The theorem fixes its squareclass but does not determine that class to be trivial. In particular, this cancellation adds no contradiction to the perfect-cuboid problem and assumes neither E1 nor a Kummer target branch.

## 5. Literature check

The targeted literature question was whether the specific normalized relation
[
left[rac{L_6}{Pi_A,t_1t_2t_3}ight]=[DEFG]
]
(or an equivalent statement identifying the product of the four cuboid diagonals as the residual class after cancelling the congruent-number invariant) is already stated in the inspected literature.

The sources inspected/search-indexed provide the adjacent ingredients:

- Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650, develops the squarefree invariant (N), the positive cuboid points, and their congruent-number setting.
- Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643, establishes the rank-at-least-two property for the three points.
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives Gaussian-integer cuboid parametrization.
- Leech, *A Remark on Rational Cuboids* (1981), develops derived-cuboid transformations.
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, develops the master-tuple/E1 setting.
- The recent AMRAL common-hypotenuse work addresses body-diagonal prime support and bounded searches.

No equivalent normalized six-matching-leg / nine-area / three-half-angle identity was located in these sources. The exact cancellation above is supplied by composing the repository's M-76 and M-175 formulas. This is a **targeted negative literature result**, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search was completed. The elementary squareclass manipulation itself is not claimed as novel mathematics.

## 6. Repository interpretation

This crosswalk connects two layers that should remain separately labelled:

1. **Congruent-number layer (M-76):** the three positive derived-triangle points carry total class ([N]).
2. **Area/matching layer (M-175):** the six normalized matching legs relative to the nine primitive areas carry class ([NPDZ]).
3. **Cancelled interface:** after dividing by the three-point product, only ([DEFG]) remains.

The identity is useful as a normalization check for future cross-network formulas: any proposed refinement of the six-leg/nine-area quotient that also incorporates the three half-angle parameters must reduce to the four-diagonal class in (1).

**Dependencies:** M-76, M-116, M-142, M-161, M-175.  
**Non-results:** no proof of E1, no proof that (DEFG) is a square, no perfect-cuboid construction, and no nonexistence result.
