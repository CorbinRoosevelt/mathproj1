# Matching/face hypotenuse gcd matrix and pairwise-coprime overlap factors

**Date:** 2026-12-11  
**Claim:** M-124  
**Status:** hand-proved exact theorem for every hypothetical primitive perfect cuboid. This is the matching/face half of the full three-network hypotenuse gcd structure. It uses the six physical atoms and the M-116 matching factorization, but does not require E1.

## 1. Setup

Let \(A,B,C\) be the edges, \(E,F,G\) the face diagonals, and \(D\) the integral body diagonal. Use the six pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
Define
\[
x_E=\frac{E}{vq_C},\qquad
x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A}.
\]
The primitive face hypotenuses are
\[
F_A=\frac Ge=q_Ax_G,\quad
F_B=\frac Fu=q_Bx_F,\quad
F_C=\frac Ev=q_Cx_E.
\]
The primitive matching-derived hypotenuses are
\[
h_A=\frac{EF}{uvq_Bq_C}=x_Ex_F,\quad
h_B=\frac{EG}{veq_Aq_C}=x_Ex_G,\quad
h_C=\frac{FG}{ueq_Aq_B}=x_Fx_G.
\]
M-116 gives \(Z=x_Ex_Fx_G\in\mathbb Z\) and \(\gcd(Z,D)=1\). Since every \(q_X\mid D\), each \(q_X\) is coprime to every \(x\)-factor.

Put
\[
r_{EF}=\gcd(x_E,x_F),\quad
r_{EG}=\gcd(x_E,x_G),\quad
r_{FG}=\gcd(x_F,x_G).
\]
Put \(R=r_{EF}r_{EG}r_{FG}\). The proof below shows the intrinsic identity
\[
\boxed{R=\gcd(h_A,h_B,h_C).}
\tag{0}
\]

## 2. Theorem (M-124): exact matching/face gcd matrix

The three pairwise gcd factors are pairwise coprime:
\[
\boxed{\gcd(r_{EF},r_{EG})=
\gcd(r_{EF},r_{FG})=
\gcd(r_{EG},r_{FG})=1.}
\tag{1}
\]
Moreover,
\[
\boxed{
\left(\gcd(h_X,F_Y)\right)_
{\substack{X=A,B,C\\Y=A,B,C}}
=
\begin{pmatrix}
r_{EG}r_{FG}&x_F&x_E\\
x_G&r_{EF}r_{FG}&x_E\\
x_G&x_F&r_{EF}r_{EG}
\end{pmatrix}.}
\tag{2}
\]
Rows are ordered \(h_A,h_B,h_C\); columns are ordered \(F_A,F_B,F_C\).

In particular, six entries are exact normalized face factors, while the three diagonal entries are products of the two pairwise-overlap factors involving the *omitted* face coordinate.

The diagonal-entry product and the full nine-entry product are squares:
\[
\boxed{
\gcd(h_A,h_B,h_C)=R,\qquad
\gcd(h_A,F_A)=\frac{R}{r_{EF}},\quad
\gcd(h_B,F_B)=\frac{R}{r_{EG}},\quad
\gcd(h_C,F_C)=\frac{R}{r_{FG}}.
}
\tag{3a}
\]
In particular,
\[
\boxed{
\prod_{X=A,B,C}\gcd(h_X,F_X)
=R^2.
}
\tag{3}
\]
\[
\boxed{
\prod_{X,Y}\gcd(h_X,F_Y)
=(Zr_{EF}r_{EG}r_{FG})^2.
}
\tag{4}
\]

## 3. Proof

First, \(x_E,x_F,x_G\) are odd. Indeed, M-116 gives \(h_A=x_Ex_F\), \(h_B=x_Ex_G\), and \(h_C=x_Fx_G\), and each \(h_X\) is the hypotenuse of a primitive Pythagorean triple, hence odd. Thus any prime dividing all three \(x\)-factors is odd.

Suppose an odd prime \(p\) divided all of \(x_E,x_F,x_G\). Then it would divide \(E,F,G\). The face-diagonal identities give
\[
2A^2=E^2+F^2-G^2,\quad
2B^2=E^2+G^2-F^2,\quad
2C^2=F^2+G^2-E^2.
\]
Hence \(p\mid A,B,C\), contradicting \(\gcd(A,B,C)=1\). Therefore
\[
\gcd(x_E,x_F,x_G)=1.
\tag{5}
\]
It follows immediately that the three pairwise gcds \(r_{EF},r_{EG},r_{FG}\) are pairwise coprime, proving (1).
Moreover, primewise a prime divides all three pair-products \(h_A=x_Ex_F,h_B=x_Ex_G,h_C=x_Fx_G\) exactly when it divides exactly two of \(x_E,x_F,x_G\). Its exponent in their common gcd is the minimum of its exponents in those two coordinates, exactly its exponent in the corresponding one of \(r_{EF},r_{EG},r_{FG}\). Since the three \(r\)-factors are pairwise coprime, this proves \(\gcd(h_A,h_B,h_C)=r_{EF}r_{EG}r_{FG}=R\).

For the matrix, use
\[
(h_A,h_B,h_C)=(x_Ex_F,x_Ex_G,x_Fx_G)
\]
and
\[
(F_A,F_B,F_C)=(q_Ax_G,q_Bx_F,q_Cx_E),
\]
together with \(\gcd(q_X,Z)=1\). Six entries follow directly:
\[
\gcd(h_A,F_B)=x_F,\quad \gcd(h_A,F_C)=x_E,
\]
\[
\gcd(h_B,F_A)=x_G,\quad \gcd(h_B,F_C)=x_E,
\]
\[
\gcd(h_C,F_A)=x_G,\quad \gcd(h_C,F_B)=x_F.
\]
For the remaining three entries, (5) implies that at each prime at most one of the two factors in the first argument is divisible whenever the omitted \(x\)-factor is divisible. Primewise this gives
\[
\gcd(x_Ex_F,x_G)=\gcd(x_E,x_G)\gcd(x_F,x_G)=r_{EG}r_{FG},
\]
and cyclically
\[
\gcd(x_Ex_G,x_F)=r_{EF}r_{FG},\quad
\gcd(x_Fx_G,x_E)=r_{EF}r_{EG}.
\]
The \(q\)-factors do not affect these gcds because they are coprime to \(Z\). This proves (2).

Multiplying the three diagonal entries in (2) gives (3). Multiplying the six off-diagonal entries gives
\[
(x_Fx_E)(x_Gx_E)(x_Gx_F)=Z^2.
\]
Together with (3), this proves (4). \(\square\)

## 4. Completion of the three-network gcd picture

Let
\[
P_F=F_AF_BF_C,\quad P_B=H_AH_BH_C,\quad
P_M=h_Ah_Bh_C.
\]
The established results give
\[
P_F=QZ,\quad P_B=D^2T,\quad P_M=Z^2,
\]
where \(Q=q_Aq_Bq_C\), \(T=D/Q\), and \(\gcd(D,Z)=1\). Consequently,
\[
\boxed{
\gcd(P_F,P_B)=Q,\quad
\gcd(P_F,P_M)=Z,\quad
\gcd(P_B,P_M)=1.
}
\tag{6}
\]
Thus the three aggregate networks have a triangular pairwise-overlap pattern: the face/body overlap is exactly the diagonal-atom product, the face/matching overlap is exactly the matching square root, and the body/matching networks are coprime.

At the individual-triangle level, the body/matching gcd matrix is the all-ones matrix, since every \(H_X\mid D\) and every \(h_Y\mid Z^2\) while \(\gcd(D,Z)=1\). The face/body matrix is M-123, and the matching/face matrix is (2). These three \(3\times3\) blocks give all 27 cross-network gcds among the nine primitive hypotenuses.

## 5. Interpretation and limitations

The three \(x\)-coordinates have no common prime. Their pairwise overlaps are therefore mutually coprime and are exactly what appears in the three exceptional diagonal positions of (2). The six off-diagonal positions simply recover the shared \(x\)-coordinate.

This is a complete arithmetic description of the matching/face cross-gcd matrix, but it does not show that any \(r_{EF},r_{EG},r_{FG}\) is 1. It does not force \(T\) to be a square, prove E1, or rule out a perfect cuboid.

## 6. Prior-art boundary

The literature reviewed includes:
- Colman's Gaussian-integer treatment of perfect cuboid equations;
- the Gaussian-integer group structure and enumeration of primitive Pythagorean triples with common hypotenuse;
- Korec's common-body-diagonal prime restrictions;
- the recent AMRAL common-hypotenuse and Gaussian-prime programme;
- Peschmann's master-tuple/E1 Gaussian framework.

These sources supply the component Pythagorean and Gaussian-integer methods. Targeted searches for the exact matching/face \(3\times3\) gcd matrix (2), the pairwise-coprime overlap factors (1), and the square product (4) did not locate this formulation. The candidate novelty is the exact cross-network matrix and its reduction to three pairwise-coprime overlap factors, not the underlying primitive-triangle parametrizations. This assessment is provisional relative to the inspected corpus, not an absolute priority certificate.

References:
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- AMRAL, *Which body diagonals a perfect cuboid can have* (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026): https://arxiv.org/abs/2605.00573

## 7. Scope

M-124 is conditional only on a hypothetical primitive perfect cuboid with integral body diagonal. It does not require E1. It is an exact theorem, not a nonexistence result. The literature novelty assessment is targeted and provisional.

\(\square\)
