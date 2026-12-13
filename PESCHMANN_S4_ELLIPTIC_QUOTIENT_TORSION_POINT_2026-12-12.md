# Peschmann specialisation s=4: the elliptic quotient's 4-torsion gives only the degenerate square point

**Date:** 2026-12-12  
**Status:** exact rational-point calculation; not a non-degenerate point and not a perfect-cuboid construction.

## 1. The genus-five cover and its elliptic quotient

For (s=a/b=4), the normalised coefficient is
[
c=\frac{161}{289},\qquad d=4c^2=\frac{103684}{83521}.
]
The genus-five cover associated with the square-value condition is
[
t^4=\frac{4(q^2-d)}{q^2(q^2-4)}. \tag{1}
]
Writing (u=q^2) and (v=t^2) gives its quotient
[
v^2=\frac{4(u-d)}{u(u-4)}. \tag{2}
]
This is a genus-one curve. Set (X=1/u) and (Z=v(1-4X)). Then
[
Z^2=4X(1-dX)(1-4X).
]
With (x=4dX) and (y=2dZ), this becomes the elliptic curve
[
\mathcal E_d:\quad y^2=x(x-4)(x-d). \tag{3}
]
The inverse coordinate relation is
[
u=\frac{4d}{x},\qquad
v=\frac{y}{2(d-x)}.
]

## 2. An explicit rational point of order four

For this specialisation,
[
d=\left(\frac{322}{289}\right)^2,
\qquad
4-d=\left(\frac{480}{289}\right)^2.
]
The point
[
R=\left(\frac{2116}{289},\frac{1015680}{83521}\right)
\in\mathcal E_d(\mathbb Q)
]
satisfies, by the elliptic-curve group law,
[
2R=(4,0).
]
Thus (R) has exact order four. Its negative maps under (2) to
[
(u,v)=\left(\frac{196}{289},1\right).
]
Consequently (1) has the rational points
[
(q,t)=\left(\pm\frac{14}{17},\pm1\right)
]
(with the signs independent).

This is a genuine rational point on the affine genus-five equation, but it is the *degenerate* square-value (t^2=f(P)=1), which is excluded in Peschmann's bridge from the elliptic curve to a non-degenerate point on the genus-three curve.

## 3. The corresponding point on Peschmann's elliptic curve

Under the reconstruction
[
x_A=q^2-2,\qquad
y_A=\frac{t^2(x_A^2-4)}2,
]
the point (q=14/17,t=1) gives
[
P_0=\left(-\frac{382}{289},-\frac{94080}{83521}\right)
\in E_A(\mathbb Q),
\quad
E_A:\ y^2=(x+A)(x-2)(x+2),
\quad A=\frac{63358}{83521}.
]
Direct substitution verifies the curve equation, and exact doubling gives
[
2P_0=(2,0).
]
Hence (P_0) has order four. Moreover
[
f(P_0)=\frac{2y_A}{x_A^2-4}=1.
]
So this point does not contradict Theorem 6.2, whose hypothesis explicitly requires a **non-torsion** point, nor Corollary 5.2, which excludes (f(P)=1).

## 4. What this calculation establishes

It identifies a concrete source of a rational point on the genus-five cover at (s=4): the rational 4-torsion on the elliptic quotient. That point is exactly the forbidden degenerate value, not a solution to the square-value problem relevant to a perfect cuboid.

The useful distinction is therefore:
- rational points on the genus-five cover do exist;
- the explicit points above all have (t^2=1);
- the unresolved task is to find or rule out points with (t^2\ne1), together with the other non-degeneracy conditions.

No claim is made here that these are the only rational points on the genus-five curve or on its elliptic quotient.


## 5. Completing the (t^2=1) fibre: there are two (q^2)-values

The preceding section listed the points arising from one pair of halves of the 2-torsion point. In fact the entire (t^2=1) fibre can be solved directly, without the elliptic group law.

Set (u=q^2) in (1) and impose (t^4=1). Then
[
u(u-4)=4(u-d),
]
so
[
u^2-8u+4d=0,qquad
u=4\pm2\sqrt{4-d}.
]
Since
[
\sqrt{4-d}=\frac{480}{289},
]
the two roots are
[
u=4\pm\frac{960}{289}
=\frac{2116}{289}=\left(\frac{46}{17}\right)^2,
\quad
\frac{196}{289}=\left(\frac{14}{17}\right)^2.
]
Therefore the complete rational fibre with (t^2=1) consists of exactly
[
(q,t)=\left(\pm\frac{14}{17},\pm1\right),
\qquad
\left(\pm\frac{46}{17},\pm1\right),
]
with independent signs. There are eight such affine rational points. This is an exact statement about the (t^2=1) fibre only; it does not classify the other rational points of the genus-five curve.

The second pair is visible on the elliptic quotient at
[
(X,Y)=\left(\frac{49}{289},\pm\frac{11760}{83521}\right)
]
in the Legendre model (Y^2=X(X-1)(X-c^2)). Under the quotient map it gives (u=2116/289) and (v=\pm1); the sign (v=1) lifts to rational (t=\pm1), while (v=-1) does not lift over (mathbb Q).
