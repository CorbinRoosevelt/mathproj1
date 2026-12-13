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
