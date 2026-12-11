# Six-hypotenuse cross-network squareclass theorem

**Date:** 2026-12-11  
**Claim:** M-118  
**Status:** exact theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It couples the three primitive matching-derived triangles to the three primitive body-diagonal triangles. It is not a nonexistence theorem.

## 1. Setup

Let \(A,B,C\) be the edges, \(D\) the integral space diagonal, and \(E,F,G\) the face diagonals:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Use the pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The three primitive matching-derived hypotenuses are
\[
h_A=\frac{EF}{uvq_Bq_C},\quad
h_B=\frac{EG}{veq_Aq_C},\quad
h_C=\frac{FG}{ueq_Aq_B}.
\]
The three primitive body-triangle hypotenuses are
\[
H_A=\frac D{q_A},\qquad H_B=\frac D{q_B},\qquad H_C=\frac D{q_C}.
\]
Put
\[
Q=q_Aq_Bq_C,\qquad T=\gcd(H_A,H_B,H_C)=\frac DQ,
\]
and
\[
Z=\sqrt{h_Ah_Bh_C}=\frac{EFG}{uveq_Aq_Bq_C}\in\mathbb Z.
\]
The integrality and square identity for \(Z\) are the M-116 matching-hypotenuse theorem; the formula for \(T\) is the M-117 body-hypotenuse gcd lattice.

## 2. Theorem (M-118)

For every hypothetical primitive perfect cuboid with integral body diagonal,
\[
\boxed{
h_Ah_Bh_CH_AH_BH_C=(DZ)^2T.
}
\tag{1}
\]
Consequently, the squareclass of the product of all six primitive hypotenuses is exactly the squareclass of the common gcd of the three primitive body hypotenuses:
\[
\boxed{
\operatorname{sf}(h_Ah_Bh_CH_AH_BH_C)=\operatorname{sf}(T).
}
\tag{2}
\]
Moreover,
\[
\boxed{\gcd(Z,D)=\gcd(Z,T)=1.}
\tag{3}
\]
Thus the matching-triangle square root \(Z\) is arithmetically disjoint from every body hypotenuse, while the only possible nonsquare contribution to the six-hypotenuse product is the common body-hypotenuse content \(T\).

## 3. Proof

M-116 gives
\[
h_Ah_Bh_C=Z^2.
\]
M-117 gives
\[
H_AH_BH_C
=\frac{D^3}{q_Aq_Bq_C}
=D^2\frac DQ
=D^2T.
\]
Multiplying yields (1).

For (3), M-116 proves
\[
\gcd\!\left(\operatorname{sf}(ABCD/2),Z\right)=1.
\]
In a primitive perfect cuboid exactly one edge is odd and the other two are even, so \(D\) is odd. Every prime divisor of \(D\) therefore divides \(\operatorname{sf}(ABCD/2)\). Hence \(\gcd(D,Z)=1\). Since \(T\mid D\), also \(\gcd(T,Z)=1\).

Equation (1) is a square times \(T\), so its squarefree kernel is \(\operatorname{sf}(T)\), proving (2). \(\square\)

## 4. Primewise interpretation

For an odd prime \(p\), let \(d=v_p(D)\) and \(t=v_p(T)\). The M-117 activation dictionary gives
\[
t=\min\{v_p(H_A),v_p(H_B),v_p(H_C)\}
=d-v_p(q_Aq_Bq_C).
\]
The total valuation of the three body hypotenuses is
\[
v_p(H_AH_BH_C)=2d+t.
\]
The three matching hypotenuses contribute the even valuation \(2v_p(Z)\). Thus the six-hypotenuse product has valuation
\[
2d+t+2v_p(Z),
\]
whose parity is exactly \(t\bmod2\). In particular, the odd-exponent primes in the product of all six primitive hypotenuses are precisely the primes occurring to odd exponent in the common gcd \(T\) of the three body hypotenuses.

This translates the primewise activation mask into a global squareclass statement. It does not say that \(T\) is a square, nor that any individual primitive hypotenuse is a square.

## 5. Why the cross-network formulation is useful

The six primitive triangles naturally split into two different triples:
- the matching-derived triangles \((AD,BC,EF)\), \((BD,AC,EG)\), \((CD,AB,FG)\), whose primitive hypotenuse product is a square;
- the body triangles \((G,A,D)\), \((F,B,D)\), \((E,C,D)\), whose primitive hypotenuse product is \(D^2T\).

M-118 identifies the exact residual squareclass when these two triples are multiplied. The result is not obtained from a single triangle, nor from the matching square-product theorem alone: it requires the six-atom factorization of the matching normalizers and the three-body Gaussian gcd lattice. It provides a single integer invariant that links the two triangle networks.

## 6. Prior-art boundary

The individual Pythagorean and Gaussian factorizations are classical. The matching-triangle square-product identity is separately recorded as M-116, and the body-hypotenuse gcd lattice as M-117. The present statement is their exact cross-network product and squareclass consequence. Targeted searches of the perfect-cuboid common-hypotenuse literature, Korec's body-diagonal restrictions, and the Gaussian-integer Pythagorean-triple literature did not locate this six-hypotenuse identity or the identification of its residual squareclass with \(T\). This is a candidate novel synthesis relative to the inspected corpus, not an absolute priority claim; the formula follows by composing the two exact component theorems.

Relevant sources reviewed:
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- AMRAL, common-hypotenuse body-diagonal programme (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026): https://arxiv.org/abs/2605.00573
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

## 7. Dependencies and limitations

- M-116: THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md.
- M-117: FOUR_STAR_GAUSSIAN_ACTIVATION_THEOREM_2026-12-10.md.
- Requires a primitive perfect cuboid with integral body diagonal.
- Does not prove \(T\) is nonsquare or square.
- Does not prove E1 or perfect-cuboid nonexistence.
- External priority remains unverified beyond the targeted source review.
