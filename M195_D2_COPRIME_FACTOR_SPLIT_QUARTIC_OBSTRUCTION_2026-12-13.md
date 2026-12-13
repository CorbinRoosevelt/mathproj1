# M-195 — coprime factor split closes the reduced d=2 quartic

**Date:** 2026-12-13

## Theorem

There are no integers a,b,s with (a,b) not equal to (0,0) satisfying
\[
s^2=72a^4+289a^2b^2+200b^4.
\]
The only solution with (a,b)=(0,0) is s=0.

This strengthens the covering application: no extra condition on 3 or 5
is needed for the quartic obstruction.

## Proof

By homogeneity, let d=gcd(|a|,|b|)>0 and write a=da_0, b=db_0.
Then d^4 divides s^2, so d^2 divides s (compare prime valuations).
Writing s=d^2s_0 and dividing by d^4 reduces to the case
\(\gcd(a_0,b_0)=1\). We may therefore assume gcd(a,b)=1.

Factor the quartic:

\[
s^2=(9a^2+8b^2)(8a^2+25b^2)=PQ,
\]

where P=9a^2+8b^2 and Q=8a^2+25b^2. The two linear combinations

\[
9Q-8P=161b^2,\qquad 25P-8Q=161a^2
\]

show that gcd(P,Q) divides 161. Indeed, a common divisor divides
161a^2 and 161b^2, and gcd(a^2,b^2)=1.

We next show that neither 7 nor 23 divides either P or Q.

- Modulo 7, the nonzero squares are 1,2,4. If 7 divided P, then
  a would be nonzero modulo 7 and (b/a)^2 = -2 = 5, impossible.
  If 7 divided Q, then b would be nonzero and (a/b)^2 = -4 = 3,
  also impossible.
- Modulo 23, the nonzero squares are
  1,2,3,4,6,8,9,12,13,16,18. If 23 divided P, then
  (b/a)^2 = -9/8 = 19, impossible. If 23 divided Q, then
  (a/b)^2 = -2/8 = 17, also impossible.

The divisions by a or b in these residue arguments are legitimate:
if the relevant denominator were zero modulo p, the corresponding
factor could not vanish unless both a and b were zero modulo p,
contrary to gcd(a,b)=1.

Thus neither prime divisor of 161 divides P or Q. Since
gcd(P,Q) divides 161, we conclude

\[
\gcd(P,Q)=1.
\]

Now PQ=s^2 is a square and P,Q are coprime positive integers, so each
factor is itself a square. In particular P must be a square.
If 3 does not divide b, then
\[
P=9a^2+8b^2\equiv 2b^2\equiv2\pmod3.
\]
If 3 divides b, coprimality gives 3 not dividing a, and instead
\[
Q=8a^2+25b^2\equiv2a^2\equiv2\pmod3.
\]
In either case one of the two coprime factors is 2 modulo 3, hence is
not a square. This contradiction proves the stronger theorem, with no
condition on divisibility by 3. \(\square\)

## Consequence for the d=2 covering

The parent reduction proves that any rational point on

\[
N^2=2(U^2-960V^2)(U^2+98V^2)
\]

would yield positive odd coprime integers a,b and an integer s with
3 not dividing ab and

\[
s^2=72a^4+289a^2b^2+200b^4.
\]

M-195 rules out that necessary quartic. Therefore the displayed d=2
covering has no rational point.

This closes this particular covering obstruction. It does not by itself
prove the perfect-cuboid conjecture, classify all rational points on the
genus-five curve, or determine the full Mordell-Weil rank: those conclusions
require checking the remaining descent classes and the dependency chain
outside this d=2 covering.

## Reproducibility

- `scripts/m195_d2_factor_coprimality_audit.py` checks the polynomial
  factorization and exhaustively verifies the nonvanishing of P and Q
  on every nonzero projective pair modulo 7 and 23.
- `.github/workflows/m195-d2-factor-coprimality-audit.yml` runs the audit.

The proof is elementary and independent of the audit; CI is a regression
check for the finite-field calculations and polynomial identity.

## Further consequence: Hasse-principle failure

The same d=2 covering is everywhere locally soluble but has no rational point. Its genus-one torsor class is a nonzero element of order two in the Sha group of its Jacobian. See [M-196](M196_D2_EVERYWHERE_LOCAL_TORSOR_SHA2_2026-12-13.md) for the local witnesses, discriminant, and Jacobian model.
