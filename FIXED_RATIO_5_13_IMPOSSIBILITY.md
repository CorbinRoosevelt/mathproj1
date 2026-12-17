# Fixed ratio 5/13 is impossible

**Theorem.** There is no positive integer solution to
\[
U^2+V^2=k^2,\qquad
x^2=169U^2+25V^2,\qquad
y^2=25U^2+169V^2,
\]
with \(\gcd(U,V)=1\) and \(U,V\) of opposite parity. Consequently no perfect cuboid has edge-to-space-diagonal ratio \(5/13\).

The proof uses the previously established square-coordinate descent on the genus-two quotient, then a new genus-two-to-elliptic quotient whose elliptic curve has rank zero. In particular, the forced prime-support condition and all primitive-factor refinements are no longer needed: the simultaneous rational-point obstruction is stronger.

## 1. The two necessary square conditions

A hypothetical positive solution gives a rational point on
\[
C_2:\quad v^2=\tau\bigl((\tau-5184)^4+18720^2\tau^2\bigr),
\qquad 0<\tau<1024.
\]
The square-numerator descent proves that every rational point on \(C_2\) has \(\tau\) a rational square. Write
\[
\tau=\rho^2,\qquad 0<\rho<32,\qquad z=v/\rho.
\]
Then
\[
z^2=Q(\rho^2),\qquad
Q(t)=(t-5184)^4+18720^2t^2.
\tag{1}
\]

The original genus-five lift has
\[
\tau=x+\frac{6305^2}{x}+13634.
\]
Since \(x\) is rational, the discriminant of its quadratic equation is a rational square. With \(\tau=\rho^2\), this gives a rational \(z_0\) satisfying
\[
z_0^2=(\rho^2-1024)(\rho^2-26244).
\tag{2}
\]
Set \(t=\rho^2\) and \(\eta=zz_0\). Equations (1) and (2) imply the rational point
\[
G:\quad \eta^2=Q(t)R(t),\qquad
R(t)=(t-1024)(t-26244),
\tag{3}
\]
with
\[
0<t<1024.
\]
We prove that (3) has no rational point in this interval.

## 2. A reciprocal involution and its elliptic quotient

Put
\[
a=5184,\qquad b=18720.
\]
The identities
\[
Q(a^2/t)=\frac{a^4}{t^4}Q(t),\qquad
R(a^2/t)=\frac{a^2}{t^2}R(t)
\]
show that the genus-two curve \(G\) has the rational involution
\[
(t,\eta)\longmapsto
\left(\frac{a^2}{t},\frac{a^3\eta}{t^3}\right).
\]
Its invariant functions are
\[
s=t+\frac{a^2}{t},\qquad
w=\frac{\eta(t+a)}{t^2}.
\]
Writing \(c=27268=1024+26244\), we have
\[
Q(t)=t^2\bigl((s-2a)^2+b^2\bigr),\qquad
R(t)=t(s-c),\qquad
\frac{(t+a)^2}{t}=s+2a.
\]
Therefore the quotient is the genus-one quartic
\[
w^2=(s+2a)(s-c)\bigl((s-2a)^2+b^2\bigr).
\tag{4}
\]

Set
\[
u=s+2a,\qquad c_1=c+2a=37636,\qquad d_1=4a=20736.
\]
Then (4) becomes
\[
w^2=u(u-c_1)\bigl((u-d_1)^2+b^2\bigr).
\tag{5}
\]
For \(u\ne0\), put
\[
X=-\frac1u,\qquad Y=\frac{w}{u^2}.
\]
Equation (5) is equivalent to
\[
Y^2=(1+c_1X)\bigl((1+d_1X)^2+b^2X^2\bigr).
\tag{6}
\]

The cubic on the right has leading coefficient
\[
c_1(d_1^2+b^2)=5419584^2.
\]
After the scaling
\[
x_1=5419584^2X,\qquad y_1=5419584^2Y
\]
and translation \(x=x_1+780420096\), equation (6) becomes
\[
\boxed{E:\quad y^2=x^3+704545920^2x.}
\tag{7}
\]
The full coefficient calculation is checked in [the exact certificate](scripts/5_13_G2_rankzero_obstruction.py).

Most importantly, the elliptic \(x\)-coordinate is
\[
\boxed{x=780420096\left(1-\frac{37636}{u}\right).}
\tag{8}
\]

## 3. The elliptic curve has rank zero and exactly two rational points

Scaling (7) by \(x=704545920^2X_0\), \(y=704545920^3Y_0\) gives
\[
E_0:\quad Y_0^2=X_0^3+X_0.
\tag{9}
\]
Its 2-isogenous curve is
\[
E_0':\quad Y_0^2=X_0^3-4X_0.
\]
For the standard 2-isogeny Kummer maps:
- the image for \(E_0\) has size \(1\). Its only possible squareclasses are \(\pm1\), and the real equation \(X_0(X_0^2+1)\ge0\) forces \(X_0\ge0\), excluding \(-1\);
- the image for \(E_0'\) has size \(4\), since its four possible classes \(1,-1,2,-2\) are represented by \(O,(0,0),(2,0),(-2,0)\), respectively.

The rank formula gives
\[
2^r=\frac{|\operatorname{Im}\alpha_{E_0}|
|\operatorname{Im}\alpha_{E_0'}|}{4}
=\frac{1\cdot4}{4}=1,
\]
so
\[
\operatorname{rank}E_0(\mathbb Q)=0.
\]

For completeness, the torsion subgroup is exactly
\[
E_0(\mathbb Q)=\{O,(0,0)\}.
\]
Indeed, direct counts give
\[
\#E_0(\mathbb F_3)=\#E_0(\mathbb F_5)=4,
\]
so good reduction bounds the rational torsion order by \(4\). There is only one nonzero rational 2-torsion point. A rational point \(P=(X_0,Y_0)\) with \(2P=(0,0)\) would satisfy
\[
X_0(2P)=\frac{(X_0^2-1)^2}{4X_0(X_0^2+1)}=0,
\]
hence \(X_0=\pm1\). These require \(Y_0^2=2\) or \(-2\), neither possible over \(\mathbb Q\). Thus there is no point of order \(4\), and the torsion subgroup has order \(2\).

## 4. The required real interval maps to a forbidden elliptic coordinate

For a hypothetical solution, \(0<t<1024\). Since
\[
R(t)=(t-1024)(t-26244)>0
\]
and
\[
u=s+2a=\frac{(t+a)^2}{t},
\qquad
u-37636=\frac{R(t)}t,
\]
we have \(u>37636\). Formula (8) therefore gives
\[
\boxed{0<x<780420096.}
\]
In particular the image is a finite rational point of \(E\) with strictly positive \(x\)-coordinate.

But (7) is isomorphic over \(\mathbb Q\) to (9), whose only rational points are \(O\) and \((0,0)\). Neither has a finite positive \(x\)-coordinate. This is a contradiction.

Therefore the simultaneous curve (3) has no rational point with \(0<t<1024\). Tracing back the necessary maps proves that the original 5/13 simultaneous-square system has no positive integer solution.

\[
\boxed{\text{The fixed ratio }5/13\text{ is impossible.}}
\]

## 5. Scope

This closes the exceptional denominator \(13\) in the numerator-\(5\) fixed-ratio family. Combined with the elementary square-gap argument for all other denominators, every feasible reduced ratio \(5/n\) is excluded.

The result is only about this fixed edge-to-space-diagonal ratio. It does not solve the unrestricted perfect-cuboid problem.

**Independent audit files:** [exact quotient/map and rank-zero script](scripts/5_13_G2_rankzero_obstruction.py); [square-coordinate descent](5_13_C2_SQUARE_NUMERATOR_DESCENT.md); [rho-model identification](5_13_X9_RHO_FIBER_PRODUCT_MODEL.md).