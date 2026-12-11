# M-159 — six-atom area / three-fold hypotenuse square law

**Date:** 2026-12-11  
**Status:** exact cross-theorem identity, hand-proved by substitution of M-140 and M-142. Candidate-new relative to the inspected literature; not an independent obstruction, E1 proof, or nonexistence result.

## 1. The question prompted by the theorem sequence

The early K4 valuation-star results (M-83 and its weighted refinement) show that a prime's physical support is encoded by a three-edge star. The later nine-hypotenuse results make a striking global appearance of the same multiplicity: M-139 proves that the sum of the nine primitive-hypotenuse valuations is three times their maximum, and M-140 refines this to an exact higher-gcd spectrum. On the other hand, M-142 proves that the product of the nine primitive triangle areas is \(2DEFG\) times a square.

This suggests a cross-network question:

> **Question.** If one multiplies the product of all nine primitive triangle areas by the three-fold gcd energy of the nine primitive hypotenuses, is the remaining squareclass determined solely by the six physical gcd atoms? In particular, does restoring their product make the result exactly twice a square?

The answer is yes.

## 2. Notation

Let \(A,B,C\) be the edges, \(E,F,G\) the face diagonals, and \(D\) the body diagonal of a hypothetical primitive perfect cuboid. Define the six pairwise-coprime physical gcd atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\]
and put
\[
Q=q_Aq_Bq_C,\qquad P=uveQ.
\]
As in M-139, define
\[
x_E=\frac{E}{vq_C},\quad
x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A},\quad
Z=x_Ex_Fx_G=\frac{EFG}{P}.
\]
Let
\[
T=D/Q,\quad
R=\gcd(h_A,h_B,h_C),\quad
\Delta=\gcd(Q,T),
\]
where \(h_A=x_Ex_F,\ h_B=x_Ex_G,\ h_C=x_Fx_G\). Finally, M-142 defines the integer
\[
W=\frac{A^3B^3C^3D}{32P^3}.
\]

Write \(\mathcal A_9\) for the nine primitive face-, body-, and matching-triangle areas, and let
\[
\Pi_{\mathcal A}=\prod_{U\in\mathcal A_9}U.
\]
Write \(\mathcal H_9\) for the nine corresponding primitive hypotenuses. Its three-fold gcd energy is
\[
\mathfrak G_3(\mathcal H_9)
=\prod_{\substack{I\subseteq\{1,\ldots,9\}\\|I|=3}}
\gcd(K_i:i\in I),
\]
where the nine entries are indexed positions, as in M-140.

## 3. Theorem (M-159)

For every hypothetical primitive positive perfect cuboid,
\[
\boxed{
P\,\Pi_{\mathcal A}\,\mathfrak G_3(\mathcal H_9)
=2\bigl(DEFG\,W\,R^4\Delta\bigr)^2.
}
\tag{1}
\]
Equivalently,
\[
\boxed{
\operatorname{sf}\!\left(
P\,\Pi_{\mathcal A}\,\mathfrak G_3(\mathcal H_9)
\right)=2.
}
\tag{2}
\]
Thus the squareclass of the product of the nine primitive areas and the three-fold hypotenuse gcd energy is exactly the inverse squareclass of the six-atom product \(P\), with the universal factor \(2\):
\[
[\Pi_{\mathcal A}\mathfrak G_3]=[2P]
\quad\text{in }\mathbb Q^\*/\mathbb Q^{\*2}.
\tag{3}
\]
Here \([P^{-1}]=[P]\) in the squareclass group.

### Proof

M-142 gives the exact area-product identity
\[
\Pi_{\mathcal A}=2DEFG\,W^2.
\tag{4}
\]
M-140 gives the exact three-fold gcd-energy identity
\[
\mathfrak G_3(\mathcal H_9)=DZ\,R^8\Delta^2
=DZ\,(R^4\Delta)^2.
\tag{5}
\]
Multiplying (4) and (5), and then using the M-139 identity \(PZ=EFG\), yields
\[
\begin{aligned}
P\,\Pi_{\mathcal A}\,\mathfrak G_3
&=P(2DEFG\,W^2)\bigl(DZ(R^4\Delta)^2\bigr)\\
&=2D^2EFG(PZ)\,W^2R^8\Delta^2\\
&=2D^2(EFG)^2W^2R^8\Delta^2\\
&=2(DEFG\,W\,R^4\Delta)^2.
\end{aligned}
\]
This proves (1), and (2)–(3) follow immediately. \(\square\)

No new prime-support classification is required: the point is the exact cancellation \(PZ=EFG\), which couples the physical six-atom normalization to the two distinct nine-object networks.

## 4. What the identity says prime by prime

Because the six physical atoms are pairwise coprime, the squareclass of \(P\) is the product of six disjoint atom squareclasses. Equation (3) says that the parity of the combined area/hypotenuse incidence product is not an arbitrary residual class: it is exactly the physical atom parity character, shifted by the fixed factor \(2\).

This is a bridge between three layers that are usually treated separately:

- M-83's physical \(K_4\) support and valuation-leader star;
- M-142's nine-area product, whose square factor is \(W^2\);
- M-140's three-fold hypotenuse gcd energy, whose square factor is \((R^4\Delta)^2\).

The diagonal overlap \(\Delta\) and matching overlap \(R\) disappear into the explicit square on the right. The surviving squareclass is controlled only by the physical atom product \(P\) and the parity prime \(2\).

This identity is global and exact, but it does not say that \(P\) is a square, nor that either network's product is separately a square. It also does not imply that any individual atom has a prescribed parity valuation.

## 5. Literature check and priority boundary

The targeted question was whether the exact product
\[
( uveq_Aq_Bq_C)\,
(\text{product of nine primitive triangle areas})\,
(\text{three-fold gcd energy of nine primitive hypotenuses})
\]
had already been evaluated as twice a square, or whether an equivalent six-atom squareclass law was recorded.

The inspected literature supplies adjacent ingredients, but no equivalent combined identity was located:

- Dragan (2014) uses Euclid-generated face triangles in a restricted parity class, while explicitly allowing non-coprime generating pairs, so its triangles need not be primitive. It does not state this nine-area / nine-hypotenuse gcd-energy product.
- Plick (2017) proves modular divisibility constraints on the seven physical segment lengths, including a divisibility statement for their product; it does not use the nine primitive triangle areas or the three-fold gcd energy.
- Colman (1994) develops a Gaussian-integer parametrization for cuboids, but the inspected article does not state the area-product / higher-gcd-energy identity.
- The recent AMRAL common-hypotenuse work studies body-diagonal prime support and bounded searches; the inspected paper does not state this combined primitive-area and higher-gcd-energy squareclass.

The literature search therefore did **not** supply an answer to the exact question. The answer above is obtained directly from the already-proved M-140 and M-142 identities. This is a candidate-new cross-theorem corollary relative to the inspected sources, not an absolute priority claim. No exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 6. Scope and limitations

- The identity is conditional only on the existence of a primitive perfect cuboid; it uses no E1, Kummer-rank, or Smith-rank hypothesis.
- It is a direct synthesis of M-140 and M-142, not an independent proof of either theorem.
- It supplies an exact squareclass constraint, not a contradiction. In particular it does not prove E1, force \(P\) square, eliminate a prime-support stratum, or prove perfect-cuboid nonexistence.
- The familiar product of the seven physical segment lengths and its known divisibility restrictions are prior art; M-159 concerns a different object, namely all nine primitive triangle areas coupled to a three-fold gcd energy of all nine primitive hypotenuses.

## 7. Dependencies

- M-83: valuation-leader star on the three matching triangles and the physical \(K_4\).
- M-139: \(Z=EFG/P\) and the nine-hypotenuse prime valuation trichotomy.
- M-140: \(\mathfrak G_3=DZ R^8\Delta^2\).
- M-142: \(\Pi_{\mathcal A}=2DEFGW^2\).

Full identity (1) is the exact cross-network consequence of the two boxed product laws and the normalization \(PZ=EFG\).
