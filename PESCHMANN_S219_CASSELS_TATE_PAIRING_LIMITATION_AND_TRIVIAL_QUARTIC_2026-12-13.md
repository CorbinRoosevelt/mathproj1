# What the Cassels–Tate pairing can and cannot decide for the (2,19) class-17 covering

Date: 2026-12-13

## The binary quartic and its Jacobian

The locally soluble quartic is
\[
g_1(U,V)=17U^4-260674U^2V^2+998787825V^4.
\]
Its binary-quartic invariants are
\[
I=271703650576,\qquad J=-283252129729793152.
\]
The Jacobian model
\[
y^2=x^3-27Ix-27J
\]
is Q-isomorphic to
\[
E':Y^2=X(X+64)(X+521284).
\]

## An explicit trivial Selmer class with the same invariants

Write
\[
A=521348,\qquad B=33362176.
\]
The Weierstrass model of E' is
\[
Y^2=X^3+AX^2+BX.
\]
A binary quartic model of the trivial torsor E' is obtained by setting
\[
X=U/V,\qquad Y=Z/V^2
\]
in the cubic equation and homogenizing:
\[
Z^2=U^3V+AU^2V^2+BUV^3.
\]
This quartic has the rational point (U:V:Z)=(0:1:0).

To put it in a coordinate chart with nonzero leading coefficient, make the unimodular substitution V\mapsto U+V. The resulting quartic is
\[
g_0(U,V)=
(A+B+1)U^4+(B+2A+3)U^3V
+(A+3)U^2V^2+UV^3.
\]
It still has a rational point, namely (U:V:Z)=(0:1:0), and its leading coefficient is
\[
g_0(1,0)=A+B+1=33883525\ne0.
\]
A direct invariant calculation gives
\[
I(g_0)=271703650576,\qquad
J(g_0)=-283252129729793152.
\]
Thus g0 and g1 are binary quartics with the same invariants and represent, respectively, the trivial Selmer class and the class under investigation.

## Why the self-pairing does not settle the question

The Cassels–Tate pairing on the 2-Selmer group is alternating. Hence
\[
\langle[g_1],[g_1]\rangle_{CT}=0
\]
regardless of whether [g1] is trivial in Sha. Pairing [g1] with a class arising from a rational point also gives zero, since the Cassels–Tate pairing factors through Sha.

Therefore the known rational points on E'—including the point with dual-isogeny Kummer class 19—do not by themselves provide a nonzero pairing partner for [g1].

Fisher's binary-quartic formula is still potentially useful, but only after producing a second locally soluble 2-covering class whose image in Sha is independent of [g1], or after computing enough of the 4-Selmer group to determine whether [g1] lies in the image of
\[
\operatorname{Sel}^{(4)}(E'/\mathbb Q)\longrightarrow
\operatorname{Sel}^{(2)}(E'/\mathbb Q).
\]
The kernel of the Cassels–Tate pairing on Sel2 is precisely this 4-Selmer image.

## Revised next step

The immediate task is not to evaluate the self-pairing. It is to compute the full 2-Selmer group of E' (not merely its 2-isogeny Selmer subgroup), identify whether there is another non-Mordell–Weil class, and then either:
1. pair [g1] with that class using Fisher's formula; or
2. perform a 4-descent if [g1] is in the Cassels–Tate radical.

This corrects the overly optimistic suggestion that the displayed quartic alone could be disposed of by a Cassels–Tate calculation.
