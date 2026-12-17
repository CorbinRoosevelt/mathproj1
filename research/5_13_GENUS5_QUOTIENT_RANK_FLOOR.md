# Additional quotient factors and a stronger rank floor for X9

This note refines the genus-five factor in the rho-model decomposition of \(X_9\). It does **not** classify rational points or prove 5/13 impossible.

## 1. Split the genus-five quotient

Recall
\[
C_{5,\rho}:\quad \eta^2=Q(\rho^2)R(\rho^2),
\quad Q(t)=(t-5184)^4+18720^2t^2,\quad
R(t)=(t-1024)(t-26244).
\]
The involution \(\rho\mapsto-\rho\) has quotient
\[
G_2:\quad \eta^2=Q(t)R(t),\qquad t=\rho^2,
\]
of genus two. Its composition with the hyperelliptic involution has quotient
\[
G_3:\quad v^2=tQ(t)R(t),\qquad v=\rho\eta,
\]
of genus three. Kani--Rosen gives
\[
J(C_{5,\rho})\sim_{\mathbb Q}J(G_2)\times J(G_3).
\]

## 2. The genus-two factor has rank three

Put \(a=5184,b=18720,c=27268\). The reciprocal involution
\[
(t,\eta)\mapsto(a^2/t,a^3\eta/t^3)
\]
on \(G_2\) has elliptic quotient
\[
E_{130}:\quad Y^2=X^3+130^2X,
\qquad X=144\left(1-\frac{37636}{u}\right),
\quad u=t+\frac{a^2}{t}+2a.
\]
The corrected exact 2-isogeny descent in [the quotient audit](scripts/5_13_G2_elliptic_quotient_rank2.py) gives
\[
\operatorname{rank}E_{130}(\mathbb Q)=2.
\]

The composition of the reciprocal involution with the hyperelliptic involution has a second elliptic quotient
\[
w_-^2=(s-2a)(s-c)((s-2a)^2+b^2),
\qquad s=t+\frac{a^2}{t}.
\]
Writing \(u=s-2a\), then \(X=-1/u\), \(Y=w_-/u^2\), and applying the exact scaling/translation gives
\[
E_-:\quad y^2=x^3-41472x^2+780420096x.
\]
This is precisely the rank-one elliptic factor \(E_+\) from the earlier \(C_2\) decomposition (see [the exact factor note](5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md)). Hence
\[
\boxed{\operatorname{rank}J(G_2)(\mathbb Q)=2+1=3.}
\]

## 3. The genus-three factor has an elliptic quotient of positive rank

The curve
\[
G_3:\quad v^2=tQ(t)R(t)
\]
has reciprocal involution
\[
(t,v)\mapsto(a^2/t,a^4v/t^4).
\]
Its invariant functions are
\[
s=t+\frac{a^2}{t},\qquad w=\frac{v}{t^2}.
\]
Using
\[
Q(t)=t^2((s-2a)^2+b^2),\qquad R(t)=t(s-c),
\]
the quotient is
\[
w^2=(s-c)((s-2a)^2+b^2).
\]
Set \(X=s-2a\) and \(x=X-16900\). The elliptic quotient is
\[
\boxed{E_3:\quad y^2=x^3+33800x^2+636048400x.}
\]
It has the rational point
\[
P=(624260,506797200).
\]
An exact 2-isogeny descent gives \(\operatorname{rank}E_3(\mathbb Q)=1\): the first Kummer image is \(\{1,65\}\), and the dual image is \(\{1,-1,65,-65\}\), with the 97-adic obstruction needed in the dual descent. The good reductions satisfy
\[
\#E_3(\mathbb F_7)=4,\quad
\#E_3(\mathbb F_{11})=8,\quad
\#E_3(\mathbb F_{17})=20,\quad
\#E_3(\mathbb F_{19})=28.
\]
For each of these four primes, the gcd of the other three group orders is \(4\). Prime-to-\(p\) injectivity therefore bounds the rational torsion order by \(4\). But \(P\bmod11\) has order \(8\), so \(P\) is non-torsion. Consequently \(\operatorname{rank}J(G_3)(\mathbb Q)\ge1\), with the elliptic quotient's rank now exact.
The exact quotient identities, point count, and modular group addition are checked in [the script](scripts/5_13_G3_elliptic_quotient.py).

## 4. Updated lower bound for the full genus-nine cover

The previous rho-model decomposition is
\[
J(X_9)\sim J(D)\times J(D_0)\times J(C_{5,\rho}).
\]
We already have
\[
\operatorname{rank}J(D)=4,\qquad
\operatorname{rank}J(D_0)=1.
\]
The new decomposition gives
\[
\operatorname{rank}J(C_{5,\rho})
=\operatorname{rank}J(G_2)+\operatorname{rank}J(G_3)
\ge3+1=4.
\]
Therefore
\[
\boxed{\operatorname{rank}J(X_9)(\mathbb Q)\ge4+1+4=9.}
\]
Since \(g(X_9)=9\), ordinary Chabauty on \(X_9\) is not available from this rank bound. This explains why the rational-point problem is not yielding to a straightforward genus-nine Chabauty computation.

The 5/13 case remains open. The missing step is still the rational-point/lifting analysis on \(G_2\) in \(0<t<1024\), together with the original primitive conditions.
