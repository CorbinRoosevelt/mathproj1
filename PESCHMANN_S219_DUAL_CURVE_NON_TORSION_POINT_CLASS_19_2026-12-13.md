# A non-torsion point on the dual curve for (a,b)=(2,19)

Date: 2026-12-13

## The dual curve and point

For (a,b)=(2,19), the isogenous curve is
\[
E':Y^2=X(X+64)(X+521284).
\]
The dual covering quartic for the class 19 is
\[
N^2=19U^4+521348U^2V^2+1755904V^4.
\]
It has the primitive solution
\[
(U,V,N)=(-152,1,148960).
\]
This gives
\[
Q'=(438976,-430196480)\in E'(\mathbb Q),
\]
with Kummer class \([438976]=[19]\), since \(438976=19\cdot152^2\).

## Non-torsion certificate

The primes 11 and 29 are both primes of good reduction for E'. Direct finite-field calculations give
\[
\#E'(\mathbb F_{11})=8,
\qquad
\operatorname{ord}(Q'\bmod29)=16.
\]
If Q' were rational torsion, its 2-primary component would inject into both reductions. The first group has 2-primary order 8, while the second reduction of Q' has order 16. This is impossible. Hence Q' is non-torsion and
\[
\operatorname{rank}E'(\mathbb Q)\geq1.
\]

Since E and E' are isogenous, they have the same Mordell-Weil rank. In particular the minus-factor curve E for (2,19) also has positive rank.

## Image under the dual isogeny

For the standard models
\[
E:y^2=x(x^2+Ax+B),\qquad
E':y^2=x(x^2-2Ax+(A^2-4B)),
\]
the dual isogeny has x-coordinate
\[
x_E=\frac{y'^2}{4x'^2}.
\]
For Q' this is
\[
x_E=240100=490^2.
\]
Thus the image point on E has trivial Kummer class for the isogeny with kernel (0,0), despite being non-torsion.

## Relation to the class 17 covering

The earlier class-17 covering for E at (2,19) is everywhere locally soluble. The present calculation proves that E has rank at least one, but the exhibited non-torsion point maps from E' with trivial Kummer class on E. It therefore does not decide whether the class 17 covering has a rational point.

The two alternatives remain:
- class 17 belongs to the Mordell-Weil Kummer image, in which case it contributes another independent Kummer class; or
- class 17 is a nontrivial element of the relevant Tate-Shafarevich group.

A Cassels-Tate pairing or a second descent is needed to distinguish them.
