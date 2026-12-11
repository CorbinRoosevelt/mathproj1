# Exact gcd of the two Brahmagupta factors of the E1 norm

**Date:** 2026-12-10  
**Claim:** M-44  
**Status:** hand proof in the standard primitive opposite-parity master-tuple domain. It factors the E1 norm into two positive coprime square tests after removing exactly q_B q_C. This is a sharper global formulation of E1, not a proof that the conditions are insoluble.

## 1. The two Brahmagupta factors

Use
\[
U_i=a_i^2-b_i^2,\quad V_i=2a_ib_i,\quad W_i=a_i^2+b_i^2
\]
with \((a_1,b_1)=(a,b)\), \((a_2,b_2)=(m,n)\). Define
\[
P_+=am+bn,\quad Q_+=an+bm,\quad
P_-=am-bn,\quad Q_-=an-bm,
\]
and
\[
R=P_+^2+Q_+^2=W_1W_2+V_1V_2,
\]
\[
L=P_-^2+Q_-^2=W_1W_2-V_1V_2.
\]
Both R and L are positive odd integers. Direct expansion gives
\[
\boxed{f_1=(W_1U_2)^2+(U_1V_2)^2=RL.}
\]
This is the Brahmagupta difference-of-squares factorization already present in Peschmann's master-tuple framework.

## 2. The exact gcd is q_B q_C

Let
\[
g=\gcd(U_1,U_2),\quad u=U_1/g,\quad v=U_2/g,
\]
so \(\gcd(u,v)=1\). The physical atoms are
\[
q_B=\gcd(F,B)=\gcd(uW_2,V_1v),\qquad
q_C=\gcd(E,C)=\gcd(W_1v,uV_2).
\]
Because each primitive Euclid triple has
\[
\gcd(U_i,V_i)=\gcd(U_i,W_i)=\gcd(V_i,W_i)=1,
\]
we have
\[
\gcd(u,V_1)=\gcd(W_2,v)=1,\qquad
\gcd(W_1,u)=\gcd(V_2,v)=1.
\]
A prime-by-prime valuation comparison therefore gives the exact identities
\[
\boxed{q_B=\gcd(W_2,V_1),\qquad q_C=\gcd(W_1,V_2).}
\]

Since R and L are odd,
\[
\gcd(R,L)=\gcd\!\left(\frac{R+L}{2},\frac{R-L}{2}\right)
=\gcd(W_1W_2,V_1V_2).
\]
The within-pair coprimalities \(\gcd(W_1,V_1)=\gcd(W_2,V_2)=1\) show that the only cross-pair gcds are \(\gcd(W_1,V_2)=q_C\) and \(\gcd(W_2,V_1)=q_B\). These two cross-gcds are coprime, so
\[
\boxed{\gcd(R,L)=q_Bq_C.}
\]
This identity is exact, including prime-power exponents; it is not merely an equality of prime supports.

## 3. E1 is equivalent to two separate coprime square conditions

Put \(H=q_Bq_C\). Since \(\gcd(R,L)=H\), the positive integers
\[
R_0=R/H,\qquad L_0=L/H
\]
are coprime. As \(f_1=RL\),
\[
f_1=H^2R_0L_0.
\]
Consequently,
\[
\boxed{
f_1\text{ is a square}
\iff
R/(q_Bq_C)\text{ and }L/(q_Bq_C)
\text{ are each squares}.
}
\]
Indeed, if \(f_1=S^2\), then \(H\mid S\) and \(R_0L_0=(S/H)^2\); coprimality forces both factors to be squares. The converse is immediate.

This separates the E1 condition into two independent square tests, one on each Brahmagupta factor, after removing their entire shared physical content. It is stronger bookkeeping than simply requiring their product to be square, and it is unconditional algebra once the master tuple is fixed.

## 4. How the q_A torsion sign selects one square side

Peschmann's gcd factors are exactly
\[
G_+=\gcd(P_+,Q_+),\qquad G_-=\gcd(P_-,Q_-),
\]
and his refined divisibility theorem gives
\[
G_+^2\mid R,\qquad G_-^2\mid L.
\]
The repository's M-41/M-42 identities give, for every odd \(p\mid q_A\),
\[
\rho_1(p)=-1\iff p\mid G_+,\qquad
\rho_1(p)=+1\iff p\mid G_-.
\]
Since the physical gcd atoms q_A,q_B,q_C are pairwise coprime, a q_A prime does not divide H=q_Bq_C. Thus the sign selects which of the two coprime E1 square factors contains its square-extracted channel:
\[
\boxed{
\rho_1(p)=-1\Rightarrow p^2\mid R_0,\qquad
\rho_1(p)=+1\Rightarrow p^2\mid L_0.
}
\]
This is the global square-factor interpretation of the local Gaussian-channel bit. It does not force either sign: both R_0 and L_0 are required to be squares under E1, so either channel is arithmetically compatible with the square condition at this level.

The new combined picture is:
- M-43: q_A and q_C primes split in \(\mathbb Z[i]\), with their roots of \(-1\) read from the primitive triangles.
- M-42: the q_A torsion sign is the Gaussian gcd-channel bit.
- M-44: that bit says whether the q_A prime is square-extracted on the R-side or L-side of the E1 norm.
- M-40: the shared space diagonal glues the three primitive triangles and supplies the cross-content H.

## 5. Scope, prior art, and what remains

Peschmann already proves the master gcd product and the refined divisibilities \(G_+^2\mid R\), \(G_-^2\mid L\). The new repository-level identity is the exact common factor
\[
\gcd(R,L)=q_Bq_C
\]
and its identification with the two physical cross-atoms, yielding the equivalence of E1 with two separate coprime square conditions. No absolute novelty claim is made.

This does not contradict the existence of Master-Hits: they satisfy the master square but generally fail one or both E1 square tests. Nor does it prove that the two normalized factors cannot both be squares. The next genuine obstruction target is the simultaneous system
\[
R_0=X^2,\quad L_0=Y^2,\quad
R=H X^2,\quad L=H Y^2,
\]
together with the exact signed-channel allocation of q_A primes and the M-40 side-gluing equations. The two square conditions must be studied jointly with the same Euclid parameters; treating R and L as independent variables would lose the master-tuple coupling.

## 6. Crosslinks

- NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md — M-39 difference-of-squares and nested Gaussian squares.
- THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md — M-40 physical gcd identifications.
- GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md — M-41 signed Gaussian channels.
- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md — M-42 missing signed coordinate.
- CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md — M-43 split-prime support.
- MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md — master/E1 gcd normalizations.


## 4A. Valuation-parity form and the two M-38 controls

The coprime-square criterion is equivalently the prime-by-prime condition
\[
v_p(R)\equiv v_p(L)\equiv v_p(H)\pmod2,qquad H=q_Bq_C.
\]
Thus the E1 square condition asks the two Brahmagupta factors to have the same valuation parity at every prime, with that parity prescribed by their exact common physical content. This is a sharper target than asking only that the total product have even valuation.

For the two M-38 Master-Hits, H=1 and the q_A prime 5 is placed on the side predicted by its torsion sign:

| Master-Hit | q_A torsion sign | 5-channel | R factorization | L factorization |
|---|---:|---|---|---|
| (13,2,32,13) | +1 | G_- on L | 421·593 | 3²·5⁴·29 |
| (72,23,94,39) | −1 | G_+ on R | 5⁶·7²·109 | 19²·41·2357 |

In each case the q_A prime is square-extracted on the side selected by the sign, while the opposite side still contains odd-exponent factors. This illustrates exactly what remains to be proved: the sign allocation is consistent, but the two residual coprime factors are not both squares on these Master-Hits.


## 7. M-53: Gaussian composition interpretation of q_B/q_C

Wongpradit–Sangwisut Lemma 10 translates exactly after taking its two input triples to be \((P_+,Q_+,\sqrt R)\) and \((P_-,Q_-,\sqrt L)\) formally at the level of their sum-of-squares norms. The prime-power extension gives the two cross-coordinate alternatives
\[
(U_1W_2,V_1U_2)\quad\text{or}\quad(W_1U_2,U_1V_2)
\]
modulo \(p^h\), where \(h=v_p(q_Bq_C)\). q_B primes select the first pair, q_C primes the second. These are the coordinate pairs of the two Gaussian compositions \(Z_B=(P_++iQ_+)(P_--iQ_-)\) and \(Z_C=(P_++iQ_+)(P_-+iQ_-)\), both of norm \(f_1=RL\).

This identifies the literature's conjugate/direct composition bit with the exact q_B/q_C allocation between the two E1-norm Gaussian representations. It does not imply extra cancellation in either R or L; the residual leading-unit ratio \(\lambda_p\) remains separate. See E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md.
