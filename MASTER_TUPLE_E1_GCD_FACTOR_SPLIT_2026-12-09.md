# Master-tuple E1 gcd factor split

**Date:** 2026-12-09  
**Status:** proved elementary identity in the standard master-tuple domain; exact finite regression is corroborative only. This is a structural refinement, not an E1 obstruction.

## Setup

Let
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
where
\[
a>b>0,\quad m>n>0,\quad \gcd(a,b)=\gcd(m,n)=1,\quad
a-b\equiv m-n\equiv1\pmod2.
\]
Thus \((U_i,V_i,W_i)\) are primitive Pythagorean triples, with \(U_i,W_i\) odd and \(V_i\) even.

Peschmann's E1 normalization uses
\[
g_0=\gcd(W_1U_2,U_1V_2),\quad
\xi=\frac{W_1U_2}{g_0},\quad
\eta=\frac{U_1V_2}{g_0}.
\]

## The factorization

Set
\[
\delta=\gcd(U_1,U_2),\qquad c=\gcd(W_1,V_2).
\]
Then
\[
\boxed{g_0=\delta c,\qquad \gcd(\delta,c)=1.}
\]
Consequently
\[
\boxed{\xi=\frac{W_1}{c}\frac{U_2}{\delta},\qquad
\eta=\frac{U_1}{\delta}\frac{V_2}{c}.}
\]

### Proof

First,
\[
\gcd(W_1,U_1)=\gcd(a^2+b^2,a^2-b^2)=1.
\]
Indeed the gcd divides \(2a^2\) and \(2b^2\), hence divides \(2\), while both entries are odd. Also
\[
\gcd(U_2,V_2)=\gcd(m^2-n^2,2mn)=1,
\]
since \(U_2\) is odd and \(\gcd(m^2-n^2,mn)=1\).

Now let \(p\) divide both \(W_1U_2\) and \(U_1V_2\). It must divide one factor from each product. The pairings \(W_1,U_1\) and \(U_2,V_2\) are impossible by the two gcd identities. Therefore the only possibilities are
\[
p\mid W_1,\ V_2
\quad\text{or}\quad
p\mid U_2,\ U_1.
\]
These two supports are disjoint, again because \(\gcd(W_1,U_1)=1\) (and also \(\gcd(U_2,V_2)=1\)). The valuations in the gcd are exactly the corresponding minima, so
\[
\gcd(W_1U_2,U_1V_2)
=\gcd(W_1,V_2)\gcd(U_2,U_1)=c\delta.
\]
The same support separation gives \(\gcd(c,\delta)=1\). Dividing the two products by \(g_0=\delta c\) gives the displayed formulas.

## Arithmetic of the extra factor \(c\)

Because \(W_1\) is odd,
\[
c=\gcd(a^2+b^2,2mn)=\gcd(a^2+b^2,mn).
\]
Since \(\gcd(m,n)=1\),
\[
c=\gcd(a^2+b^2,m)\,\gcd(a^2+b^2,n),
\]
and these two factors are coprime.

Every prime \(p\mid c\) satisfies
\[
p\mid a^2+b^2,\quad p\mid mn,\quad p\nmid ab,
\]
so \(-1\) is a quadratic residue modulo \(p\). Thus
\[
\boxed{p\mid c\implies p\equiv1\pmod4.}
\]
In particular \(c\) is odd and is supported entirely on split primes of \(\mathbb Z[i]\).

There is also a physical interpretation. If
\[
X=U_1U_2/\delta,\quad Y=V_1U_2/\delta,\quad
Z=U_1V_2/\delta,\quad d_{XY}=W_1U_2/\delta,
\]
then
\[
c=\gcd(d_{XY},Z),\qquad
(\xi,\eta)=\left(\frac{d_{XY}}c,\frac Zc\right).
\]
So the E1 pair is precisely the primitive pair of legs in the right triangle
\((d_{XY},Z,D)\), where \(D\) is the space diagonal if the final square condition holds.

## Why this is useful

The gcd removed in E1 is not an opaque common factor. It splits into:

1. \(\delta=\gcd(U_1,U_2)\), the normalization gcd already present in the primitive edge parametrization;
2. \(c=\gcd(W_1,V_2)=\gcd(a^2+b^2,mn)\), a coprime cross-factor supported only on primes \(1\bmod4\).

Thus the E1 primitive pair is the crossed product
\[
\left((W_1/c)(U_2/\delta),\ (U_1/\delta)(V_2/c)\right).
\]
This makes the prime support of the E1 normalization explicit and separates the common factors arising from the two Euclid pairs from the cross-common factors. It should be compared with the four signed gcd factors \(d_{++},d_{--},d_{+-},d_{-+}\) and with the product-only \(h,r,s,t\) support split.

It is **not** yet a contradiction: \(c\) may be nontrivial, and knowing its primes are \(1\bmod4\) does not prevent \(\xi^2+\eta^2\) from being square. The next question is whether the master square condition \(M=\square\), together with the four signed gcd factors, forces a forbidden valuation or Euclid-parameter allocation in this crossed pair.

## Verification

\`verify_e1_gcd_factor_split.py\` checks the identities on 1,442,000 admissible parameter quadruples and factors \(c\) in each case. The proof above is universal; the regression is only an error check.
