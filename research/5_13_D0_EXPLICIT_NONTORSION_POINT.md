# An explicit non-torsion point on the 5/13 discriminant quartic

The auxiliary quartic is
\[
D_0:\quad z_0^2=(\rho^2-1024)(\rho^2-26244).
\]
The exact 2-isogeny descent in [the rank-one note](5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md) proves that its Jacobian has rank one. This note supplies an explicit non-torsion rational point and records its location relative to the interval required by the 5/13 problem.

## Construction from the dual descent

On
\[
E': y^2=x^3+13634x^2+6305^2x,
\]
the dual-descent covering for squareclass \(d=97\) has the exact solution
\[
(M,e,N)=(487,113,10656754).
\]
It gives
\[
(x',y')=\left(\frac{23005393}{12769},
\frac{503414402206}{1442897}\right)\in E'(\mathbb Q).
\]
Under the dual 2-isogeny to
\[
E:y^2=x^3-6817x^2+1296^2x,
\]
the point maps by
\[
x_E=\frac{y'^2}{4x'^2},\qquad
y_E=\frac{y'(6305^2-x'^2)}{8x'^2}.
\]
The corresponding point on
\[
E_D:Y^2=X(X-1024)(X-26244),\quad X=4x_E,\quad Y=8y_E,
\]
has square X-coordinate. Its lift to \(D_0\) is
\[
\boxed{
(\rho,z_0)=
\left(\frac{10656754}{55031},
\frac{61364718669408}{3028410961}\right).
}
\]
Direct substitution verifies the quartic equation. In particular,
\[
\rho=\frac{10656754}{55031}>32,
\]
so this explicit point lies outside the interval \(0<\rho<32\) relevant to an original 5/13 solution.

## Non-torsion certificate

For the integral Weierstrass model E, direct point counting gives
\[
\#E(\mathbb F_{41})=48,\quad
\#E(\mathbb F_{43})=40,\quad
\#E(\mathbb F_{47})=48.
\]
All three are good reduction primes. The prime-to-p part of rational torsion injects under reduction at p. Applying this at the three primes shows that every rational torsion order divides 8: for any prime divisor \(\ell\), use the reductions with \(p\ne\ell\); the only possible prime is 2, with exponent at most 3.

Exact elliptic-curve addition on E gives \([8]P\ne O\) for the image P of the displayed point. Thus P is non-torsion. Since the map from \(D_0\) to E_D sends the chosen rational base point \((32,0)\) to a 2-torsion point, translating by that image does not change non-torsion status. The displayed point therefore gives an explicit non-torsion class in \(\operatorname{Jac}(D_0)(\mathbb Q)\).

The exact rational substitutions, group additions, good-reduction checks, and point counts are implemented using only the Python standard library in [the companion script](scripts/5_13_D0_explicit_nontorsion_point.py).

## The quartic's explicit Weierstrass model

There is a particularly useful birational map from (D_0) to its own Jacobian. Put
[
u=\frac1{\rho-32},\qquad v=\frac{z_0}{(\rho-32)^2}.
]
Using (32^2=1024) and (162^2=26244), the quartic becomes
[
v^2=(1+64u)(1-130u)(1+194u).
]
After the scaling
[
x=-403520u,\qquad y=-201760v,
]
this is the elliptic curve
[
oxed{G:\quad y^2=(x-6305)(x+3104)(x-2080).}
]
The inverse map is
[
\rho=32-\frac{403520}{x},\qquad
z_0=-\frac{807040y}{x^2}.
]
In particular (G) is (mathbb Q)-isomorphic to the dual curve (E') above: set (x'=x-6305), giving
[
y^2=x'(x'+4225)(x'+9409).
]
Thus the rank-one descent is directly a rank-one Mordell--Weil group for (D_0), not merely an isogenous auxiliary model.

The interval condition has a simple exact translation:
[
0<\rho<32\quad\Longleftrightarrow\quad x>12610.
]
The boundary point ((\rho,z_0)=(0,5184)) maps to ((12610,-1021410)), whose double is ((6305,0)); hence it is a point of order four. The boundary itself is excluded, but this identifies a visible torsion point on (G).

The explicit non-torsion point above maps to
[
(x,y)=\left(
-\frac{11103054560}{4447881},
-\frac{1467632247361280}{9380581029}
\right).
]
Its double has (x>12610), so it yields a rational (D_0)-point with (0<\rho<32). Explicitly,
[
\rho_2=\frac{101199560239709978450161696}
{8015100558232677473468417}.
]
This particular point does not satisfy the other necessary condition (D): substituting it into
[
Q(\rho)=(\rho^2-5184)^4+18720^2\rho^4
]
gives
[
Q(\rho_2)\equiv 29\pmod{43}
]
after reducing the rational number modulo 43. Since 29 is a nonsquare modulo 43, (Q(\rho_2)) is not a rational square. This is a concrete successful rejection by the *simultaneous* sieve, not a global obstruction.

In fact (D_0) alone has infinitely many rational points in the interval. The non-torsion point gives a non-torsion element of (G(mathbb Q)); its even multiples lie in the identity component of (G(mathbb R)), and their cyclic subgroup is dense in that real circle. Points sufficiently close to the identity have (x>12610), so infinitely many even multiples correspond to (0<\rho<32). Therefore the rank-one (D_0) condition cannot by itself reduce the problem to finitely many candidates. The genus-three square condition (D) must be imposed simultaneously.

The exact transformations, boundary torsion calculation, double-point substitution, and mod-43 obstruction are included in [the companion script](scripts/5_13_D0_explicit_nontorsion_point.py).

## Scope

This makes the rank-one elliptic group concrete, but does not determine all points of \(D_0\), and the displayed point is outside the target interval. The unresolved problem remains to combine the rank-one group with
\[
D:z^2=(\rho^2-5184)^4+18720^2\rho^4
\]
and determine whether any common rational \(\rho\) lies in \(0<\rho<32\), before imposing the C5/X9 lifting and primitive-support conditions. No impossibility conclusion follows from this point alone.
