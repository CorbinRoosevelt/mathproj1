# 5/13 genus-two quotient and its elliptic factors

**Date:** 2026-12-17  
**Status:** exact quotient maps from the genus-five curve \(C_5\) to a genus-two curve \(C_2\), and from \(C_2\) to two elliptic curves, are derived and checked. The positive region becomes the bounded interval \(0<\tau<1024\). Exact 2-isogeny descents give ranks 1 and 2 for the elliptic factors, hence rank J(C2)=3; this does not yet solve the rational-point problem.

Quotient-map checks are in research/scripts/5_13_genus2_quotient_audit.py; exact elliptic ranks are in research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md and research/scripts/5_13_elliptic_factor_2isogeny_descent.py.

## 1. Quotient of the correct 5/13 genus-five curve

Use the universal model from research/5_13_FULL_COVER_E0_AND_GENUS5.md:
\[
C_5:\quad V^2=f(x)H(x),
\]
where
\[
f(x)=x(x+4225)(x+9409),\qquad
H(x)=\bigl((x+4225)^2+4680^2\bigr)^4+18720^2f(x)^2.
\]
Put
\[
c=6305^2=4225\cdot9409,\qquad
u=x+\frac c x,\qquad
\tau=u+13634,\qquad v=\frac{V}{x^3}.
\]
The identities
\[
f(x)=x^2(u+13634),\qquad
(x+4225)^2+4680^2=x(u+8450)
\]
give
\[
H(x)=x^4\left((u+8450)^4+18720^2(u+13634)^2\right).
\]
Since \(u+8450=\tau-5184\), the quotient curve is
\[
\boxed{C_2:\quad v^2=\tau\left((\tau-5184)^4+18720^2\tau^2\right).}
\]
This is a squarefree degree-five model, hence has genus two. The map \(C_5\to C_2\) is degree two; it is the quotient by \(x\mapsto c/x\), with \(V\mapsto c^3V/x^6\).

The positive interval on \(C_5\),
\[
-9409<x<-6305,\qquad V>0,
\]
maps monotonically to
\[
\boxed{0<\tau<1024,\qquad v<0.}
\]
Indeed \(u=x+c/x\) increases from \(-13634\) to \(-12610\) on this interval. The endpoints correspond to \(\tau=0\) and \(\tau=1024\), respectively. The upper boundary point is
\[
(\tau,v)=(1024,-826408960)\in C_2(\mathbb Q),
\]
and is excluded from the positive problem.

Thus a 5/13 solution gives a rational point on \(C_2\) in this bounded interval. A point on \(C_2\) need not lift to \(C_5\), so this is a necessary quotient.

## 2. A reciprocal involution and two elliptic quotients

Write
\[
a=5184,\qquad b=18720.
\]
The genus-two equation is
\[
v^2=\tau\bigl((\tau-a)^4+b^2\tau^2\bigr).
\]
It has the rational involution
\[
(\tau,v)\longmapsto\left(\frac{a^2}{\tau},\frac{a^3v}{\tau^3}\right),
\]
because
\[
\left(\frac{a^2}{\tau}-a\right)^4+
b^2\frac{a^4}{\tau^2}
=\frac{a^4}{\tau^4}\bigl((\tau-a)^4+b^2\tau^2\bigr).
\]
Set
\[
s=\tau+\frac{a^2}{\tau},\qquad
w_+=\frac{v(\tau+a)}{\tau^2},\qquad
w_-=\frac{v(\tau-a)}{\tau^2}.
\]
The two quotient maps give
\[
E_+:\quad w_+^2=(s+2a)\bigl((s-2a)^2+b^2\bigr),
\]
\[
E_-:\quad w_-^2=(s-2a)\bigl((s-2a)^2+b^2\bigr).
\]
They are degree-two maps to elliptic curves. The corresponding two elliptic involutions on \(C_2\) give a \((2,2)\)-isogeny
\[
J(C_2)\ \sim_{\mathbb Q}\ E_+\times E_-.
\]

In standard Weierstrass coordinates these are
\[
\boxed{E_+:\ y^2=X(X^2-41472X+780420096),}
\]
and, on writing \(Z=s-10368\),
\[
\boxed{E_-:\ y^2=Z^3+18720^2Z.}
\]
The \(E_-\) curve is the 2-isogenous curve to
\[
E_{65}:\quad y^2=x^3-9360^2x
\]
from the Pythagorean quartic in the preceding note: quotienting \(E_{65}\) by \((0,0)\) gives \(y^2=x^3+4\cdot9360^2x=y^2=x^3+18720^2x\).

## 3. Exact ranks of the two elliptic factors

The quotient elliptic curves are
\[
E_+:\ y^2=x(x^2-41472x+780420096)
\]
and
\[
E_-:\ y^2=x^3+18720^2x.
\]
The exact 2-isogeny descents are recorded in research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md and checked by research/scripts/5_13_elliptic_factor_2isogeny_descent.py.

The first factor has rank
\[
\operatorname{rank}E_+(\mathbb Q)=1.
\]
For the second factor, \(E_-\) is 2-isogenous (after the scaling recorded in the descent note) to the congruent-number curve \(y^2=x^3-65^2x\), whose exact 2-isogeny descent gives
\[
\operatorname{rank}E_-(\mathbb Q)=2.
\]
The two factors are non-isogenous: \(j(E_+)=26902916593344/374036212225\) is a rational non-integer, while \(j(E_-)=1728\).

The two quotient maps induce a \((2,2)\)-isogeny \(J(C_2)\sim_{\mathbb Q}E_+\times E_-\). Therefore the exact rank is
\[
\boxed{\operatorname{rank}J(C_2)(\mathbb Q)=1+2=3.}
\]

## 4. Real region on the elliptic quotients

For \(0<\tau<1024<a\), the function \(s=\tau+a^2/\tau\) is decreasing and satisfies
\[
s>27268.
\]
Consequently the corresponding elliptic points satisfy
\[
X=s+10368>37636,\qquad Z=s-10368>16900.
\]
Since \(v<0\), one also has \(w_+<0\) and \(w_->0\). These are necessary real-region constraints on the two elliptic images of any original solution.

## 5. Current boundary and next task

**Established:** the exact genus-two quotient \(C_2\), its bounded positive interval, its reciprocal involution, the two elliptic quotient maps, and the exact rank
\[
\operatorname{rank}J(C_2)(\mathbb Q)=3
\]
are checked. A further exact descent proves that every rational point on \(C_2\) has square \(\tau\); see research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md and research/scripts/5_13_c2_square_numerator_descent.py. Thus the positive region lifts to the genus-three curve
\[
D:\ z^2=(\rho^2-5184)^4+18720^2\rho^4,\qquad 0<\rho<32.
\]
For points coming from \(C_5\), the additional discriminant condition is
\[
D_0:\ z_0^2=(\rho^2-1024)(\rho^2-26244).
\]
This genus-one quartic has Jacobian rank exactly 1 by the 2-isogeny descent in research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md and research/scripts/5_13_c5_discriminant_elliptic_descent.py.

**Not established:** the rational points of \(D\) in \(0<\rho<32\), the simultaneous points satisfying \(D_0\), or whether any such points lift to \(C_5\) and \(X_9\). The original primitive gcd and forced-support conditions remain to be imposed.

**Next task:** determine the rational points on the simultaneous \(D,D_0\) cover in \(0<\rho<32\), using the exact rank information for \(J(C_2)\) and the rank-one Mordell--Weil group of \(D_0\) in a certified Mordell--Weil sieve or covering descent. Ordinary Chabauty on \(C_2\) is unavailable because its Jacobian rank is 3. Do not claim that the exact rank or square-coordinate descent settles the 5/13 problem.
