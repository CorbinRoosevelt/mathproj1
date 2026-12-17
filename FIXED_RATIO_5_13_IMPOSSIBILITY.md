# Withdrawn attempted 5/13 exclusion: the elliptic quotient is a rank-two twist

**Status: the former rank-zero conclusion is withdrawn.** The error was a false Q-isomorphism: the curve
\[
E:\quad y^2=x^3+704545920^2x
\]
is not isomorphic to \(y^2=x^3+x\). Since
\[
704545920=130\cdot2328^2,
\]
the correct Q-isomorphic curve is
\[
\boxed{E_{130}:\quad Y^2=X^3+130^2X.}
\]
In fact \(E_{130}\) has rank exactly \(2\), not \(0\). Thus this quotient does not prove 5/13 impossible.

## Corrected quotient map

Let
\[
G:\quad \eta^2=Q(t)R(t),\quad
Q(t)=(t-5184)^4+18720^2t^2,\quad
R(t)=(t-1024)(t-26244).
\]
It has reciprocal involution
\[
(t,\eta)\mapsto(5184^2/t,\ 5184^3\eta/t^3).
\]
With
\[
s=t+5184^2/t,\quad w=\eta(t+5184)/t^2,\quad u=s+10368,
\]
the quotient is
\[
w^2=u(u-37636)((u-20736)^2+18720^2).
\]
Putting \(X_1=-1/u,\ Y_1=w/u^2\), then scaling and translating, gives
\[
E:y^2=x^3+704545920^2x,\qquad
x=780420096(1-37636/u).
\]
Because \(704545920=130\cdot2328^2\), the actual smaller model is
\[
E_{130}:Y^2=X^3+130^2X,\qquad
\boxed{X=144(1-37636/u).}
\]
For \(0<t<1024\), one has \(u>37636\), so \(0<X<144\). Unlike the withdrawn claim, this interval does contain rational points on \(E_{130}\), for example \((26,676)\).

## Exact rank-two descent on E130

Write
\[
E_{130}:y^2=x^3+Ax^2+Bx,\quad A=0,\ B=16900.
\]
Its 2-isogenous curve is
\[
E_{130}':y^2=x^3-67600x.
\]
For the first Kummer image, real positivity excludes negative classes. The signed squarefree-divisor candidates are therefore \(1,2,5,10,13,26,65,130\). The covering
\[
N^2=dM^4+(16900/d)e^4
\]
has no primitive solution modulo \(5^3\) for \(d=2,5,13,130\). The four remaining classes are
\[
\{1,10,26,65\}.
\]
They are all represented: \(1\) by \(O\), \(26\) by \((26,676)\), and \(10,65\) by the exact covering solutions
\[
(M,e,N)=(197,9,122770),\qquad (73,28,44785).
\]
Thus \(|\operatorname{Im}\alpha_E|=4\).

For \(E_{130}'\), modulo \(2^8\) every candidate except \(1,-1,65,-65\) is obstructed. Those four classes are represented by \(O,(0,0),(260,0),(-260,0)\). Hence \(|\operatorname{Im}\alpha_{E'}|=4\), and the 2-isogeny rank formula gives
\[
2^r=\frac{4\cdot4}{4}=4,\qquad
\boxed{\operatorname{rank}E_{130}(\mathbb Q)=2.}
\]
All finite covering tests and representatives are checked in [the corrected script](research/scripts/5_13_G2_elliptic_quotient_rank2.py).

## Why this does not settle G

The quotient point \((26,676)\) lies in the image interval \(0<X<144\), but it does not lift to a rational point of \(G\). Indeed it gives
\[
u=\frac{37636\cdot72}{59},\qquad
s=u-10368=\frac{2098080}{59},
\]
and
\[
s^2-4\cdot5184^2=\frac{4027748115456}{3481},
\]
whose numerator has odd prime factors \(13\) and \(397\), so it is not a rational square. This is one rejected quotient point, not a complete sieve.

The rational points of \(G\) in \(0<t<1024\) remain unresolved. The earlier purported 5/13 impossibility proof must not be cited; the corrected quotient has rank two and the lifting condition still needs to be solved.
