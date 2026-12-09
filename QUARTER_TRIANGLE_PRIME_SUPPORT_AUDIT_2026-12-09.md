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
LeanPlayground/PerfectCuboid/QuarterTriangle.lean, proves that the quarter condition on this triangle includes
\[
\frac{ag}{k}=(\sigma\delta)^2.
\]
(The full equivalent system also has \((de+bc)/k=\sigma^4\), \((de-bc)/k=\delta^4\), and \(\sigma^2+\delta^2=2\tau^2\).) Only the first equality is needed below. The quarter-triangle obstruction itself (that no such derived triangle occurs in a positive cuboid) remains open in that project.

## Exact valuation conditions

Assume \(T_1=(ag,bc,de)\) is a quarter triangle. Fix a prime \(p\mid a\), and put
\[
A=v_p(a),\quad B=v_p(b),\quad C=v_p(c),\quad G=v_p(g).
\]
Since \(\gcd(a,b,c)=1\), at most one of \(B,C\) is positive. Also
\[
v_p(ag/k)=A+G-\min(A+G,B+C)
\]
must be even.

This gives the following exact cases.

1. **\(p\mid b\).** Then \(C=0\), and \(p\nmid g\), because
   \(g^2\equiv c^2\not\equiv0\pmod p\). Thus \(G=0\), and
   \[
   v_p(ag/k)=A-\min(A,B)=\max(A-B,0).
   \]
   Consequently
   \[
   \boxed{A>B\ \Longrightarrow\ A-B\text{ is even}.}
   \]
   There is no extra condition when \(A\le B\).

2. **\(p\mid c\).** Symmetrically, \(B=0\), \(G=0\), and
   \[
   \boxed{A>C\ \Longrightarrow\ A-C\text{ is even}.}
   \]

3. **\(p\nmid bc\).** Then \(B=C=0\), so \(v_p(k)=0\) and
   \[
   \boxed{A+G\text{ is even}.}
   \]
   In particular, if \(A\) is odd then \(G\) is odd and \(p\mid g\). Since
   \(g^2-a^2=f^2\), this also forces \(p\mid f\). This is a prime-support consequence only; in general one cannot conclude \(v_p(f)=v_p(g)=A\), because cancellation in \(g^2-a^2\) can raise a valuation when \(A=G\).

The exact boxed parity conditions are necessary for a quarter derived triangle. They are obtained directly from \(ag/k\) being a square and do not require assuming pairwise coprimality of the edges (which does not follow from \(\gcd(a,b,c)=1\)).

## What this does and does not buy

- It supplies a valuation filter for the open quarter branch, distinguishing primes shared by \(a\) with \(b\) or \(c\) from primes private to \(a\).
- It does **not** imply that every prime divisor of \(a\) divides \(g\). If \(p\nmid bc\), only odd \(v_p(a)\) force \(p\mid g\); if \(p\mid b\) or \(p\mid c\), the condition is instead a parity restriction on the excess valuation.
- It does **not** contradict the known edge prime-support theorem. The forced primes dividing \(g\) are compatible with the known condition that primes dividing \(g\) are \(1\bmod4\).
- It is not a new global obstruction and does not settle Theorem K. To become useful, it must be combined with an independent restriction on common prime support or valuation patterns among \(a,b,c,f,g\), or with a global product identity involving all three derived triangles.

## Status

**Proved conditional lemma:** the three valuation conditions above, assuming the first quarter-triangle square condition.

**Open:** whether any positive perfect cuboid can satisfy the quarter-triangle system. No nonexistence claim is made.
