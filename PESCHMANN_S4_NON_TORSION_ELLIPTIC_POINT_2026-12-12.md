# A non-torsion point on the s=4 elliptic quotient, and its failed lift

**Date:** 2026-12-12  
**Status:** exact rational point and reduction certificate. This proves positive Mordell-Weil rank for the elliptic quotient, but does not give a rational point on the genus-five square-value cover.

## 1. Legendre model

For (s=4),
[
c=\frac{161}{289},\qquad
d=4c^2=\frac{103684}{83521}.
]
The elliptic quotient
[
v^2=\frac{4(u-d)}{u(u-4)}
]
is birational to
[
E:\quad Y^2=X(X-1)(X-c^2)
]
under
[
X=\frac d u,\qquad
Y=\frac{d,v(u-4)}{4u}.
]
The inverse relation is
[
u=\frac dX,\qquad v=\frac{4Y}{d-4X}.
]

## 2. An explicit non-torsion rational point

The point
[
P=\left(\frac{361}{289},\frac{45144}{83521}\right)
=\left(\left(\frac{19}{17}\right)^2,
\frac{45144}{83521}\right)
]
lies on (E). Exact substitution gives
[
Y(P)^2=X(P)(X(P)-1)(X(P)-c^2)
=\frac{2037980736}{6975757441}.
]

Here is a reduction certificate that (P) is non-torsion.

The curve has good reduction at (11,13,37), and direct finite-field counts give
[
\#E(\mathbb F_{11})=16,\qquad
\#E(\mathbb F_{13})=16.
]
For each prime (\ell\ne11), the rational (\ell)-primary torsion injects under reduction at 11, so its order divides 16. The 11-primary torsion injects at 13 and is trivial. Hence the full rational torsion subgroup has order dividing 16.

Modulo 37,
[
c^2\equiv11,\qquad P\equiv(33,25).
]
Repeated addition gives
[
egin{array}{c|c}
n&nP\hline
1&(33,25)\\
2&(10,13)\\
3&(9,2)\\
4&(4,29)\\
5&(3,27)\\
6&(1,0)\\
12&O
end{array}
]
Thus the reduction of (P) has exact order 12. Since the rational torsion subgroup has order dividing 16, reduction at 37 is injective on it; a rational torsion point cannot reduce to order 12. Therefore (P) is non-torsion and
[
\boxed{\operatorname{rank}E(\mathbb Q)\ge1.}
]

## 3. The point lies in the square-(u) locus, but fails the square-(v) condition

The inverse map sends (P) to
[
u=\frac dX=\frac{103684}{104329}
=\left(\frac{322}{323}\right)^2,
\qquad
v=\frac{4Y}{d-4X}=-\frac{19}{33}.
]
Replacing (P) by (-P) changes (v) to (+19/33). Neither sign is a rational square: the prime valuations at 19, 3, and 11 are odd.

So this is a non-torsion rational point on the elliptic quotient with (u) a rational square, and therefore it lifts through the (q^2=u) map with (q=\pm322/323). But it does **not** lift to a rational point on the genus-five curve, because its required value (t^2=v) is not a rational square.

This is a concrete demonstration that the (u)-square condition alone is not the obstruction: the additional square condition on (v) is essential.

## 4. Scope

The calculation proves positive rank of the specialized elliptic quotient and exhibits a non-torsion point in its (u)-square locus. It does not determine the full Mordell-Weil group, prove rank one, or rule out other points for which both (u) and (v) are squares. In particular, it is not a solution or a nonexistence proof for the original Peschmann square-value problem.


## 5. The square-(X) condition is an isogeny-image condition

The Legendre curve has a rational 2-torsion point (T_0=(0,0)). Its 2-isogenous curve is
[
E':quad Y'^2=X'^3+2(1+\lambda)X'^2+(1-\lambda)^2X',
\qquad \lambda=c^2.
]
For the dual 2-isogeny \(\widehat\phi:E'\to E\), the standard formula is
[
X=\frac{Y'^2}{4X'^2},\qquad
Y=\frac{Y'(1-(1-\lambda)^2/X'^2)}8.
]
In particular, every point in its image has square (X)-coordinate. The converse, away from the 2-torsion exceptional points, is the usual 2-isogeny descent criterion: (X(P)in\mathbb Q^{*2}) precisely when the Kummer class of (P) for the kernel (T_0) is trivial, equivalently (P\in\widehat\phi(E'(\mathbb Q))).

For the point (P) above, write (r=19/17), so (X(P)=r^2). Solving the dual-isogeny (X)-coordinate equation gives
[
X'=2X-(1+\lambda)\pm\frac{2Y}{r}.
]
The two rational preimages have coordinates
[
P'_1=\left(\frac{180000}{83521},\frac{6840000}{1419857}\right),\qquad
P'_2=\left(\frac{18432}{83521},\frac{700416}{1419857}\right)
]
on (E'); direct substitution verifies both points, and the dual isogeny sends each to (P) (with the displayed sign convention).

Thus the first square condition is not an arbitrary extra restriction: it selects the image of a 2-isogeny. The unresolved second condition is the square condition on
[
v=\frac{4Y}{4\lambda-4X}
]
after pulling this function back to (E'). This reframes the remaining problem as rational points on a double cover of the 2-isogenous curve; it does not itself show that the cover has no non-degenerate rational points.

## 6. Finite-field certificate (explicit corrected multiples)

For clarity, the reduction of (P) modulo 37 is ((33,25)), and the successive multiples are
[
egin{array}{c|c}
n&nP\
1&(33,25)\
2&(10,13)\
3&(9,2)\
4&(4,29)\
5&(3,27)\
6&(1,0)\
7&(3,10)\
8&(4,8)\
9&(9,35)\
10&(10,24)\
11&(33,12)\
12&O.
end{array}
]
So its exact order is 12. The counts at 11 and 13 are both 16; the rational torsion order divides 16, hence this reduction proves (P) non-torsion.
