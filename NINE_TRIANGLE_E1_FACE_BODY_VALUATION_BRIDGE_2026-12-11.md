# E1 gcd channels as face/body hypotenuse intersections

**Date:** 2026-12-11  
**Claim:** M-122  
**Status:** exact cross-network theorem for every hypothetical primitive perfect cuboid with integral body diagonal and its standard master tuple satisfying the master-square and E1-square conditions. It identifies the E1 gcd channels with the exact common content of the body diagonal and the primitive face hypotenuses. It is not a nonexistence result.

## 1. Notation

Let \(A,B,C\) be the primitive edges, \(E,F,G\) the face diagonals, and \(D\) the integral body diagonal:
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Use the pairwise-coprime physical atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G)=\gcd(A,D),\quad
q_B=\gcd(B,F)=\gcd(B,D),\quad
q_C=\gcd(C,E)=\gcd(C,D).
\]
The three primitive face hypotenuses are
\[
F_A=G/e,\qquad F_B=F/u,\qquad F_C=E/v.
\]
The three primitive body hypotenuses are
\[
H_A=D/q_A,\qquad H_B=D/q_B,\qquad H_C=D/q_C.
\]

In the standard master-tuple coordinates let
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
and \(g=\gcd(U_1,U_2)\). Under the master-square and E1-square conditions, write
\[
S=\sqrt{f_1}=gD.
\]
The exact E1 gcd identities are
\[
\gcd(S,U_1U_2)=gq_A,\qquad
\gcd(S,abmn)=q_Bq_C.
\tag{1}
\]
The support refinement is asymmetric:
\[
q_A\mid g,\qquad \gcd(g,q_Bq_C)=1.
\tag{2}
\]
Thus the \(q_A\) E1 channel must be divided by \(g\) before comparing it with a physical atom.

## 2. Theorem (M-122): the E1 gcd channels are exactly the face-hypotenuse intersections

Define the normalized E1 gcd channels
\[
\Gamma_A=\frac{\gcd(S,U_1U_2)}{g},\qquad
\Gamma_{BC}=\gcd(S,abmn).
\]
Then
\[
\boxed{
\Gamma_A=q_A=\gcd(D,F_A)=\gcd(D,G/e),
}
\tag{3A}
\]
and
\[
\boxed{
\Gamma_{BC}=q_Bq_C
=\gcd(D,F_BF_C)
=\gcd\!\left(D,\frac Fu\frac Ev\right).
}
\tag{3BC}
\]
More finely,
\[
\boxed{
\gcd(D,F_A)=q_A,\quad
\gcd(D,F_B)=q_B,\quad
\gcd(D,F_C)=q_C.
}
\tag{4}
\]
Thus the E1-exclusive \(q_A\) channel is exactly the body-diagonal common content of the \(BC\)-face primitive hypotenuse, while the E1-common \(q_Bq_C\) channel is exactly the combined body-diagonal common content of the other two face primitive hypotenuses. In particular, their product is the full diagonal-atom product:
\[
\boxed{\Gamma_A\Gamma_{BC}=Q
=\gcd(D,F_A)\gcd(D,F_B)\gcd(D,F_C).}
\tag{3C}
\]
For every odd prime \(p\mid D\), the prime divides \(\Gamma_A\Gamma_{BC}\) if and only if its physical support is a diagonal atom \(XD\); singleton-\(D\) primes are exactly the body-diagonal primes invisible to both E1 gcd channels.

### Primewise face/body valuation refinement

Let \(p\) be an odd prime dividing one diagonal atom \(q_X\), and put
\[
d=v_p(D),\qquad x=v_p(X).
\]
Then \(x\ne d\), and
\[
v_p(q_X)=\min(x,d).
\]
For the corresponding face and body hypotenuses,
\[
\boxed{
v_p(\Gamma_X)=v_p(F_X)=\min(x,d),\qquad
v_p(H_X)=\max(d-x,0).
}
\tag{5}
\]
Here \(\Gamma_X=\Gamma_A\) when \(X=A\), and \(\Gamma_X=\Gamma_{BC}\) when \(X=B\) or \(C\); in the latter two cases the other \(q\)-atom is p-coprime. In particular,
\[
\boxed{
v_p(D)=v_p(\Gamma_X)+v_p(H_X)
      =v_p(F_X)+v_p(H_X).
}
\tag{6}
\]
So the normalized E1 gcd records exactly the face-hypotenuse part of the diagonal valuation, while the own body hypotenuse carries the complementary residual exponent.

## 3. Proof

The E1 gcd identities (1) immediately give
\[
\Gamma_A=q_A,\qquad \Gamma_{BC}=q_Bq_C.
\]

We prove the three geometric gcd identities in (4). By M-105,
\[
q_A=\gcd(D,G).
\]
Since the six physical atoms are pairwise coprime, \(\gcd(q_A,e)=1\). Also \(q_A\mid G\), so \(q_A\mid G/e=F_A\). Hence \(q_A\mid\gcd(D,F_A)\). Conversely, any common divisor of \(D\) and \(G/e\) also divides \(D\) and \(G\), so it divides \(\gcd(D,G)=q_A\). Therefore \(\gcd(D,F_A)=q_A\).

The same argument, using \(\gcd(q_B,u)=1\), \(q_B\mid F\), and \(q_B=\gcd(D,F)\), gives
\[
\gcd(D,F/u)=q_B.
\]
Using \(\gcd(q_C,v)=1\), \(q_C\mid E\), and \(q_C=\gcd(D,E)\), gives
\[
\gcd(D,E/v)=q_C.
\]
Because \(q_B,q_C\) are coprime, these imply
\[
\gcd(D,F_BF_C)=q_Bq_C.
\]
This proves (3A), (3BC), and (4), and multiplying the two E1 channel identities gives (3C). For the final support statement, use the physical six-atom support classification: a prime of D either lies on one diagonal atom, in which case it divides Q, or has singleton-D support, in which case it divides none of q_A,q_B,q_C. Since \(\Gamma_A\Gamma_{BC}=Q\), this is exactly the claimed E1 visibility dichotomy.

For the primewise refinement, the physical support theorem says an odd prime on \(q_X\) is supported on the diagonal atom \(XD\), with endpoint valuations unequal. For \(X=A\), the identity
\[
G^2=D^2-A^2
\]
therefore has two terms of unequal p-adic valuation, so
\[
v_p(G)=\min(v_p(D),v_p(A))=\min(d,x).
\]
Since \(p\nmid e\), this gives \(v_p(F_A)=\min(d,x)\). The cyclic identities
\[
F^2=D^2-B^2,\qquad E^2=D^2-C^2
\]
give the corresponding statements for \(X=B,C\). Since \(v_p(q_X)=\min(d,x)\), (3A)/(3BC) yield \(v_p(\Gamma_X)=v_p(F_X)=\min(d,x)\). Finally,
\[
v_p(H_X)=v_p(D/q_X)=d-\min(d,x)=\max(d-x,0).
\]
Adding proves (6). \(\square\)

## 4. The corrected q_A exponent in M-120

M-38 proves \(q_A\mid g\); therefore the unnormalized q_A gcd channel has
\[
v_p(\gcd(S,U_1U_2))=v_p(g)+v_p(q_A),
\]
not merely \(v_p(q_A)\). The corrected M-120 theorem records
\[
v_p(U_1U_2)=v_p(g)+x
\]
on the \(q_A\)-supported \(p\mid T\) stratum. Dividing the exact gcd by \(g\) removes this master contribution and leaves the geometric face atom \(q_A\), exactly as (3A) states. The \(q_B,q_C\) channel is different because those atoms are coprime to \(g\).

This correction is essential: a proof that treats \(q_A\) as coprime to \(g\), or that drops \(v_p(g)\) from the raw \(q_A\) gcd valuation, is invalid.

## 5. Why the cross-network identity is useful

The three face/body pairs are now aligned with the three physical diagonal atoms:
\[
q_A\longleftrightarrow (G/e,\ D/q_A),\quad
q_B\longleftrightarrow (F/u,\ D/q_B),\quad
q_C\longleftrightarrow (E/v,\ D/q_C).
\]
At a prime of \(q_X\), the normalized E1 gcd channel measures the face hypotenuse valuation, and the own body hypotenuse supplies the remaining part of \(v_p(D)\). The E1 channels therefore have a direct geometric interpretation:
- the q_A-exclusive master-odd-leg gcd is the D-content of the \(BC\)-face primitive hypotenuse;
- the q_B/q_C common parameter-product gcd is the D-content of the \(AC\)- and \(AB\)-face primitive hypotenuses.

This is more precise than saying that the E1 gcds are the same physical atoms: it identifies the exact primitive face hypotenuses in which those atoms occur and matches their exponents to the complementary body hypotenuse.

It does not determine the Gaussian conjugate orientations, the side of the Brahmagupta factorization carrying a residual square, or the parity of \(v_p(T)\). It supplies a coordinate dictionary for a later argument using the full E1 square conditions.

## 6. Prior-art boundary

The inspected literature contains the master-tuple and E1 norm/Gaussian gcd architecture (Peschmann), the three body-diagonal triangles sharing \(D\) and their prime restrictions (Korec), and Gaussian-integer parametrizations of cuboid equations (Colman). Those components are prior art. The exact cross-identification of the normalized E1 gcd channels with the D-gcds of the three primitive face hypotenuses in (3A)–(4), and the resulting face/body valuation partition (5)–(6), was not located in the targeted searches.

Relevant sources:
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026): https://arxiv.org/abs/2605.00573
- Korec, *Lower bounds for perfect rational cuboids* (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Wongpradit–Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10279819/

This is a **candidate novel cross-network theorem relative to the inspected corpus**, not an absolute priority claim. The result is an exact composition of the E1 gcd laws with the physical face/body gcd identities; it is not a new master-tuple parametrization or a new single-triangle theorem. A broader MathSciNet/zbMATH, dissertation, and multilingual search remains outstanding.

## 7. Scope and dependencies

- Requires a hypothetical primitive perfect cuboid with integral body diagonal and the standard master tuple satisfying both square conditions.
- Uses M-38/M-06 for \(q_A\mid g\) and \(\gcd(g,q_Bq_C)=1\).
- Uses M-39/M-40 for \(\gcd(S,U_1U_2)=gq_A\).
- Uses the E1 parameter-product gcd theorem for \(\gcd(S,abmn)=q_Bq_C\).
- Uses M-105 and pairwise coprimality of the six physical atoms for the face/body gcd identities.
- Uses M-121's strict diagonal-endpoint valuation comparison for the primewise refinement.
- Does not prove E1, \(T\) square, or perfect-cuboid nonexistence.

\(\square\)
