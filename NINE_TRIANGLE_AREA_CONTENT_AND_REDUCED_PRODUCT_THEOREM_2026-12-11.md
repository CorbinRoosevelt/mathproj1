# M-142 — Nine-triangle area content and reduced-product theorem

**Date:** 2026-12-11  
**Status:** complete hand proof; candidate-new cross-network theorem relative to the inspected literature.  
**Scope:** every hypothetical primitive positive perfect cuboid, with integral face diagonals and integral space diagonal. No E1, Kummer-rank, or Smith-rank hypothesis is used.

## 1. The nine primitive triangles

Write the edges as \(A,B,C\), the face diagonals as
\[
E^2=A^2+B^2,\qquad F^2=A^2+C^2,\qquad G^2=B^2+C^2,
\]
and the space diagonal as
\[
D^2=A^2+B^2+C^2.
\]
Use the six pairwise-coprime physical gcd atoms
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
The three matching normalizers are
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B,
\]
so \(K_AK_BK_C=P^2\).

The nine primitive integer Pythagorean triangles are:

- face triangles:
\[
(A/v,B/v,E/v),\quad(A/u,C/u,F/u),\quad(B/e,C/e,G/e);
\]
- body-diagonal triangles:
\[
(G/q_A,A/q_A,D/q_A),\quad
(F/q_B,B/q_B,D/q_B),\quad
(E/q_C,C/q_C,D/q_C);
\]
- matching-derived triangles:
\[
(AD/K_A,BC/K_A,EF/K_A),
\]
\[
(BD/K_B,AC/K_B,EG/K_B),
\]
\[
(CD/K_C,AB/K_C,FG/K_C).
\]

Let their nine positive integer areas be denoted by
\[
\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},
\quad \mathcal B_A,\mathcal B_B,\mathcal B_C,
\quad \mathcal M_A,\mathcal M_B,\mathcal M_C.
\]
Explicitly,
\[
\begin{aligned}
\mathcal F_{AB}&=\frac{AB}{2v^2},&
\mathcal F_{AC}&=\frac{AC}{2u^2},&
\mathcal F_{BC}&=\frac{BC}{2e^2},\\
\mathcal B_A&=\frac{AG}{2q_A^2},&
\mathcal B_B&=\frac{BF}{2q_B^2},&
\mathcal B_C&=\frac{CE}{2q_C^2},\\
\mathcal M_A&=\frac{ABCD}{2K_A^2},&
\mathcal M_B&=\frac{ABCD}{2K_B^2},&
\mathcal M_C&=\frac{ABCD}{2K_C^2}.
\end{aligned}
\]

## 2. The theorem

Define
\[
g_u=\gcd\!\left(u,\frac{AC}{u^2}\right),\quad
g_v=\gcd\!\left(v,\frac{AB}{v^2}\right),\quad
g_e=\gcd\!\left(e,\frac{BC}{e^2}\right),
\]
and
\[
\boxed{\displaystyle \Gamma=\frac{g_ug_vg_e}{2}.}
\]
The quotient is an integer; in fact \(v_2(g_e)\ge2\).

Also put
\[
W=\frac{A^3B^3C^3D}{32P^3}.
\]

**Theorem (M-142).** For every hypothetical primitive positive perfect cuboid:

1. The common content of the nine primitive triangle areas is exactly
\[
\boxed{\displaystyle
\gcd(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},
\mathcal B_A,\mathcal B_B,\mathcal B_C,
\mathcal M_A,\mathcal M_B,\mathcal M_C)=\Gamma.}
\]

2. The integer \(W\) is divisible by \(\Gamma^4\), and \(\Gamma\mid 2DEFG\).

3. After removing the common area content from each of the nine areas, their product has the exact form
\[
\boxed{\displaystyle
\frac{\mathcal F_{AB}\mathcal F_{AC}\mathcal F_{BC}
\mathcal B_A\mathcal B_B\mathcal B_C
\mathcal M_A\mathcal M_B\mathcal M_C}{\Gamma^9}
=
\frac{2DEFG}{\Gamma}
\left(\frac{A^3B^3C^3D}{32P^3\Gamma^4}\right)^2.}
\]
In particular, the squarefree kernel of the product of the nine content-normalized areas is
\[
\operatorname{sf}\!\left(\frac{2DEFG}{\Gamma}\right).
\]

This is a strict necessary arithmetic condition on a hypothetical perfect cuboid. It does not prove E1, eliminate a support stratum, or prove nonexistence.

## 3. Proof of the exact area gcd

We determine the valuation of the gcd prime by prime.

### 3.1 Odd primes

The six physical gcd atoms are pairwise coprime. Thus an odd prime \(p\) can divide at most one of them. If it divides none of \(A,B,C,D\), all three face areas are \(p\)-units. If it divides only one of \(A,B,C,D\), one of the three face areas opposite that coordinate is a \(p\)-unit. If it lies on a diagonal atom \(q_A,q_B,q_C\), respectively, the opposite face area \(\mathcal F_{BC},\mathcal F_{AC},\mathcal F_{AB}\) is a \(p\)-unit. None of these cases contributes to the gcd of all nine areas.

It remains to consider an odd prime on one ordinary edge atom. For example, suppose \(p\mid v=\gcd(A,B)\), and write
\[
r=v_p(A),\qquad s=v_p(B),\qquad h=\min(r,s),\qquad
\delta=|r-s|.
\]
The other two edges and \(D\) are \(p\)-units. If \(r\ne s\), the valuation of the nine areas, up to the displayed ordering, is
\[
(\delta,r,s;\ r,s,h;\ \delta,\delta,r+s).
\]
Indeed, the face \(AB\) area has valuation \(\delta\); the other two face areas have valuations \(r,s\); the body triangle with leg \(E\) contributes \(h\), while the other two body areas contribute \(r,s\); and the three matching areas contribute \(\delta,\delta,r+s\). Hence the minimum is
\[
\min(h,\delta).
\]
If \(r=s\), the face \(AB\) area is a \(p\)-unit and the same formula gives zero.

The same calculation applies cyclically to \(u=\gcd(A,C)\) and \(e=\gcd(B,C)\). But
\[
v_p(g_v)=\min(h,\delta),
\]
and the corresponding formulas hold for \(g_u,g_e\). Since the six atoms are pairwise coprime, the odd part of the gcd of the nine areas is exactly the odd part of \(g_ug_vg_e\).

### 3.2 The prime \(2\)

In a primitive perfect cuboid, \(A,D\) are odd and \(B,C\) are even. Thus \(u,v,q_A,q_B,q_C\) are odd and \(e\) is even. Put
\[
b=v_2(B),\quad c=v_2(C),\quad h=\min(b,c)=v_2(e),
\quad \delta=|b-c|.
\]
The primitive face triangle \((B/e,C/e,G/e)\) has one odd leg and one even leg; the even leg is divisible by \(4\). Therefore \(\delta\ge2\), and \(G/e\) is odd, so \(v_2(G)=h\). The primitive body triangle \((G/q_A,A/q_A,D/q_A)\) has odd hypotenuse and odd second leg, so its even leg is divisible by \(4\); hence \(h\ge2\).

The nine area valuations are
\[
(b-1,\ c-1,\ \delta-1;\ h-1,\ b-1,\ c-1;\
b+c-1,\ \delta-1,\ \delta-1).
\]
Their minimum is
\[
\min(h,\delta)-1.
\]
On the other hand,
\[
v_2(BC/e^2)=b+c-2h=\delta,
\]
so
\[
v_2(g_e)=\min(h,\delta).
\]
Since \(g_u,g_v\) are odd, this proves that the \(2\)-adic valuation of the nine-area gcd is exactly \(v_2(g_ug_vg_e)-1\). Together with the odd-prime calculation, this proves the first assertion and the integrality of \(\Gamma\).

## 4. Proof of the product identity

Multiplying the three face areas gives
\[
\mathcal F_{AB}\mathcal F_{AC}\mathcal F_{BC}
=\frac{A^2B^2C^2}{2^3u^2v^2e^2}.
\]
Multiplying the three body areas gives
\[
\mathcal B_A\mathcal B_B\mathcal B_C
=\frac{ABCEFG}{2^3Q^2}.
\]
Multiplying the three matching areas and using \(K_AK_BK_C=P^2\) gives
\[
\mathcal M_A\mathcal M_B\mathcal M_C
=\frac{(ABCD)^3}{2^3P^4}.
\]
Since \(P=uveQ\), multiplication yields
\[
\boxed{\displaystyle
\prod_{j=1}^9\mathcal A_j
=\frac{A^6B^6C^6D^3EFG}{2^9P^6}
=2DEFG\,W^2.}
\]

It remains to justify the integer divisibilities used in the normalized formula.

First, \(W\) is an integer. Every odd prime power in \(P\) belongs to exactly one of the six pairwise-coprime atoms. An ordinary atom \(u,v,e\) divides two of \(A,B,C\), so its exponent in \(A^3B^3C^3D\) is at least six times its exponent in that atom. A diagonal atom \(q_A,q_B,q_C\) divides one of \(A,B,C\) and also \(D\), so its exponent in the numerator is at least four times its exponent in that atom. Both bounds dominate the exponent contributed by \(P^3\).

For \(p=2\), only \(e\) contributes to \(P\), and
\[
v_2(W)=3(b+c)-3h-5=3(h+\delta)-5\ge0
\]
because \(h,\delta\ge2\). Thus \(W\in\mathbb Z_{>0}\).

Next, let \(p\) be odd and divide \(\Gamma\). It lies on exactly one ordinary atom. With \(h\) and \(\delta\) as in §3.1, its exponent in \(\Gamma\) is
\[
\gamma=\min(h,\delta),
\]
whereas its exponent in \(W\) is \(3(h+\delta)\). Hence
\[
v_p(W)\ge4\gamma.
\]
For \(p=2\), put \(m=\min(h,\delta)\). Then
\[
v_2(\Gamma)=m-1,\qquad v_2(W)=3(h+\delta)-5
\ge6m-5\ge4m-4=4v_2(\Gamma).
\]
Therefore \(\Gamma^4\mid W\).

Finally, \(\Gamma\mid2DEFG\). For odd \(p\mid\Gamma\), the corresponding ordinary atom has unequal endpoint valuations, and the associated face diagonal \(E,F,\) or \(G\) has valuation \(h\), at least the exponent \(\min(h,\delta)\) in \(\Gamma\). At \(p=2\),
\[
v_2(2DEFG)=1+h\ge \min(h,\delta)-1=v_2(\Gamma).
\]
Thus \(2DEFG/\Gamma\) is an integer.

Dividing \(\prod_j\mathcal A_j=2DEFGW^2\) by \(\Gamma^9=\Gamma(\Gamma^4)^2\) now gives the displayed normalized product identity, with integer square root \(W/\Gamma^4\). This completes the proof.

## 5. Structural interpretation

The gcd \(\Gamma\) is supported only on the three ordinary edge atoms \(u,v,e\), never on the three diagonal atoms \(q_A,q_B,q_C\). At an odd prime on an ordinary edge \(XY\), if the endpoint valuations are \(r,s\), the common area content has exponent
\[
\min\bigl(\min(r,s),\,|r-s|\bigr).
\]
Thus it measures the overlap between the common edge gcd and the residual valuation gap after that gcd is removed. The \(2\)-adic correction is exactly one power of \(2\), reflecting the fact that each primitive Pythagorean area divides the even leg by \(2\).

This gives an area-side complement to the existing nine-hypotenuse gcd-energy results: the latter track diagonal/matching overlap, while \(\Gamma\) isolates the ordinary-edge content common to all nine primitive areas.

## 6. Literature and novelty boundary

The literature check was targeted, not exhaustive. It searched for the exact nine-triangle area-product/gcd statement and inspected the following relevant primary sources:

- Valeriu Dragan, “Notes on a Particular Class of Perfect Cuboids,” *WSEAS Transactions on Mathematics* 13 (2014), 811–819. The paper discusses face Pythagorean triangles and a three-triangle common-hypotenuse configuration; its abstract explicitly notes that its Euclid parameter pairs need not be coprime, so the triangles are not necessarily primitive. No nine-primitive-triangle area gcd or reduced-area product law was located.
- Thomas A. Plick, “A New Constraint on Perfect Cuboids,” *Integers* 17 (2017), A3. The paper proves a divisibility condition on the seven physical segment lengths using congruences modulo \(125\); it does not state an area invariant for the nine primitive triangles.
- The repository’s earlier three-matching normalizer and congruent-number notes already contain the three matching triangles, their exact normalizers, and their common area class. The nine-hypotenuse results already organize all face/body/matching hypotenuses. M-142 is not a claim that these ingredients are new; it is the exact extension to the common gcd and reduced product of the full nine-area family.

The targeted search did not locate the exact theorem above. This supports **candidate novelty relative to the inspected corpus only**; it is not an absolute priority certificate. A broader MathSciNet/zbMATH, dissertation, and multilingual search remains outstanding.

## 7. Dependencies and limits

The proof uses the six-atom pairwise-coprime incidence structure, the primitive face/body/matching triangle normalizations, the matching-normalizer product \(K_AK_BK_C=P^2\), and the standard primitive-cuboid \(2\)-adic parity gap. It is unconditional within the stated hypothetical primitive-perfect-cuboid setting.

It does not imply that \(\Gamma\) is square, that \(2DEFG/\Gamma\) is square, or that any of the nine areas is individually square. It gives no contradiction and does not prove the universal E1 obstruction. The main research priority therefore remains unchanged.
