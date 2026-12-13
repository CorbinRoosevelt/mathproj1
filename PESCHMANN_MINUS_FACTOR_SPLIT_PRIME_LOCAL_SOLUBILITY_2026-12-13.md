# The surviving split primes are locally soluble at their own places

Date: 2026-12-13

## Statement

Keep the notation
\[
d=a^2+b^2,\qquad e=a^2-b^2,\qquad
E:Y^2=X(X-d^2)(X-e^2),
\]
and the Kummer covering quartic
\[
N^2=\delta U^4-(d^2+e^2)U^2V^2+
\frac{d^2e^2}{\delta}V^4.
\tag{1}
\]

Let \(p\) be an odd prime dividing \(de\), with \(p\nmid\gcd(d,e)\), and suppose \(p\equiv1\pmod4\). If \(p\mid\delta\), then (1) has a non-singular \(\mathbb Q_p\)-point with \(U=V=1\).

### Proof when p divides e

Write \(r=v_p(e)\geq1\). Since \(p\nmid d\), \(p\mid\delta\), and \(\delta\) is squarefree, the right side of (1) at \(U=V=1\) satisfies
\[
R:=\delta-(d^2+e^2)+\frac{d^2e^2}{\delta}
\equiv -d^2\pmod p.
\]
Indeed, the first term is divisible by \(p\), and the last has valuation \(2r-1\geq1\). Since \(-1\) is a square modulo \(p\), \(-d^2\) is a nonzero square modulo \(p\). Hensel's lemma lifts a square root of \(R\bmod p\) to \(N\in\mathbb Z_p\). The derivative \(2N\) is a unit, so this is a nonsingular point.

### Proof when p divides d

The same argument gives
\[
R\equiv-e^2\pmod p,
\]
again a nonzero square because \(p\equiv1\pmod4\). Hensel's lemma applies identically.

## Consequence

The elementary local analysis at a prime in the support of \(de\) is now sharp in the following sense:

- If \(p\equiv3\pmod4\) divides \(de\), the earlier valuation/residue argument excludes \(p\mid\delta\).
- If \(p\equiv1\pmod4\) divides \(de\), then the quartic is automatically soluble over \(\mathbb Q_p\) at that prime whenever \(p\mid\delta\).

Thus a stronger proof cannot come merely from asking for local solubility at the same prime that occurs in the Kummer class. Any further restriction on the surviving split-prime factors must come from another place (including primes dividing other factors of \(de\)), a global reciprocity condition, or a genuinely global argument.

This is a statement about local solubility at the indicated prime only; it does not assert that the covering quartic is soluble over every completion of \(\mathbb Q\).
