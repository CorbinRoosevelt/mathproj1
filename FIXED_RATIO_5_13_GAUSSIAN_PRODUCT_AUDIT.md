# Fixed ratio 5/13 — strengthened Gaussian product constraint

**Status: proved necessary condition; no impossibility conclusion.**

This note strengthens the Entry 32 consequence (36\mid AB) to (72\mid AB), by using both the sum and difference of the two primitive Pythagorean representations of the same hypotenuse.

## Setup retained from the exact reduction

A hypothetical (5/13) cuboid gives positive coprime (U,V) of opposite parity and
\[
U^2+V^2=k^2,\qquad
x^2=169U^2+25V^2,\qquad y^2=25U^2+169V^2.
\]
The paired Gaussian argument already established
\[
R=(x+y)/2,\quad S=(x-y)/2,\quad
R^2+S^2=97k^2,\quad RS=36(U^2-V^2),
\]
and
\[
R+iS=\varepsilon(9+4i)(A+iB)
\quad\hbox{or}\quad
R+iS=\varepsilon(9-4i)(A+iB),
\]
where \(\varepsilon\in\{\pm1,\pm i\}\), and
\[
A=m^2-n^2,\quad B=2mn,\quad A^2+B^2=k^2,
\quad \gcd(A,B)=1,\quad A\text{ odd},\quad 4\mid B.
\]
By changing the signs/order of the Gaussian parameters, take \(A,B>0\).

## Exact unit/conjugate audit

For the (9+4i) choice,
\[
(9+4i)(A+iB)=(9A-4B)+i(4A+9B),
\]
so the product of real and imaginary coordinates is
\[
36(A^2-B^2)+65AB.
\]
For the (9-4i) choice,
\[
(9-4i)(A+iB)=(9A+4B)+i(-4A+9B),
\]
and that coordinate product is
\[
-36(A^2-B^2)+65AB.
\]
Multiplication by \(\pm1\) leaves the coordinate product unchanged; multiplication by \(\pm i\) negates it. Consequently there are signs \(\tau,\delta\in\{\pm1\}\) such that
\[
36(U^2-V^2)=RS
=36\tau(A^2-B^2)+65\delta AB.
\tag{1}
\]
The two signs are independent across the four conjugate/unit possibilities.

But the two triples have the same hypotenuse:
\[
U^2+V^2=A^2+B^2=k^2.
\tag{2}
\]
Adding (1), after division by 36, to (2), and dividing by two, gives
\[
U^2=
\begin{cases}
A^2+\delta\,65AB/72,&\tau=1,\\
B^2+\delta\,65AB/72,&\tau=-1.
\end{cases}
\]
The left side and the displayed base square are integers. Since \(\gcd(65,72)=1\), this forces
\[
\boxed{72\mid AB.}
\tag{3}
\]
This argument covers every Gaussian unit and both conjugate choices; it does not depend on which of \(U,V\) is even.

Because \(A\) is odd, \(B\) is even, and \(\gcd(A,B)=1\), (3) has exactly two forms:
\[
\boxed{\text{I. }A=9a,\ B=8b,\quad \gcd(a,b)=1,\ 3\nmid b;}
\]
or
\[
\boxed{\text{II. }A=a,\ B=72b,\quad \gcd(a,b)=1,\ 3\nmid a;}
\]
Here \(a,b\) are positive integers; in Case I, \(a\) is odd and \(b\) is unrestricted in parity, while in Case II, \(a\) is odd.

## Resulting pair of square factorizations

Put \(T=\delta\,65AB/72\). Equation (1) together with (2) says that, in one of the two possible assignments,
\[
\{U^2,V^2\}
=\{A^2+T,\ B^2-T\}
\quad\hbox{or}\quad
\{B^2+T,\ A^2-T\}.
\tag{4}
\]
Thus the two expressions on the right are both integer squares.

In Case I, \(T=\delta 65ab\), so the two expressions are
\[
81a^2+\delta65ab=a(81a+\delta65b),
\]
\[
64b^2-\delta65ab=b(64b-\delta65a).
\tag{5}
\]
In Case II, \(T=\delta65ab\) again, and they are
\[
a^2+\delta65ab=a(a+\delta65b),
\]
\[
5184b^2-\delta65ab=b(5184b-\delta65a).
\tag{6}
\]
In each displayed product, the gcd of the two factors divides 65:
\[
\gcd(a,81a\pm65b)\mid65,\quad
\gcd(b,64b\mp65a)\mid65,
\]
and similarly with 81,64 replaced by 1,5184 in Case II. This follows from \(\gcd(a,b)=1\) and \(\gcd(65,81)=\gcd(65,64)=\gcd(65,5184)=1\). Hence each square product has a common squarefree factor supported only on \(5,13\).

## Local 2-adic and 3-adic refinements

Write the two square products in either normal form as
\[
P=aL_1,\qquad Q=bL_2,
\]
where
\[
(L_1,L_2)=
\begin{cases}
(81a+\delta65b,\ 64b-\delta65a),&\text{Case I},\\
(a+\delta65b,\ 5184b-\delta65a),&\text{Case II}.
\end{cases}
\]
Both \(P\) and \(Q\) are integer squares, \(a\) is odd, and \(\delta=\pm1\).

**At 2.** If \(b\) is even, then \(P\) is odd and \(P\equiv a(a+\delta b)\pmod8\). Since an odd square is \(1\bmod8\), \(8\mid b\). Also \(L_2\) is odd, so \(v_2(Q)=v_2(b)\) is even; hence \(16\mid b\). If \(b\) is odd, then \(Q\equiv-\delta ab\pmod8\), so \(\delta ab\equiv-1\pmod8\). This forces \(L_1\equiv0\pmod8\). Since \(a\) is odd and \(P=aL_1\) is a square, \(v_2(L_1)\) is even; hence \(16\mid L_1\). Thus the exact necessary alternative is
\[
\boxed{2\mid b\Rightarrow16\mid b;\qquad
2\nmid b\Rightarrow16\mid L_1.}
\]

**At 3.** In Case I, \(3\nmid b\). If \(3\mid a\), then \(L_1\) is a 3-adic unit and \(P=aL_1\) square forces \(9\mid a\). If \(3\nmid a\), the condition that \(P\) be a square modulo 3 gives \(2\delta ab\equiv1\pmod3\), which makes \(3\mid L_2\); then \(Q=bL_2\) square forces \(9\mid L_2\). Hence
\[
\boxed{\text{Case I: }9\mid a\quad\text{or}\quad
9\mid(64b-\delta65a).}
\]
In Case II, \(3\nmid a\). If \(3\mid b\), then \(L_2\) is a 3-adic unit and \(Q=bL_2\) square forces \(9\mid b\). If \(3\nmid b\), the condition that \(Q\) be a square modulo 3 makes \(3\mid L_1\), and \(P=aL_1\) square forces \(9\mid L_1\). Thus
\[
\boxed{\text{Case II: }9\mid b\quad\text{or}\quad
9\mid(a+\delta65b).}
\]
These are exact valuation consequences, not merely checks modulo \(8\) or \(9\). They narrow the normal forms but do not eliminate either one.

## A shared genus-one curve after the squarefree split

Let \(d\) be the common squarefree part of \(a,L_1\), and \(e\) the common squarefree part of \(b,L_2\). Since the factor gcds divide \(65\),
\[
d,e\in\{1,5,13,65\},\qquad \gcd(d,e)=1,
\]
and write
\[
a=dr^2,\quad L_1=ds^2,\qquad
b=eu^2,\quad L_2=ev^2.
\]
The linear identities defining \(L_1,L_2\) give, in Case I,
\[
d(s^2-81r^2)=\delta65e u^2,\qquad
e(64u^2-v^2)=\delta65d r^2,
\]
and, in Case II,
\[
d(s^2-r^2)=\delta65e u^2,\qquad
e(5184u^2-v^2)=\delta65d r^2.
\]
Multiplication cancels \(d,e,\delta\) and yields
\[
(s^2-81r^2)(64u^2-v^2)=65^2r^2u^2
\tag{7-I}
\]
or
\[
(s^2-r^2)(5184u^2-v^2)=65^2r^2u^2.
\tag{7-II}
\]
With \(X=s/r\) and \(Y=v/u\), these become
\[
(X^2-81)(64-Y^2)=4225
\]
and
\[
(X^2-1)(5184-Y^2)=4225.
\]
Consequently, setting \(Z=Y(X^2-81)\) in Case I and \(Z=Y(X^2-1)\) in Case II gives the genus-one quartics
\[
C_I:\quad Z^2=(X^2-81)(64X^2-9409),
\]
\[
C_{II}:\quad Z^2=(X^2-1)(5184X^2-9409).
\]
Each has a rational boundary point: respectively \((X,Z)=(97/8,0)\) and \((97/72,0)\).

### Their common Jacobian (exact invariant calculation)

For a binary quartic \(f(X,1)=\alpha X^4+\gamma X^2+\eta\), use
\[
I=12\alpha\eta+\gamma^2,\qquad
J=72\alpha\gamma\eta-2\gamma^3,
\]
whose Jacobian model is \(y^2=x^3-27Ix-27J\).

For \(C_I\), \((\alpha,\gamma,\eta)=(64,-14593,81\cdot9409)\); for \(C_{II}\), \((5184,-14593,9409)\). Both give exactly
\[
I=798270721,\qquad J=-45033693502462.
\]
Thus both quartics have the same Jacobian
\[
E_*:\quad y^2=x^3-21553309467x+1215909724566474
\]
\[
\phantom{E_*:}\quad=(x-87558)(x-81933)(x+169491).
\]
This common Jacobian is a useful structural compression of the two Gaussian normal forms. It does **not** by itself exclude either case.

### Torsion and positive rank of the product-curve Jacobian (proved)

The points
\[
P=(49533,16426800),\qquad Q=(125583,22130550)
\]
lie on \(E_*\), and direct group-law calculation gives
\[
2P=2Q=(87558,0).
\]
Together with the three nonzero rational 2-torsion points and \(O\), these give eight distinct rational torsion points. The cubic has good reduction at \(7,11\), with
\[
\#E_*(\mathbb F_7)=\#E_*(\mathbb F_{11})=8.
\]
The reduction bound therefore shows
\[
\boxed{\#E_*(\mathbb Q)_{\rm tors}=8.}
\]

There is also a non-torsion point on the isomorphic model
\[
E_1:\quad y^2=x(x+625)(x+28561)
=x^3+29186x^2+17850625x.
\]
The isomorphism to \(E_*\) is \(x_*=9x+87558,\ y_*=27y\). The point
\[
P_1=(291785,165324510)
\]
lies on \(E_1\). Its ordinate factors as
\[
165324510=2\cdot3^3\cdot5\cdot13\cdot19\cdot37\cdot67.
\]
After the integral short-model change \(X=9x+3\cdot29186,\ Y=27y\), the discriminant is
\[
3^{12}\cdot2^{14}\cdot3^4\cdot5^8\cdot13^8\cdot97^2,
\]
which has no factors \(19,37,67\). Thus \(Y^2\) does not divide the short-model discriminant, and Lutz--Nagell proves \(P_1\) is non-torsion. Hence
\[
\boxed{\operatorname{rank}E_*(\mathbb Q)\ge1.}
\]
In particular, the product-only genus-one curves \(C_I,C_{II}\) have infinitely many rational points; the product equation alone cannot give a finite-point obstruction. The separate squarefree equations must be retained.

This is a new exact reduction of the two Gaussian branches to two pairs of square products with gcd supported on \(\{5,13\}\). It is **not yet** a contradiction: neither Case I nor Case II has been eliminated, and the signs/assignment in (4) must be retained in any further descent.

## Retaining both squarefree equations: a second common Jacobian and a local sieve

The product equations above lose the ratio \(e/d\). Retain it. With
\[
a=dr^2,\quad L_1=ds^2,\qquad b=eu^2,\quad L_2=ev^2,
\]
where \(d,e\in\{1,5,13,65\}\) and \(\gcd(d,e)=1\), the full equations are intersections of two quadrics in \(\mathbb P^3\).

In Case I they are
\[
d s^2-81d r^2-\delta65e u^2=0,\qquad
e v^2-64e u^2+\delta65d r^2=0.
\tag{8-I}
\]
In Case II they are
\[
d s^2-d r^2-\delta65e u^2=0,\qquad
e v^2-5184e u^2+\delta65d r^2=0.
\tag{8-II}
\]
For \(t=\delta65e/d\) and \(q=\delta65d/e\), one has \(tq=4225\). Dividing the two quadrics by \(d,e\), their pencil determinants, up to a nonzero square factor, are
\[
f_I(\lambda,\mu)=\lambda\mu(-81\lambda+q\mu)(-t\lambda-64\mu),
\]
\[
f_{II}(\lambda,\mu)=\lambda\mu(-\lambda+q\mu)(-t\lambda-5184\mu).
\]
Expanding either quartic gives coefficients \((0,B_1,959,D_1,0)\), with
\[
B_1D_1=-5184tq=-5184\cdot4225.
\]
Therefore both binary quartics have the same invariants
\[
I=66626881,\qquad J=-190803562558.
\]
Their common Jacobian is
\[
E_{\rm cov}:\quad y^2=x^3-1798925787x+5151696189066
=(x-40902)(x-2877)(x+43779).
\]
Under the rational scaling \(x_*=9x+40902,\ y_*=27y\), this is isomorphic to the simpler integral model
\[
\boxed{E_0:\quad y^2=x(x+65^2)(x+97^2).}
\]
The pencil invariants above are the exact common-Jacobian calculation. In fact, a separate 2-isogeny descent proves \(\operatorname{rank}E_0(\mathbb Q)=1\), as detailed below.

The torsion subgroup of \(E_0(\mathbb Q)\) is exactly of order \(8\). The points
\[
P_0=(6305,1021410),\qquad Q_0=(-6305,201760)
\]
lie on \(E_0\), and direct group-law calculation gives
\[
2P_0=2Q_0=(0,0).
\]
Together with the other two nonzero rational 2-torsion points \((-4225,0),(-9409,0)\) and \(O\), these give eight distinct torsion points. The discriminant is
\[
2^{16}\cdot3^8\cdot5^4\cdot13^4\cdot97^4,
\]
so \(7,11\) are good primes; direct counts give
\[
\#E_0(\mathbb F_7)=\#E_0(\mathbb F_{11})=8.
\]
Reduction bounds the rational torsion by \(8\), proving the claim. No rank assertion is made.

### Compatibility with the original \((d_0,d'_0)\) branches

The old squarefree parameter \(d_0=1\) in the \(U\)-factorization forces \(5\nmid U\), but the reason uses \(\gcd(U,k)=1\), not merely the squarefree kernel. Indeed, \(6U=r_0s_0\) and \(5k=s_0^2-r_0^2\). If \(5\mid U\), then one of \(r_0,s_0\) is divisible by \(5\); the difference congruence forces the other to be divisible by \(5\) as well. Then \(25\mid s_0^2-r_0^2=5k\), so \(5\mid k\), contradicting \(\gcd(U,k)=1\). Similarly \(d'_0=1\Rightarrow5\nmid V\).

Consequently the original \((1,1)\) branch has \(5\nmid U,V\). The modulo-\(25\) contradiction below now eliminates that entire branch, so its conditional reduction to the new pair \((d,e)=(1,1)\) is moot. The asymmetric original branches \((1,5)\) and \((5,1)\) remain.

### Modulo-\(25\) elimination of the original \((d_0,d'_0)=(1,1)\) branch (proved)

Assume \(d_0=d'_0=1\). The preceding argument gives \(5\nmid U,V\). Since \(U^2+V^2=k^2\), reducing modulo \(5\) shows the two unit squares must be \(1\) and \(4\), so \(5\mid k\).

The first paired factorization has
\[
6U=r_0s_0,\qquad 5k=s_0^2-r_0^2.
\]
As \(5\nmid r_0s_0\) and \(25\mid5k\), one has
\[
(s_0/r_0)^2\equiv1\pmod{25},
\]
hence \(s_0\equiv\pm r_0\pmod{25}\). Therefore
\[
U\equiv\pm r_0^2/6\pmod{25}.
\]
The second paired factorization similarly gives \(V\equiv\pm u_0^2/6\pmod{25}\). Taking the ratio, and using that \(-1\equiv7^2\pmod{25}\), proves that \(U/V\) is a square modulo \(25\).

But \(25\mid k^2\) and \(U^2+V^2=k^2\) imply
\[
(U/V)^2\equiv-1\pmod{25}.
\]
The only roots of \(-1\) modulo \(25\) are \(7,18\), neither of which is a square modulo \(25\) (the unit squares are \(1,4,6,9,11,14,16,19,21,24\)). Contradiction. Thus
\[
\boxed{(d_0,d'_0)=(1,1)\text{ is impossible}.}
\]
This leaves only the original asymmetric branches \((1,5)\) and \((5,1)\).

### The asymmetric original branches force one new squarefree part to contain \(5\)

Write the two linear factors uniformly as
\[
L_1=\alpha a+65\delta b,\qquad L_2=\beta b-65\delta a,
\]
where \((\alpha,\beta)=(81,64)\) in Case I and \((1,5184)\) in Case II. In either case \(\alpha\equiv1\pmod5\) and \(\beta\equiv-1\pmod5\).

If the original branch is \((d_0,d'_0)=(1,5)\), then \(U\) is a 5-adic unit and \(5\mid V\). If \(U^2=aL_1\), then \(a,L_1\) are units; because \(V^2=bL_2\) is divisible by \(25\), both \(b,L_2\) are divisible by \(5\). Moreover, \(L_2=\beta b-65\delta a\) with \(a\) a unit: if \(v_5(b)\ge2\), then \(v_5(L_2)=1\); if \(v_5(b)=1\), the evenness of \(v_5(bL_2)=v_5(V^2)\) forces \(v_5(L_2)\) odd. Thus \(v_5(b)\) and \(v_5(L_2)\) are both odd, so \(5\mid e\). If instead \(U^2=bL_2\) and \(V^2=aL_1\), the same argument with \(L_1=\alpha a+65\delta b\) shows \(5\mid d\).

The branch \((d_0,d'_0)=(5,1)\) is symmetric: \(5\mid U\), \(V\) is a unit, and the new squarefree part attached to \(U^2\) must contain \(5\). Consequently, in either surviving asymmetric original branch, at least one of \(d,e\) is divisible by \(5\). This removes \((d,e)=(1,1)\) from the five local survivors, leaving exactly
\[
\boxed{(1,65),\ (5,13),\ (13,5),\ (65,1).}
\]
The assignment of which entry contains \(5\) depends on the Gaussian sign \(\tau\) and on which original asymmetric branch is taken; no one of these four pairs is yet eliminated.

### Exact rank of the full-cover Jacobian: \(\operatorname{rank}E_0=1\) (proved)

Write
\[
E_0:\ y^2=x(x^2+Ax+B),\quad A=13634,\quad B=6305^2.
\]
Its 2-isogenous curve is
\[
E_0':\ y^2=x(x^2-27268x+5184^2)
=x(x-1024)(x-26244).
\]
For the standard 2-isogeny descent maps \(\alpha_E,\alpha_{E'}\), a squareclass \(d\) in either image must make the quartic
\[
N^2=d\,u^4+A_Eu^2v^2+(B_E/d)v^4
\tag{9}
\]
have a rational point.

For \(E_0\), the candidates are the signed squarefree divisors of \(B\):
\[
d\in\{\pm1,\pm5,\pm13,\pm65,\pm97,\pm485,\pm1261,\pm6305\}.
\]
Exact projective residue enumeration in the two charts \(u=1\) and \(v=1\) gives no square value modulo \(32\) for \(d=5,13,485,1261\), and no square value modulo \(64\) for \(d=-5,-13,-485,-1261\). Thus
\[
|\alpha_{E_0}(E_0(\mathbb Q))|\le8.
\]

For \(E_0'\), the real locus has \(x\ge0\), so only \(d=1,2,3,6\) can occur. Modulo \(5\), the projective quartic values for \(d=2\) and \(d=3\) are contained in \(\{2,3\}\), which are nonsquares. Modulo \(13\), the projective quartic values for \(d=6\) are contained in \(\{2,5,6,7,8\}\), also all nonsquares. Since \(d=1\) occurs, this proves
\[
|\alpha_{E_0'}(E_0'(\mathbb Q))|=1.
\]
The standard 2-isogeny rank formula
\[
2^{\operatorname{rank}E_0(\mathbb Q)}
=\frac{|\alpha_{E_0}(E_0(\mathbb Q))|\,
|\alpha_{E_0'}(E_0'(\mathbb Q))|}{4}
\]
therefore gives \(\operatorname{rank}E_0(\mathbb Q)\le1\).

There is an explicit non-torsion point. The exact identity
\[
65(2212)^4+13634(2212)^2(67)^2+611585(67)^4
=(43219737)^2
\]
gives
\[
P=\left(\frac{318041360}{4489},
\frac{6214133785860}{300763}\right)\in E_0(\mathbb Q).
\]
Its \(x\)-coordinate is not one of the torsion \(x\)-coordinates \(0,-4225,-9409,6305,-6305\), so \(P\) is non-torsion. Hence
\[
\boxed{\operatorname{rank}E_0(\mathbb Q)=1.}
\]
All finite quartic residue checks and the explicit point identity are reproducible in research/scripts/5_13_E0_isogeny_descent.py.

### Explicit rational boundary points on the four remaining coverings

For the four surviving pairs, both \(65e/d\) and \(65d/e\) are rational squares:
\[
\begin{array}{c|cc}
(d,e)&65e/d&65d/e\\ \hline
(1,65)&4225&1\\
(5,13)&169&25\\
(13,5)&25&169\\
(65,1)&1&4225
\end{array}
\]
In either Case I or Case II, for sign \(\delta=+1\) the point \(r=0,u=1\) gives \(s^2=65e/d\) and \(v^2=64\) or \(5184\). For sign \(\delta=-1\), the point \(u=0,r=1\) gives \(s^2=81\) or \(1\), and \(v^2=65d/e\). Thus every one of the four remaining genus-one coverings has a rational boundary point. Since its Jacobian \(E_0\) has rank one, each covering has infinitely many rational points. The unresolved condition is not rational-point existence on these curves, but the original positivity, primitive-factor, and divisibility constraints.

### Finite local elimination among the squarefree pairs (computationally verified)

For each of the nine ordered coprime pairs
\[
(d,e)\in\{(1,1),(1,5),(1,13),(1,65),(5,1),(5,13),(13,1),(13,5),(65,1)\}
\]
and both signs \(\delta\), I tested the full projective two-quadric system (8-I) and (8-II). The pencil quartics have four distinct roots: the only possible collision of the two finite nonzero roots would require \(tq=-5184\), whereas \(tq=4225\). Thus these are smooth genus-one intersections of two quadrics. A \(p\)-adic point gives a primitive projective solution. If \(p\mid r,u\), the two equations and squarefreeness of \(d,e\) force \(p\mid s,v\) as well, contradicting primitiveness. Hence at least one of \(r,u\) is a unit, and the two charts \(r=1\) and \(u=1\) are exhaustive.

Exact residue enumeration modulo \(2^5=32\) and \(97^2=9409\) shows that, for **each** of the two cases and **each** sign, the four pairs
\[
(1,5),\ (1,13),\ (5,1),\ (13,1)
\]
have no projective solution at either modulus. Thus only
\[
\boxed{(d,e)\in\{(1,1),(1,65),(5,13),(13,5),(65,1)\}}
\]
survive these two local tests. Reproducible standard-library enumeration: research/scripts/5_13_squarefree_cover_local_sieve.py. The five survivors also have projective solutions modulo every prime \(p\le500\), and at the additional prime powers \(2^6,2^7,3^3,3^4,5^3,13^3,97^3\); this does not establish compatible \(p\)-adic lifts. The pencil-invariant and torsion arithmetic is checked in research/scripts/5_13_shared_jacobian_audit.py; the exact rank-one 2-isogeny descent is in research/scripts/5_13_E0_isogeny_descent.py. After compatibility with the two asymmetric original branches, four new pairs remain: \((1,65),(5,13),(13,5),(65,1)\).

## Audit scope and next task

The coordinate products were checked by direct complex multiplication for all four units and both conjugate factors; the standard-library script records this finite sign audit. The universal divisibility (3) follows from the displayed algebra, not from a bounded search.

**Next task:** the full-cover Jacobian now has rank exactly one, so the four remaining genus-one coverings have infinitely many rational points once their boundary points are chosen. A rational-point nonexistence argument on these coverings is therefore unavailable. The next target is to derive explicit maps to (E_0), identify the non-boundary points corresponding to positive (r,u,s,v), and impose the original asymmetric paired-factor conditions, coprimality, and the forced support (11,134,893\mid UV). The (5/13) case remains open; no nonexistence claim is justified yet.
