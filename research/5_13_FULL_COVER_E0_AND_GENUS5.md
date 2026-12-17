# 5/13 full-cover maps, positivity interval, and genus-5 quotient

**Date:** 2026-12-17  
**Status:** exact birational maps from all sixteen surviving full-cover models to the common elliptic curve \(E_0\) are now derived and checked. Positivity is equivalent to one fixed real interval on \(E_0\). Reimposing the Pythagorean condition on the Gaussian legs produces a universal genus-3/genus-5 quotient and a genus-9 fiber product. This was structural progress at the time of writing; the 5/13 impossibility is now proved by the genus-two quotient in [FIXED_RATIO_5_13_IMPOSSIBILITY.md](../FIXED_RATIO_5_13_IMPOSSIBILITY.md).

The exact standard-library verification is in research/scripts/5_13_full_cover_E0_maps.py.

## 1. Scope correction: the earlier 61/11 Stoll route is not 5/13

The 5/13 problem in the reduction note is
\[
U^2+V^2=k^2,\qquad
X^2=169U^2+25V^2,\qquad
Y^2=25U^2+169V^2.
\]
The diagonal genus-five curve
\[
H^2=a^2+b^2,\quad
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2
\]
instead has coefficients \(61^2,11^2\), and is the 11/61 fixed-ratio curve documented in FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md. The previous file FIXED_RATIO_5_13_GENUS5_COVERING_LITERATURE_ROUTE.md and its 61/11 Stoll quotient calculations were misattributed to 5/13. They must not be used as evidence about the 5/13 problem. A correction is also appended to the research journal and status record.

The actual 5/13 paired-factor/Gaussian route has common elliptic curve
\[
E_0:\quad y^2=x(x+4225)(x+9409).
\]
This note derives the maps from the four surviving full-cover pairs to this \(E_0\), then adds back the Pythagorean condition that the bare covers do not impose.

## 2. The sixteen full-cover models

The four surviving squarefree pairs are
\[
(d,e)\in\{(1,65),(5,13),(13,5),(65,1)\}.
\]
For each pair, both \(65e/d\) and \(65d/e\) are rational squares. The two full-cover cases and the sign \(\delta\in\{\pm1\}\) are
\[
\begin{array}{ll}
\mathrm{I}:&
d s^2-81d r^2-\delta65e u^2=0,\quad
e v^2-64e u^2+\delta65d r^2=0,\\[2mm]
\mathrm{II}:&
d s^2-d r^2-\delta65e u^2=0,\quad
e v^2-5184e u^2+\delta65d r^2=0.
\end{array}
\]
There are \(4\times2\times2=16\) models. These equations retain the two squarefree equations arising from the paired-factor/Gaussian reduction. They are not, by themselves, the complete original problem: the condition that the Gaussian legs form a Pythagorean triple must still be imposed in §7.

Set
\[
A_0=\frac{65e}{d},\qquad B_0=\frac{65d}{e}.
\]
For the four pairs, the positive square roots of \(A_0\), in pair order above, are \(65,13,5,1\); those of \(B_0\) are \(1,5,13,65\).

## 3. A uniform birational map to \(E_0\)

For each of the sixteen models, define \(t,X,Y,\rho,\sigma,\beta,\gamma\) by this table. Here \(\rho,\sigma\) are positive rational integers.

| Model | \(t\) | \(X\) | \(Y\) | \(\rho\) | \(\sigma\) | \(\beta\) | \(\gamma\) |
|---|---|---|---|---:|---:|---:|---:|
| I, \(\delta=+1\) | \(r/u\) | \(s/u\) | \(v/u\) | \(\sqrt{A_0}\) | 8 | 81 | \(B_0\) |
| II, \(\delta=+1\) | \(r/u\) | \(s/u\) | \(v/u\) | \(\sqrt{A_0}\) | 72 | 1 | \(B_0\) |
| I, \(\delta=-1\) | \(u/r\) | \(v/r\) | \(s/r\) | \(\sqrt{B_0}\) | 9 | 64 | \(A_0\) |
| II, \(\delta=-1\) | \(u/r\) | \(v/r\) | \(s/r\) | \(\sqrt{B_0}\) | 1 | 5184 | \(A_0\) |

In every row the two quadrics become
\[
X^2=\rho^2+\beta t^2,\qquad
Y^2=\sigma^2-\gamma t^2.
\]
The numbers \(\gamma\) are squares in all sixteen cases. Put
\[
c=\frac{\beta}{\gamma},\qquad
q=\frac{X-\rho}{Y-\sigma},\qquad
w=\frac{\sqrt\gamma}{2}\,t(q^2+c).
\]
Direct elimination gives
\[
X=\frac{\rho(c-q^2)-2c\sigma q}{q^2+c},\qquad
Y=\frac{\sigma q^2-2\rho q-c\sigma}{q^2+c},
\]
and
\[
w^2=\rho\sigma\,q(q-q_1)(q-q_3),
\qquad
q_1=-\frac{c\sigma}{\rho},\quad q_3=\frac{\rho}{\sigma}.
\]
The parameter identity common to all rows is
\[
\frac{c\sigma^2}{\rho^2}=\frac{5184}{4225},
\qquad\text{so}\qquad
\frac{q_1}{q_3}=-\frac{5184}{4225}.
\]

Now set
\[
\lambda=\frac{4225\sigma}{\rho},\qquad
\mu=\frac{65\lambda}{\rho},\qquad
x=\lambda q-4225,\qquad y=\mu w.
\]
Since \(\mu^2\rho\sigma=\lambda^3\), the three cubic roots map as
\[
q=q_3\mapsto x=0,\qquad
q=0\mapsto x=-4225,\qquad
q=q_1\mapsto x=-9409.
\]
Thus, in every case,
\[
\boxed{y^2=x(x+4225)(x+9409).}
\]
The inverse is rational:
\[
q=\frac{x+4225}{\lambda},\quad w=\frac y\mu,\quad
t=\frac{2w}{\sqrt\gamma(q^2+c)},
\]
followed by the displayed formulas for \(X,Y\), and then the ratios in the table. Hence each full-cover genus-one curve is birational over \(\mathbb Q\) to \(E_0\).

The boundary point \(t=0\) has \(q=q_1\), so it maps to \(T=(-9409,0)\in E_0[2]\). This is the point corresponding to \(r=0\) for \(\delta=+1\), or \(u=0\) for \(\delta=-1\).

## 4. The normalized Kummer functions

Order the roots of \(E_0\) as \(e_1=-9409,e_2=-4225,e_3=0\). Translating the raw image by \(T=(e_1,0)\) gives
\[
x_T=e_1+\frac{(e_1-e_2)(e_1-e_3)}{x-e_1}.
\]
The two independent Kummer squareclasses are therefore
\[
[x_T-e_1]=\left[\frac{5184\cdot9409}{x+9409}\right]=[x+9409],
\]
\[
[x_T-e_2]=\left[\frac{-5184x}{x+9409}\right]=[-x(x+9409)].
\]
Here \(5184\cdot9409=(72\cdot97)^2\). These functions are common to all sixteen covers. At the exceptional 2-torsion points, use the standard limiting Kummer definitions.

## 5. Exact positive region on \(E_0(\mathbb R)\)

For a positive solution, the variables in the table satisfy
\[
t>0,\qquad X>\rho,\qquad 0<Y<\sigma.
\]
The defining relation for \(q\) also gives
\[
q=-c\,\frac{Y+\sigma}{X+\rho}.
\]
As \(t\) increases from \(0\) to the endpoint \(Y=0\), \(q\) increases from
\[
q_1=-\frac{c\sigma}{\rho}
\quad\text{to}\quad
q_{\rm end}=-\frac{32\rho}{65\sigma}.
\]
The endpoint calculation uses \(X=97\rho/65\). Under \(x=\lambda q-4225\),
\[
q_1\mapsto-9409,\qquad q_{\rm end}\mapsto-6305.
\]
Moreover \(y>0\) is equivalent to \(t>0\), since all scale factors are positive. Conversely, the inverse formulas show that \(x\) in this interval and \(y>0\) give \(t>0,X>0,Y>0\), with \(X>\rho\) and \(Y<\sigma\). Therefore, for every one of the sixteen models,
\[
\boxed{\text{all four covering coordinates positive}
\iff -9409<x<-6305,\quad y>0.}
\]
The endpoints are excluded: \(x=-9409\) is the \(t=0\) boundary; \(x=-6305\) is the \(Y=0\) boundary.

This also explains why the rank-one result for \(E_0\) alone cannot solve the problem: the positive region is a nonempty open arc, and the rational points of an infinite-rank-one elliptic group are dense in its real components.

## 6. The universal Pythagorean quartic

The full-cover equations do not by themselves say that the two Gaussian legs have a common integral hypotenuse. That original condition is
\[
\mathcal A^2+\mathcal B^2=k^2.
\]
In Case I the Gaussian legs are
\[
\mathcal A=9d r^2,\qquad \mathcal B=8e u^2,
\]
and in Case II they are
\[
\mathcal A=d r^2,\qquad \mathcal B=72e u^2.
\]
Thus the additional condition is a quartic in \(\theta=r/u\):
\[
\begin{array}{ll}
\mathrm{I}:&
z^2=81d^2\theta^4+64e^2,\quad z=k/u^2,\\
\mathrm{II}:&
z^2=d^2\theta^4+5184e^2,\quad z=k/u^2.
\end{array}
\]
For \(\delta=-1\), the E0 parameter is \(t=1/\theta\), so after multiplying the ordinate by \(t^2\) the quartic becomes
\[
\begin{array}{ll}
\mathrm{I},\ \delta=-1:&z^2=64e^2t^4+81d^2,\\
\mathrm{II},\ \delta=-1:&z^2=5184e^2t^4+d^2.
\end{array}
\]
In all sixteen cases it has the form \(z^2=\alpha t^4+\beta_1\), with \(\alpha,\beta_1\) rational squares and
\[
4\alpha\beta_1=(144de)^2=9360^2.
\]
The quartic is birational to
\[
E_{65}:\quad \mathcal Y^2=\mathcal X^3-9360^2\mathcal X
\]
via, on a dense chart,
\[
W_0=\frac{z+\sqrt{\beta_1}}{t^2},\qquad
\mathcal X=2\sqrt{\beta_1}\,W_0,\qquad
\mathcal Y=2\sqrt{\beta_1}\,t(W_0^2-\alpha).
\]
The curve \(E_{65}\) is the congruent-number curve for \(65\), after scaling \(9360=144\cdot65\). The extra quartic is not a local obstruction; it is a second global elliptic condition that must be imposed simultaneously with the \(E_0\) point.

## 7. A universal genus-3 curve, genus-5 quotient, and genus-9 fiber product

Substitute the E0 inverse for \(t\). In every row of the table,
\[
t=C_t\,\frac{y}{\mathscr D(x)},\qquad
C_t=\frac{130\sigma}{\sqrt\gamma},
\]
where
\[
f(x)=x(x+4225)(x+9409),\qquad
\mathscr D(x)=(x+4225)^2+4680^2.
\]
The exact constant identity, checked in all sixteen cases, is
\[
\frac{\sqrt\alpha\,C_t^2}{\sqrt{\beta_1}}=18720.
\]
Consequently, with \(W=z\mathscr D(x)^2/\sqrt{\beta_1}\), every original solution gives a rational point on the same curve
\[
C_3:\quad W^2=H(x),\qquad
H(x)=\mathscr D(x)^4+18720^2 f(x)^2.
\]
The polynomial factors over \(\mathbb Q\) as
\[
\begin{aligned}
H(x)={}&
(x^4+9100x^3+27426750x^2+39275988700x+63212119866025)\\
&\cdot
(x^4+24700x^3+685668750x^2+9043813187500x+39507574916265625).
\end{aligned}
\]
It is squarefree of degree eight, so \(C_3\) has genus three.

The simultaneous curve
\[
X_9:\quad y^2=f(x),\qquad W^2=H(x)
\]
is a degree-four \((\mathbb Z/2)^2\)-cover of the \(x\)-line. The two branch sets are disjoint: \(f\) has the three roots \(-9409,-4225,0\) and infinity, while \(H\) has eight distinct finite roots and is nonzero at the roots of \(f\). Riemann--Hurwitz gives genus nine.

Taking the product \(V=yW\) gives the genus-five quotient
\[
\boxed{C_5:\quad V^2=f(x)H(x).}
\]
The polynomial \(fH\) is squarefree of degree eleven, so this is genus five. Every original 5/13 solution yields a rational point on \(C_5\), and more strongly a lift to \(X_9\). A rational point on \(C_5\) need not lift, so \(C_5\) is a necessary quotient, not yet an equivalent model.

For an original positive solution, the point lies in
\[
-9409<x<-6305,\qquad y>0,\quad W>0,
\]
and hence \(V>0\). Thus proving that \(C_5(\mathbb Q)\) has no point in this interval (or proving that no such point lifts to \(X_9\)) would rule out 5/13.

The three quotient curves of the V4 action on \(X_9\) are \(E_0\), \(C_3\), and \(C_5\); the quotient by the full V4 is \(\mathbb P^1_x\). Accordingly the Jacobian of \(X_9\) is \(\mathbb Q\)-isogenous to
\[
E_0\times J(C_3)\times J(C_5).
\]
This is the correct genus-five object arising from the 5/13 Gaussian/paired-factor route. It is unrelated to the 61/11 diagonal genus-five curve.

## 8. What is established and what remains

**Established exactly in this note and its script:**
- all sixteen full-cover models have explicit rational maps and inverses to \(E_0\);
- the common normalized Kummer functions are \([x+9409]\) and \([-x(x+9409)]\);
- the positive region is exactly \(-9409<x<-6305,\ y>0\);
- the omitted Pythagorean condition is a quartic with Jacobian \(E_{65}\);
- pulling that quartic back to \(E_0\) gives the universal squarefree genus-three and genus-five models \(C_3,C_5\), and the genus-nine fiber product \(X_9\).

**Not established:** the rational points on \(C_3\), \(C_5\), or \(X_9\); the rank of \(J(C_3)\) or \(J(C_5)\); the lifting condition from \(C_5\) to \(X_9\); the original primitive gcd and forced-support conditions on these curves; or 5/13 impossibility.

**Next concrete task:** compute exact, independently audited Selmer/rank information for \(J(C_3)\) and \(J(C_5)\), beginning with the V4 quotient structure and the rational 2-torsion supplied by the factorization of \(H\). Then use the positive interval and the forced prime support \(11134893\mid UV\) to isolate the relevant rational points. Do not infer nonexistence from the rank-one result for \(E_0\) alone.


## 9. Further genus-two quotient

The genus-five quotient \(C_5\) has an additional involution \(x\mapsto 6305^2/x\). Its quotient is the genus-two curve
\[
C_2:\quad v^2=\tau\bigl((\tau-5184)^4+18720^2\tau^2\bigr),
\qquad \tau=x+\frac{6305^2}{x}+13634.
\]
The positive region maps to \(0<\tau<1024,\ v<0\). This genus-two curve has a reciprocal involution and its Jacobian is isogenous to a product of two elliptic curves \(E_+\times E_-\); the exact 2-isogeny descents give \(\operatorname{rank}E_+=1\) and \(\operatorname{rank}E_-=2\), hence \(\operatorname{rank}J(C_2)=3\). Full equations, quotient maps, and rank certificates are documented in research/5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md and research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md, and checked by research/scripts/5_13_genus2_quotient_audit.py and research/scripts/5_13_elliptic_factor_2isogeny_descent.py.


A further denominator/squareclass descent on \(C_2\) proves that every rational point has \(\tau\in\mathbb Q^2\). The proof writes \(\tau=m/n\), shows \(n\) is a square and the squarefree part of \(m\) lies in \(\{1,2,3,6\}\), eliminates \(3,6\) by the two-squares theorem and \(2\) over \(\mathbb Q_5\). Thus \(\tau=\rho^2\), and the positive region has \(0<\rho<32\). For a point lifting through \(C_5\), the quadratic equation defining \(\tau=x+6305^2/x+13634\) also forces
\[
z_0^2=(\rho^2-1024)(\rho^2-26244).
\]
See research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md and research/scripts/5_13_c2_square_numerator_descent.py. This is an additional necessary descent, not a solution of the rational-point or lifting problem. The auxiliary genus-one quartic D0 has Jacobian rank exactly 1 by the 2-isogeny descent in research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md and research/scripts/5_13_c5_discriminant_elliptic_descent.py.


## 10. Alternative rho-model: the simultaneous D,D0 cover is X9

The square-coordinate lift
\[
D:z^2=(\rho^2-5184)^4+18720^2\rho^4
\]
and the discriminant quartic
\[
D_0:z_0^2=(\rho^2-1024)(\rho^2-26244)
\]
have a fiber product birational to the original genus-nine curve \(X_9\). The exact maps are
\[
\rho=-y/x,\quad z=W/x^2,\quad z_0=x-6305^2/x,
\]
and
\[
x=(\rho^2-13634+z_0)/2,\quad y=-x\rho,\quad W=x^2z.
\]
The algebra follows from
\[
f=x^2\tau,\qquad H=x^4((\tau-5184)^4+18720^2\tau^2),\qquad
\tau=x+6305^2/x+13634=\rho^2.
\]
Thus imposing both D and D0 is already the full \(X_9\) lift; there is no further lifting step from this simultaneous cover to \(X_9\). The original positive region corresponds to
\[
0<\rho<32,\quad z>0,\quad z_0<0.
\]
See [the exact rho-model note](5_13_X9_RHO_FIBER_PRODUCT_MODEL.md) and [map audit](scripts/5_13_X9_rho_fiber_product_map.py).


## 11. Final closure

The genus-nine cover is no longer an unresolved rational-point target for the 5/13 problem. The final proof passes to the genus-three quotient \(G_3:v^2=tQ(t)R(t)\), then to the genus-two quotient \(H\), whose rational points are completely determined using two elliptic quotients of the rank-zero curve \(E_H:y^2=x(x-25)(x+144)\). The required interval is impossible. See [the complete proof](../FIXED_RATIO_5_13_IMPOSSIBILITY.md) and [the exact audit](scripts/5_13_H2_rankzero_and_G3_points.py).
