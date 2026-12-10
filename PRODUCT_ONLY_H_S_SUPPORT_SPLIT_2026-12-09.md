# Product-only branch: support split between the square factors h and s

**Date:** 2026-12-09  
**Status:** proved conditional local valuation lemma; no branch elimination and no novelty claim.  
**Scope:** a hypothetical cuboid in the product-only normal form, after the square conditions from the valuation synthesis.


> **CRITICAL CORRECTION (2026-12-09):** The initial support-split lemma and its proof through the exact identity \(\gcd(h,s)=h_1\) are retained. The later section beginning “Stronger observation from the defining product for R” contains a false inference: two coordinates being p-adic units does not imply their sum/difference of squares is a p-adic unit. Consequently the claims \(h_1=1\), \(\gcd(h,s)=1\), \(\gcd(s,m)=1\), the unnormalized quotient \(t=(r^2+k)/s^2\), and the downstream LCM/master-tuple conclusions in the remainder of this file are **withdrawn**. Do not use them. The corrected normalization with \(h_1,h_0,s_0\), including the valid quotient \(t=(r^2+k)/s_0^2\), is in PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md.


Let
\[
m=xyz=hr^2,\qquad \kappa=hk,\qquad
S=(r^2-k)s^2,\qquad h^2(r^2+k)=s^2Q,
\]
where \(h=\gcd(m,\kappa)\), \(r^2=m/h\), and \(s^2=S/(r^2-k)\). For every prime \(p\mid m\), primitivity gives exactly one or exactly two coordinates divisible by \(p\).

## The support-split lemma

For a prime \(p\mid m\):

1. If \(p\) divides exactly one of \(x,y,z\), then
   \[
   \boxed{v_p(s)\ge v_p(h).}
   \]
   In particular, the full prime-power contribution of every one-coordinate prime to \(h\) divides \(s\).

2. If \(p\) divides exactly two coordinates with unequal valuations, then
   \[
   \boxed{v_p(s)=0.}
   \]
   Thus such a prime may divide \(h\), but it is coprime to \(s\).

3. If \(p\) divides exactly two coordinates with equal valuations, the good-pair condition gives
   \[
   v_p(Q)=2v_p(h),\qquad v_p(r)=\tfrac12v_p(h)>0,\qquad p\nmid k.
   \]
   Thus \(r^2+k\) is a p-adic unit, and the equation forces \(v_p(s)=0\). The bad-pair case is impossible for a hypothetical cuboid.

Consequently, if \(h_{1}\) is the factor of \(h\) supported on primes dividing exactly one coordinate, then
\[
\boxed{h_1\mid s.}
\]
In fact the three cases show the exact identity \(\boxed{\gcd(h,s)=h_1}\): every one-coordinate prime occurs in \(s\) to at least its exponent in \(h\), and no two-coordinate prime occurs in \(s\).

## Proof

Use
\[
h^2(r^2+k)=s^2Q.
\]

### One-coordinate support

Suppose \(p^a\parallel x\) and \(p\nmid yz\). Then \(Q\equiv y^2z^2\not\equiv0\pmod p\), so \(v_p(Q)=0\). Put \(b=v_p(\kappa)\). Since \(v_p(h)=\min(a,b)\), the square condition on \(m/h\) gives:
- if \(b<a\), then \(v_p(r)=(a-b)/2>0\) and \(p\nmid k\), so \(r^2+k\) is a unit;
- if \(b>a\), then \(p\nmid r\) and \(p\mid k\), so \(r^2+k\) is a unit;
- if \(b=a\), both \(r,k\) are p-adic units, so \(v_p(r^2+k)\ge0\).

Taking valuations in the displayed equation gives
\[
2v_p(s)=2v_p(h)+v_p(r^2+k)\ge2v_p(h).
\]
The same proof works when the unique coordinate is \(y\) or \(z\), since the corresponding reductions of \(Q\) are \(x^2z^2\) and \(-x^2y^2\), both units.

### Two-coordinate unequal support

For example, let \(p^a\parallel x\), \(p^b\parallel y\), \(p\nmid z\), with \(a\ne b\). Then
\[
v_p(\kappa)=\min(a,b),\quad
v_p(h)=\min(a,b),\quad
v_p(r)=|a-b|/2>0,
\]
and \(p\nmid k\), so \(r^2+k\) is a unit. Also \(v_p(Q)=2\min(a,b)=2v_p(h)\), because the lower-valuation one of \(x^2z^2,y^2z^2\) is the unique lowest-order term. The equation therefore gives \(2v_p(s)=0\). For the pairs \((x,z)\) and \((y,z)\), the corresponding lowest-order term in \(Q\) is again unique, with the same valuation.

### Two-coordinate equal support

Suppose \(p^a\parallel x,y\), \(p\nmid z\), with equal exponent \(a\). The bad-pair case is excluded for a hypothetical cuboid by the source's exact pair-bad lemma. In the good case, the normalized factor \(x_0^2+y_0^2\) is a p-adic unit, hence
\[
v_p(\kappa)=v_p(h)=a,\qquad v_p(Q)=2a.
\]
Since \(v_p(m)=2a\), we have \(v_p(m_1)=a\). The already-proved square condition on \(m_1=r^2\) forces \(a\) even and \(v_p(r)=a/2>0\), while \(p\nmid k\). Hence \(r^2+k\) is a p-adic unit. The coupled equation now gives \(v_p(s)=0\). The other coordinate pairs are identical with the appropriate plus/minus normalized factor.

## Why this is not yet a global obstruction

The lemma identifies a clean separation:
- one-coordinate primes in \(h\) are forced into \(s\);
- unequal two-coordinate primes in \(h\) are forbidden from \(s\);
- no two-coordinate prime can divide \(s\), including the equal-valuation good-pair case.

Thus \(\gcd(h,s)=h_1\), and the equal-valuation two-coordinate primes do not provide any hidden common support. The remaining gap is to bound or eliminate the one-coordinate common factor \(h_1\) using the coordinate-size relations and kernel decomposition. This is a structural lemma, not a proof of nonexistence.

## Finite consistency check

A separate exact enumeration through \(x\le1500\) found 20 primitive product-only triples with \(R\) square and \(Q>0\); none passed even the necessary \(m/h\) square test. This is only a bounded observation and is not used in the proof above. It does not replace a global argument.


## Coordinate-difference corollary

Write \(h_1=D_xD_yD_z\), where \(D_x,D_y,D_z\) collect the prime powers in (h_1) whose primes divide only (x,y,z), respectively. Their prime supports are pairwise disjoint. Since (h_1\mid s), one has (h_1^2\mid s^2\), and therefore
\[
d h_1^2\mid S=x^2+y^2-z^2,\qquad d=r^2-k.
\]
For each prime power (p^e\parallel D_x), we have (p^e\mid x) and (p^{2e}\mid S). Subtracting (x^2\), which is divisible by (p^{2e}), gives (p^{2e}\mid y^2-z^2). The other two coordinate supports give the analogous conditions. Hence
\[
\boxed{D_x^2\mid y^2-z^2,\quad
D_y^2\mid x^2-z^2,\quad
D_z^2\mid x^2+y^2.}
\]
This packages the one-coordinate part of the h-divisibility into three simultaneous divisibilities among the face-form expressions. It may be useful alongside the squarefree-kernel factorization of (R), but no contradiction follows from these divisibilities alone.


## Withdrawn historical continuation

All derivations in the original draft from this point to the end are withdrawn. They depended on the false claim that a prime dividing exactly one coordinate divides none of the three factors of R. This invalidates the claims h_1=1, gcd(h,s)=1, gcd(s,m)=1, the unnormalized common quotient, the old LCM-square formula, the old primitive triple with denominator h, and the old master-tuple residual square q^2|z.

Use PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md for the corrected normalization and the results that survive. In particular, the correct variables are h_1, h_0=h/h_1, and s_0=s/h_1; the valid quotient is t=(r^2+k)/s_0^2 with Q=t h_0^2. The remaining master-tuple residual factor is open and must be reproved.
