# Nine-area / nine-hypotenuse product-ratio crosswalk

**Date:** 2026-12-11  
**Status:** exact cross-theorem identity; deliberately not assigned a new M-number. The identity is a genuine arithmetic pattern, but its proof is already contained in the existing theorem chain M-116, M-139, M-140, M-142, and M-159. It is recorded here as a crosswalk and novelty-control, not as a new theorem.

## The question

The main branch separately develops:

- the product of the nine primitive triangle areas (M-142);
- the product and LCM of the nine primitive triangle hypotenuses (M-139);
- the six-atom normalization of the matching network (M-116);
- the higher gcd energy of the nine hypotenuses (M-140);
- the combined area/hypotenuse squareclass (M-159).

Does the quotient of the two nine-object products have a simple squareclass, and does it remember precisely the six physical gcd atoms?

## Answer

Write
\[
P=uveq_Aq_Bq_C,\qquad Z=\frac{EFG}{P},
\]
and let
\[
\Pi_{\mathcal A}=\prod_{U\in\mathcal A_9}U,\qquad
\Pi_{\mathcal H}=\prod_{K\in\mathcal H_9}K.
\]
M-142 gives
\[
\Pi_{\mathcal A}=2DEFG\,W^2,
\qquad
W=\frac{A^3B^3C^3D}{32P^3}\in\mathbb Z.
\]
M-139 gives
\[
\Pi_{\mathcal H}=(DZ)^3.
\]
Since M-116 gives \(PZ=EFG\), direct division yields
\[
\begin{aligned}
\frac{\Pi_{\mathcal A}}{\Pi_{\mathcal H}}
&=\frac{2DEFG\,W^2}{D^3Z^3}\\
&=\frac{2PZ\,W^2}{D^2Z^3}\\
&=\boxed{2P\left(\frac{W}{DZ}\right)^2}.
\end{aligned}
\]
Consequently, in \(\mathbb Q^\*/\mathbb Q^{\*2}\),
\[
\boxed{\left[\frac{\Pi_{\mathcal A}}{\Pi_{\mathcal H}}\right]=[2P].}
\]
Equivalently, the parity of the valuation difference between the total area product and total hypotenuse product is exactly the parity character of the six pairwise-coprime physical gcd atoms, with one additional fixed factor of \(2\):
\[
v_p(\Pi_{\mathcal A})-v_p(\Pi_{\mathcal H})
\equiv v_p(P)+\mathbf 1_{p=2}\pmod2.
\]
The identity is a rational squareclass statement; it does not assert that either product divides the other.

## Why this is a useful pattern

The area and hypotenuse networks have quite different local incidence laws. M-158 already shows that the nine-area valuation sum does not obey the nine-hypotenuse three-times-maximum law on a D-leading diagonal atom. Nevertheless, after multiplying across all nine objects, the quotient forgets the detailed local allocation and retains exactly the six-atom product squareclass (plus the fixed factor \(2\)).

Thus the local networks differ, while their global product quotient synchronizes them through the physical gcd atoms. This is the product-level counterpart to M-160's synchronization of the area/hypotenuse energy with the earlier quarter-character product.

## Is this new?

No new theorem is claimed. The displayed identity is an immediate composition of existing repository results:

1. M-142: \(\Pi_{\mathcal A}=2DEFGW^2\);
2. M-139: \(\Pi_{\mathcal H}=(DZ)^3\);
3. M-116: \(PZ=EFG\).

It is also already implicit in M-159 together with M-140: M-140 gives
\[
\mathfrak G_3(\mathcal H_9)=DZ(R^4\Delta)^2,
\]
so \(\mathfrak G_3(\mathcal H_9)/\Pi_{\mathcal H}\) is a rational square. M-159's
\[
P\Pi_{\mathcal A}\mathfrak G_3(\mathcal H_9)
=2(\text{integer})^2
\]
therefore gives the same squareclass relation. The direct three-line derivation above is shorter and makes the area/hypotenuse quotient visible.

## Literature check and boundary

Targeted web searches for perfect-cuboid products of primitive triangle areas and hypotenuses, and for an \(EFG/P\)-type normalization, returned standard Euler-brick/perfect-cuboid descriptions, Pythagorean-triangle area facts, and adjacent cuboid constraints, but no source stating this exact nine-area/nine-hypotenuse quotient. The inspected results included Leech's 1981 rational-cuboid note, Plick's 2017 segment-divisibility constraint, standard references on Euler bricks/perfect cuboids, and general Pythagorean-triangle area material. These sources establish the underlying geometry and primitive-triple context, not this nine-object product ratio.

That search is not an exhaustive priority review. In any event, the repository derivation is a short algebraic corollary of already recorded results, so the absence of an exact literature hit does not justify a novelty claim.

**Limit:** This squareclass identity does not force \(P\) to be a square, does not prove E1, does not exclude any support stratum, and does not prove perfect-cuboid nonexistence. Its value is as a clean global cross-network invariant and as a check against treating M-159's energy formulation as the only way to couple the two nine-object families.

## Repository cross-links

- M-116: THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md
- M-139: NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md
- M-140: NINE_TRIANGLE_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md
- M-142: NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md
- M-158: NINE_AREA_CUBIC_LCM_FALSE_POSITIVE_AND_SQUARECLASS_LAW_2026-12-11.md
- M-159: SIX_ATOM_AREA_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-11.md
- M-160: QUARTER_CHARACTER_NINE_NETWORK_SQUARECLASS_SYNCHRONIZATION_2026-12-11.md
