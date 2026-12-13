# Odd-prime local analysis of the minus-factor Kummer quartics

Date: 2026-12-13

## Setup

Let a,b be coprime integers of opposite parity, and put
\[
d=a^2+b^2,\qquad e=a^2-b^2.
\]
Then d,e are odd and \(\gcd(d,e)\mid2\). Consider
\[
E:Y^2=X(X-d^2)(X-e^2)
\]
and the 2-isogeny covering quartic
\[
N^2=\delta U^4-(d^2+e^2)U^2V^2+
\frac{d^2e^2}{\delta}V^4.
\tag{1}
\]
Here \(\delta\) is a signed squarefree representative supported on the primes dividing de.

## Theorem

Let p be any odd prime dividing de. Then:

1. If \(p\nmid\delta\), equation (1) has a nonsingular \(\mathbb Q_p\)-point.
2. If \(p\mid\delta\) and \(p\equiv1\pmod4\), equation (1) has a nonsingular \(\mathbb Q_p\)-point.
3. If \(p\mid\delta\) and \(p\equiv3\pmod4\), equation (1) has no primitive \(\mathbb Z_p\)-solution.

Thus the only odd-prime obstruction at primes dividing de is the already-known exclusion of factors \(p\equiv3\pmod4\) from \(\delta\).

### Proof of (1): p divides e, p does not divide delta

Write \(r=v_p(e)\geq1\). Since p is odd and \(\gcd(d,e)\mid2\), p does not divide d. Reducing (1) modulo p gives
\[
N^2\equiv \delta U^4-d^2U^2V^2
=U^2(\delta U^2-d^2V^2)\pmod p.
\]
Choose \(U=1\). We need a solution \((N,V)=(w,t)\) to
\[
w^2+d^2t^2=\delta
\quad\text{over }\mathbb F_p
\]
with \(w\ne0\). The number of affine solutions is
\[
p-\chi_p(-1),
\]
where \(\chi_p\) is the quadratic character. This is at least p-1, hence at least 2. At most two solutions have w=0, but in fact the count of solutions with w nonzero is positive: if w=0 occurs, it contributes exactly two, and the total is at least four for p≥5; for p=3 the total is four and the same conclusion holds. (Equivalently, the standard count for the nonsingular affine conic gives at least two points with w nonzero.) At such a point the derivative with respect to N is 2w, a unit. Hensel's lemma lifts it to a nonsingular \(\mathbb Q_p\)-point of (1).

If p divides d instead, interchange d and e and use the same argument.

### Proof of (2)

Suppose p divides e, and let r=v_p(e). Since \(p\mid\delta\), squarefreeness gives v_p(delta)=1. At U=V=1, the right side R of (1) satisfies
\[
R=\delta-(d^2+e^2)+\frac{d^2e^2}{\delta}
\equiv-d^2\pmod p,
\]
because the last term has valuation 2r-1≥1. Since p≡1 mod4, -d² is a nonzero square modulo p. Hensel's lemma lifts a square root; its derivative 2N is a unit. If p divides d, the reduction is \(-e^2\), with the same conclusion.

### Proof of (3)

This is the valuation-and-residue obstruction established in
\texttt{PESCHMANN\_GENERAL\_MINUS\_FACTOR\_LOCAL\_KUMMER\_OBSTRUCTION\_2026-12-12.md}.
It applies for every valuation r≥1 of the relevant one of d,e.

## Consequence and boundary of the result

At every odd prime dividing de, local solubility is automatic unless the candidate class contains a prime congruent to 3 modulo 4, in which case it is impossible. This means that further restrictions on the Kummer image cannot be obtained by examining only the local equations at odd primes dividing de.

This theorem does not settle local solubility at 2, nor does it establish global solubility of any covering quartic. Primes not dividing 2de are good primes for the displayed model and are not addressed by this theorem.
