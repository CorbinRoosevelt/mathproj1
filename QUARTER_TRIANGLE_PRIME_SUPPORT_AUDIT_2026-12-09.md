# Prime-support consequence of a quarter derived triangle

**Date:** 2026-12-09  
**Scope:** a conditional arithmetic filter for the open quarter-triangle obstruction. This is not a proof that a quarter derived triangle cannot occur.

## Setup

Let \((a,b,c)\) be a primitive positive perfect cuboid, so
\[
\gcd(a,b,c)=1,
\]
and let
\[
d^2=a^2+b^2,\quad e^2=a^2+c^2,\quad
f^2=b^2+c^2,\quad g^2=a^2+b^2+c^2.
\]
Take \(a\) to be the odd edge. The derived Pythagorean triangle
\[
(ag,bc,de),\qquad (ag)^2+(bc)^2=(de)^2,
\]
has scale
\[
k=\gcd(ag,bc).
\]

The external formalization yachi/lean-playground, file
LeanPlayground/PerfectCuboid/QuarterTriangle.lean, proves that the quarter condition on this triangle is equivalent to
\[
\frac{ag}{k}=(\sigma\delta)^2,\quad
\frac{de+bc}{k}=\sigma^4,\quad
\frac{de-bc}{k}=\delta^4,\quad
\sigma^2+\delta^2=2\tau^2.
\]
Only the first equality is needed below. The quarter-triangle obstruction itself (that no such derived triangle occurs in a positive cuboid) remains open in that project.

## Valuation lemma

Assume \(T_1=(ag,bc,de)\) is a quarter triangle. For every prime \(p\mid a\), exactly one of the following cases applies because \(\gcd(a,b,c)=1\).

1. **\(p\mid b\).** Then \(p\nmid c\). From \(d^2=a^2+b^2\), the standard gcd identity for a Pythagorean triple gives
   \[
   v_p(a)=v_p(b)=v_p(d).
   \]
   Also \(p\nmid g\), since \(g^2\equiv c^2\not\equiv0\pmod p\). Hence
   \[
   v_p(k)=\min(v_p(ag),v_p(bc))=v_p(a),
   \]
   so \(v_p(ag/k)=0\).

2. **\(p\mid c\).** Symmetrically, \(p\nmid b\), \(v_p(a)=v_p(c)=v_p(e)\), \(p\nmid g\), and \(v_p(ag/k)=0\).

3. **\(p\nmid bc\).** Then \(v_p(k)=0\). Since \(ag/k\) is a square,
   \[
   v_p(a)+v_p(g)\equiv0\pmod2.
   \]
   In particular, if \(v_p(a)\) is odd, then \(p\mid g\). Now \(g^2-a^2=f^2\), so \(p\mid f\). The same Pythagorean-triple gcd identity applied to \((a,f,g)\) yields
   \[
   v_p(a)=v_p(f)=v_p(g).
   \]

Therefore the following necessary condition is proved:

\[
\boxed{
p\mid a,\quad p\nmid bc,\quad v_p(a)\text{ odd}
\ \Longrightarrow\
v_p(a)=v_p(f)=v_p(g)>0.
}
\]

Equivalently, every prime occurring to odd exponent in \(a\) and not shared with either \(b\) or \(c\) must occur in both the opposite face diagonal \(f\) and the space diagonal \(g\), with exactly the same valuation as in \(a\).

The proof uses only the quarter square \(ag/k\), primitivity \(\gcd(a,b,c)=1\), and the two Pythagorean triples \((a,b,d)\), \((a,f,g)\).

## What this does and does not buy

- It gives a quick necessary test for the open quarter branch using the prime valuations of \(a,b,c,f,g\).
- It does **not** imply that every prime divisor of \(a\) divides \(g\): primes shared with \(b\) or \(c\) are absorbed into \(k\), and private primes occurring to even exponent need not divide \(g\).
- It does **not** contradict the known edge prime-support theorem. The forced primes are compatible with the known condition that primes dividing \(g\) are \(1\bmod4\).
- It is not a new global obstruction and does not settle Theorem K. To become useful, it must be combined with an independent restriction on common prime support of \(a,f,g\), or with a global product/valuation identity involving all three derived triangles.

## Status

**Proved conditional lemma:** the boxed valuation implication, assuming the first quarter-triangle square condition.

**Open:** whether any positive perfect cuboid can satisfy the quarter-triangle system. No nonexistence claim is made.
