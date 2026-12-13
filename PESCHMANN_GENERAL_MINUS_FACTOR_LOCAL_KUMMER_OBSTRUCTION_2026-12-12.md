# A uniform local restriction on the minus-factor 2-isogeny descent

Date: 2026-12-12

## Setup

Let (a,b) be coprime integers of opposite parity, and put
[
d=a^2+b^2,qquad e=a^2-b^2.
]
The minus-factor elliptic curve in integral form is
[
E:quad Y^2=X(X-d^2)(X-e^2).
]
The standard 2-isogeny descent attached to the rational 2-torsion point ((0,0)) represents a Kummer class by a squarefree integer (delta) supported on the primes dividing (d e). Its covering quartic is
[
N^2=delta U^4-(d^2+e^2)U^2V^2
          +rac{d^2e^2}{delta}V^4,
	ag{1}
]
where (U,V) may be taken coprime integers. The sign convention is the one for the curve with roots (0,d^2,e^2).

## Lemma

Suppose (p) is an odd prime, (pmid e), and (p
mid d). If (pmiddelta), then (1) has no primitive integer solution whenever (pequiv3pmod4).

In fact, the conclusion holds for every exponent (r=v_p(e)\geq1); no assumption that (r=1) is needed.

### Proof

Since (delta) is squarefree, (v_p(delta)=1). Write (r=v_p(e)\geq1). Since (gcd(U,V)=1), at most one of (U,V) is divisible by (p).

* If (p
mid UV), reduction of (1) modulo (p) gives
  [
  N^2\equiv-d^2U^2V^2\pmod p.
  ]
  This is a nonsquare because (-1) is a nonsquare modulo (pequiv3pmod4), while (dUV) is a unit.

* If (pmid V), then (p
mid U). The three terms on the right of (1) have respective valuations
  [
  1,quad \geq2,quad \geq 2r+3.
  ]
  Thus the right side has valuation exactly one, impossible for a square.

* If (pmid U), write (k=v_p(U)\\geq1), so (p\\nmid V). The three valuations are
  [
  1+4k,quad 2k,quad 2r-1.
  ]
  If (k\\geq r), the last term has the unique smallest valuation (2r-1), which is odd, impossible for a square. If (k<r), the middle term has the unique smallest valuation (2k). Dividing (1) by (p^{2k}) and reducing modulo (p) gives
  [
  (N/p^k)^2\\equiv-d^2(U/p^k)^2V^2\\pmod p.
  ]
  This is a nonsquare because (p\\equiv3\\pmod4). Thus this case is impossible too.

This proves the lemma. The same proof, interchanging (d) and (e), applies when (pmid d) and (p
mid e). (square)

## Corollary for the Euclid-parameter family

For coprime opposite-parity (a,b), one has
[
gcd(d,e)mid2.
]
Also, an odd prime (p\equiv3\pmod4) cannot divide (d=a^2+b^2): if it did, (-1) would be a square modulo (p), since (b) is nonzero modulo (p). Consequently every odd prime (p\equiv3\pmod4) in the squarefree support of (de) lies in (e), and the lemma excludes it from every soluble Kummer class.

Thus:

[
\boxed{\text{Every odd prime divisor of a soluble Kummer representative }\delta
\text{ is }1\pmod4.}
]

The possible factor (2) is not addressed by this odd-prime argument.

## What this does and does not prove

This is a uniform restriction on the first 2-isogeny Kummer image. It removes all squarefree classes containing a prime congruent to (3\pmod4), regardless of the valuation of that prime in (e). It does **not** show that the image is just \(\{1,d\}\): primes congruent to (1\pmod4), and the 2-adic class, remain to be controlled. In particular, it is not a general rank-zero theorem.

The complementary isogeny has curve
[
E':quad Y^2=X(X+4a^4)(X+4b^4),
]
and its Kummer support is among primes dividing (2ab). Since (gcd(ab,de)) is a power of (2), its odd-prime local analysis is genuinely separate; the lemma above should not be misapplied to (E').
