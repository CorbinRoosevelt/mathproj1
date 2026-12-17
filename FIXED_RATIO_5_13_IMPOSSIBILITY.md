# Fixed-ratio 5/13 is impossible

<badge label="Proved" color="success"/> 

**Theorem.** There is no positive-integer solution to the fixed-ratio 5/13 system. Equivalently, the 5/13 perfect-cuboid case is impossible.

The proof reduces any hypothetical solution to a rational point on a genus-three curve in a strict real interval. A degree-two quotient maps that curve to a genus-two curve \(H\). Two elliptic quotient maps from \(H\), together with an exact rank-zero 2-isogeny descent, determine \(H(\mathbb Q)\) and exclude the interval.

## 1. From the original integer system to \(G_3\)

The exact reduction of a hypothetical \(5/13\) cuboid is
\[
U^2+V^2=k^2,\qquad
x_1^2=169U^2+25V^2,\qquad
y_1^2=25U^2+169V^2,
\]
with positive integers \(U,V,k,x_1,y_1\), \(\gcd(U,V)=1\), and \(U,V\) of opposite parity. Conversely, every such solution gives a \(5/13\) cuboid. The paired-factor/Gaussian reduction and its sixteen full-cover models are derived in [the factorization audit](FIXED_RATIO_5_13_FACTOR_AUDIT.md), [the Gaussian product audit](FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md), and [the full-cover map note](research/5_13_FULL_COVER_E0_AND_GENUS5.md).

The full-cover map sends every original solution to a rational point \((\xi,Y,\Omega)\) on
\[
X_9:\qquad Y^2=f(\xi),\qquad \Omega^2=\mathcal H(\xi),
\]
where
\[
f(\xi)=\xi(\xi+4225)(\xi+9409),
\]
\[
\mathcal D(\xi)=(\xi+4225)^2+4680^2,\qquad
\mathcal H(\xi)=\mathcal D(\xi)^4+18720^2f(\xi)^2.
\]
The positive cuboid branch is exactly
\[
-9409<\xi<-6305,\qquad Y>0,\quad \Omega>0.
\]
These are the explicit positive-arc conditions proved for all sixteen models in §5–§7 of the full-cover map note.

Put \(\kappa=6305^2=4225\cdot9409\) and
\[
\tau=\xi+\frac{\kappa}{\xi}+13634.
\]
The identities
\[
f(\xi)=\xi^2\tau,\qquad
\mathcal D(\xi)=\xi(\tau-5184)
\]
are direct expansions. Since \(-9409<\xi<-6305\), the function \(\tau\) increases strictly from \(0\) to \(1024\): its derivative is \(1-\kappa/\xi^2>0\), and its endpoint values are \(0\) and \(1024\). Hence \(0<\tau<1024\).

Define rational numbers
\[
\rho=-\frac{Y}{\xi},\qquad
z=\frac{\Omega}{\xi^2},\qquad
z_0=\xi-\frac{\kappa}{\xi}.
\]
Then
\[
\rho^2=\frac{Y^2}{\xi^2}=\tau,\qquad 0<\rho<32.
\]
Moreover,
\[
z^2=\frac{\mathcal H(\xi)}{\xi^4}
=(\tau-5184)^4+18720^2\tau^2=Q(\rho^2),
\]
and
\[
z_0^2
=\left(\xi+\frac{\kappa}{\xi}\right)^2-4\kappa
=(\tau-13634)^2-4\cdot6305^2
=(\tau-1024)(\tau-26244)=R(\rho^2).
\]
Thus every hypothetical positive cuboid gives rational \(\rho,z,z_0\) satisfying
\[
z^2=Q(\rho^2),\qquad z_0^2=R(\rho^2),\qquad 0<\rho<32.
\]

Now put
\[
t=\rho^2,\qquad \eta=zz_0,\qquad v=\rho\eta.
\]
We obtain a rational point on
\[
\boxed{G_3:\quad v^2=tQ(t)R(t),\qquad 0<t<1024.}
\]
This direct map from the original positive branch is all that is needed below. The separate square-coordinate descent on \(C_2\) and the rank-one descent on \(D_0\) are independent supporting results, not hidden assumptions in this implication.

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
Consequently
\[
\sigma_\pm(X,\omega)=
\left(f(X),\ \pm\frac{L^3\omega}{(X+20736)^3}\right)
\]
are commuting involutions of \(H\), whose product is the hyperelliptic involution.

Their common invariant is
\[
r=\frac{X^2+18720^2}{X+20736}.
\]
The identities
\[
r+97344=\frac{(X+48672)^2}{X+20736},\qquad
r-14400=\frac{(X-7200)^2}{X+20736}
\]
show that the invariant ordinates can be written without artificial poles:
\[
V_+=\frac{\omega(X+48672)}{(X+20736)^2},\qquad
V_-=\frac{\omega(X-7200)}{(X+20736)^2}.
\]
The quotient maps, including the square rescalings to the common model, are
\[
\boxed{
\pi_+(X,\omega)=
\left(\frac r{676},
\frac{\omega(X+48672)}{26^3(X+20736)^2}\right),
}
\]
\[
\boxed{
\pi_-(X,\omega)=
\left(\frac r{100}-144,
\frac{\omega(X-7200)}{1000(X+20736)^2}\right).
}
\]
Substitution in \(F(X)=\omega^2\) gives
\[
\pi_\pm(H)\subseteq E_H:\quad y^2=x(x-25)(x+144).
\]
For example, before scaling, the two quotient equations are
\[
V_+^2=r(r-16900)(r+97344),\qquad
V_-^2=r(r-16900)(r-14400).
\]
The scale factors are \(676^3=26^6\) and \(100^3=1000^2\), respectively.

These are degree-two quotient maps. Indeed, \(r\) is invariant under \(X\mapsto f(X)\), and \(X\) satisfies
\[
X^2-rX+(18720^2-20736r)=0.
\]
Thus \(\mathbb Q(X)/\mathbb Q(r)\) has degree two and \([\mathbb Q(H):\mathbb Q(r)]=4\). Each cubic right-hand side has three distinct roots, so \(V_\pm\notin\mathbb Q(r)\) and \([\mathbb Q(r,V_\pm):\mathbb Q(r)]=2\). The displayed \(V_+\) is invariant under \(\sigma_+\), and \(V_-\) is invariant under \(\sigma_-\); hence each pair \((r,V_\pm)\) generates the corresponding index-two fixed field. This proves that these are the two elliptic quotient maps and that their Jacobians are the two elliptic factors of \(J(H)\). Since \(\sigma_+\sigma_-\) is the hyperelliptic involution, the Kani--Rosen decomposition is \(J(H)\sim E_H\times E_H\).

Their \(x\)-coordinates are
\[
x_+=\frac r{676},\qquad x_-=\frac r{100}-144.
\]
Consequently every \(H(\mathbb Q)\) point has both quotient images in \(E_H(\mathbb Q)\), and
\[
\boxed{x_-=\frac{169}{25}x_+-144.}
\]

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

The quartic coverings are tested on the two primitive charts \(e=1\) and \(M=1\), which exhaust projective pairs modulo each prime power. The exact local obstructions are:
| Curve | Candidate squareclasses excluded | Obstructing modulus |
|---|---|---:|
| \(E_H\) | \(\{\pm3,\pm6,\pm15,\pm30\}\) | \(3^3\) |
| \(E_H\) | \(\{\pm2,\pm5\}\) | \(13^2\) |
| \(E_H'\) | \(\{-1,13,-13\}\) | \(2^8\) |

The only surviving candidates are therefore
\[
\operatorname{Im}\alpha_{E_H}\subseteq\{1,-1,10,-10\},\qquad
\operatorname{Im}\alpha_{E_H'}\subseteq\{1\}.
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
The second count rules out 7-primary rational torsion, since 7-primary torsion injects at good reduction modulo 11. Every other primary torsion subgroup injects modulo 7, so the entire rational torsion group has order dividing 8. The following eight distinct points are on \(E_H\):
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


## Independent audit

The original reduction, all sixteen covering models, the direct map to G3, the genus-two quotient maps, and the terminal 2-isogeny descent are independently audited in [research/5_13_REPLACEMENT_PROOF_AUDIT.md](research/5_13_REPLACEMENT_PROOF_AUDIT.md). The standard-library symbolic certificate is [research/scripts/5_13_H2_symbolic_audit.py](research/scripts/5_13_H2_symbolic_audit.py). The withdrawn E130-twist attempt has no role in this proof.
