# An everywhere-locally-soluble candidate in the (a,b)=(2,19) descent

Date: 2026-12-13

## The covering

Take
\[
(a,b)=(2,19),\quad d=365,\quad e=-357.
\]
The normalized split-prime set is \(e_1=17\). The only odd prime dividing ab is 19, and
\[
\left(\frac{17}{19}\right)=1.
\]
Thus the Legendre-symbol sieve leaves the nontrivial normalized class \(\delta=17\).

Its 2-isogeny covering quartic is
\[
C_{17}:\quad
N^2=17U^4-260674U^2V^2+998787825V^4.
\tag{1}
\]

## Local solubility at every place

This quartic has a point over every completion of Q.

### The real place and p=2

At \(V=0,U=1\), equation (1) becomes \(N^2=17\). This has a real solution. It also has a solution over Q_2 because an odd 2-adic unit is a square precisely when it is congruent to 1 modulo 8, and \(17\equiv1\pmod8\).

### The primes dividing de

The odd primes dividing de are 3,5,7,17,73.

- At p=3 and p=7, p divides e but not delta. Reducing the quartic modulo p with U=1 gives
  \[
  N^2\equiv17-d^2V^2\pmod p.
  \]
  Nonsingular solutions (N,V)=(1,1) modulo 3 and (1,3) modulo 7 are immediate. The derivative 2N is a unit, so Hensel lifts them.
- At p=5 and p=73, p divides d but not delta. Reducing with U=1 gives
  \[
  N^2\equiv17-e^2V^2\pmod p.
  \]
  Nonsingular solutions (N,V)=(1,2) modulo 5 and (1,36) modulo 73 lift by Hensel.
- At p=17, which divides both e and delta, take U=V=1. The right-hand side is congruent to \(-d^2\pmod{17}\). Since d≡8 (mod 17), this is 4, with square root 2; Hensel applies.

### The prime p=19 dividing ab

Here \((17/19)=1\). At U=1,V=0, the right-hand side is 17, a nonzero square modulo 19 (for example, \(6^2\equiv17\pmod{19}\)). Hensel gives a Q_19 point.

### All remaining primes

For p not dividing 2abde, the smooth projective genus-one model of (1) has good reduction. For every such prime p≥5, the Hasse bound gives at least
\[
p+1-2\sqrt p>0
\]
points over \(\mathbb F_p\). Smoothness makes any such point lift by Hensel's lemma. The only prime below 5 is 3, already handled above.

Therefore (1) is soluble over R and over Q_p for every prime p. It defines an element of the 2-isogeny Selmer group.

## Global status: deliberately unresolved

A search over primitive integer pairs with \(|U|\leq3000\), \(1\leq V\leq3000\) found no rational point, but this finite search proves nothing about global insolubility. The quartic may have a rational point with much larger coordinates.

If it has no rational point, this Selmer element represents a nontrivial class in the relevant Tate-Shafarevich group. If it does have a rational point, it contributes to the Mordell-Weil Kummer image and forces positive rank beyond the known order-four class. Distinguishing these alternatives requires a global argument, such as a second descent or a Cassels-Tate pairing calculation.

The important point is that the local Legendre and 2-adic filters are not the end of the story: this parameter pair produces a concrete, everywhere-locally-soluble nontrivial covering whose global status is a genuine arithmetic question.

## Global status: resolved

The covering has no rational point. The proof is an elementary gcd-and-residue obstruction at 73; it is recorded in full in
`PESCHMANN_S219_DIRECT_MAGMA_FOUR_DESCENT_EXPERIMENT_2026-12-13.md`.

In brief, factor the right side as
[
A B=(U^2-7497V^2)(17U^2-133225V^2).
]
For coprime integers (U,V), the identity (B-17A=-5776V^2), together with (gcd(A,V)=1), forces (gcd(A,B)mid5776=2^4 19^2). If (AB) were a square, both (A) and (B) would therefore have the same squareclass supported only at 2 and 19. Every such signed squareclass is a square modulo 73. But modulo 73,
[
Bequiv17U^2,qquad Aequiv U^2+22V^2,
]
and both 17 and 22 are quadratic nonresidues. If (U
e0), (B) is a nonresidue; if (U=0), primitivity makes (V
e0), and (A) is a nonresidue. Contradiction.

Thus the locally soluble class 17 is not in the rational Kummer image.
