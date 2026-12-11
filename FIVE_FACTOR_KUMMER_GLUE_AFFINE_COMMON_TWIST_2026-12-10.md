# Fifth-factor Kummer gluing is an affine shadow of the four-quotient map

**Date:** 2026-12-10  
**Claim:** M-91  
**Status:** exact squareclass identities and F2 rank/kernel theorem for the distinguished five elliptic points induced by one genus-five rational point. This is a gluing relation, not a full Jacobian Selmer computation.

## 1. Squareclass identity linking the weighted and unweighted sums

Use
\[
L_i=\tau+y_i,\qquad S_{ij}=y_i+y_j,\qquad
r_i=\frac{y_i}{d_i\tau},\qquad R_{ij}=r_i+r_j,
\]
where \(d_U=U,d_V=V,d_W=W\) and \(y_i^2=\tau^2+d_i^2\). Write lower-case letters for squareclasses in \(\mathbb Q^\times/\mathbb Q^{\times2}\):
\[
l_i=[L_i],\quad s_{ij}=[S_{ij}],\quad \rho_{ij}=[R_{ij}].
\]
Also define the fixed-point squareclass
\[
b_{ij}=\left[\frac{d_i+d_j}{2d_id_j\tau}\right].
\]

A direct identity gives
\[
S_{ij}R_{ij}
=\frac{(d_i+d_j)(\tau^2+d_id_j+y_iy_j)}{d_id_j\tau}.
\]
Since
\[
\tau^2+d_id_j+y_iy_j
=\frac{(L_iL_j+d_id_j)^2}{2L_iL_j},
\]
we obtain the squareclass relation
\[
\boxed{\rho_{ij}=b_{ij}+l_i+l_j+s_{ij}.}
\]
This is the exact bridge from the new weighted-sum inputs of \(Q_B\) to the six unweighted Kummer sums of \(Q_{UV},Q_{UW},Q_{VW},Q_\Sigma\).

## 2. The fifth Kummer vector is determined by the other four

Let \(H_K\) be the pairwise-sum matrix
\[
H_K=\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix},
\]
The three pairwise quotient Kummer vectors and the \(\Sigma\)-quotient vector are
\[
\begin{aligned}
\delta_{UV}&=H_K(l_U,l_V,s_{UV})^T,\\
\delta_{UW}&=H_K(l_U,l_W,s_{UW})^T,\\
\delta_{VW}&=H_K(l_V,l_W,s_{VW})^T,\\
\delta_\Sigma&=H_K(s_{UV},s_{UW},s_{VW})^T.
\end{aligned}
\]
The fifth quotient has
\[
\delta_B=H_K(\rho_{UV},\rho_{UW},\rho_{VW})^T.
\]
Substitute the squareclass identity from §1. In the Kummer coordinate order of M-27/M-29 this gives
\[
\boxed{
\delta_B=
\begin{pmatrix}c_1\\c_2\\c_3\end{pmatrix}
+
\begin{pmatrix}
(\delta_{VW})_1\\
(\delta_{UW})_1\\
(\delta_{UV})_1
\end{pmatrix}
+\delta_\Sigma,
}
\]
where the constants are
\[
\begin{aligned}
c_1&=b_{UV}+b_{UW}
=\left[\frac{(U+V)(U+W)}{VW}\right],\\
c_2&=b_{UV}+b_{VW}
=\left[\frac{(U+V)(V+W)}{UW}\right],\\
c_3&=b_{UW}+b_{VW}
=\left[\frac{(U+W)(V+W)}{UV}\right].
\end{aligned}
\]
Here \((\delta_{ij})_1\) denotes the first coordinate, the pairwise sum of the two \(L\)-classes on that elliptic half. The \(\Sigma\)-coordinates are ordered as \((s_{UV}+s_{UW},s_{UV}+s_{VW},s_{UW}+s_{VW})\).

The offset \(c=(c_1,c_2,c_3)\) is independent of \(\tau\) and has even weight:
\[
c_1+c_2+c_3
=\left[
\left(\frac{(U+V)(U+W)(V+W)}{UVW}\right)^2
\right]=0.
\]
Thus the fifth elliptic Kummer vector is an **affine function** of the four earlier quotient Kummer vectors, with a fixed offset determined only by the second Euclid triple \((U,V,W)\).

## 3. The five-factor observation matrix has the same rank and common kernel

Take the six old input bits in order
\[
(l_U,l_V,l_W,s_{UV},s_{UW},s_{VW}).
\]
Stack the three pairwise quotient maps, the \(\Sigma\)-quotient map, and the linear part of the \(B\)-quotient map. This is a \(15\times6\) matrix. Its rank is
\[
\boxed{\operatorname{rank}_{\mathbb F_2} M_5=5,\qquad
\ker M_5=\langle(1,1,1,1,1,1)\rangle.}
\]
The fifth block adds no new rank: its rows are already in the row span of the first four blocks. The affine constant \(c\) changes the output origin but not the rank or kernel.

The common twist survives. If
\[
l_i\mapsto l_i+\lambda,\qquad s_{ij}\mapsto s_{ij}+\lambda
\]
for one \(\lambda\in\mathbb F_2\), then every old Kummer vector is unchanged. Each \(\rho_{ij}=b_{ij}+l_i+l_j+s_{ij}\) also changes by
\[
\lambda+\lambda+\lambda=\lambda,
\]
so all three \(\rho\)-bits flip together; \(H_K\) kills that common flip. Therefore the fifth elliptic factor does **not** remove M-29's common all-six twist.

This is a precise negative result: adding the fifth distinguished elliptic Kummer vector does not resolve the old common-twist ambiguity. It is nevertheless useful, because it gives the exact affine gluing relation that five independent elliptic classes would have to satisfy in order to come from the same genus-five point.

## 4. Interpretation for the 968-fiber full-five audit

The five-factor Jacobian decomposition is not a product of five independent Kummer problems on the distinguished point. The fifth factor's Kummer image is constrained by the other four through the formula in §2. This is a concrete candidate gluing condition to look for in the companion full-five descent package.

The result does **not** show that the full-five descent is this five-factor construction. It does not identify the isogeny kernel, the full Selmer group, or all local conditions. Nor does it prove a cuboid obstruction. It only gives the exact relation satisfied by the five elliptic Kummer images induced by a rational point on \(C\).

## 5. Matrix and graph interpretation

There are two exact appearances of the same rank-two pairwise-sum operator (with row permutations determined by output ordering):
1. pairwise products on each of the five elliptic halves, in Kummer order \((xy,xz,yz)\);
2. the affine Gaussian torsion-orientation map O2, whose displayed rows are a permutation of the Kummer rows.
The 8-by-8 Hadamard table supplies the character labels for the six half-functions and organizes this operator, but is not itself the 3-by-3 map.

M-89 identifies the six unweighted sum forms with six weight-one/weight-two characters. M-90 adds the complementary elliptic factor and its weighted sums. M-91 shows that these weighted sums are not independent: their Kummer vector is an affine recombination of the four earlier quotient vectors. The common-flip kernel is therefore a genuine shared gauge direction across the five-factor distinguished-point system.

## 6. Crosslinks and next target

- GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md — fifth half and weighted sums (M-90).
- GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md — eight-point character table (M-89).
- GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md — four-quotient \(12\times6\) map (M-29).
- GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md — first three quotient halves (M-27).
- COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md — O2.
- 968-fibers-(Cipollini)/docs/61_common_full_five_descent_global_gate.md — the unresolved full-five descent gate.

Next target: combine the affine gluing relation with M-28's sparse local sum-edge image and M-90's weighted-sum difference identities. The target is a local restriction on the five-factor gluing class; merely restating the rank-five common kernel is not progress.


## 4A. The M-28 sparse local image collapses by opposite K4 edges

In the all-odd rank-two Kummer-\(T\) branch, M-28 proves that for an odd \(p\mid N\), the six unweighted sum-edge parity vector
\[
s_p=(BE,BG,BD,EG,ED,GD)\bmod2
\]
is either zero or one-hot. The linear part of the fifth-factor formula in §2 is the map
\[
\phi:
\begin{pmatrix}BE\\BG\\BD\\EG\\ED\\GD\end{pmatrix}
\longmapsto
\begin{pmatrix}
BG+BD+EG+ED\\
BE+BD+EG+GD\\
BE+BG+ED+GD
\end{pmatrix}.
\]
Its matrix has rank two and image the even-weight subspace of \(\mathbb F_2^3\). On the seven M-28 local states:
\[
\begin{array}{c|c}
s_p&\phi(s_p)\\ \hline
000000&000\\
100000\ (BE)&011\\
010000\ (BG)&101\\
001000\ (BD)&110\\
000100\ (EG)&110\\
000010\ (ED)&101\\
000001\ (GD)&011
\end{array}
\]
Thus the fifth-factor Kummer vector at p is \(c_p+\phi(s_p)\), where \(c_p\) is the valuation-parity vector of the fixed offset c. It sees the six nonzero sum edges only in three opposite-edge pairs:
\[
BE\sim GD,\qquad BG\sim ED,\qquad BD\sim EG.
\]
This does not lose information from the full four-quotient system: M-46 already proves that the four-quotient map is injective on M-28's seven admissible local states. It does show that the fifth factor alone is a coarser local fingerprint, and that its local value is completely predicted by the old sparse edge vector plus c_p.


The two nonzero coordinates in each \(\phi(e)\) are the two \(E_B\) 2-torsion Kummer slots activated by that edge; the zero coordinate is the omitted slot. Thus the linear part is the quotient map from the six edges of the sum \(K_4\) to the three edges of the \(U,V,W\) coordinate triangle, identifying opposite edges. This is distinct from M-30's two-face map to the four elliptic quotient faces; the two maps should be compared, not conflated.

- GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md — M-28 sparse one-edge local image.
- LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md — M-46 injectivity on the seven admissible local states.
- CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md and WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md — M-85/M-86 Euclid factor locations.


The physical six sums differ from \(L_i,S_{ij}\) by the common scale \(U/A\). Its valuation contributes the all-six vector \(111111\), which lies in \(\ker\phi\). Therefore the displayed \(\phi(s_p)\) is independent of that common normalization and applies directly to M-28's physical sum-parity vector.
