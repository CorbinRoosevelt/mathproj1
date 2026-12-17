# Exact quotient decomposition and rank of the full genus-nine cover

This note records the exact quotient decomposition used in the final 5/13 proof. The full impossibility argument is in [FIXED_RATIO_5_13_IMPOSSIBILITY.md](../FIXED_RATIO_5_13_IMPOSSIBILITY.md).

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

## 2. Exact rank of the genus-two factor G2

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
It is Q-isomorphic to the rank-one elliptic factor \(E_+\) from the earlier \(C_2\) decomposition (see [the exact factor note](5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md)). Thus
\[
\boxed{\operatorname{rank}J(G_2)(\mathbb Q)=2+1=3.}
\]

## 3. Exact rank of the genus-three factor G3

The reciprocal involution
\[
(t,v)\mapsto(a^2/t,a^4v/t^4)
\]
has quotient
\[
E_3:\quad y^2=x^3+33800x^2+636048400x.
\]
An exact 2-isogeny descent gives \(\operatorname{rank}E_3(\mathbb Q)=1\). Its first Kummer image is \(\{1,65\}\), and its dual image is \(\{1,-1,65,-65\}\); the 97-adic local obstruction is needed in the dual descent. The exact script is [here](scripts/5_13_G3_elliptic_quotient.py).

The other quotient, by the composition with the hyperelliptic involution, is the genus-two curve
\[
H:\quad \omega^2=X(X+20736)(X-16900)(X^2+18720^2).
\]
This curve has two commuting elliptic quotient maps, both Q-isomorphic to
\[
E_H:\quad y^2=x(x-25)(x+144).
\]
The exact 2-isogeny descent gives \(\operatorname{rank}E_H(\mathbb Q)=0\). Kani--Rosen gives \(J(H)\sim E_H\times E_H\), so \(\operatorname{rank}J(H)=0\). The two quotient x-coordinates are related by
\[
x_-=\frac{169}{25}x_+-144.
\]
Using \(E_H(\mathbb Q)\) exactly, this determines
\[
H(\mathbb Q)=\{(-20736,0),(0,0),(16900,0),\infty\}.
\]
The local descent, torsion enumeration, and rational-point argument are checked in [the final exact script](scripts/5_13_H2_rankzero_and_G3_points.py) and proved in [the impossibility note](../FIXED_RATIO_5_13_IMPOSSIBILITY.md).

Since \(J(G_3)\sim E_3\times J(H)\), it follows that
\[
\boxed{\operatorname{rank}J(G_3)(\mathbb Q)=1.}
\]

## 4. Exact rank of the genus-nine cover

The rho-model decomposition is
\[
J(X_9)\sim J(D)\times J(D_0)\times J(C_{5,\rho}),
\]
with
\[
\operatorname{rank}J(D)=4,\qquad
\operatorname{rank}J(D_0)=1.
\]
From the two genus-five quotients,
\[
\operatorname{rank}J(C_{5,\rho})
=\operatorname{rank}J(G_2)+\operatorname{rank}J(G_3)
=3+1=4.
\]
Therefore
\[
\boxed{\operatorname{rank}J(X_9)(\mathbb Q)=4+1+4=9.}
\]
This equals \(g(X_9)=9\), so ordinary Chabauty on the full genus-nine curve is unavailable. The 5/13 impossibility proof instead uses the rank-zero genus-two quotient \(H\) and its two elliptic maps.
