# The complete higher gcd-energy spectrum of the nine primitive hypotenuses

**Date:** 2026-12-11  
**Claim:** M-140  
**Status:** exact hand-proved structural theorem for every hypothetical primitive perfect cuboid. It extends M-125 from pairwise gcd energy to every subset size. The exact hierarchy is a candidate-new synthesis relative to the primary sources and research papers inspected below; it is not an absolute priority claim, an E1 proof, or a nonexistence result.

## 1. The nine primitive hypotenuses and their two prime regimes

Let \(A,B,C\) be the edges of a hypothetical primitive perfect cuboid, with face diagonals \(E,F,G\) and integral body diagonal \(D\):
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Use the six pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\qquad Q=q_Aq_Bq_C.
\]
Put
\[
T=D/Q,\qquad
x_E=\frac{E}{vq_C},\quad x_F=\frac{F}{uq_B},\quad
x_G=\frac{G}{eq_A},\quad Z=x_Ex_Fx_G.
\]
The nine primitive Pythagorean hypotenuses, treated as nine indexed positions, are
\[
\mathcal H_9=(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C),
\]
where
\[
(F_A,F_B,F_C)=(q_Ax_G,q_Bx_F,q_Cx_E),
\]
\[
(H_A,H_B,H_C)=(D/q_A,D/q_B,D/q_C),
\]
\[
(h_A,h_B,h_C)=(x_Ex_F,x_Ex_G,x_Fx_G).
\]
The established nine-triangle results give
\[
\gcd(D,Z)=1,\qquad \gcd(x_E,x_F,x_G)=1.
\]
Define
\[
R=\gcd(h_A,h_B,h_C)
 =\gcd(x_E,x_F)\gcd(x_E,x_G)\gcd(x_F,x_G),
\]
and
\[
\Delta=\gcd(Q,T).
\]
The three pairwise factors in \(R\) are pairwise coprime, \(R\mid Z\), \(\Delta\mid D\), and \(\gcd(R,\Delta)=1\).

For \(1\le k\le9\), define the \(k\)-fold gcd energy
\[
\mathfrak G_k(\mathcal H_9)
=\prod_{\substack{I\subseteq\{1,\ldots,9\}\\|I|=k}}
\gcd(H_i:i\in I).
\]
The subsets are subsets of positions, so repeated numerical values, if any, retain their distinct positions.

## 2. Theorem (M-140): exact spectrum

For every hypothetical primitive perfect cuboid,
\[
\boxed{
\begin{aligned}
\mathfrak G_1&=(DZ)^3,\\
\mathfrak G_2&=(DZ)^3R^4\Delta,\\
\mathfrak G_3&=DZ\,R^8\Delta^2,\\
\mathfrak G_4&=R^5\Delta,\\
\mathfrak G_5&=R,\\
\mathfrak G_k&=1\qquad(6\le k\le9).
\end{aligned}}
\tag{1}
\]
Here \(\mathfrak G_1\) is the product of the nine hypotenuses, and \(\mathfrak G_2\) is exactly the 36-pair gcd energy of M-125. The new levels \(k=3,4,5\) are determined by the same two coprime content invariants \(R\) and \(\Delta\).

Several immediate consequences are:
\[
\boxed{\frac{\mathfrak G_3}{DZ}=(R^4\Delta)^2,}
\tag{2}
\]
so the three-fold gcd energy is exactly \(DZ\) times a square;
\[
\boxed{\frac{\mathfrak G_4}{R\Delta}=R^4,}
\tag{3}
\]
and
\[
\boxed{\mathfrak G_5=R.}
\tag{4}
\]
Moreover every six of the nine indexed hypotenuses have gcd \(1\). The squarefree kernels satisfy
\[
\operatorname{sf}\!\left(\frac{\mathfrak G_2}{\mathfrak G_1}\right)
=\operatorname{sf}(\Delta),\qquad
\operatorname{sf}(\mathfrak G_4)=\operatorname{sf}(R\Delta),
\]
with the two factors \(R,\Delta\) coprime.

## 3. Proof

It is enough to compute the exponent of an arbitrary prime \(p\) in each \(\mathfrak G_k\). If the valuations of the nine entries are \(c_1,\ldots,c_9\), then
\[
v_p(\mathfrak G_k)
=\sum_{\substack{I\subseteq\{1,\ldots,9\}\\|I|=k}}
\min_{i\in I}c_i.
\tag{5}
\]
By the nine-triangle valuation theorem, \(p\) divides \(DZ\), and the two cases \(p\mid D\) and \(p\mid Z\) are disjoint.

### 3.1. Primes dividing \(D\)

Write \(d=v_p(D)\). The diagonal-prime support theorem gives either singleton-\(D\) support or one diagonal atom \(XD\), with \(x=v_p(X)\ne d\).

- If the support is singleton \(D\), exactly the three body hypotenuses have positive valuation, each \(d\).
- If the support is \(XD\) and \(x>d\), exactly three hypotenuses have positive valuation, each \(d\).
- If the support is \(XD\) and \(d>x\), the four positive valuations are
  \[
  x,\quad d-x,\quad d,\quad d,
  \]
  and the other five valuations are zero. In this case
  \[
  v_p(\Delta)=\min(x,d-x).
  \]

For three positive entries all equal to \(d\), the sum (5) is \(3d\) for \(k=1,2\), \(d\) for \(k=3\), and zero for \(k\ge4\), where for \(k=2\) there are three pairs and for \(k=1\) there are three singleton positions.

For the four-entry profile \((x,d-x,d,d)\), let \(c=\min(x,d-x)\). The singleton energy is \(3d\). The pair energy is \(3d+c\): among the six pairs, the sum of their minima is \(3c+2(d-c)+d=3d+c\). The triple energy is \(d+2c\): the four triples have minima \(d-x,x,c,c\). The four-fold energy is \(c\), and all higher energies vanish. Thus the complete \(D\)-side contribution is
\[
\begin{array}{c|ccccc}
k&1&2&3&4&k\ge5\\ \hline
v_p(\mathfrak G_k)&3d&3d+v_p(\Delta)&d+2v_p(\Delta)&v_p(\Delta)&0.
\end{array}
\tag{6}
\]

### 3.2. Primes dividing \(Z\)

Write
\[
\alpha=v_p(x_E),\quad \beta=v_p(x_F),\quad
\gamma=v_p(x_G).
\]
Since \(\gcd(x_E,x_F,x_G)=1\), at least one of \(\alpha,\beta,\gamma\) is zero.

If exactly one is positive, say \(\alpha=z\), the prime occurs in exactly three hypotenuses: \(F_C,h_A,h_B\), each to exponent \(z\). Therefore
\[
v_p(\mathfrak G_1)=v_p(\mathfrak G_2)=3z,\quad
v_p(\mathfrak G_3)=z,\quad
v_p(\mathfrak G_k)=0\ (k\ge4).
\tag{7}
\]
Here \(v_p(R)=0\).

If exactly two are positive, say \(\alpha,\beta>0\) and \(\gamma=0\), the five positive hypotenuse valuations are
\[
\alpha,\quad\beta,\quad\alpha+\beta,\quad\alpha,\quad\beta,
\]
and the other four are zero. Put \(a=\min(\alpha,\beta)\), \(b=\max(\alpha,\beta)\). The five positive valuations in increasing order are
\[
a,\quad a,\quad b,\quad b,\quad a+b.
\]
The prime exponent in \(R\) is \(a\), and its exponent in \(Z\) is \(a+b\). Applying (5), the contributions for \(k=1,\ldots,5\) are respectively
\[
3(a+b),\quad 3(a+b)+4a,\quad (a+b)+8a,\quad 5a,\quad a,
\tag{8}
\]
and vanish for \(k\ge6\). For example, the coefficients in the triple energy are \(6,3,1\) on the three smallest positive positions, giving \(6a+3a+b=(a+b)+8a\); each of the five four-subsets has minimum \(a\).

Combining the one-coordinate and two-coordinate cases, the complete \(Z\)-side contribution is
\[
\begin{array}{c|ccccc}
k&1&2&3&4&5\\ \hline
v_p(\mathfrak G_k)&3v_p(Z)&3v_p(Z)+4v_p(R)&
v_p(Z)+8v_p(R)&5v_p(R)&v_p(R),
\end{array}
\tag{9}
\]
and it is zero for \(k\ge6\).

### 3.3. Assemble the primewise formulas

For \(p\mid D\), equation (6) supplies the \(D\)-factor and the \(\Delta\)-factor. For \(p\mid Z\), equation (9) supplies the \(Z\)-factor and the \(R\)-factor. Since \(\gcd(D,Z)=1\) and \(\gcd(R,\Delta)=1\), multiplying the primewise contributions gives exactly (1). Equations (2)–(4), the squarefree-kernel statements, and the six-fold gcd assertion follow immediately. \(\square\)

## 4. What the hierarchy records

The spectrum separates two geometrically different sources of repeated prime content.

- \(R\) is the common gcd of the three matching-derived hypotenuses. Its primes lie on the \(Z\)-side. A prime shared by two of \(x_E,x_F,x_G\) appears in five of the nine hypotenuses, with the five-level valuation pattern above.
- \(\Delta=\gcd(Q,T)\) is the overlap of the diagonal-atom product with the residual common body-hypotenuse content. Its primes lie on the \(D\)-side. Such a prime appears in four hypotenuses precisely on a \(D\)-leading diagonal atom, with the complementary valuation pair \(x,d-x\).

Thus the two content channels are not merely coprime: they are detected at different subset sizes. The five-fold gcd energy is exactly \(R\), while the four-fold gcd energy is \(R^5\Delta\). The three-fold energy has the particularly rigid square normalization (2).

The result extends M-125, which gives only \(k=2\), and M-139, which gives the \(k=1\) product and the maximal occupancy bound. It does not assert \(R=1\) or \(\Delta=1\), and it does not eliminate any cuboid stratum.

## 5. E1 interface and proof boundary

Under the master-tuple/E1 dictionary, \(q_A\) is the exclusive signed channel and \(q_Bq_C\) is the common-content channel. The present theorem packages the full diagonal-atom overlap \(\Delta=\gcd(q_Aq_Bq_C,T)\) together with the independent matching overlap \(R\). In particular, the square identity
\[
\mathfrak G_3/(DZ)=(R^4\Delta)^2
\]
does not imply that \(T\) is a square: it only says that a new aggregate of the nine primitive hypotenuses has a prescribed square normalization. Nor does it prove the E1 square condition. It is a structural theorem that may be used as an invariant in a later E1 argument, not itself the missing E1 obstruction.

The proof uses the exact valuation allocations in M-121/M-139 and the coprime-coordinate structure in M-124. No Kummer-rank, E1, bounded-parameter, or computational hypothesis is imposed.

## 6. Literature and novelty assessment

The comparison focused on the exact object
\[
\left\{\prod_{|I|=k}\gcd(H_i:i\in I):1\le k\le9\right\}
\]
for the nine primitive face/body/matching hypotenuses, and on the formulas (1)–(4), rather than on the standard Pythagorean or Gaussian ingredients.

Primary-source material inspected includes:

- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), especially the canonical E1 decomposition and its Gaussian gcd channels, §§4.5–4.6: https://arxiv.org/abs/2605.00573
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- AMRAL, *Which body diagonals a perfect cuboid can have* (2026), on common-hypotenuse prime support: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/
- AMRAL, *No perfect cuboid with body diagonal below \(10^{12}\)* (2026), on the common-hypotenuse search and its explicit scope: https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010), and Plick's 2017 modular constraint paper, as cross-referenced in the repository's M-139 literature review.

These sources contain the standard seven-length equations, common-hypotenuse/prime-support analysis, Gaussian parametrizations, and master-tuple E1 gcd structure. In the inspected material I did **not** find the nine-position \(k\)-subset gcd-energy spectrum (1), the exact \(R,\Delta\) exponents at levels \(k=3,4,5\), or the six-wise gcd-one consequence stated as part of this hierarchy. The contribution claimed here is this exact all-level synthesis, not any of the component triangle, Gaussian, or valuation facts.

**Novelty status:** candidate-new relative to the inspected corpus. This is not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search, so absolute priority is not claimed.

## 7. Dependencies and scope

- M-121: NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md.
- M-123: NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md.
- M-124: MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md.
- M-125: NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md.
- M-139: NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md.

The theorem is conditional only on the existence of a primitive perfect cuboid with integral body diagonal. It is exact and hand-proved; no computational or Lean verification is claimed. It is not a proof of E1 or of perfect-cuboid nonexistence.

\(\square\)
