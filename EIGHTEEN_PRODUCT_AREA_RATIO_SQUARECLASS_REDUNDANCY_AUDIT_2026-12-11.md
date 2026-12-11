# Cross-theorem audit — the eighteen-object product and the area/hypotenuse ratio are the same squareclass

**Date:** 2026-12-11  
**Status:** exact redundancy/consistency audit; no new M-number. This records a cross-theorem pattern found by scanning the early K4/matching-leg results and the later nine-triangle results on `main`. It is not a new obstruction, E1 result, or nonexistence theorem.

## The question

M-142 and M-139 define two nine-object products:
[
\Pi_A=\prod_{U\in\mathcal A_9}U,\qquad
\Pi_H=\prod_{H\in\mathcal H_9}H.
]
M-172 studies their product (\Pi_{18}=\Pi_A\Pi_H). A separate crosswalk studies their quotient (\Pi_A/\Pi_H) and finds the six-atom squareclass ([2P]), where
[
P=uveq_Aq_Bq_C,\qquad Z=\frac{EFG}{P}.
]
This looks like two distinct global invariants: one from combining the networks and one from comparing them.

> **Question.** Are (\Pi_A\Pi_H) and (\Pi_A/\Pi_H) genuinely different squareclass measurements, or do they encode exactly the same arithmetic character? If they coincide, does that also explain why M-172's local minimum-endpoint parity and the ratio crosswalk's atom character agree?

**Answer: they are exactly the same squareclass.** The apparent second invariant is a false positive caused by the fact that the two expressions differ by the square (\Pi_H^2).

## Exact global identity

M-121/M-139 give
[
\Pi_H=(DZ)^3.
]
M-142 gives
[
\Pi_A=2DEFG\,W^2.
]
Since (EFG=PZ), the two expressions are
[
\Pi_A\Pi_H
=2EFGZ\,(D^2ZW)^2
=2PZ^2\,(D^2ZW)^2,
]
and
[
\frac{\Pi_A}{\Pi_H}
=2P\left(\frac{W}{DZ}\right)^2.
]
Consequently,
[
\boxed{
[\Pi_A\Pi_H]
=[\Pi_A/\Pi_H]
=[2P]
=[2EFGZ]
}
\quad\text{in }\mathbb Q_{>0}^*/\mathbb Q_{>0}^{*2}.
]
The first equality is completely general for nonzero rationals: the quotient of the product and ratio is (\Pi_H^2). The second and third equalities use the cuboid-specific product identities and (EFG=PZ).

This is an exact identity, not a numerical observation. It shows that M-172's eighteen-object squareclass and the area/hypotenuse product-ratio crosswalk are not independent global characters.

## Primewise interpretation across the early and late theorem families

For every prime (p), not merely (p\mid N_{\rm odd}),
[
v_p(\Pi_A\Pi_H)-v_p(\Pi_A/\Pi_H)
=2v_p(\Pi_H),
]
so their valuation parities agree identically.

On the odd physical squarefree support, M-167 and M-163 refine this common character:

- On singleton edge or singleton (D) support, the eighteen-object valuation is (6t), hence even.
- On any two-coordinate physical atom with endpoint valuations (r,s), (r+s) is odd and M-172 gives
  [
  v_p(\Pi_{18})=6\max(r,s)+\min(r,s)
  \equiv\min(r,s)\pmod2.
  ]
  The ratio (\Pi_A/\Pi_H) has exactly the same parity, because it differs from (\Pi_{18}) by the square (\Pi_H^{-2}). M-116's pairwise-coprime atom decomposition identifies this bit with (v_p(P)\bmod2).

This links M-75's physical atom minima, M-107's odd six-leg total, M-139/M-163's hypotenuse visibility, M-142/M-167's area valuations, and M-172's aggregate. M-173 then reads the complementary endpoint bit: since the six-leg total is odd at every (p\mid N_{\rm odd}), its quotient by (\Pi_{18}) has parity (1+\min(r,s)\equiv\max(r,s)\pmod2). On singleton support, the corresponding pair is six-leg parity (1) and eighteen-object parity (0).

Thus there are two useful local readouts (minimum and maximum endpoint parity), but they are not two independent bits on (N_{\rm odd}): the endpoint valuations have odd sum, so the bits are complementary. M-173 already records the leader-parity readout; this audit clarifies that replacing the eighteen-object product by the area/hypotenuse ratio does not create another readout.

## Literature check and answer boundary

Targeted web searches used the exact combinations “perfect cuboid nine primitive triangle areas hypotenuses valuation product gcd squareclass”, “product of the nine primitive triangle areas perfect cuboid”, “six normalized matching triangle legs perfect cuboid valuation”, and “valuation leader perfect cuboid squareclass”. The results located adjacent classical work, including:

- John Leech, *A Remark on Rational Cuboids* (1981), on the simultaneous quadratic equations and derived-cuboid transformations.
- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), on congruence and prime-divisor restrictions.
- Thomas A. Plick, *A New Constraint on Perfect Cuboids* (2017), on divisibility among the seven segment lengths.
- Standard references on primitive Pythagorean triangles and their areas.

The inspected/search-returned material does not state this repository's nine-area/nine-hypotenuse product identities or the six-atom normalization. But no literature priority claim is needed for the answer here: the equality of the two squareclasses follows formally from their definitions, and the ([2P]) evaluation follows from M-116/M-139/M-142. The search was targeted, not exhaustive; it cannot establish absolute novelty for the surrounding cuboid-specific identities.

Sources inspected or located: Leech (1981), Roberts (2010), Plick (2017), and standard Pythagorean-triangle references. Web search results: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26C1C29173FCB3E94C343C4ED8669FB3/S0008439500063608a.pdf/div-class-title-a-remark-on-rational-cuboids-div.pdf ; https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf ; https://math.colgate.edu/~integers/r3/r3.pdf .


## Explicit comparison with the early weighted-star theorem

There is an even stronger redundancy check than the complementary-parity calculation. M-83 gives the three positive matching-leg valuations on a two-coordinate atom as
[
(r+s,|r-s|,|r-s|).
]
The sum and gap recover the endpoints exactly:
[
max(r,s)=\frac{(r+s)+|r-s|}{2},\qquad
min(r,s)=\frac{(r+s)-|r-s|}{2}.
]
For singleton support, M-83 gives ((t,t,t)). Thus the early weighted-star data already determine all endpoint valuations and the leader vertex. M-172/M-173 add global product identities and a useful independent consistency check, but their two parity readouts contain strictly less local information than M-83. In particular, the apparent “two-bit recovery” is not a new arithmetic invariant or a missing endpoint datum.

This is the final novelty classification for the pattern: **real cross-network identity; false positive as new endpoint information**. The exact formulas should remain in the record as a cross-family checksum, not be promoted to a new M-number.

## Conclusion

The pattern is **real as an identity but a false positive as an additional invariant**. The eighteen-object product and the area/hypotenuse ratio carry exactly the same squareclass ([2P]). Their primewise minimum-endpoint parity is the atom character already present in (P); M-173's maximum-endpoint parity is its complement on (N_{\rm odd}), not an independent obstruction. No E1 conclusion, branch elimination, or perfect-cuboid nonexistence result follows.

## Cross-links

- M-75: physical six-atom support and endpoint minima.
- M-83/M-107: weighted valuation-leader star and odd six-leg total.
- M-116/M-139: (PZ=EFG) and the nine-hypotenuse cube.
- M-142/M-167: nine-area product and support valuations.
- M-172/M-173: eighteen-object aggregate and leader-parity quotient.
- `NINE_AREA_NINE_HYPOTENUSE_PRODUCT_RATIO_CROSSWALK_2026-12-11.md`: prior ratio formulation; this note makes its exact equivalence with M-172 explicit.
