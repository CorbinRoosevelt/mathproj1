# Explicit Kummer images of the three pairwise elliptic halves

**Date:** 2026-12-10  
**Claim:** M-27  
**Status:** exact algebraic identity obtained by substituting Cipollini's explicit halves into the standard split-cubic Kummer map. It is a new cross-coordinate calculation relative to the inspected repository notes; no absolute literature-priority claim and no cuboid obstruction.

## 1. Setup

Use the genus-five coordinate crosswalk in `GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md):
[
t:=\tau=\frac{UB}{A},\qquad
y_U=\frac{UE}{A},\quad y_V=\frac{UG}{A},\quad y_W=\frac{UD}{A},
]
where (E^2=A^2+B^2), (G^2=B^2+C^2), (D^2=A^2+B^2+C^2), and (U=m^2-n^2) is the odd Euclid leg in the second master pair. Then (y_i^2=t^2+d_i^2) for (d_U=U,d_V=V,d_W=W).

For (i,j\in\{U,V,W\}), Cipollini's elliptic quotient is
[
\mathcal E_{ij}:Y^2=X(X+d_i^2)(X+d_j^2),
]
and its explicitly given half of the genus-five point is
[
Q_{ij}=(x_{ij},z_{ij})
=((t+y_i)(t+y_j),\ (t+y_i)(t+y_j)(y_i+y_j)).
]

## 2. Exact factorization of the three Kummer coordinates

The standard split-cubic Kummer map at a point (Q=(x,z)) records
[
\delta(Q)=([x],[x+d_i^2],[x+d_j^2])
\in(\mathbb Q^*/\mathbb Q^{*2})^3,
]
with the usual product-square relation.

Since (d_i^2=y_i^2-t^2), direct factorization gives
[
\begin{aligned}
x_{ij}&=(t+y_i)(t+y_j),\\
x_{ij}+d_i^2&=(t+y_i)(y_i+y_j),\\
x_{ij}+d_j^2&=(t+y_j)(y_i+y_j).
\end{aligned}
]
Thus the three Kummer coordinates are the pairwise products of the three linear forms
[
L_i=t+y_i,\quad L_j=t+y_j,\quad S_{ij}=y_i+y_j:
]
[
\boxed{\delta(Q_{ij})=([L_iL_j],[L_iS_{ij}],[L_jS_{ij}]).}
]
Their product is a square, as required. This is not the trivial Kummer image of (2Q_{ij}): it is the generally nontrivial image of the *half*.

## 3. Physical-coordinate form

Substitute the physical formulas for (t,y_U,y_V,y_W). The common factor (U/A) contributes only squares to each Kummer coordinate, so:
[
\boxed{
\begin{aligned}
\delta(Q_{UV})={}&([(B+E)(B+G)],\\
&[(B+E)(E+G)],\\
&[(B+G)(E+G)]),\\[2mm]
\delta(Q_{UW})={}&([(B+E)(B+D)],\\
&[(B+E)(E+D)],\\
&[(B+D)(E+D)]),\\[2mm]
\delta(Q_{VW})={}&([(B+G)(B+D)],\\
&[(B+G)(G+D)],\\
&[(B+D)(G+D)]).
\end{aligned}}
]
Each row is ordered as (([x],[x+d_i^2],[x+d_j^2])). The factors (B+E,B+G,B+D,E+G,E+D,G+D) are positive integers in a positive cuboid.

Equivalently, for each pair (i,j), if (r_i=[t+y_i]), (r_j=[t+y_j]), and (s_{ij}=[y_i+y_j]), then the Kummer vector is
[
(r_i+r_j, r_i+s_{ij}, r_j+s_{ij})
]
in additive (mathbb F_2)-notation. This is exactly the same (3\times3) pairwise-product matrix
[
H=\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix}
]
that appears in the repository's opposite-edge squareclass quotient. It has rank two and diagonal kernel (langle(1,1,1)\rangle). The same abstract quotient therefore appears twice:
- opposite-edge classes ((X,Y,Z)) map to the three derived-triangle gcd characters;
- the three half-coordinate linear-form classes ((L_i,L_j,S_{ij})) map to the three Kummer coordinates of (Q_{ij}).

This is an algebraic reuse of a matrix, not an identification of the underlying classes. The diagonal/common-twist ambiguity is present in both maps.

## 4. What the three quotients jointly expose

The three pairwise elliptic halves use the following six physical sums:
[
B+E, B+G, B+D, E+G, E+D, G+D.
]
Their incidence is the edge set of a second (K_4), now on the four labels ({B,E,G,D}). The quotient (mathcal E_{UV}) sees the triangle ((B+E,B+G,E+G)); (mathcal E_{UW}) sees ((B+E,B+D,E+D)); and (mathcal E_{VW}) sees ((B+G,B+D,G+D)). The three triangles share edges in a tetrahedral pattern.

This is structurally parallel to, but distinct from, the original physical gcd (K_4) on vertices ({A,B,C,D}). It gives a second incidence layer:
- original (K_4): pairwise gcd atoms of physical lengths;
- sum-(K_4): linear factors controlling Kummer images of the elliptic halves.

A useful future calculation is to compute (v_p(B+E),ldots,v_p(G+D)) from the signed sum/difference identities and compare their parity with the six original gcd-atom coordinates. No such atom-to-sum valuation theorem is claimed here.

## 5. Connection to the all-odd torsion-T branch

M-25 assigns every odd (p\mid N) to a unique half-angle index (t_1,t_2,t_3), using the physical atom and (for ordinary-edge atoms) the larger endpoint valuation. M-27 does not replace that classification. It gives a new target for it: determine how the selected signed factor (Delta_i^\pm) controls the valuations of the six sum-linear forms appearing in the three elliptic halves.

The half-points (Q_{UV},Q_{UW},Q_{VW}) are correlated because they arise from the same genus-five point. Their three Kummer images cannot be chosen independently. The six-sum (K_4) packages this correlation without pretending that the original Kummer images of the doubled points are nontrivial: those doubled-point images remain trivial, as recorded in the genus-five crosswalk.

## 6. Scope and next tests

- The formulas are exact on the positive genus-five chart; degeneracies where a Kummer coordinate vanishes are excluded by positivity.
- The common scale (U/A) disappears in square classes because it occurs squared in each coordinate.
- No claim is made that the six sum factors are pairwise coprime, or that their prime support is determined by the six gcd atoms.
- No new local obstruction, height bound, or nonexistence theorem follows automatically.
- The immediate next target is a signed valuation-incidence matrix for the six sums (B+E,B+G,B+D,E+G,E+D,G+D), using M-23–M-25 and the product-difference identities. In particular, test whether a prime assigned to one (t_i) forces a parity relation among one triangle of the sum-(K_4).

## 7. Crosslinks

- `GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md`: genus-five model and explicit halves.
- `OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md`: same rank-two pairwise-product matrix and its diagonal kernel.
- `DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md`: completed physical atom-to-T-index support map (M-25).
- `TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md`: signed half-angle factors and Euclid coordinates.
- `THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md`: common congruent-number invariant and residual T condition.
- `ATOM_VISIBILITY_MATRIX_2026-12-09.md` and `MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md`: original physical atom incidence and minimal parity decoder.


## M-28 crosslink — local valuation fingerprints of the half-Kummer sum graph

`GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md` derives the six sum–difference identities for the second K4 on `(B,E,G,D)`, gives the atom-stratum parity vectors for odd `p|N` in the all-odd rank-two T branch, and computes the stacked `9×6` half-Kummer map. Its rank is 5 with common-twist kernel `(1,1,1,1,1,1)`. The local vectors depend on minimum endpoint valuations in `v,e,q_B,q_C`; singleton `B` retains the exceptional `E+G` bit. The companion audit checks identities and all 64 matrix inputs, not the hand valuation proof. This is not a cuboid obstruction.


## M-29 fourth-quotient completion

The fourth half `Q_Sigma` contributes the Kummer vector `([(E+G)(E+D)],[(E+G)(G+D)],[(E+D)(G+D)])`, i.e. the remaining `EG,ED,GD` triangle of the sum K4. These rows are already in the span of the first three quotient maps; the full `12×6` matrix has rank 5 and common-twist kernel. See `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`.

## External 2-cover descent comparison

Hast (arXiv:2009.10313v4) realizes 2-descent on genus-two curves through genus-five Kummer hyperplane sections and an isogeny of the genus-five Jacobian to a restriction of scalars of a genus-one Jacobian. The Cassels squareclass map (J(k)/2J(k)\to L^*/L^{*2}k^*) is a useful analogue for thinking about our six-sum Kummer parity matrix. It is not the same Jacobian or curve: the repository's genus-five master fibre is not shown to be a 2-cover quotient of a genus-two curve. A concrete bridge would require an explicit genus-two quotient and pullback of the six atom/sum functions.


## Infinity character-table crosslink (M-89)

The six physical Kummer sum functions (B+E,B+G,B+D,E+G,E+D,G+D), after common scaling, have divisor coefficient vectors at the eight rational infinity points equal to the six weight-one/weight-two characters of ((\mathbb Z/2)^3). They are the six edges of the character-space K4; the missing weight-three character is the triple-product genus-two quotient. See GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md.
