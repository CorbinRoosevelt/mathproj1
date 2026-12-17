# Fixed-ratio 5/13: replacement proof and independent audit

**Status:** the earlier \(E_{130}\)-quotient contradiction is withdrawn. The replacement genus-two quotient proof in [the complete proof](../FIXED_RATIO_5_13_IMPOSSIBILITY.md) has been audited independently through the original reduction, all sixteen covering models, the genus-three/genus-two maps, and the terminal elliptic descent.

This is a fixed-ratio result only. It does not settle the unrestricted perfect-cuboid problem.

## 1. Keep the two attempted closures separate

The attempted closure in research-journal Entry 60 is invalid. Its elliptic curve
\[
y^2=x^3+704545920^2x
\]
is not \(\mathbb Q\)-isomorphic to \(Y^2=X^3+X\), because
\[
704545920=130\cdot2328^2.
\]
The correct twist is \(Y^2=X^3+130^2X\); the repository's corrected exact descent gives it rank two. In any event, it is not the rank-zero curve used by the attempted contradiction. Entry 61 correctly withdraws that proof.

The replacement proof does **not** use that elliptic curve, its claimed rank, or its false isomorphism. It uses a different genus-two curve \(H\) and the rank-zero elliptic curve
\[
E_H:\quad y^2=x(x-25)(x+144).
\]
The terminal rank-zero calculation is supported by a separate 2-isogeny descent, given below.

## 2. Original Diophantine system and the covering models

A hypothetical positive-integer \(5/13\) cuboid gives
\[
U^2+V^2=k^2,\qquad
x_1^2=169U^2+25V^2,\qquad
y_1^2=25U^2+169V^2,
\]
where \(\gcd(U,V)=1\) and \(U,V\) have opposite parity. Conversely, such a solution gives the cuboid with edges \((5k,12U,12V)\).

The paired factorizations of \(x_1^2-25k^2=144U^2\) and \(y_1^2-25k^2=144V^2\) give
\[
x_1=d_0(r_0^2+s_0^2),\quad
5k=d_0(s_0^2-r_0^2),\quad
6U=d_0r_0s_0,
\]
and the analogous equations with \(d'_0,u_0,v_0,V,y_1\), where \(d_0,d'_0\in\{1,5\}\). The \((5,5)\) branch contradicts \(\gcd(U,V)=1\). The \((1,1)\) branch is excluded modulo \(25\): it forces \(5\nmid U,V\), then \(5\mid k\), and the two paired factorizations make \(U/V\) a square modulo \(25\), whereas \((U/V)^2\equiv-1\pmod{25}\); the two roots \(7,18\) of \(-1\) modulo \(25\) are not squares. Thus only \((1,5)\) and \((5,1)\) remain.

The Gaussian factorization is
\[
R=(x_1+y_1)/2,\quad S=(x_1-y_1)/2,\quad
R^2+S^2=97k^2,\quad RS=36(U^2-V^2).
\]
The coprimality \(\gcd(R,S)=1\) follows from \(\gcd(x_1,y_1)=1\); the latter follows from
\(x_1^2+y_1^2=194k^2\), \(x_1^2-y_1^2=144(U^2-V^2)\), \(3\nmid k\), and \(\gcd(U,V)=1\).
Unique factorization in \(\mathbb Z[i]\) then gives
\[
R+iS=\varepsilon(9\pm4i)(m+in)^2,\qquad
k=m^2+n^2,
\]
with \(\varepsilon\in\{\pm1,\pm i\}\). Put \(A=m^2-n^2\), \(B=2mn\). Auditing all unit and conjugate choices in the displayed product gives
\[
36(U^2-V^2)=36\tau(A^2-B^2)+65\delta AB
\]
for signs \(\tau,\delta\in\{\pm1\}\). Combining this with
\(U^2+V^2=A^2+B^2\) gives
\[
U^2=
\begin{cases}
A^2+\delta65AB/72,&\tau=1,\\
B^2+\delta65AB/72,&\tau=-1.
\end{cases}
\]
The left side and the base square are integers, so \(72\mid65AB\), hence \(72\mid AB\). Since \(A\) is odd, \(4\mid B\), and \(\gcd(A,B)=1\), there are exactly two normal forms:
\[
\mathrm I:\quad A=9a,\ B=8b;\qquad
\mathrm{II}:\quad A=a,\ B=72b.
\]
The two square products have the form \(aL_1=U^2\) and \(bL_2=V^2\), possibly with the assignment interchanged, where
\[
(L_1,L_2)=
\begin{cases}
(81a+65\delta b,\ 64b-65\delta a),&\mathrm I,\\
(a+65\delta b,\ 5184b-65\delta a),&\mathrm{II}.
\end{cases}
\]
Their factor gcds divide \(65\). Writing their squarefree parts as
\[
a=dr^2,\quad L_1=ds^2,\quad b=eu^2,\quad L_2=ev^2
\]
therefore gives coprime squarefree \(d,e\mid65\), and the two covering models
\[
\begin{array}{ll}
\mathrm I:&
ds^2-81dr^2-\delta65eu^2=0,\quad
ev^2-64eu^2+\delta65dr^2=0,\\[1mm]
\mathrm{II}:&
ds^2-dr^2-\delta65eu^2=0,\quad
ev^2-5184eu^2+\delta65dr^2=0.
\end{array}
\]

For each case and sign, the exact projective local sieve modulo \(2^5\) and \(97^2\) leaves
\[
(1,1),\ (1,65),\ (5,13),\ (13,5),\ (65,1).
\]
The projective charts \(r=1\) and \(u=1\) are exhaustive at these two primes: if \(p\mid r,u\), then \(p\nmid de\) for \(p=2,97\), and the two equations force \(p\mid s,v\), contradicting projective primitiveness. The exact residue enumeration is in research/scripts/5_13_squarefree_cover_local_sieve.py.

Compatibility with the two surviving original asymmetric branches removes \((d,e)=(1,1)\): in either branch one of \(U,V\) is a 5-adic unit and the other is divisible by \(5\); the two square-product assignments force at least one of the squarefree parts \(d,e\) to contain \(5\). Hence the four pairs are
\[
(1,65),\ (5,13),\ (13,5),\ (65,1).
\]
This is the exact domain of the sixteen full-cover models (four pairs, two cases, two signs).

## 3. All sixteen covers map to the same elliptic curve

For each of the sixteen models, the explicit birational map in
research/5_13_FULL_COVER_E0_AND_GENUS5.md sends the covering curve to
\[
E_0:\quad y^2=x(x+4225)(x+9409).
\]
The parameter identity
\[
\frac{c\sigma^2}{\rho^2}=\frac{5184}{4225}
\]
holds in all sixteen rows. The inverse formulas are rational. For each cover, positivity of its four covering coordinates is equivalent to the fixed open arc
\[
-9409<x<-6305,\qquad y>0
\]
on \(E_0\). The original Gaussian-leg hypotenuse condition is imposed separately in the next paragraph. The exact map script checks all sixteen parameter rows and the inverse identities.

The covering equations alone have discarded the requirement that the two Gaussian legs \(A,B\) have the common hypotenuse \(k\). In Case I they are \(A=9dr^2,B=8eu^2\); in Case II they are \(A=dr^2,B=72eu^2\). Reimposing \(A^2+B^2=k^2\) gives, in the relevant parameter \(t\), a quartic \(z^2=\alpha t^4+\beta_1\). For each of the sixteen rows the full-cover inverse has
\[
t=C_t\frac{y}{\mathcal D(x)},\qquad C_t=\frac{130\sigma}{\sqrt\gamma},
\qquad \frac{\sqrt\alpha C_t^2}{\sqrt{\beta_1}}=18720.
\]
Thus setting \(\Omega=z\mathcal D(x)^2/\sqrt{\beta_1}\) gives the same full fiber product
\[
X_9:\quad Y^2=f(\xi),\quad \Omega^2=\mathcal H(\xi),
\]
where
\[
f(\xi)=\xi(\xi+4225)(\xi+9409),
\]
\[
\mathcal D(\xi)=(\xi+4225)^2+4680^2,\qquad
\mathcal H(\xi)=\mathcal D(\xi)^4+18720^2f(\xi)^2.
\]
Every original positive solution gives a rational point on \(X_9\) with
\[
-9409<\xi<-6305,\qquad Y>0,\quad\Omega>0.
\]
This is a necessary map from the original problem; no converse from arbitrary \(X_9(\mathbb Q)\) points is needed.

## 4. Direct map from \(X_9\) to the genus-three curve

Set
\[
\kappa=6305^2=4225\cdot9409,\qquad
\tau=\xi+\frac{\kappa}{\xi}+13634.
\]
Direct expansion gives
\[
f(\xi)=\xi^2\tau,\qquad
\mathcal D(\xi)=\xi(\tau-5184).
\]
For a point on the positive arc, define
\[
\rho=-Y/\xi,\quad z=\Omega/\xi^2,\quad z_0=\xi-\kappa/\xi.
\]
All three are rational, and
\[
\rho^2=\tau,\qquad
z^2=Q(\tau),\qquad z_0^2=R(\tau),
\]
where
\[
Q(t)=(t-5184)^4+18720^2t^2,\qquad
R(t)=(t-1024)(t-26244).
\]
The interval gives \(0<\tau<1024\), hence \(0<\rho<32\). Put
\[
t=\rho^2,\qquad v=\rho zz_0.
\]
Then
\[
\boxed{G_3:\quad v^2=tQ(t)R(t),\qquad 0<t<1024.}
\]
This direct derivation is important: the replacement proof does not depend on the earlier square-coordinate descent on \(C_2\), nor on the false \(E_{130}\)-to-\(Y^2=X^3+X\) identification.

## 5. The genus-three to genus-two map

Let \(a=5184\), \(b=18720\), \(c=27268=1024+26244\). On \(G_3\), put
\[
s=t+\frac{a^2}{t},\qquad X=s-2a,\qquad
\omega=\frac{v(t^2-a^2)}{t^3}.
\]
The exact identities
\[
Q(t)=t^2((s-2a)^2+b^2),\qquad R(t)=t(s-c)
\]
give
\[
H:\quad\omega^2=X(X+20736)(X-16900)(X^2+18720^2).
\]
Moreover
\[
X-16900=s-c=\frac{R(t)}{t}>0
\]
for \(0<t<1024\). Thus every hypothetical solution gives \(H(\mathbb Q)\) a point with \(X>16900\).

## 6. Two elliptic quotients and the rank-zero curve

Write
\[
F(X)=X(X+20736)(X-16900)(X^2+18720^2),
\]
\[
f_H(X)=\frac{18720^2-20736X}{X+20736},\qquad L=27936,
\]
and
\[
r=\frac{X^2+18720^2}{X+20736}.
\]
The identities
\[
f_H(f_H(X))=X,\quad
F(f_H(X))=\frac{L^6F(X)}{(X+20736)^6},
\]
\[
r+97344=\frac{(X+48672)^2}{X+20736},\qquad
r-14400=\frac{(X-7200)^2}{X+20736}
\]
give two commuting involutions of \(H\). Their elliptic quotient maps are
\[
\pi_+(X,\omega)=
\left(\frac r{676},
\frac{\omega(X+48672)}{26^3(X+20736)^2}\right),
\]
\[
\pi_-(X,\omega)=
\left(\frac r{100}-144,
\frac{\omega(X-7200)}{1000(X+20736)^2}\right).
\]
Both land on
\[
E_H:\quad y^2=x(x-25)(x+144).
\]
The quotient x-coordinates satisfy
\[
x_-=\frac{169}{25}x_+-144.
\]
The identities are polynomial/rational-function identities, not numerical interpolation; the added audit script checks them symbolically over \(\mathbb Q(X)\).

For
\[
E_H:y^2=x^3+119x^2-3600x
\]
the 2-isogenous curve is
\[
E_H':y^2=x^3-238x^2+28561x.
\]
The standard quartic coverings are
\[
N^2=dM^4+119M^2e^2+\frac{-3600}{d}e^4
\]
and the dual analogues. The candidate squareclasses are the signed squarefree divisors supported on \(\{2,3,5\}\) for \(E_H\), and \(\{\pm1,\pm13\}\) for \(E_H'\). Exact primitive projective enumeration in the two charts \(e=1\) and \(M=1\), at moduli \(2^8,3^3,5^3,13^2\), gives
\[
\operatorname{Im}\alpha_{E_H}=\{1,-1,10,-10\},\qquad
\operatorname{Im}\alpha_{E_H'}=\{1\}.
\]
Each surviving class is represented by a rational point: \(1\) by \(O\), \(-1\) by \((0,0)\), \(-10\) by \((-40,520)\), \(10\) by \((90,1170)\); the dual class \(1\) is represented by \(O\). The 2-isogeny rank formula gives
\[
2^{\operatorname{rank}E_H(\mathbb Q)}
=\frac{4\cdot1}{4}=1,
\qquad \operatorname{rank}E_H(\mathbb Q)=0.
\]

Good reduction gives
\[
\#E_H(\mathbb F_7)=8,\qquad \#E_H(\mathbb F_{11})=16.
\]
The prime-to-7 torsion injects modulo 7, and the 7-primary torsion injects modulo 11, so the rational torsion order divides 8. The eight points
\[
O,\ (0,0),\ (25,0),\ (-144,0),\
(-40,\pm520),\ (90,\pm1170)
\]
are distinct and lie on \(E_H\). Consequently they are all of \(E_H(\mathbb Q)\).

## 7. Determine \(H(\mathbb Q)\) and finish

The finite rational x-coordinates on \(E_H\) are
\[
S=\{0,25,-144,-40,90\}.
\]
For a rational point on \(H\), both quotient images are rational points on \(E_H\), so \(x_+,x_-\in S\) and
\[
x_-=\frac{169}{25}x_+-144.
\]
The only compatible finite pairs are
\[
(x_+,x_-)=(0,-144),\qquad(25,25).
\]
Thus \(r\in\{0,16900,\infty\}\). Since
\[
r=\frac{X^2+18720^2}{X+20736},\qquad
18720^2=16900\cdot20736,
\]
the three cases give:
- \(r=0\): \(X^2=-18720^2\), impossible over \(\mathbb Q\);
- \(r=16900\): \(X^2=16900X\), hence \(X=0\) or \(16900\);
- \(r=\infty\): \(X=-20736\) or the point at infinity.

Therefore
\[
H(\mathbb Q)=\{(-20736,0),(0,0),(16900,0),\infty\}.
\]
No point has \(X>16900\), contradicting the point obtained from a hypothetical positive cuboid. The fixed-ratio \(5/13\) case is excluded.

## 8. Independent checks recorded in this branch

- Re-derived the old paired-factor and Gaussian identities, including the unit/conjugate signs and the deduction \(72\mid AB\).
- Reproduced the exact projective local sieve survivors for all four case/sign combinations.
- Rechecked all sixteen \(E_0\) parameter rows and the universal coefficient identity for the Pythagorean quartic.
- Reproduced both 2-isogeny Kummer images for \(E_H\) using direct square-residue enumeration.
- Recomputed \(\#E_H(\mathbb F_7)\) and \(\#E_H(\mathbb F_{11})\).
- Added research/scripts/5_13_H2_symbolic_audit.py, which verifies the terminal quotient identities and the \(G_3\to H\) map as exact rational-function identities over \(\mathbb Q\), in addition to the finite descent and point-count checks.

No Magma, floating-point rank calculation, or bounded search is used in the proof. The finite modular enumerations are only used as exact local obstructions; the global conclusions follow from the standard 2-isogeny descent theorem and the displayed rational maps.
