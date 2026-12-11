# Opposite-edge factorization of the six gcd atoms: the Beauville plane as a quotient

**Date:** 2026-12-09  
**Status:** exact algebraic synthesis of existing six-atom and derived-triangle identities. It is a new coordinate compression relative to the inspected repository notes; no claim of absolute literature priority and no new cuboid obstruction.

## 1. The overlooked pairing in the K4 picture

Use the K4 edge labels already established:
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,D),\quad q_B=\gcd(B,D),\quad q_C=\gcd(C,D).
\]

The three pairs of **opposite edges** of K4 are
\[
(AC,BD)=(u,q_B),\quad
(AB,CD)=(v,q_C),\quad
(BC,AD)=(e,q_A).
\]
Define their product classes
\[
X=[u q_B],\qquad Y=[v q_C],\qquad Z=[e q_A]
\]
in \(V=\mathbb Q^*/\mathbb Q^{*2}\), viewed as an \(\mathbb F_2\)-vector space.

The three derived-triangle leg gcds factor exactly as
\[
\boxed{[K_A]=XY,\qquad [K_B]=YZ,\qquad [K_C]=XZ.}
\]
Indeed, using the existing identities,
\[
K_A=uvq_Bq_C=(u q_B)(v q_C),
\]
\[
K_B=veq_Aq_C=(v q_C)(e q_A),
\]
\[
K_C=ueq_Aq_B=(u q_B)(e q_A).
\]

This packages six atom classes into three opposite-edge pair classes. The derived-triangle character plane is therefore the pairwise-product image of the three opposite-edge classes.

## 2. The 3-by-3 matrix and its one-dimensional gauge kernel

Write \(x,y,z\in\mathbb F_2\) for the exponents of \(X,Y,Z\) relative to any fixed prime or square-class coordinate. The map to the three character exponents is
\[
\begin{pmatrix}
k_A\\k_B\\k_C
\end{pmatrix}
=
H
\begin{pmatrix}x\\y\\z\end{pmatrix},
\qquad
H=
\begin{pmatrix}
1&1&0\\
0&1&1\\
1&0&1
\end{pmatrix}.
\]
Over \(\mathbb F_2\),
\[
\operatorname{rank}(H)=2,\qquad
\ker(H)=\langle(1,1,1)\rangle,
\]
and the image is the even-parity plane
\[
k_A+k_B+k_C=0.
\]

Thus the three derived-triangle characters determine the three opposite-edge pair classes **only up to a common twist**:
\[
(X,Y,Z)\longmapsto(\lambda X,\lambda Y,\lambda Z)
\]
leaves all three pairwise products unchanged, for any square class \(\lambda\).

Equivalently, the Beauville character plane is naturally
\[
(\mathbb F_2^3)/\langle(1,1,1)\rangle,
\]
not the full three-dimensional opposite-pair space. This explains exactly why the product relation \(K_AK_BK_C\in\mathbb Q^{*2}\) is automatic from pairwise products, and why the character data alone cannot recover the absolute common twist.

This is an algebraic quotient statement, not a claim that \(X,Y,Z\) are independent or arbitrary in cuboid arithmetic.

## 3. Relation to the existing K4 cut/cycle decomposition

The K4 note identifies:
- physical length incidence with the vertex-edge incidence matrix \(M\);
- its kernel with the three-dimensional cycle space;
- the derived-triangle characters with three cuts, of rank two;
- the product-only selector \(P\) with the star at the odd vertex \(A\);
- the remaining kernel after \(M,P\) with the opposite triangle \(BCD\).

The opposite-edge compression is a second coordinate system on this same structure. It groups the six edges into the three perfect matchings of K4. Each derived-triangle character is the product of two of these matching-pair classes. The two-dimensional character plane is the quotient by the diagonal/common-twist direction.

The useful distinction is:
- the K4 cycle space describes atom combinations invisible to physical vertex incidence;
- the opposite-edge quotient describes the information lost when passing from the three matching-pair classes to their pairwise products.

These are related linear-algebraic shadows, but they are not the same kernel and must not be conflated.

## 4. What this says about the matrix programme

The existing 6-column matrices \(M,T,P,Q_B,Q_C\) remain the correct support-level model. This note supplies a compressed 3-column factorization for \(T\):
\[
T=H O,
\qquad
O=
\begin{pmatrix}
1&0&0&0&1&0\\
0&1&0&0&0&1\\
0&0&1&1&0&0
\end{pmatrix},
\]
where columns of \(O\) are ordered \((u,v,e,q_A,q_B,q_C)\), so
\[
O(u,v,e,q_A,q_B,q_C)^T=(u+q_B,v+q_C,e+q_A)^T.
\]
The matrix identity is exact over \(\mathbb F_2\): the rows of \(HO\) are precisely the three derived-triangle character rows.

This factorization makes the role of each opposite-edge pair explicit and is a convenient interface for future weighted-prime calculations. It also gives a compact consistency check for any proposed new incidence row: first ask whether it distinguishes the common twist, or merely repeats pairwise-product information already present in the Beauville plane.

## 5. Prime-local refinement: what is known and what is missing

For a fixed prime \(p\), let
\[
\omega_p=(v_p(u),v_p(v),v_p(e),v_p(q_A),v_p(q_B),v_p(q_C))\pmod2.
\]
The opposite-pair parity vector is
\[
\rho_p=O\omega_p
=(v_p(uq_B),v_p(vq_C),v_p(eq_A))\pmod2.
\]
The derived-triangle character vector is \(H\rho_p\).

Separately, the physical weighted-K4 result says that if \(p\) lies on an atom edge joining lengths \(L_r,L_s\), then
\[
v_p(ABCD)=2v_p(\gcd(L_r,L_s))
+|v_p(L_r)-v_p(L_s)|,
\]
so for odd \(p\mid N=\operatorname{sf}(ABCD/2)\), the valuation gap on that edge is odd. In the specified rank-two Kummer-T branches, exactly one half-angle parameter \(t_i\) has nonzero \(p\)-valuation, and its sign selects one of \(\Delta_i^-\) or \(\Delta_i^+\).

The new compression does **not** identify the atom edge with \(i\), nor does it determine the sign. It does isolate a sharper intermediate target:

> Determine whether the signed valuation-gap data on the three opposite-edge pairs \((u,q_B),(v,q_C),(e,q_A)\), together with the common-twist class, determine the Kummer-T index \(i(p)\) and sign of \(v_p(t_i)\).

A proof would have to use the actual formulas
\[
t_1=\frac{AD}{EF+BC},\quad
t_2=\frac{BD}{EG+AC},\quad
t_3=\frac{CD}{FG+AB}
\]
and analyze the valuations of the sums and differences, including cancellation cases. A matching count or graph symmetry is not enough.

## 6. Immediate crosslinks and tests

1. K4 graph: K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md — six atoms as edges, cycle/cut spaces, rooted star and residual triangle.
2. Atom visibility: ATOM_VISIBILITY_MATRIX_2026-12-09.md — physical/product-only/E1 selectors and exact rank completion.
3. Beauville characters: DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md — exact \(K_i\) products and quarter-character orientation.
4. Torsion-T allocation: TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md — unique nonunit half-angle coordinate and signed \(\Delta_i^\pm\).
5. 5-adic signatures: E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md — unique 5-atom and the four allowed E1 normalization supports.
6. Repository atlas: REPOSITORY_CONNECTION_ATLAS_2026-12-09.md and SECOND_GENERATION_CROSSLINK_MATRIX_2026-12-09.md — global dependency routing.

Suggested exact tests:
- At \(p=3\), \(q_A,q_B,q_C\) are units, so the opposite-pair parity is controlled by \(u,v,e\); the residual visibility class \([e q_Bq_C]\) detects the \(e\)-orientation.
- At \(p=5\), exactly one atom contains 5. Record its edge, opposite-edge pair, E1 signature, and residual-class parity in one table; do not infer the half-angle index without the valuation calculation.
- At split primes \(p\equiv1\pmod4\), compare the physical q-atom and master-tuple Gaussian factor \(c=\gcd(a^2+b^2,m_0n)\). No equality between these quantities is currently known.

## 7. Novelty and verification boundary

The identities in §1 and the matrix calculation in §2 follow by direct substitution from the established six-atom and derived-triangle gcd formulas. The repository's K4 note already identifies the opposite edges geometrically, but the explicit three-variable factorization \(K_A=XY,K_B=YZ,K_C=XZ\), its rank-two quotient, and the common-twist ambiguity were not stated in the inspected K4, atom-visibility, or second-generation crosslink notes. This is a **new repository-level synthesis**, not an absolute novelty claim.

No new computation was required for the 3-by-3 matrix: its rank and kernel are verified by direct row reduction. No scripts, external Lean builds, or independent CAS runs were performed in this pass. The result is a structural reformulation only. It does not eliminate a cuboid case, prove E1, or establish unrestricted nonexistence.


## 8. Joint reconstruction with the physical and product-only projections

The opposite-pair quotient loses the common twist when viewed only through T=HO. M-21 shows a different and stronger reconstruction when the full atom coordinates are retained: stack the physical incidence M, the product-only selector P, and O. The resulting six-column map has rank six over F2; the first two O rows suffice. Thus the opposite-edge pairing information complements the product-only star projection to recover every atom parity. This does not contradict the H-kernel: H is a quotient from three pair classes to three character products, whereas M+P+O is a map on the original six atom coordinates. See JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md.


## Second occurrence of the pairwise-product quotient (M-27)

The same (3\times3) matrix (H) occurs in the Kummer images of the three pairwise elliptic halves on the genus-five curve: (([t+y_i],[t+y_j],[y_i+y_j])) maps to the three pairwise products. This is formally the same diagonal/common-twist quotient as the opposite-edge-to-derived-triangle map, but the classes are not identified. Physical forms and the second K4 are recorded in GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md.


## Second K4 comparison (M-28)

The M-27 genus-five half-point construction produces a different six-edge K4 on `(B,E,G,D)`. Its stacked pairwise-product Kummer map has rank 5 and common all-six-edge twist kernel, as shown in `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`. This is analogous in form to M-20's gauge kernel, but the input edge sets and maps are distinct; do not identify the two kernels as the same arithmetic class.


## 2026-12-10 crosslink to the legacy Gaussian twist product (M-97)

M-97 identifies \((c_1,c_2,c_3)=(2^\epsilon Z,Y,X)\), hence
\[
[c_1c_2c_3]=[2^\epsilon XYZ].
\]
Because the pairwise-product map \((X,Y,Z)\mapsto(XY,YZ,XZ)\) has diagonal common-twist kernel, the total product \(XYZ\) selects the representative in that kernel fiber. The older \(Q(i)\)-twist product therefore supplies the same common-twist normalizer, up to the known 2-adic correction. See [M-97](../LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md).


## 2026-12-10 crosslink to the genus-five \(K_3\) incidence matrix

The pairwise-product map on \((X,Y,Z)\) has the additive parity matrix
\[
H=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}.
\]
This is exactly the \(K_3\) vertex-edge incidence matrix used in M-94 for both \(T=HO\) and \(\Phi=H\Pi\). Thus the M-20 opposite-edge quotient and the M-94 common K3 factor are the same linear operator, with the same diagonal common-twist kernel. M-99 adds the legacy Gaussian twist coordinate chart.
