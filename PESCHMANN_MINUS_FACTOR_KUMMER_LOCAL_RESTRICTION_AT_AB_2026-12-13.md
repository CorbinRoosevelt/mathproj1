# New local Kummer restriction at odd primes dividing ab

Date: 2026-12-13

## Setup

Let a,b be coprime integers of opposite parity, and put
\[
d=a^2+b^2,\qquad e=a^2-b^2.
\]
Consider
\[
E:Y^2=X(X-d^2)(X-e^2)
\]
and its 2-isogeny covering quartic
\[
N^2=\delta U^4-(d^2+e^2)U^2V^2+
\frac{d^2e^2}{\delta}V^4.
\tag{1}
\]
Here \(\delta\) is a signed squarefree representative supported on the primes dividing de, and U,V are coprime integers. Since \(\gcd(ab,de)\mid2\), every odd prime dividing ab is coprime to de and hence to delta.

## Theorem

For every odd prime p dividing ab, a soluble covering quartic (1) must satisfy
\[
\boxed{\left(\frac{\delta}{p}\right)=1.}
\]

In particular, this condition is invariant under replacing delta by d delta: if p divides a then d≡b² (mod p), and if p divides b then d≡a² (mod p), so \((d/p)=1\).

### Proof when p divides a

Since p is odd and gcd(a,b)=1, p does not divide b. We have
\[
d+e=2a^2,
\]
and the quartic right-hand side admits the exact identity
\[
\delta U^4-(d^2+e^2)U^2V^2+
\frac{d^2e^2}{\delta}V^4
=
\frac{(\delta U^2+deV^2)^2}{\delta}
-(d+e)^2U^2V^2.
\tag{2}
\]
Modulo p,
\[
d\equiv b^2,\qquad e\equiv-b^2,
\qquad de\equiv-b^4,
\]
and \(p\mid d+e\). Thus (1) and (2) give
\[
N^2\equiv
\frac{(\delta U^2-b^4V^2)^2}{\delta}
\pmod p.
\tag{3}
\]
Because gcd(U,V)=1, U and V are not both zero modulo p. If
\(\delta U^2-b^4V^2\equiv0\pmod p\), then neither U nor V can be zero modulo p, and
\[
\delta\equiv b^4(V/U)^2\pmod p,
\]
which says delta is a square modulo p. Therefore, if delta were a nonsquare, the numerator in (3) would be nonzero for every primitive pair U,V. The right-hand side would then be a nonsquare, contradicting that it equals N². Hence \((\delta/p)=1\).

### Proof when p divides b

Use instead the exact identity
\[
\delta U^4-(d^2+e^2)U^2V^2+
\frac{d^2e^2}{\delta}V^4
=
\frac{(\delta U^2-deV^2)^2}{\delta}
-(d-e)^2U^2V^2.
\tag{4}
\]
Now \(d-e=2b^2\), and modulo p,
\[
d\equiv e\equiv a^2,\qquad de\equiv a^4.
\]
Consequently
\[
N^2\equiv
\frac{(\delta U^2-a^4V^2)^2}{\delta}
\pmod p.
\]
The same primitive-pair argument proves \((\delta/p)=1\).

This completes the proof.

## Compatibility with the order-four normalization

The rational order-four point has Kummer class d. Since \((d/p)=1\) for every odd p dividing ab, the condition \((\delta/p)=1\) is unchanged when the representative is multiplied by d.

Combining this with the earlier normalization, let u be a positive squarefree divisor of the product e_1 of primes q dividing e with q≡1 (mod 4), representing the Kummer class modulo the known class d. Then every such u must satisfy
\[
\boxed{\left(\frac{u}{p}\right)=1
\quad\text{for every odd prime }p\mid ab.}
\tag{5}
\]
By quadratic reciprocity, since every prime q dividing u is 1 modulo 4,
\[
\left(\frac{u}{p}\right)
=\prod_{q\mid u}\left(\frac{q}{p}\right)
=\prod_{q\mid u}\left(\frac{p}{q}\right).
\]
Thus the surviving prime factors q of the Kummer class must have an even total quadratic-character contribution from each prime p dividing ab.

## Checks on the previously treated parameters

- (a,b)=(2,3): the nontrivial class is 13; \((13/3)=1\).
- (a,b)=(2,5): the nontrivial class is 29; \((29/5)=1\).
- (a,b)=(2,7): the nontrivial class is 53; \((53/7)=1\).

These are consistency checks, not evidence of a general rank theorem.

## What this gives us next

The first descent image is now constrained by two independent types of local information:

1. Its prime factors must be 1 modulo 4 and lie in the support of d e; after quotienting by d, only the 1-modulo-4 primes of e remain.
2. Every surviving class must be a quadratic residue modulo every odd prime dividing ab.

The second condition is the new interaction between the parameter primes and the Kummer primes. It can be tested against the factorization e=(a-b)(a+b), and may yield a useful reciprocity sieve. It does not yet prove that the only surviving class is the trivial class modulo d.
