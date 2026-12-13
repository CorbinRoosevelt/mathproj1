# A universal 2-adic necessary condition for a square value of f on the δ₃=1 stratum

**Date:** 2026-12-12  
**Status:** proved local necessary condition; not a proof of the global nonsquare assertion.

## Setup

Use the family
\[
E_A:y^2=(x+A)(x-2)(x+2),\qquad A=2-4c^2,
\]
where the Euclid parameter is \(s=a/b\), with coprime positive integers \(a,b\) of opposite parity, and
\[
c=\frac{a^4-6a^2b^2+b^4}{(a^2+b^2)^2}.
\]
The numerator and denominator in this expression are odd when \(a,b\) have opposite parity. Hence
\[
v_2(c)=0.
\]

Under the paper's literal descent definition, \(\delta_3=1\) means that
\[
x+2=q^2
\]
for some rational \(q\). Suppose additionally that \(f(P)\) is a rational square, say \(f(P)=t^2\), where
\[
f(P)=\frac{2y}{(x-2)(x+2)}.
\]
Since \(y^2=(x+A)(x-2)(x+2)\), squaring this identity gives
\[
t^4=\frac{4(x+A)}{x^2-4}.
\]
Substitute \(x=q^2-2\) and \(A=2-4c^2\). Then
\[
\boxed{t^4q^2(q^2-4)=4(q^2-4c^2).}\tag{1}
\]

## Proposition

If \(\delta_3=1\) and \(f(P)\in\mathbb Q^{*2}\), then
\[
\boxed{v_2(q)\equiv1\pmod2,\qquad
v_2(x+2)\equiv2\pmod4.}
\]

### Proof

If \(q\) were odd in \(\mathbb Q_2\), then \(q^2\), \(q^2-4\), and \(q^2-4c^2\) would all be 2-adic units, because \(c\) is odd in \(\mathbb Z_2\). In (1), the left side would have valuation \(4v_2(t)\), while the right side would have valuation exactly 2. This is impossible. Therefore \(v_2(q)\ge1\), so write \(q=2r\) with \(r\in\mathbb Z_2\).

Equation (1) simplifies to
\[
t^4r^2(r^2-1)=r^2-c^2.\tag{2}
\]
If \(r\) is odd, then \(v_2(r)=0\), and hence \(v_2(q)=1\).

If \(r\) is even, then both \(r^2-1\) and \(r^2-c^2\) are 2-adic units. Taking valuations in (2) yields
\[
4v_2(t)+2v_2(r)=0.
\]
Thus \(v_2(r)=-2v_2(t)\) is even. In either case, \(v_2(r)\) is even, and
\[
v_2(q)=1+v_2(r)
\]
is odd. Since \(x+2=q^2\), its valuation is twice an odd integer, proving the claim. \(\square\)

## Interpretation

This is a uniform local restriction on every hypothetical square value of \(f\) in the \(\delta_3=1\) stratum. In particular, candidates with \(v_2(x+2)\not\equiv2\pmod4\) are excluded immediately.

It does **not** eliminate the stratum: the explicit point used in the companion audit has \(v_2(x(Q)+2)=2\), so it passes this necessary condition. The result is a genuine local filter, not a global proof.

## Relation to the squareclass claim

The argument uses only \(\delta_3=1\), the special parity of the Euclid parameter, and the supposition that \(f(P)\) is square. It does not assume the disputed identity \(f(P)\equiv2\pmod{\mathbb Q^{*2}}\).
