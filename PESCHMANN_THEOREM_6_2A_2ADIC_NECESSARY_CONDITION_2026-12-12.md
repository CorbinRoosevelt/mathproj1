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

Put \(k=v_2(q)\). We split into three cases.

If \(k=0\), then \(q^2\), \(q^2-4\), and \(q^2-4c^2\) are all 2-adic units, since \(c\) is odd. In (1), the left side has valuation \(4v_2(t)\), while the right side has valuation 2. This is impossible.

If \(k<0\), then the \(q^2\) terms dominate the constants 4 and \(4c^2\), so
\[
v_2(q^2-4)=v_2(q^2-4c^2)=2k.
\]
Taking valuations in (1) gives
\[
4v_2(t)+4k=2+2k,
\]
so \(4v_2(t)=2-2k\). Since \(v_2(t)\) is an integer, \(k\) must be odd.

If \(k>0\), write \(q=2r\), where \(r\in\mathbb Z_2\). Equation (1) becomes
\[
t^4r^2(r^2-1)=r^2-c^2.\tag{2}
\]
If \(r\) is odd, then \(k=1\), which is odd. If \(r\) is even, both \(r^2-1\) and \(r^2-c^2\) are 2-adic units. Taking valuations in (2) yields
\[
4v_2(t)+2v_2(r)=0.
\]
Thus \(v_2(r)=-2v_2(t)\) is even, and \(k=1+v_2(r)\) is odd.

In all possible cases, \(v_2(q)\) is odd. Since \(x+2=q^2\), its valuation is twice an odd integer, proving the claim. \(\square\`

## Interpretation

This is a uniform local restriction on every hypothetical square value of \(f\) in the \(\delta_3=1\) stratum. In particular, candidates with \(v_2(x+2)\not\equiv2\pmod4\) are excluded immediately.

It does **not** eliminate the stratum: the explicit point used in the companion audit has \(v_2(x(Q)+2)=2\), so it passes this necessary condition. The result is a genuine local filter, not a global proof.

## Relation to the squareclass claim

The argument uses only \(\delta_3=1\), the special parity of the Euclid parameter, and the supposition that \(f(P)\) is square. It does not assume the disputed identity \(f(P)\equiv2\pmod{\mathbb Q^{*2}}\).
