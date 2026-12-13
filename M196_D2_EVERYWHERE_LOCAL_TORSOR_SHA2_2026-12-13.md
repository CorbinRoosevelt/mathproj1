# M-196 — an everywhere locally soluble genus-one torsor with no rational point

**Date:** 2026-12-13

## Theorem

Let C be the smooth projective model of

\[
N^2=2(U^2-960V^2)(U^2+98V^2).
\]

Then C has a point over R and over Q_p for every prime p, but C(Q) is
empty. Its Jacobian is

\[
J:\quad Y^2=X^3+3448X^2+4477456X.
\]

The genus-one torsor class [C] is therefore a nonzero element of
\(\Sha(J/\mathbb Q)[2]\), of exact order 2.

## Proof of local solubility

Write

\[
F(U,V)=2(U^2-960V^2)(U^2+98V^2).
\]

The quartic is separable. Its binary-quartic discriminant is

\[
\Delta=16\cdot2\cdot(-188160)\cdot(4477456)^2
=-2^{21}\cdot3\cdot5\cdot7^2\cdot23^8.
\]

Thus the projective double cover has good reduction at every odd prime
p outside {3,5,7,23}. For every p>=11 with p not 23, the Hasse bound
for a smooth genus-one curve gives

\[
\#C(\mathbb F_p)\ge p+1-2\sqrt p>0.
\]

A smooth point over F_p lifts by Hensel's lemma, so C(Q_p) is nonempty
at all these good primes.

The remaining places have explicit points:

| Place | (U,V) | Right side F(U,V) | Square argument |
|---|---:|---:|---|
| R | (32,1) | 2^8 * 561 | positive |
| Q_2 | (32,1) | 2^8 * 561 | 561 is 1 mod 8, hence a Q_2 square |
| Q_3 | (1,1) | 9 * (-21098) | -21098 is 1 mod 3, hence a Q_3 unit square |
| Q_5 | (1,2) | 2 * (-3839) * 393 | unit is 1 mod 5, hence a Q_5 square |
| Q_7 | (1,0) | 2 | 3^2 is 2 mod 7 |
| Q_23 | (1,0) | 2 | 5^2 is 2 mod 23 |

For Q_2, every odd unit congruent to 1 modulo 8 is a square.
For Q_3 and Q_5, a unit whose residue is a nonzero square modulo the
prime is a square in the corresponding p-adic field by Hensel's lemma.
At Q_7 and Q_23 the displayed roots of 2 lift because the derivatives
are nonzero modulo the prime. This proves local solubility everywhere.

## No rational point

M-195 proves that the reduced quartic

\[
s^2=72a^4+289a^2b^2+200b^4
\]

has no integer solutions when gcd(a,b)=1 and 3 does not divide b.
The parent Peschmann reduction proves that every rational point on C
would yield such a pair (a,b). It also separately excludes V=0.
Therefore C(Q) is empty.

## Jacobian and Sha class

For a smooth quartic model
\(y^2=AX^4+BX^2Z^2+CZ^4\), the Jacobian has Weierstrass model

\[
Y^2=X^3-2B X^2+(B^2-4AC)X.
\]

Here A=2, B=-1724, C=-188160, giving

\[
J:\quad Y^2=X^3+3448X^2+4477456X.
\]

The two points at infinity are conjugate over Q(sqrt(2)); their sum
is a rational divisor of degree 2 on C. Hence the period of the
torsor class [C] divides 2. Since C(Q) is empty, [C] is nonzero,
so its order is exactly 2.

Because C has points over every completion of Q, its torsor class lies
in the Tate-Shafarevich group of its Jacobian. Thus

\[
0\ne[C]\in\Sha(J/\mathbb Q)[2].
\]

This identifies a concrete order-two Sha class for the displayed
Jacobian. It does not by itself determine the full Sha group or the
perfect-cuboid problem.

## Reproducibility

- `scripts/m196_d2_genus_one_local_solubility_audit.py` checks the
  discriminant factorization, the Jacobian coefficients, and the
  explicit local evaluations and residues.
- `.github/workflows/m196-d2-local-solubility-audit.yml` runs the audit.
- The global no-point input is [M-195](M195_D2_COPRIME_FACTOR_SPLIT_QUARTIC_OBSTRUCTION_2026-12-13.md).
## Relation to the rank-zero elliptic factor

Let

\[
E_0:\quad y^2=x^3-1724x^2-376320x.
\]

The standard 2-isogeny formula sends E_0 to the Jacobian J above.
Moreover E_0 is Q-isomorphic to the already studied curve
\(E_A'':Y^2=X(X-49)(X-529)\): the change of variables is

\[
x=4(X-49),\qquad y=8Y.
\]

Indeed, after writing x=4x_0 and y=8y_0, the equation becomes
\(y_0^2=x_0(x_0-480)(x_0+49)\); setting \(x_0=X-49\) gives
\(Y^2=X(X-49)(X-529)\). Thus J is 2-isogenous to E_A'' and belongs
to the same Q-isogeny class.

Since M-191 proves rank E_A''(Q)=0, the isogenous Jacobian J also has
rank zero. M-196 therefore exhibits a nontrivial order-two Sha class
on a rank-zero elliptic curve in the same isogeny class as the remaining
Peschmann elliptic factor. This is compatible with, and gives arithmetic
context for, the auxiliary 2-descent data; it does not change the
Mordell-Weil rank.

No claim is made here that this class is identified with a particular element in PARI/GP's auxiliary `ellrank` output. The proof establishes the existence and exact order of the Sha class directly from the torsor and its local points.


## PARI 2-descent consequence

The reproducible PARI audit on this Jacobian returns `ellrank(J)=[0,2,0,[]]` at efforts 0 and 10. The third entry is the exact F_2-rank of Sha(J)[2]/2Sha(J)[4]; since it is zero, the nonzero order-two class [C] from M-196 is twice an element of Sha(J)[4]. Hence Sha(J) contains an element of order 4. The deduction and its scope are recorded separately as [M-197](M197_D2_ORDER_FOUR_SHA_FROM_PARIS_DESCENT_2026-12-13.md). The rank interval [0,2] from this particular PARI call is not used to prove rank zero; rank zero follows by isogeny from M-191.
