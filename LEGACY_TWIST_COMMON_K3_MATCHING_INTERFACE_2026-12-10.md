# The legacy twist triple is a third coordinate chart on the common K3 matching interface

**Claim:** M-99  
**Date:** 2026-12-10  
**Status:** exact composition of M-94 and M-97 at the squareclass-parity level. This is a structural crosslink, not an identification of curves, Selmer groups, or arithmetic inputs.

## 1. The three-coordinate matching interface

M-94 identifies the physical derived-triangle character map and the genus-five fifth-factor Kummer map as
\[
T=HO,\qquad \Phi=H\Pi,
\]
where
\[
H=
\begin{pmatrix}
1&1&0\\
0&1&1\\
1&0&1
\end{pmatrix}
\]
is the \(K_3\) vertex-edge incidence matrix over \(\mathbb F_2\). The maps \(O\) and \(\Pi\) are different compressions into the same three-coordinate opposite-edge/matching-character space. M-94 proves the shared factor \(H\), not equality of the inputs \(O\eta\) and \(\Pi\eta'\).

Write that matching-character space as
\[
\xi=(X,Y,Z),\qquad
X=[u q_B],\quad Y=[v q_C],\quad Z=[e q_A].
\]

## 2. The legacy Gaussian coordinates are another chart on this space

M-97 proves the exact legacy twist dictionary
\[
(c_1,c_2,c_3)=(2^\epsilon Z,Y,X),
\qquad
\epsilon=\mathbf1_{v_2(B)<v_2(C)}.
\]
Thus
\[
\boxed{\xi=(c_3,c_2,2^\epsilon c_1).}
\tag{1}
\]
There are two different local statements to keep separate:

- For the **valuation-parity vector** \((v_p(\cdot)\bmod2)\), the factor \(2^\epsilon\) contributes nothing at every odd prime because \(v_p(2)=0\). Thus the odd-prime valuation-parity coordinates are just the permutation \((c_3,c_2,c_1)\).
- For the **full local squareclass in \(\mathbb Q_p^\*/\mathbb Q_p^{\*2}\)**, \(2^\epsilon\) must not be discarded at odd \(p\): it is a unit, but it can be a nonsquare unit (for example when \(p\equiv3,5\pmod8\)). Globally, \([2]\) is nontrivial as well. At \(p=2\), the factor changes the valuation parity by \(\epsilon\).

In global squareclass notation, let
\[
P=
\begin{pmatrix}
0&0&1\\
0&1&0\\
1&0&0
\end{pmatrix}.
\]
Then (1) is exactly
\[
\xi=P(c_1,c_2,c_3)^T+\epsilon[2](0,0,1)^T,
\]
where the entries are elements of \(\mathbb Q^\*/\mathbb Q^{\*2}\). After taking \(p\)-adic valuation parity, the offset vanishes for odd \(p\) and remains \(\epsilon\) at \(p=2\).

## 3. The three-way structural connection

The repository now has three distinct constructions meeting at the same three-dimensional matching-character interface:

1. **Legacy \(Q(i)\) twist descent:** the three rational coefficients \((c_1,c_2,c_3)\), now identified by M-97 with a permutation and one 2-adic offset of \((X,Y,Z)\).
2. **Physical derived-triangle characters:** the map \(T=HO\) from M-94.
3. **Genus-five fifth-factor Kummer characters:** the map \(\Phi=H\Pi\) from M-94.

This explains why the older twist package and the newer K4/genus-five framework repeatedly exhibit three-coordinate and \(K_3\)-incidence patterns: they share a natural squareclass interface, not necessarily the same covering curve.

## 4. Strict limits

- \(O\eta\) and \(\Pi\eta'\) are not proved equal; M-94 explicitly leaves the arithmetic inputs distinct.
- The legacy genus-17 twist covers are not identified with the genus-five master-fiber curve.
- No map between their Jacobians, Selmer groups, local conditions, or Chabauty sets is constructed.
- The result does not strengthen E1 and does not imply perfect-cuboid nonexistence.

The next legitimate step is to compare local conditions after transporting squareclass coordinates through (1), prime by prime, without assuming an isomorphism of the covering curves.

## 5. Crosslinks

- M-94 — common \(K_3\) incidence factorization \(T=HO,\Phi=H\Pi\).
- M-97 — full legacy Gaussian twist dictionary.
- M-98 — B-star transversal of the three opposite-edge pairings.
- M-20 — opposite-edge quotient and matching classes.
- PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md.
- LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md.
- research/claims.json — machine-readable claim M-99.


## 6. Common-twist normalization

The product relation from M-97 is
\[
[c_1c_2c_3]=[2^\epsilon XYZ].
\]
Since M-20's pairwise-product quotient has diagonal kernel, \(XYZ\) fixes the common-twist representative. Thus the legacy twist product is also a normalizer for the common K3 matching interface, up to the same 2-adic correction.


## 7. The \(K_3\) operator is literally the M-20 pairwise-product operator

In additive \(\mathbb F_2\) squareclass-parity coordinates, M-20's map
\[
(X,Y,Z)\longmapsto(XY,YZ,XZ)
\]
has matrix
\[
\begin{pmatrix}
1&1&0\\
0&1&1\\
1&0&1
\end{pmatrix}=H.
\]
So M-94's \(K_3\) incidence operator is not merely analogous to the opposite-edge quotient: it is the same linear operator, with the same diagonal kernel \(\langle(1,1,1)\rangle\). M-97 supplies the legacy twist chart on its input space. This is the exact algebraic reason the three strands meet.


## 8. Quarter-character coordinates (M-100)

The quarter-character products satisfy
\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3).
\]
After dividing the middle coordinate by 2, they are exactly the same \(K_3\) pairwise-product map. The branch-dependent \(2^\epsilon\) cancels against the quarter-character square/twice-square choice. See [M-100](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).


## 9. Modular \(X(8)\) chart (M-101)

M-101 proves the legacy parameter \(s\) equals the modular parameter \(\xi\), and the modular twist triple is \((d_1,d_2,d_3)=(2c_1,c_3,c_2)\). Thus the common matching interface has a fourth explicit chart: physical opposite-edge classes \((X,Y,Z)\), legacy twists \((c_1,c_2,c_3)\), modular twists \((d_1,d_2,d_3)\), and the genus-five K3 incidence coordinates. The underlying curves remain distinct.
