# Exact rank-one descent for the C5 discriminant elliptic curve

**Result:** the genus-one quartic
\[
D_0:\quad z^2=(\rho^2-1024)(\rho^2-26244)
\]
has Jacobian of exact Mordell--Weil rank \(1\). The 2-isogeny descent is fully explicit and is checked by research/scripts/5_13_c5_discriminant_elliptic_descent.py.

## 1. The elliptic curve

The degree-two map
\[
D_0\longrightarrow E_D:\quad
X=\rho^2,\quad Y=\rho z
\]
lands on
\[
E_D:\quad Y^2=X(X-1024)(X-26244).
\]
The quartic \(D_0\) has rational points, for example \((32,0)\), so it is a genus-one curve with a rational base point. The map above is a degree-two morphism of genus-one curves and induces an isogeny of Jacobians. Hence
\[
\operatorname{rank}\operatorname{Jac}(D_0)(\mathbb Q)
=\operatorname{rank}E_D(\mathbb Q).
\]

Set \(X=4x,\ Y=8y\). Then \(E_D\) is \(\mathbb Q\)-isomorphic to
\[
E:\quad y^2=x^3-6817x^2+1296^2x.
\]
Its 2-isogenous curve is
\[
E':\quad y^2=x^3+13634x^2+6305^2x.
\]

## 2. The first descent image

For a curve \(y^2=x^3+ax^2+bx\), the 2-isogenous covering attached to a squareclass \(d\) is
\[
N^2=dM^4+aM^2e^2+(b/d)e^4,
\]
where \(d\) is a squarefree divisor of \(b\). The 2-isogeny rank formula is
\[
2^r=\frac{|\operatorname{Im}\alpha_E|\,|\operatorname{Im}\beta_{E'}|}{4}.
\]
These are the standard 2-isogeny descent formulas; see A. Dujella, “15.5 Rank of elliptic curves,” pp. 507–512:
https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf

Here
\[
b=1296^2=2^8 3^8,
\]
so the only candidate squareclasses are
\[
\{\pm1,\pm2,\pm3,\pm6\}.
\]
The local quartic tests give:
- \(d=2,-2\) have no primitive solution modulo \(5\);
- \(d=3,6,-3,-6\) have no primitive solution modulo \(3^8=6561\).

The remaining candidate \(d=-1\) is impossible over \(\mathbb R\): its covering equation has right side
\[
-M^4-6817M^2e^2-1296^2e^4<0
\]
for every nonzero pair \((M,e)\). The class \(d=1\) is represented by \(O\). Therefore
\[
\boxed{\operatorname{Im}\alpha_E=\{1\},\quad
|\operatorname{Im}\alpha_E|=1.}
\]

## 3. The dual descent image

Since
\[
6305=5\cdot13\cdot97,\qquad b'=6305^2,
\]
the candidates for \(\operatorname{Im}\beta_{E'}\) are
\[
\{\pm1,\pm5,\pm13,\pm65,\pm97,\pm485,\pm1261,\pm6305\}.
\]
The following 2-adic obstructions eliminate all but eight:
- \(d=5,13,485,1261\) have no primitive solution modulo \(2^9=512\);
- \(d=-5,-13,-485,-1261\) have no primitive solution modulo \(2^{10}=1024\).

The remaining classes are
\[
\{\pm1,\pm65,\pm97,\pm6305\}.
\]
All eight are genuinely represented by rational points:
- \(1\): \(O\);
- \(-1\): the rational 2-torsion point \((-4225,0)\);
- \(6305\): \((6305,1021410)\);
- \(-6305\): \((-6305,201760)\);
- \(97\): the covering solution \((M,e,N)=(487,113,10656754)\);
- \(-97\): the product of the classes \(-1\) and \(97\);
- \(65\): the product \(6305\cdot97=65\cdot97^2\);
- \(-65\): the product of \(-1\) and \(65\).

Thus
\[
\boxed{|\operatorname{Im}\beta_{E'}|=8.}
\]
The local obstructions and all rational representatives are checked exactly in the accompanying standard-library script.

## 4. Exact rank

The rank formula now gives
\[
2^r=\frac{1\cdot8}{4}=2,
\]
so
\[
\boxed{\operatorname{rank}E_D(\mathbb Q)
=\operatorname{rank}\operatorname{Jac}(D_0)(\mathbb Q)=1.}
\]

## 5. An explicit non-torsion point

The dual-descent representative for (d=97),
[
(M,e,N)=(487,113,10656754),
]
gives a point on (E')
[
(x',y')=\left(\frac{23005393}{12769},
\frac{503414402206}{1442897}\right).
]
Applying the dual 2-isogeny to (E), then (X=4x, Y=8y) to (E_D), yields the following exact point on (D_0):
[
\boxed{(\rho,z_0)=
\left(\frac{10656754}{55031},
\frac{61364718669408}{3028410961}\right).}
]
Substitution verifies the quartic equation, and
[
\rho=\frac{10656754}{55031}>32.
]
Thus this particular point lies outside the interval required by a 5/13 solution.

For completeness, this point is non-torsion. On the integral model (E), good reductions give
[
\#E(\mathbb F_{41})=48,\quad
\#E(\mathbb F_{43})=40,\quad
\#E(\mathbb F_{47})=48.
]
Using prime-to-(p) injectivity at these three primes shows that every rational torsion order divides (8). Exact addition gives ([8]P\ne O) for the corresponding point (P\in E(\mathbb Q)). Therefore (P) is non-torsion. The image of the quartic base point ((32,0)) is the 2-torsion point ((1024,0)), so translating by the base point preserves non-torsion; the displayed point gives a non-torsion class in (\operatorname{Jac}(D_0)(\mathbb Q)).

All substitutions, group additions, and point counts are checked in [the explicit-point script](scripts/5_13_D0_explicit_nontorsion_point.py).

## 6. Direct model for the quartic

The quartic is itself birational to
\[
G:y^2=(x-6305)(x+3104)(x-2080),
\]
under
\[
x=-\frac{403520}{\rho-32},\quad
y=-\frac{201760z_0}{(\rho-32)^2}.
\]
This is the dual curve (E') after the translation (x'=x-6305). In particular (operatorname{Jac}(D_0)cong E') over (mathbb Q), and the target interval (0<\rho<32) is exactly (x>12610). The full inverse and an explicit interval-point sieve are recorded in [the direct-model note](5_13_D0_EXPLICIT_NONTORSION_POINT.md).

## 7. Scope

This determines the rank of the auxiliary genus-one curve \(D_0\) and gives its direct Weierstrass model. The simultaneous fiber product of \(D_0\) with
\[
D:\quad z^2=(\rho^2-5184)^4+18720^2\rho^4
\]
is birational to the full genus-nine curve \(X_9\), as shown in [the rho-model note](5_13_X9_RHO_FIBER_PRODUCT_MODEL.md). The rank-one result supplies the \(E_0\) quotient group for a Mordell--Weil sieve on \(X_9\); it does not determine the rational points in the required real region or prove impossibility.
