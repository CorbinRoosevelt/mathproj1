# The quarter-character products are the pairwise products of the legacy Gaussian twists, with one fixed factor of two

**Claim:** M-100  
**Date:** 2026-12-10  
**Status:** exact synthesis of the derived-triangle quarter-character identities and the full legacy twist dictionary. The factor-of-two cancellation is proved by the two possible 2-adic orderings. This is a coordinate identity, not a cuboid obstruction.

## 1. Inputs

Assume a hypothetical primitive perfect cuboid with odd edge \(A\), even edges \(B,C\), face diagonals \(E,F,G\), and body diagonal \(D\). Define
\[
\beta=v_2(B),\qquad \gamma=v_2(C),\qquad
\epsilon=\mathbf 1_{\beta<\gamma}.
\]
The primitive Pythagorean condition on \((B/e,C/e,G/e)\) gives \(\beta\ne\gamma\).

Use the three derived-triangle gcds
\[
K_A=\gcd(AD,BC),\quad K_B=\gcd(BD,AC),\quad
K_C=\gcd(CD,AB),
\]
and the quarter-character products
\[
W_A=(A+F)(D+F)(A+E)(D+E),
\]
\[
W_B=(B+G)(D+G)(B+E)(D+E),
\]
\[
W_C=(C+G)(D+G)(C+F)(D+F).
\]
The quarter-character theorem recorded in [DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md](DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md) gives:
- \(K_AW_A\) is a square;
- \(K_BW_B\) is a square if \(\beta<\gamma\), and \(2K_BW_B\) is a square if \(\beta>\gamma\);
- \(K_CW_C\) is a square if \(\gamma<\beta\), and \(2K_CW_C\) is a square if \(\gamma>\beta\).

M-97 gives the full Gaussian twist dictionary
\[
(c_1,c_2,c_3)=(2^\epsilon Z,Y,X),
\quad X=[uq_B],\ Y=[vq_C],\ Z=[eq_A],
\]
and hence
\[
[K_A]=c_2c_3,\qquad
[K_B]=2^\epsilon c_1c_2,\qquad
[K_C]=2^\epsilon c_1c_3.
\]

## 2. Exact cancellation of the orientation branch

All equations below are in \(\mathbb Q^\*/\mathbb Q^{\*2}\).

For \(A\), the quarter-character identity immediately gives
\[
[W_A]=[K_A]=c_2c_3.
\]

For \(B\), split into the two exhaustive cases:
- If \(\beta<\gamma\), then \(\epsilon=1\) and \(K_BW_B\) is square. Thus
  \[
  [W_B]=[K_B]=2c_1c_2.
  \]
- If \(\beta>\gamma\), then \(\epsilon=0\) and \(2K_BW_B\) is square. Thus
  \[
  [W_B]=2[K_B]=2c_1c_2.
  \]

The branch disappears: the same formula holds in either ordering.

For \(C\):
- If \(\beta<\gamma\), then \(\epsilon=1\) and \(2K_CW_C\) is square. Thus
  \[
  [W_C]=2[K_C]=2\cdot2c_1c_3=c_1c_3.
  \]
- If \(\beta>\gamma\), then \(\epsilon=0\) and \(K_CW_C\) is square. Thus
  \[
  [W_C]=[K_C]=c_1c_3.
  \]

Again the branch disappears. We obtain the orientation-free dictionary
\[
\boxed{
([W_A],[W_B],[W_C])
=(c_2c_3,\;2c_1c_2,\;c_1c_3).
}
\tag{1}
\]

This is stronger than simply saying the quarter-character branch is synchronized with the even-edge ordering: after rewriting in the legacy twist coordinates, the branch-dependent factors cancel to a fixed coordinate offset.

## 3. A new product law and the K3 quotient

Multiplying (1),
\[
\boxed{[W_AW_BW_C]=[2].}
\tag{2}
\]
Thus the product of the three quarter-character factors is twice a rational square. The factor \(2\) is forced and does not depend on whether \(B\) or \(C\) has the larger 2-adic valuation.

After correcting the middle coordinate by \(2\), equation (1) is exactly the M-20 pairwise-product map:
\[
([W_A],[W_B/2],[W_C])
=(c_2c_3,c_1c_2,c_1c_3).
\]
Its additive matrix is the same \(K_3\) matrix
\[
H=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix},
\]
with diagonal common-twist kernel. Hence the quarter-character triple, after the fixed middle-coordinate correction, determines the legacy twist triple up to common multiplication by a squareclass.

M-97/M-99 also provide the total-product normalizer
\[
[c_1c_2c_3]=[2^\epsilon XYZ].
\]
That product fixes the common-twist ambiguity. In particular, the three quarter-character classes together with the known legacy total product recover all three twist coordinates exactly.

For clarity, if \(T=[c_1c_2c_3]\), then
\[
[c_1]=\frac{[W_B/2][W_C]}{T},\qquad
[c_2]=\frac{[W_A][W_B/2]}{T},\qquad
[c_3]=\frac{[W_A][W_C]}{T}.
\]
All divisions are in the squareclass group (equivalently, multiplication, since every class has order two).

## 4. Cross-program meaning

This connects four strands that had previously been recorded separately:

1. the physical six-atom K4 and opposite-edge classes \(X,Y,Z\) (M-20);
2. the full legacy Gaussian twist coordinates \(c_1,c_2,c_3\) (M-97);
3. the common \(K_3\) incidence operator and its diagonal kernel (M-94/M-99);
4. the quarter-character products \(W_A,W_B,W_C\) and their 2-adic square/twice-square orientation (derived-triangle crosswalk).

The key new simplification is that the branch-dependent quarter-character theorem becomes the fixed formula (1) in the legacy twist chart. This may be useful when transporting local conditions: the only fixed correction is the middle factor \(2\), while the separate \(2^\epsilon\) in the twist-to-matching dictionary is retained in the total-product normalizer.

## 5. Scope and limitations

- The result assumes a hypothetical primitive perfect cuboid with all face and space diagonals integral.
- The quarter-character theorem is an external formalized input inspected in the repository's literature crosswalk; this repository has not rebuilt that external Lean development.
- M-97 is a hand proof recorded in its own note; the M-100 composition is a direct two-case derivation from M-97 and the quarter-character theorem.
- No covering curves, Jacobians, Selmer groups, or local conditions are identified.
- No E1 contradiction, finiteness result, or perfect-cuboid nonexistence conclusion follows.
- The formula \([W_AW_BW_C]=[2]\) is a necessary squareclass identity, not an obstruction.

## 6. Crosslinks

- [M-20 opposite-edge quotient](OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md).
- [M-94 physical/genus-five \(K_3\) intertwining](PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md).
- [M-97 full Gaussian twist dictionary](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md).
- [M-99 common \(K_3\) matching interface](LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md).
- [Derived-triangle quarter-character crosswalk](DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md).
- [research/claims.json](research/claims.json), claim M-100.


## 7. The three normalizer pairwise gcds are the twist coordinates

The matching-normalizer matrix note proves the integer identities
\[
\gcd(K_A,K_B)=vq_C,\quad
\gcd(K_A,K_C)=uq_B,\quad
\gcd(K_B,K_C)=eq_A.
\]
Their squareclasses are therefore
\[
[\gcd(K_A,K_B)]=c_2,\quad
[\gcd(K_A,K_C)]=c_3,\quad
[\gcd(K_B,K_C)]=2^\epsilon c_1.
\]
So the legacy twist coordinates are not only opposite-edge atom pairings: they are exactly the three pairwise-intersection classes of the three derived-triangle normalizers, with the known factor \(2^\epsilon\) in the \(K_B,K_C\) intersection. This gives a second geometric reading of the M-97 dictionary.

In these terms, the quarter-character normal form is
\[
[W_A]=[\gcd(K_A,K_B)\gcd(K_A,K_C)],
\]
\[
[W_B]=2^{1+\epsilon}[\gcd(K_A,K_B)\gcd(K_B,K_C)],
\qquad
[W_C]=2^\epsilon[\gcd(K_A,K_C)\gcd(K_B,K_C)]
\]
as squareclasses. The middle factor 2 is exactly the residual factor in (1).


## 8. Modular \(X(8)\) form (M-101)

Since the legacy parameter is exactly the modular parameter, \(d_1=2c_1,d_2=c_3,d_3=c_2\). The quarter-character normal form (1) becomes
\[
([W_A],[W_B],[W_C])=(d_2d_3,d_1d_3,2d_1d_2).
\]
Thus the fixed factor 2 is in the third modular-coordinate product. See [M-101](LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md).


## Exceptional-prime support in the modular chart (M-102)

The B-star \(\{e,q_B,v\}\) selects one of \(d_1,d_2,d_3\) at 5, and the corresponding \(W\)-classes are the two pairwise products containing that twist. At 3, only \(d_1/e\) and \(d_3/v\) can overlap the weighted-sum support. See [M-102](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md).
