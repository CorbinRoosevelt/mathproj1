# 5/13 genus-two quotient and its elliptic factors

**Date:** 2026-12-17  
**Status:** exact quotient maps from the genus-five curve \(C_5\) to a genus-two curve \(C_2\), and from \(C_2\) to two elliptic curves, are derived and checked. The positive region becomes the bounded interval \(0<\tau<1024\). Both elliptic factors have positive rank, so the genus-two Jacobian has rank at least two; this does not yet solve the rational-point problem.

Exact standard-library checks are in research/scripts/5_13_genus2_quotient_audit.py.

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

## 3. Both elliptic factors have positive rank

The boundary point \((\tau,v)=(1024,-826408960)\) maps to
\[
s=27268,\qquad
(X,w_+)=(37636,-4892680)\in E_+(\mathbb Q),
\]
\[
(Z,w_-)=(16900,3278600)\in E_-(\mathbb Q).
\]
For \(E_+\), the point \((37636,4892680)\) reduces modulo the good prime \(23\) to a point of order \(14\). By Mazur's theorem, a rational torsion point has order at most \(12\); since reduction at \(23\) is injective on rational torsion, this point is non-torsion. Hence
\[
\operatorname{rank}E_+(\mathbb Q)\ge1.
\]

For \(E_{65}:y^2=x^3-65^2x\), the point \((169,2028)\) is non-torsion: its reductions at the good primes \(23\) and \(29\) have orders \(3\) and \(10\), respectively. A rational torsion point has order at most \(12\), and reduction is injective at both primes, so these two orders cannot occur for a torsion point. Therefore \(E_{65}\), and hence its 2-isogenous curve \(E_-\), has positive rank.

The \(j\)-invariant of \(E_+\) is
\[
\frac{26902916593344}{374036212225},
\]
a rational non-integer, whereas \(j(E_-)=1728\). Thus \(E_+\) is non-CM and cannot be isogenous to the CM curve \(E_-\). The two factors are distinct, and the isogeny decomposition gives
\[
\boxed{\operatorname{rank}J(C_2)(\mathbb Q)\ge2.}
\]

This lower bound is already equal to the genus of \(C_2\). Ordinary Chabauty on \(C_2\), which requires rank strictly less than genus, therefore cannot be applied on the basis of these factors. This does not rule out quadratic Chabauty, a Mordell--Weil sieve, or a more refined lifting argument.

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

**Established:** the exact genus-two quotient \(C_2\), its bounded positive interval, its reciprocal involution, the two elliptic quotient maps, and the lower bound \(\operatorname{rank}J(C_2)\ge2\) are checked by the accompanying script.

**Not established:** the exact ranks of \(E_+\) and \(E_-\), the rational points of \(C_2\) in \(0<\tau<1024\), whether such points lift to \(C_5\), or whether any lift satisfies the original primitive gcd and forced-support conditions.

**Next task:** determine the exact Mordell--Weil groups of \(E_+\) and \(E_-\) by transparent 2-isogeny descents, then use the two quotient maps together (or quadratic Chabauty/Mordell--Weil sieve) to determine \(C_2(\mathbb Q)\) in the interval \(0<\tau<1024\). Do not claim that the rank lower bound or the boundary point settles the 5/13 problem.
