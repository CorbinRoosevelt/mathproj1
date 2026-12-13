# Dual 2-isogeny: local Kummer analysis

Date: 2026-12-12

## Setup

Let \(a,b\) be coprime integers of opposite parity, and consider
\[
E':\quad Y^2=X(X+4a^4)(X+4b^4).
\]
The standard 2-isogeny covering quartic for a signed squarefree class \(\delta\) supported on \(2ab\) is
\[
N^2=\delta U^4+4(a^4+b^4)U^2V^2+
\frac{16a^4b^4}{\delta}V^4, \tag{1}
\]
with coprime integers \(U,V\). The calculations below concern local solubility of (1), not the global Kummer image.

## Odd primes dividing one parameter

Let \(p\) be odd, \(p\mid a\), \(p\nmid b\), and put \(r=v_p(a)\ge1\). Suppose \(p\mid\delta\), so \(v_p(\delta)=1\). Write \(k=v_p(U)\) when \(p\mid U\).

**Local criterion.** Equation (1) has a primitive \(\mathbb Q_p\)-solution with \(U,V\in\mathbb Z_p\) and at least one a unit if and only if
\[
v_p(V)=0,\qquad v_p(U)<2r.
\]
Here \(v_p(U)=0\) is allowed.

**Proof.** The valuations of the three terms on the right of (1), when \(V\) is a unit and \(k=v_p(U)\), are
\[
1+4k,\qquad 2k,\qquad 4r-1.
\]
If \(k\ge2r\), the third is uniquely minimal and odd, so the sum cannot be a square. If \(0\le k<2r\), the middle term is uniquely minimal. After dividing by \(p^{2k}\), the right side is congruent modulo \(p\) to
\[
4b^4(U/p^k)^2V^2,
\]
a nonzero square. Hensel's lemma therefore supplies a square root in \(\mathbb Q_p\).

If instead \(p\mid V\), primitivity makes \(U\) a unit. The three valuations are respectively \(1\), at least \(2\), and at least \(4r+3\); the unique minimum is odd, impossible for a square. This proves the criterion.

The same statement with \(a,U\) and \(b,V\) interchanged holds when \(p\mid b\), \(p\nmid a\), and \(p\mid\delta\).

**Consequence.** Unlike the minus-factor Kummer quartic, no congruence condition \(p\equiv1\pmod4\) follows here. Indeed, when \(U,V\) are units the reduced right side is \(4b^4U^2V^2\), a square for every odd prime, and Hensel lifts it. The surviving restriction is a valuation bound on the coordinate opposite the parameter divisible by \(p\), not exclusion of the prime from \(\delta\).

## The dyadic parity split

Because \(a,b\) have opposite parity, write \(2^r\Vert a\) after interchanging their names if necessary, with \(r\ge1\) and \(b\) odd. Then
\[
a^4+b^4\equiv1\pmod{16},\qquad
v_2(16a^4b^4)=4+4r.
\]

If \(\delta\) is even, squarefreeness gives \(v_2(\delta)=1\). The valuations of the three terms in (1), for \(u=v_2(U)\), \(v=v_2(V)\), are
\[
1+4u,\qquad 2+2u+2v,\qquad 3+4r+4v.
\]
If \(U\) is odd, then either \(V\) is even or odd; in both cases the first term has uniquely lowest valuation 1. Thus no solution is possible. Primitivity then forces
\[
\boxed{\delta\text{ even}\ \Longrightarrow\ U\text{ even},\ V\text{ odd}.}
\]
This is a necessary parity condition; no sufficiency is asserted.

If \(\delta\) is odd, reduction modulo 8 gives three cases:
- If \(U\) is odd and \(V\) even, then \(N^2\equiv\delta\pmod8\), so \(\delta\equiv1\pmod8\).
- If both \(U,V\) are odd, then \(N^2\equiv\delta+4\pmod8\), so \(\delta\equiv5\pmod8\).
- If \(U\) is even and \(V\) odd, every term on the right is divisible by 16; this gives no further congruence on \(\delta\) at this level.

These are necessary conditions only. In particular, the two residue classes \(1\) and \(5\pmod8\) occur in different coordinate-parity strata; they must not be conflated into a global congruence for \(\delta\).

## Status and next step

This is a local analysis of the dual isogeny. It does not determine the global Kummer image or the rank of \(E'\). The useful next question is whether the valuation bounds at primes dividing \(a\) and \(b\), combined with the dyadic coordinate-parity split and the explicit rational order-four point
\[
(4a^2b^2,\,8a^2b^2(a^2+b^2)),
\]
force a global restriction on the admissible signed squarefree classes. No such global conclusion is claimed here.
