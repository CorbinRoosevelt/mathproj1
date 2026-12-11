# The face/body hypotenuse gcd matrix

**Date:** 2026-12-11  
**Claim:** M-123  
**Status:** exact conditional theorem for every hypothetical primitive perfect cuboid. It uses only the six physical gcd atoms and the three face/body Pythagorean networks; it does not require E1. It gives a complete \(3\times3\) gcd matrix and a primewise support/leader decoder.

## 1. Setup

Let \(A,B,C\) be the primitive edges, \(E,F,G\) the face diagonals, and \(D\) the integral body diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Put
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G)=\gcd(D,G),\quad
q_B=\gcd(B,F)=\gcd(D,F),\quad
q_C=\gcd(C,E)=\gcd(D,E).
\]
The six physical atoms are pairwise coprime. In particular \(q_A,q_B,q_C\) are pairwise coprime and
\[
Q=q_Aq_Bq_C\mid D,\qquad T=D/Q.
\]

Define the primitive face hypotenuses and primitive body hypotenuses by
\[
F_A=G/e,\quad F_B=F/u,\quad F_C=E/v,
\]
\[
H_A=D/q_A,\quad H_B=D/q_B,\quad H_C=D/q_C.
\]
The geometric gcd identities are
\[
\gcd(D,F_A)=q_A,\quad
\gcd(D,F_B)=q_B,\quad
\gcd(D,F_C)=q_C.
\tag{1}
\]

## 2. Theorem (M-123): exact face/body gcd matrix

Let
\[
\Delta_A=\gcd(q_A,T),\quad
\Delta_B=\gcd(q_B,T),\quad
\Delta_C=\gcd(q_C,T).
\]
Then
\[
\boxed{
\left(\gcd(F_X,H_Y)\right)_{X,Y\in\{A,B,C\}}
=
\begin{pmatrix}
\Delta_A&q_A&q_A\\
q_B&\Delta_B&q_B\\
q_C&q_C&\Delta_C
\end{pmatrix}.}
\tag{2}
\]
Equivalently:
- for \(X\ne Y\), \(\gcd(F_X,H_Y)=q_X\);
- on the diagonal, \(\gcd(F_X,H_X)=\gcd(q_X,T)\).

Consequently,
\[
\boxed{\prod_{X=A,B,C}\gcd(F_X,H_X)=\gcd(Q,T),}
\tag{3}
\]
and the product of all nine entries of the matrix is
\[
\boxed{Q^2\gcd(Q,T).}
\tag{4}
\]

There is also an aggregate product identity:
\[
\boxed{\gcd(F_AF_BF_C,H_AH_BH_C)=Q,\qquad
\gcd\!\left(\frac{F_AF_BF_C}{Q},\frac{H_AH_BH_C}{Q}\right)=1.}
\tag{5}
\]
For a prime p on q_X, write d=v_p(D) and x=v_p(X). The physical support theorem gives x≠d, and the corresponding face equation has the form F_X^2=D^2-X^2 (up to division by a p-unit physical atom). Since the two terms on the right have unequal p-adic valuations, v_p(F_X)=min(x,d)=v_p(q_X)=c. The body-product valuation is (d-c)+d+d=3d-c≥c. For primes p|D outside Q, (1) shows that every F_X is a p-unit, while the body product divides D^3; primes p∤D cannot divide the body product. Thus the gcd is exactly Q. The quotients are integral: each q_X divides F_X and also divides the two body hypotenuses H_Y with Y≠X.

Thus the off-diagonal entries recover the full face atom \(q_X\), while the diagonal entry measures exactly the overlap between that absorbed face exponent and the residual triple-body content \(T\).

## 3. Proof

Fix \(X\). From (1), \(q_X=\gcd(D,F_X)\).

If \(Y\ne X\), pairwise coprimality gives \(\gcd(q_X,q_Y)=1\). Since
\[
H_Y=D/q_Y,
\]
we have \(q_X\mid H_Y\): every prime power in \(q_X\) occurs in \(D\), and none is removed by \(q_Y\). Also \(q_X\mid F_X\). Hence \(q_X\mid\gcd(F_X,H_Y)\). Conversely \(H_Y\mid D\), so every common divisor of \(F_X,H_Y\) divides \(\gcd(F_X,D)=q_X\). Therefore
\[
\gcd(F_X,H_Y)=q_X\quad(Y\ne X).
\]

For the diagonal entry, write \(d=v_p(D)\), \(f=v_p(F_X)\), and \(c=v_p(q_X)=\min(d,f)\). Then
\[
v_p\bigl(\gcd(F_X,D/q_X)\bigr)
=\min(f,d-c)
=\min(c,d-c).
\]
On the other hand, because \(D/q_X=(Q/q_X)T\) and \(q_X\) is coprime to \(Q/q_X\),
\[
v_p(\gcd(q_X,T))=\min(c,d-c).
\]
The valuations agree for every prime \(p\), proving
\[
\gcd(F_X,H_X)=\gcd(q_X,T).
\]
This proves (2).

Finally, \(q_A,q_B,q_C\) are pairwise coprime, so
\[
\prod_X\gcd(q_X,T)=\gcd(q_Aq_Bq_C,T)=\gcd(Q,T),
\]
which proves (3). Multiplying the six off-diagonal entries gives \(Q^2\), and multiplying by the three diagonal entries gives (4). \(\square\)

## 4. Primewise decoder

Let \(p\) be an odd prime dividing \(D\), with \(d=v_p(D)\).

The physical support theorem gives exactly the following alternatives.

1. **Singleton-\(D\) support.** Then \(p\nmid Q\), so every entry in (2) is a \(p\)-adic unit.
2. **Diagonal-atom support \(XD\).** Put \(x=v_p(X)\). The endpoint valuations are unequal and \(v_p(q_X)=\min(x,d)\). Only row \(X\) of the matrix is nonunit:
   - if \(x>d\), its diagonal entry has valuation 0 and each off-diagonal entry has valuation d;
   - if \(d>x\), its valuation row has diagonal entry \(\min(x,d-x)\) and both off-diagonal entries \(x\).
   
All other rows are \(p\)-adic units.

Hence the matrix determines:
- whether \(p\) lies on a diagonal atom or has singleton-\(D\) support;
- which edge \(X\) is the diagonal-atom endpoint;
- whether \(D\) or \(X\) is the valuation-leading endpoint;
- in the \(D\)-leading case, the exact overlap exponent \(\min(x,d-x)\).

The diagonal entry is nonzero precisely on the \(D\)-leading diagonal-atom stratum. It is the local gcd overlap of the face hypotenuse \(F_X\) with its own body hypotenuse \(H_X\); the two *other* body hypotenuses each contain the entire \(q_X\) contribution.

## 5. Connection to the E1 channels

Under the additional master-square and E1-square assumptions, M-122 identifies
\[
\Gamma_A=\frac{\gcd(S,U_1U_2)}g=q_A,\qquad
\Gamma_{BC}=\gcd(S,abmn)=q_Bq_C.
\]
Thus the E1 channels recover the row labels in (2), while the diagonal entries \(\Delta_X=\gcd(q_X,T)\) quantify which part of each E1-visible atom also survives in the triple body-hypotenuse gcd. In particular,
\[
\prod_X\Delta_X=\gcd(Q,T)
\]
is the exact residual overlap between the full E1-visible diagonal-atom product and the M-117 triple-body content.

This does **not** show that \(T\) is a square, that \(\gcd(Q,T)=1\), or that E1 is impossible. It is an exact incidence theorem and a primewise decoder, not a nonexistence result.

## 6. Prior-art boundary

The inspected prior art includes:
- Korec's analysis of the three body-diagonal Pythagorean triangles sharing \(D\) and the prime restrictions on \(D\);
- the common-hypotenuse framework and prime-factor work on the body diagonal;
- Peschmann's master-tuple/E1 Gaussian gcd framework;
- standard Euclid/Gaussian parametrizations of individual primitive Pythagorean triangles.

Those works supply the component triangle and prime-support facts. Targeted searches for the exact \(3\times3\) matrix (2), the off-diagonal identities \(\gcd(F_X,H_Y)=q_X\) for \(X\ne Y\), and the diagonal formula \(\gcd(F_X,H_X)=\gcd(q_X,T)\) did not locate this formulation. The candidate novelty is the cross-network gcd matrix and its support/leader decoder, not the individual Pythagorean gcd identities. This is a provisional assessment relative to the inspected corpus, not an absolute priority certificate.

Relevant references:
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026): https://arxiv.org/abs/2605.00573
- AMRAL, *Which body diagonals a perfect cuboid can have* (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf

## 7. Scope

The theorem is conditional only on the existence of a primitive perfect cuboid. It does not require the master tuple or E1 conjecture. The E1 interpretation in §5 is conditional on the additional E1/master-square framework. No nonexistence claim is made.

\(\square\)
