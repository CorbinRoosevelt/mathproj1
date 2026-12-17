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

## Current frontier (updated 2026-12-16)

The exact simultaneous system above remains the definitive target. Subsequent work has substantially sharpened it:

- Paired factorization leaves original squarefree branches \((d_0,d'_0)=(1,1),(1,5),(5,1)\). The \((1,1)\) branch is now rigorously excluded modulo \(25\); only \((1,5)\) and \((5,1)\) remain.
- A finite projective residue sieve through \(p\le500\) proves \(11\cdot134\cdot893\mid UV\).
- Gaussian-integer parametrization gives \(R+iS=\varepsilon(9\pm4i)(m+in)^2\), with \(k=m^2+n^2\), and strengthens the auxiliary leg divisibility to \(72\mid AB\).
- Retaining both squarefree equations and cross-referencing the two asymmetric original branches leaves four full genus-one coverings, with new squarefree pairs
  \[
  (d,e)=(1,65),(5,13),(13,5),(65,1).
  \]
  Each has a rational boundary point.
- Their common Jacobian is
  \[
  E_0:y^2=x(x+65^2)(x+97^2),
  \]
  with torsion order \(8\) and rank exactly \(1\), proved by an explicit 2-isogeny descent and a non-torsion point. Consequently the four bare coverings have infinitely many rational points; rational-point nonexistence on those curves cannot finish the problem.

The remaining task is to combine the rank-one group structure with the original asymmetric paired-factor identities, positivity, primitive gcd conditions, and the forced prime support. Full derivations are in the [factorization audit](FIXED_RATIO_5_13_FACTOR_AUDIT.md) and [Gaussian/squarefree-cover audit](FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md); the exact rank computation is reproduced in [the 2-isogeny descent script](research/scripts/5_13_E0_isogeny_descent.py), and the full history is in the [research journal](research/FIXED_RATIO_11_61_RESEARCH_JOURNAL.md).

**Conclusion:** all feasible reduced ratios \(5/n\) with \(n\ne13\) are excluded. The \(5/13\) case remains open in this project ledger. This is a fixed-ratio question and makes no claim about the unrestricted perfect-cuboid problem.
