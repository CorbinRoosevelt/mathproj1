# E1 as a coprime Euclid-parameter factorization: an attempted descent

**Date:** 2026-12-10  
**Claim:** M-45  
**Status:** hand proof of an exact reformulation and a 2-adic necessary condition; the proposed descent does not close. No nonexistence theorem is claimed.

## 1. Starting point

Use the M-44 notation
\[
U_i=a_i^2-b_i^2,\quad V_i=2a_ib_i,\quad W_i=a_i^2+b_i^2,
\]
where \((a_1,b_1)=(a,b)\), \((a_2,b_2)=(m,n)\), and
\[
R=W_1W_2+V_1V_2,\qquad L=W_1W_2-V_1V_2,\qquad
H=q_Bq_C=\gcd(R,L).
\]
The M-44 theorem says that E1 is equivalent to
\[
R/H=X^2,\qquad L/H=Y^2,\qquad \gcd(X,Y)=1.
\]
All of \(R,L,H,X,Y\) are positive odd integers, and \(R>L\), so \(X>Y\).

## 2. A second exact form: a coprime product-and-sum system

Assume E1 and define
\[
r=\frac{X+Y}{2},\qquad s=\frac{X-Y}{2}.
\]
Then \(r,s\) are positive coprime integers of opposite parity. Indeed, a common divisor of \(r,s\) divides both \(X=r+s\) and \(Y=r-s\), whose gcd is one.

Adding and subtracting the two square equations gives
\[
\boxed{r^2+s^2=\frac{W_1W_2}{H}},\qquad
\boxed{rs=\frac{V_1V_2}{2H}=\frac{2abmn}{H}}.
\]
Conversely, if positive coprime opposite-parity integers \(r,s\) satisfy these two equations for the fixed master tuple and its fixed physical factor \(H=q_Bq_C\), then
\[
\frac RH=(r+s)^2,\qquad \frac LH=(r-s)^2,
\]
so E1 follows. Thus this is an exact equivalence, not merely a necessary condition:
\[
\boxed{
\text{E1}\iff
\exists\ r>s>0,\ \gcd(r,s)=1,\ r\not\equiv s\pmod2:
\quad
H(r^2+s^2)=W_1W_2,\quad Hrs=2abmn.
}
\]

This converts the two normalized Brahmagupta squares into one coprime factorization problem. The product equation says that the two coprime factors \(r,s\) partition the prime powers of \(2abmn/H\); the sum-of-squares equation says their squared sum is the product of the two Euclid hypotenuses after removal of the exact cross-content \(H\).

## 3. A forced 2-adic asymmetry

The physical atoms \(q_B,q_C\) are odd, hence \(H\) is odd. Since each primitive Euclid pair has opposite parity, both \(ab\) and \(mn\) are even. Therefore
\[
v_2(rs)=v_2(2abmn/H)=1+v_2(abmn)\ge 3.
\]
Because \(\gcd(r,s)=1\) and \(r,s\) have opposite parity, exactly one is even, and that even member is divisible by at least \(8\). More precisely,
\[
\boxed{v_2(\text{the even member of }\{r,s\})
=1+v_2(abmn).}
\]
This is a strict constraint on the Euclid parameters of the hypothetical pair \((X,Y)\). It is compatible with the ordinary primitive Pythagorean parity conditions and does not by itself give a contradiction.

There is also no missing common odd factor: by construction
\[
\gcd\!\left(\frac{W_1W_2}{H},\frac{V_1V_2}{H}\right)=1,
\]
since M-44 proves \(H=\gcd(W_1W_2,V_1V_2)\). Thus the product and sum equations already have the expected coprimality; a proof cannot get a contradiction simply by finding a shared prime in these two quantities.

## 4. How this meets the published E1 formulation

Peschmann's arXiv:2605.00573, Lemma 4.13 and Conjecture 4.14, write
\[
f_1=g_0^2(\xi^2+\eta^2),\qquad \gcd(\xi,\eta)=1,
\]
and conjecture that \(\xi^2+\eta^2\) is never a square on a Master-Hit. M-44 gives the independent exact factorization
\[
f_1=RL=H^2\left(\frac RH\right)\left(\frac LH\right),
\qquad \gcd(R/H,L/H)=1.
\]
The new \((r,s)\) form is a repackaging of the same E1 condition, not an independent obstruction. It does, however, expose the specific multiplicative structure that a descent would have to exploit:
\[
H(r^2+s^2)=
(a^2+b^2)(m^2+n^2),\qquad
Hrs=2abmn,
\]
with \(H=\gcd(W_1,V_2)\gcd(W_2,V_1)\) and \(\gcd(r,s)=1\).

The literature is explicit that the universal E1 statement remains a conjecture; the exponent-one blocker phenomenon is verified on 151,575 fully factored Master-Hits, not proved for all Master-Hits. The paper identifies the same bottleneck: combining the master-square quartic with the hypothetical second Pythagorean/Gaussian-square condition while controlling the elliptic-fibre height/discriminant. This repository's M-44/M-45 variables sharpen the gcd and factorization bookkeeping but do not remove that global difficulty.

## 5. Attempted obstruction and exact point of failure

The tempting next step is to use
\[
rs=2abmn/H
\]
to allocate each prime of \(abmn\) wholly to one of \(r,s\), then compare
\[
r^2+s^2=W_1W_2/H
\]
modulo the same primes. At a prime dividing \(a\) or \(b\), however, the only way it can also divide the opposite hypotenuse is already absorbed into \(q_B=\gcd(W_2,V_1)\); similarly, primes from \(m,n\) that divide \(W_1\) are absorbed into \(q_C=\gcd(W_1,V_2)\). After dividing by \(H\), these elementary local gcd obstructions have been removed exactly. The remaining prime factors of \(r,s\) are coprime to \(r^2+s^2\), as they must be, and the elementary congruences supply no contradiction.

So the attempted descent stalls at a genuinely global condition: prove that the two equations above have no solutions when \((a,b,m,n)\) also lies on the Master-Hit quartic. The equations alone are not contradictory, and the master-square equation cannot be discarded. In particular, this note does **not** prove E1, nor does it strengthen the universal exponent-one blocker conjecture to a theorem.

## 6. Crosslinks

- `BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md` — M-44 exact gcd and two coprime square factors.
- `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md` — linked Gaussian-square normalizations.
- `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md` — physical triangle gcds and shared-hypotenuse gluing.
- `CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md` — split-prime support on \(q_A,q_C\).
