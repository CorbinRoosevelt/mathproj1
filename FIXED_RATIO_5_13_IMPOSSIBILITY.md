# Fixed-ratio 5/13 is impossible

<badge label="Proved" color="success"/> 

**Theorem.** There is no positive-integer solution to the fixed-ratio 5/13 system. Equivalently, the 5/13 perfect-cuboid case is impossible.

The proof reduces any hypothetical solution to a rational point on a genus-three curve in a strict real interval. A degree-two quotient maps that curve to a genus-two curve \(H\). Two elliptic quotient maps from \(H\), together with an exact rank-zero 2-isogeny descent, determine \(H(\mathbb Q)\) and exclude the interval.

## 1. From a hypothetical solution to \(G_3\)

Set
\[
Q(t)=(t-5184)^4+18720^2t^2,\qquad
R(t)=(t-1024)(t-26244).
\]
The square-coordinate descent on the genus-two quotient \(C_2\) proves that its rational coordinate \(\tau\) is a square. On the positive branch of the original problem, write
\[
\tau=\rho^2,\qquad 0<\rho<32.
\]
The exact \(C_5\) discriminant condition supplies a rational \(z_0\) with
\[
z_0^2=R(\rho^2),
\]
while the \(C_2\) equation supplies a rational \(z\) with
\[
z^2=Q(\rho^2).
\]
These two reductions, including their derivations, are documented in [the square-coordinate descent](research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md) and [the \(C_5\) discriminant descent](research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md).

Put
\[
t=\rho^2,\qquad \eta=zz_0,\qquad v=\rho\eta.
\]
Then a hypothetical solution gives a rational point on
\[
\boxed{G_3:\quad v^2=tQ(t)R(t),\qquad 0<t<1024.}
\]

## 2. Map \(G_3\) to a genus-two curve

Let
\[
a=5184,\quad b=18720,\quad c=27268=1024+26244.
\]
On \(G_3\), define
\[
s=t+\frac{a^2}{t},\qquad
X=s-2a,\qquad
\omega=\frac{v(t^2-a^2)}{t^3}.
\]
The identities
\[
Q(t)=t^2\big((s-2a)^2+b^2\big),\qquad
R(t)=t(s-c)
\]
give
\[
\boxed{
H:\quad
\omega^2=X(X+20736)(X-16900)(X^2+18720^2).
}
\]
Thus every rational point on \(G_3\) maps to a rational point on \(H\).

The interval becomes a strict inequality on \(H\). Indeed,
\[
s-c=\frac{R(t)}{t}>0
\]
for \(0<t<1024\), because both factors of \(R(t)\) are negative there. Therefore
\[
\boxed{X=s-2a>c-2a=16900.}
\]
It remains to determine \(H(\mathbb Q)\).

## 3. Two elliptic quotients of \(H\)

Write
\[
F(X)=X(X+20736)(X-16900)(X^2+18720^2),
\]
and define
\[
f(X)=\frac{18720^2-20736X}{X+20736},\qquad L=27936.
\]
Direct algebra gives
\[
f(f(X))=X,\qquad
F(f(X))=\frac{L^6}{(X+20736)^6}F(X),
\qquad
f(X)+20736=\frac{L^2}{X+20736},
\]
as well as
\[
f(X)+48672=\frac{L(X+48672)}{X+20736},\qquad
f(X)-7200=-\frac{L(X-7200)}{X+20736}.
\]
Consequently the two maps
\[
(X,\omega)\longmapsto
\left(f(X),\ \pm\frac{L^3\omega}{(X+20736)^3}\right)
\]
are commuting involutions of \(H\), whose product is the hyperelliptic involution.

Their common invariant is
\[
r=\frac{X^2+18720^2}{X+20736}.
\]
For the plus involution, put
\[
W_+=\frac{\omega}{(X+48672)^3};
\]
for the minus involution, put
\[
W_-=\frac{\omega}{(X-7200)^3}.
\]
The exact quotient identities are
\[
W_+^2(r+97344)^3=r(r-16900),
\]
\[
W_-^2(r-14400)^3=r(r-16900).
\]
Set \(V_+=W_+(r+97344)^2\) and \(V_-=W_-(r-14400)^2\). After clearing the displayed cubic factors, the two quotient elliptic curves are
\[
E_+:\quad V_+^2=r(r-16900)(r+97344),
\]
\[
E_-:\quad V_-^2=r(r-16900)(r-14400).
\]
They are both \(\mathbb Q\)-isomorphic to
\[
\boxed{E_H:\quad y^2=x(x-25)(x+144).}
\]
Explicitly, their \(x\)-coordinates are
\[
x_+=\frac r{676},\qquad x_-=\frac r{100}-144.
\]
In particular, for every \(H(\mathbb Q)\) point,
\[
\boxed{x_-=\frac{169}{25}x_+-144,}
\]
and both \(x_+\) and \(x_-\) must be \(x\)-coordinates of rational points on \(E_H\).

## 4. Exact rank and rational points of \(E_H\)

Write
\[
E_H:\ y^2=x^3+119x^2-3600x.
\]
Its 2-isogenous curve is
\[
E_H':\ y^2=x^3-238x^2+28561x.
\]
The standard 2-isogeny descent uses the quartic coverings
\[
N^2=dM^4+119M^2e^2+\frac{-3600}{d}e^4
\]
and the corresponding dual coverings. The squarefree-divisor candidates for \(E_H\) are the signed divisors supported on \(\{2,3,5\}\); those for \(E_H'\) are \(\{\pm1,\pm13\}\).

Exhaustive primitive-chart tests modulo \(2^8,3^3,5^3,13^2\) leave precisely
\[
\operatorname{Im}\alpha_{E_H}=\{1,-1,10,-10\},\qquad
\operatorname{Im}\alpha_{E_H'}=\{1\}.
\]
Every surviving first-image class is globally represented: \(1\) by \(O\), \(-1\) by \((0,0)\), \(-10\) by \((-40,520)\), and \(10\) by \((90,1170)\). The dual image is represented by \(O\), since \(28561=169^2\). Thus the 2-isogeny rank formula gives
\[
2^{\operatorname{rank}E_H(\mathbb Q)}
=\frac{4\cdot1}{4}=1,
\qquad
\boxed{\operatorname{rank}E_H(\mathbb Q)=0.}
\]

For completeness, good reduction gives
\[
\#E_H(\mathbb F_7)=8,\qquad \#E_H(\mathbb F_{11})=16.
\]
The second count rules out 7-primary rational torsion; the first then bounds the entire rational torsion group by 8. The following eight distinct points are on \(E_H\):
\[
O,\ (0,0),\ (25,0),\ (-144,0),\
(-40,\pm520),\ (90,\pm1170).
\]
Hence these are all the rational points of \(E_H\), and its finite rational \(x\)-coordinates are exactly
\[
S=\{0,25,-144,-40,90\}.
\]
The local tests, representatives, point counts, and group additions are checked in [the exact verification script](research/scripts/5_13_H2_rankzero_and_G3_points.py).

## 5. Determine \(H(\mathbb Q)\)

For any \(P\in H(\mathbb Q)\), both quotient images lie in \(E_H(\mathbb Q)\). Therefore \(x_+,x_-\in S\) and
\[
x_-=\frac{169}{25}x_+-144.
\]
Checking the five possible finite values in \(S\), the other three give
\[
-144\mapsto-\frac{27936}{25},\qquad
-40\mapsto-\frac{10360}{25},\qquad
90\mapsto\frac{11610}{25},
\]
none of which belongs to \(S\). The only compatible pairs are
\[
(x_+,x_-)=(0,-144),\qquad (25,25).
\]
The point at infinity maps to the point at infinity on both quotients. Since \(x_+=r/676\), this forces
\[
r\in\{0,16900,\infty\}.
\]

Now use
\[
r=\frac{X^2+b^2}{X+20736},\qquad b^2=16900\cdot20736.
\]
- \(r=0\) would give \(X^2=-b^2\), impossible for rational \(X\).
- \(r=16900\) gives \(X^2=16900X\), so \(X=0\) or \(X=16900\).
- \(r=\infty\) gives \(X=-20736\) or the point at infinity.

Consequently
\[
\boxed{H(\mathbb Q)=
\{(-20736,0),(0,0),(16900,0),\infty\}.}
\]

## 6. Contradiction and conclusion

A hypothetical 5/13 solution would give a rational point on \(G_3\) with \(0<t<1024\), and hence a rational point on \(H\) with \(X>16900\). But the complete list of \(H(\mathbb Q)\) has no such point.

This contradiction proves
\[
\boxed{\text{There is no positive-integer solution in the fixed-ratio }5/13\text{ case.}}
\]

The proof uses the corrected rank-two \(E_{130}\) quotient only as structural context; the actual obstruction is the rank-zero elliptic curve \(E_H\) and the two quotient maps of \(H\). The earlier false twist identification has no role in this proof.
