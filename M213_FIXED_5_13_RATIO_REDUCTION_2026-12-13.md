# The fixed ratio 5/13: reduction and remaining Diophantine system

**Date:** 2026-12-13  
**Status:** reduction established; impossibility not proved here.

## Theorem (elementary part)

For a perfect cuboid with a chosen edge-to-space-diagonal ratio \(5/n\), where the fraction is reduced and \(n>5\), the opposite-face diagonal rules out every denominator except \(n=13\).

Indeed, writing \(a=5k,d=nk\), the opposite face diagonal \(f\) satisfies
\[
f^2=(n^2-25)k^2.
\]
Therefore \(m^2=n^2-25\) for an integer \(m\geq0\), and
\[
(n-m)(n+m)=25.
\]
The positive factor pairs of \(25\) with matching parity yield only \((n,m)=(13,12)\) and \((5,0)\). The latter is not feasible because \(d>a\), so only \(n=13\) remains.

## Exact reduction of the exceptional case

Assume a primitive perfect cuboid has \(a/d=5/13\), so \(a=5k,d=13k\). The opposite face gives
\[
b^2+c^2=144k^2.
\]
Modulo \(3\), this forces \(3\mid b,c\). Put \(b=3B,c=3C\); then
\[
B^2+C^2=16k^2.
\]
Modulo \(16\), both \(B,C\) must be divisible by \(4\). Hence write
\[
b=12U,\qquad c=12V.
\]
Then
\[
U^2+V^2=k^2.
\]
Primitivity implies \(\gcd(U,V)=1\), and therefore \(U,V\) have opposite parity.

The two remaining face diagonals must be integers \(x,y\), with
\[
x^2=25k^2+144U^2,\qquad
y^2=25k^2+144V^2.
\]
Eliminating \(k^2\) gives the equivalent simultaneous system
\[
\boxed{
U^2+V^2=k^2,\quad
x^2=169U^2+25V^2,\quad
y^2=25U^2+169V^2,
}
\]
where \(U,V,k,x,y\) are positive integers, \(\gcd(U,V)=1\), and \(U,V\) have opposite parity.

Conversely, any solution of this system gives a perfect cuboid with edges \(5k,12U,12V\) and space diagonal \(13k\): the displayed equations give the space diagonal and all three face diagonals. Thus this is an exact reformulation of the exceptional fixed-ratio problem.

## Current frontier

The reduction above is rigorous, but it does not establish that the simultaneous system has no positive primitive solutions. No complete descent, local obstruction, or rational-point computation proving that assertion is supplied in this note. A paired factorization of \(x^2-25k^2\) and \(y^2-25k^2\) now reduces their squarefree parts to three branches \((d,d')=(1,1),(1,5),(5,1)\); see [the factorization audit](FIXED_RATIO_5_13_FACTOR_AUDIT.md). A finite residue sieve through \(p\le500\) proves the necessary condition \(11\,134\,893\mid UV\), but this is not a contradiction.

**Conclusion:** all feasible reduced ratios \(5/n\) with \(n\ne13\) are excluded by the opposite-face square condition. The ratio \(5/13\) remains unresolved in this project ledger. This is a fixed-ratio question and makes no claim about the unrestricted perfect-cuboid problem.
