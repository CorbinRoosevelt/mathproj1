# Nine-triangle valuation trichotomy and cube-LCM theorem

**Date:** 2026-12-11  
**Claim:** M-139  
**Status:** exact hand-proved synthesis theorem for every hypothetical primitive perfect cuboid with integral body diagonal. It completes the primewise occupancy analysis of the nine primitive face/body/matching hypotenuses by treating the previously unclassified matching-square-root prime support. It is not a nonexistence theorem.

## 1. Setup

Let \(A,B,C\) be the primitive edges, \(E,F,G\) the face diagonals, and \(D\) the integral body diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Use the six pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad Q=q_Aq_Bq_C.
\]
Set
\[
x_E=\frac{E}{vq_C},\qquad
x_F=\frac{F}{uq_B},\qquad
x_G=\frac{G}{eq_A},\qquad Z=x_Ex_Fx_G.
\]
The nine primitive Pythagorean hypotenuses are
\[
\begin{array}{lll}
F_A=G/e=q_Ax_G,&F_B=F/u=q_Bx_F,&F_C=E/v=q_Cx_E,\\
H_A=D/q_A,&H_B=D/q_B,&H_C=D/q_C,\\
h_A=x_Ex_F,&h_B=x_Ex_G,&h_C=x_Fx_G.
\end{array}
\]
Here \(F_X\), \(H_X\), and \(h_X\) denote the face, body, and matching-derived blocks. The established M-116–M-124 identities give
\[
\gcd(x_E,x_F,x_G)=1,\quad Q\mid D,\quad
\gcd(D,Z)=1.
\]
Let \(\mathcal H_9\) be this nine-element multiset.

## 2. Theorem (M-139)

For every prime \(p\) dividing at least one member of \(\mathcal H_9\), exactly one of the following mutually exclusive cases occurs.

### (D) Body-diagonal support

Put \(d=v_p(D)\). Then \(p\nmid Z\), and:

1. If the physical support of \(p\) is the singleton \(\{D\}\), then \(p\) divides exactly \(H_A,H_B,H_C\), each to exponent \(d\).
2. Otherwise the physical support is one diagonal atom \(XD\), for a unique \(X\in\{A,B,C\}\). Put \(x=v_p(X)\). Then \(x\ne d\), and the only nonzero valuations among the nine hypotenuses are
   \[
   v_p(F_X)=\min(x,d),\quad
   v_p(H_X)=\max(d-x,0),\quad
   v_p(H_Y)=v_p(H_Z)=d
   \]
   for \(\{X,Y,Z\}=\{A,B,C\}\).

Thus the occupancy is exactly three if \(x>d\), and exactly four if \(d>x\). In either subcase,
\[
\sum_{K\in\mathcal H_9}v_p(K)=3d
=3\max_{K\in\mathcal H_9}v_p(K).
\]

### (Z) Matching-square-root support

Put
\[
\alpha=v_p(x_E),\quad \beta=v_p(x_F),\quad
\gamma=v_p(x_G),\quad z=\alpha+\beta+\gamma=v_p(Z).
\]
Then \(p\nmid DQ\), at least one of \(\alpha,\beta,\gamma\) is zero, and \(z>0\).

1. If exactly one of \(\alpha,\beta,\gamma\) is positive, then \(p\) divides exactly three hypotenuses: the corresponding face hypotenuse and the two matching hypotenuses containing that \(x\)-coordinate. All three valuations equal \(z\).
2. If exactly two of \(\alpha,\beta,\gamma\) are positive, then \(p\) divides exactly five hypotenuses: the two corresponding face hypotenuses and all three matching hypotenuses. If, for example, \(\alpha,\beta>0\) and \(\gamma=0\), their valuations are
   \[
   v_p(F_C)=\alpha,\quad v_p(F_B)=\beta,\quad
   v_p(h_A)=\alpha+\beta,\quad v_p(h_B)=\alpha,\quad
   v_p(h_C)=\beta.
   \]

Thus the occupancy is exactly three or five, and in either subcase
\[
\sum_{K\in\mathcal H_9}v_p(K)=3z
=3\max_{K\in\mathcal H_9}v_p(K).
\]

Consequently, for every prime \(p\),
\[
\boxed{\sum_{K\in\mathcal H_9}v_p(K)
=3\max_{K\in\mathcal H_9}v_p(K).}
\tag{1}
\]
Equivalently, the exact global identities are
\[
\boxed{\operatorname{lcm}(\mathcal H_9)=DZ,}
\tag{2}
\]
and
\[
\boxed{\prod_{K\in\mathcal H_9}K
=\operatorname{lcm}(\mathcal H_9)^3=(DZ)^3.}
\tag{3}
\]
In particular, every prime divisor of the nine-hypotenuse LCM occurs in exactly \(3\), \(4\), or \(5\) of the nine entries; the allowed counts are \(3,4\) on the \(D\)-side and \(3,5\) on the \(Z\)-side.

## 3. Proof

The cases \(p\mid D\) and \(p\mid Z\) are disjoint because \(\gcd(D,Z)=1\). Every prime dividing one of the nine hypotenuses lies in one of these two sets: each face hypotenuse is \(q_X\) times one \(x\)-coordinate, each body hypotenuse divides \(D\), and each matching hypotenuse divides \(Z\).

### 3.1 The \(D\)-side

The physical six-atom support theorem says that an odd prime dividing \(D\) has either singleton support \(\{D\}\) or support \(XD\) for exactly one edge \(X\). The prime \(D\) is odd.

For singleton support, all three \(q_X\) and all face hypotenuses are \(p\)-units, while \(v_p(H_A)=v_p(H_B)=v_p(H_C)=d\). The matching block is \(p\)-unit because \(\gcd(D,Z)=1\).

For support \(AD\), put \(x=v_p(A)\). The support-parity theorem gives \(x+d\) odd, so \(x\ne d\). From
\[
G^2=D^2-A^2
\]
and the unequal valuations of the two terms on the right,
\[
v_p(G)=\min(x,d),\qquad v_p(q_A)=\min(x,d).
\]
Pairwise coprimality of the six physical atoms makes \(q_B,q_C,u,v,e\) \(p\)-units. Hence among the face hypotenuses only \(F_A=q_Ax_G=G/e\) is divisible by \(p\), to exponent \(\min(x,d)\). The body exponents are
\[
v_p(H_A)=d-\min(x,d)=\max(d-x,0),\quad
v_p(H_B)=v_p(H_C)=d.
\]
This proves the asserted occupancy. The sum of the nonzero exponents is
\[
\min(x,d)+\max(d-x,0)+d+d=3d,
\]
and the maximum is \(d\). The \(BD\) and \(CD\) cases follow by cyclic permutation. This is also the \(D\)-prime valuation law of M-121.

### 3.2 The \(Z\)-side

Suppose \(p\mid Z\). Since \(\gcd(D,Z)=1\) and \(Q\mid D\), the prime \(p\) divides none of \(D,q_A,q_B,q_C\). Thus the valuations of the face block are exactly \(\gamma,\beta,\alpha\), respectively, and the body block is entirely \(p\)-unit. The matching block has valuations
\[
\alpha+\beta,\quad \alpha+\gamma,\quad \beta+\gamma.
\]
M-124 proves \(\gcd(x_E,x_F,x_G)=1\), so at least one of \(\alpha,\beta,\gamma\) is zero.

If only \(\alpha\) is positive, the nonzero valuations are \(z,z,z\), on \(F_C,h_A,h_B\). If only \(\beta\) is positive, they are \(z,z,z\), on \(F_B,h_A,h_C\). If only \(\gamma\) is positive, they are \(z,z,z\), on \(F_A,h_B,h_C\).

If exactly \(\alpha,\beta\) are positive, the five nonzero valuations are
\[
\alpha,\ \beta,\ \alpha+\beta,\ \alpha,\ \beta
\]
on \(F_C,F_B,h_A,h_B,h_C\), respectively. The other two cases are cyclic permutations. Their sum is \(3(\alpha+\beta)=3z\), and their maximum is \(z\). This proves the \(Z\)-side trichotomy.

### 3.3 LCM and product

The preceding primewise analysis proves (1). Since the exponent of a prime in an LCM is the maximum of its exponents, (1) implies
\[
v_p\!\left(\prod_{K\in\mathcal H_9}K\right)
=3v_p(\operatorname{lcm}(\mathcal H_9))
\]
for every prime \(p\), proving (3).

For the explicit LCM in (2), the \(D\)-side calculation shows
\[
\operatorname{lcm}(H_A,H_B,H_C)=D:
\]
at each prime dividing \(D\), at least two of the pairwise-coprime \(q_X\) are units, so at least one (indeed two) body hypotenuses retain the full exponent \(v_p(D)\). Similarly, since \(\gcd(x_E,x_F,x_G)=1\), at least one of \(\alpha,\beta,\gamma\) is zero at every prime, and the maximum of
\[
\alpha+\beta,\quad\alpha+\gamma,\quad\beta+\gamma
\]
is \(\alpha+\beta+\gamma\). Therefore
\[
\operatorname{lcm}(h_A,h_B,h_C)=Z.
\]
The two blocks are coprime, so the LCM of the six body and matching hypotenuses is \(DZ\). Every face hypotenuse \(F_X=q_Xx_{\bullet}\) divides \(DZ\), because \(q_X\mid D\) and \(x_{\bullet}\mid Z\). Thus adjoining the face block does not change the LCM, proving (2).

Finally, the M-121 product law gives \(\prod_{K\in\mathcal H_9}K=(DZ)^3\), in agreement with (3). \(\square\)

## 4. What M-139 adds to M-121–M-125

M-121 already proves the nine-hypotenuse product \((DZ)^3\) and gives the complete \(D\)-prime allocation, but explicitly leaves the distribution of primes dividing \(Z\) among the face and matching blocks unclassified. M-124 supplies the missing input \(\gcd(x_E,x_F,x_G)=1\) and the exact matching/face factorization. M-139 uses that input to prove the complementary \(Z\)-prime trichotomy.

The new synthesis is therefore not merely another product identity:
- it completes the prime-support classification on both coprime sides \(D\) and \(Z\);
- it proves the universal \(3/4/5\) occupancy rule for the nine normalized hypotenuses;
- it identifies their LCM as \(DZ\), so their product is exactly the cube of their LCM.

The theorem is independent of E1 and of every Kummer-rank/target assumption. It does not force a particular prime to exist, eliminate a cuboid stratum, prove E1, or prove nonexistence.

## 5. Prior-art boundary

The targeted literature check compared the exact nine-entry normalized statement and its \(3/4/5\) prime-occupancy law with the following primary sources:

- Plick, *A New Constraint on Perfect Cuboids*, Integers 17 (2017), A3. The paper works with the seven original segment lengths and obtains modulo-\(125\) divisibility constraints and a product divisibility corollary. It does not formulate the nine primitive face/body/matching hypotenuses or the primewise \(3/4/5\) allocation.
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010). The paper proves, among other things, that every prime factor of the space diagonal is \(1\bmod4\). It does not give the nine-hypotenuse normalized support distribution.
- Korec, *Lower bounds for perfect rational cuboids*, Mathematica Slovaca 42 (1992), 565–582. The paper develops body-diagonal prime restrictions and common-hypotenuse representations; the exact nine-triangle occupancy and cube-LCM statement were not located.
- Colman, *A Perfect Cuboid in Gaussian Integers*, Fibonacci Quarterly 32 (1994), 266–268 (submitted 1992). It develops a Gaussian-integer parametrization of cuboid equations; the nine primitive hypotenuse normalization and the asserted valuation trichotomy were not located.
- The AMRAL 2026 common-hypotenuse papers treat the three body-diagonal representations and prime-factor restrictions on the body diagonal. The nine-entry face/body/matching occupancy law was not located.

The standard primitive-triangle, Gaussian, and physical gcd-atom ingredients are prior art or established repository results. The candidate novelty is specifically the **completion of the \(Z\)-prime allocation and the resulting exact \(3/4/5\) occupancy plus cube-LCM law**. This is a provisional candidate-new synthesis relative to the inspected corpus, not an absolute priority certificate; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

Primary-source links:
- Plick (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- Roberts (2010): https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Korec (1992): https://dml.cz/handle/10338.dmlcz/132903
- Colman (1994): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- AMRAL body-diagonal factorization (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

## 6. Dependencies and scope

- M-116: THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md (matching product \(h_Ah_Bh_C=Z^2\), \(Q\mid D\), and \(\gcd(D,Z)=1\)).
- M-121: NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md (nine-hypotenuse product and \(D\)-prime valuation conservation).
- M-124: MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md (\(\gcd(x_E,x_F,x_G)=1\), matching/face factorization).
- The six-atom physical support theorem and pairwise coprimality of \(u,v,e,q_A,q_B,q_C\).

The theorem is hand-proved in the stated primitive integral-body-diagonal scope. No computational or Lean formalization is claimed.

\(\square\)
