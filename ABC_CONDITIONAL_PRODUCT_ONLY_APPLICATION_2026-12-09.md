# Conditional abc applications and Vojta geometry target

**Date:** 2026-12-09  
**Branch:** research/internet-update-2026-12-09  
**Status:** two rigorous conditional abc inequalities; Vojta model identified, but the compactification/exceptional-locus analysis is unfinished. No cuboid branch is eliminated.

This note uses the standing user-authorized assumptions in CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md.

## 1. Exact normalized input

In the corrected product-only normalization,
\[
m=h_1h_0r^2,\qquad \kappa=h_1h_0k,
\]
\[
S=(r^2-k)h_1^2s_0^2,\qquad
h_0^2(r^2+k)=s_0^2Q.
\]
The proved arithmetic conditions include
\[
r>0,\quad s_0>0,\quad 0<k<r^2,\quad r\ \text{odd},\quad 16\mid k,
\]
\[
\gcd(r,k)=\gcd(r,s_0)=\gcd(k,s_0)=1.
\]
The common quotient
\[
t=\frac{r^2+k}{s_0^2}
\]
is a positive integer and \(\gcd(t,m)=1\). In particular \(\gcd(t,r)=1\). Also \(\gcd(t,k)=1\): a prime dividing both would divide \(r^2=t s_0^2-k\), contrary to \(\gcd(r,k)=1\).

These are the exact hypotheses used below; do not replace \(s_0\) by the old \(s\), or assume \(\gcd(s_0,m)=1\).

## 2. First abc application: the square \(r^2\)

There is a primitive pairwise-coprime positive-integer equation
\[
\boxed{(r^2-k)+k=r^2.}
\]
Indeed,
\[
\gcd(r^2-k,k)=\gcd(r^2,k)=1,
\]
and the same identity gives coprimality with \(r^2\). Positivity follows from \(0<k<r^2\).

Thus abc gives, for every \(\varepsilon>0\),
\[
\boxed{
r^2\le C_\varepsilon
\operatorname{rad}\!\bigl(r^2(r^2-k)k\bigr)^{1+\varepsilon}
=C_\varepsilon
\operatorname{rad}\!\bigl(r(r^2-k)k\bigr)^{1+\varepsilon}.
}
\]
Equivalently,
\[
\operatorname{rad}\!\bigl(r(r^2-k)k\bigr)
\ge C_\varepsilon^{-1/(1+\varepsilon)}
r^{2/(1+\varepsilon)}.
\]

This is a conditional lower bound on the combined prime support of the three pairwise-coprime terms. By itself it is not a contradiction: the present reductions do not give a sufficiently small upper bound for this radical.

## 3. Second abc application: the normalized sum

A second primitive equation is
\[
\boxed{(r^2-k)+2k=r^2+k=t s_0^2.}
\]
Its three terms are pairwise coprime:
- \(\gcd(r^2-k,2k)=1\), since \(r^2-k\) is odd and \(\gcd(r,k)=1\);
- \(\gcd(2k,r^2+k)=1\), since \(r\) is odd and \(\gcd(r,k)=1\);
- the first two identities imply \(\gcd(r^2-k,r^2+k)=1\).

Therefore abc yields
\[
\boxed{
r^2+k\le C_\varepsilon
\operatorname{rad}\!\bigl(2k(r^2-k)(r^2+k)\bigr)^{1+\varepsilon}.
}
\]
Since \(r^2+k=t s_0^2\), the last radical is also
\[
\operatorname{rad}\!\bigl(2k(r^2-k)t s_0\bigr).
\]
This supplies a second conditional support lower bound. It does not assert that \(t\) and \(s_0\) are coprime; they need not be.

## 4. What is still missing for abc to bite

The two inequalities become useful only if the cuboid identities force an upper bound on one or both radicals in terms of a smaller set of prime divisors, or force unusually large common square factors among the terms. Current results give
\[
r^2\mid m,\qquad
(r^2-k)h_1^2s_0^2=S,\qquad
h_0^2(r^2+k)=s_0^2Q,
\]
but they do not bound
\(\operatorname{rad}(r(r^2-k)k)\) or
\(\operatorname{rad}(2k(r^2-k)t s_0)\)
strongly enough. Do not present either abc inequality as a branch elimination.

A concrete next algebraic target is to relate the prime supports of \(r^2-k\), \(k\), and \(t s_0\) to the four signed master-tuple gcd factors and to \(Q,S\), while retaining the corrected \(h_1\)-allocation.

## 5. Vojta: an explicit projective model, and a necessary correction

Let
\[
m=xyz,\quad S=x^2+y^2-z^2,\quad
Q=z^2(x^2+y^2)-x^2y^2,
\]
\[
R=(x^2+y^2)(x^2-z^2)(y^2-z^2).
\]
The product-only branch equations are
\[
F_1:=\kappa^2-R=0,\qquad
F_2:=A^2(m-\kappa)-mS=0.
\]
They are weighted homogeneous for weights
\[
\operatorname{wt}(x)=\operatorname{wt}(y)=
\operatorname{wt}(z)=\operatorname{wt}(A)=1,\qquad
\operatorname{wt}(\kappa)=3,
\]
with degrees \(6\) and \(5\), respectively. Thus they define a natural candidate in
\(\mathbb P(1,1,1,1,3)\).

The scheme is reducible, but the two equations do form a regular sequence. Indeed, over \(\mathbb Q(x,y,z)\), \(R\) is not a square: in
\[
R=(x^2+y^2)(x-z)(x+z)(y-z)(y+z)
\]
each displayed irreducible factor has odd valuation. Hence \(F_1=\kappa^2-R\) is irreducible in \(\mathbb Q[x,y,z,A,\kappa]\). The polynomial \(F_2\) has degree one in \(\kappa\), so \(F_1\nmid F_2\). Thus \((F_1,F_2)\) is a regular sequence of codimension two.

The weighted-projective ambient space \(\mathbb P(1,1,1,1,3)\) has its only quotient-singular point at \([0:0:0:0:1]\), and this point is not on \(F_1=0\). Consequently the complete-intersection dualizing sheaf is given by weighted adjunction:
\[
\boxed{\omega_X\simeq\mathcal O_X(6+5-(1+1+1+1+3))
=\mathcal O_X(4).}
\]
The restriction of \(\mathcal O(1)\) is ample as a \(\mathbb Q\)-line bundle. This is a genuine positive canonical-class calculation for the full (possibly reducible and singular) complete-intersection scheme.

However, \(X\) contains the two-dimensional degenerate component
\[
Y_0:\quad S=0,\qquad \kappa=m,
\]
with \(A\) free, because
\[
R-m^2=S(x^2y^2-x^2z^2-y^2z^2).
\]
The cuboid branch lies on the complementary component(s), in the open set \(m-\kappa\ne0\). One cannot simply apply Vojta to the reducible/singular scheme \(X\), nor automatically identify \(\mathcal O_X(4)\) with the canonical divisor of an individual residual component. The normalization and conductor along the intersection with \(Y_0\) must be computed. The likely useful object is the log pair consisting of a normalized residual component together with its conductor and the remaining boundary; its log-canonical divisor may inherit bigness from \(\omega_X=\mathcal O_X(4)\), but that implication must be proved.

There is a useful local fact: every actual cuboid point lies in
\[
A\kappa(m-\kappa)\ne0,
\]
and the Jacobian minor in the \(A,\kappa\) columns is
\[
\det\begin{pmatrix}
\partial_A F_1&\partial_\kappa F_1\\
\partial_A F_2&\partial_\kappa F_2
\end{pmatrix}
=-4A\kappa(m-\kappa)\ne0.
\]
Hence the affine branch variety is smooth at every point arising from a hypothetical cuboid.

An equivalent pair of equations on the cuboid open set is useful. Put
\[
F_3:=A^2Q-m(m+\kappa).
\]
The polynomial identity
\[
\boxed{mF_1=(m-\kappa)F_3-QF_2}
\]
shows that, when \(m(m-\kappa)\ne0\), the equations \(F_1=F_2=0\) are equivalent to \(F_2=F_3=0\). Their weighted degrees are \(5,6\). On \(F_3=0\), the \(A,\kappa\) Jacobian minor for \((F_2,F_3)\) is \(4Am\kappa\), also nonzero at every cuboid point. The scheme \(F_2=F_3=0\) has its own boundary components on \(m=0\), so this is an equation change on the open branch, not yet a clean projective compactification.

The residual-component intersection with \(Y_0\) is constrained by \(F_3=0\), hence by
\[
S=0,\qquad \kappa=m,\qquad A^2Q=2m^2.
\]
On the chart \(z\ne0\), put \(u=x/z\), \(v=y/z\), \(a=A/z\). Then
\[
u^2+v^2=1,\qquad a^2(1-u^2v^2)=2u^2v^2.
\]
Parametrize the conic by
\[
u=\frac{2t}{1+t^2},\qquad v=\frac{1-t^2}{1+t^2}.
\]
After removing rational square factors, the resulting double cover is birational to
\[
\boxed{W^2=2f_+(t)f_-(t),}
\]
where
\[
f_+(t)=t^4-2t^3+2t^2+2t+1,\qquad
f_-(t)=t^4+2t^3+2t^2-2t+1.
\]
The exact checks \(\gcd(f_+,f_-)=1\) and
\(\operatorname{disc}(f_+)=\operatorname{disc}(f_-)=2304\)
show that \(f_+f_-\) is squarefree of degree eight. The smooth projective model is therefore a genus-three hyperelliptic curve. By Faltings' theorem its rational points are finite.

This is a useful candidate for the conductor/intersection curve, but the equality between this curve and the full conductor of the normalized residual component still has to be proved. It does show that the explicitly identified intersection locus contributes only finitely many rational points; it does not control other exceptional curves on the residual surface.

**Vojta target:** isolate the residual component(s) of \(X\) by saturation with \(m-\kappa\), compute their normalizations and conductor divisors, and resolve the remaining boundary. Determine whether the resulting log-canonical divisor is big. Then apply Vojta to the smooth projective resolutions and analyze every exceptional curve. Vojta does not automatically give finiteness if all relevant points lie on an exceptional curve.
## 6. Research status

- **Proved conditional consequences:** the two displayed abc inequalities, from pairwise-coprime triples.
- **Not proved:** a radical upper bound strong enough to contradict either inequality.
- **Vojta:** a weighted-projective complete intersection with \(\omega_X=\mathcal O_X(4)\) is identified by a regular-sequence and adjunction calculation. The scheme is reducible and contains a degenerate surface component; the residual component's normalization/conductor and log-canonical bigness remain to be proved before applying Vojta.
- **Global coverage:** all statements are necessary conditions on the hypothetical product-only cuboid branch; none eliminates it.


## 7. Residual branch as a double cover of a K3 surface: stronger Vojta candidate

There is a more intrinsic model for the residual branch. Let
\[
Y:\quad \kappa^2=R
\]
in \(\mathbb P(1,1,1,3)\), with projection \(\pi:Y\to\mathbb P^2\) and \(H=\pi^*\mathcal O_{\mathbb P^2}(1)\). The branch sextic \(R=0\) factors over \(\overline{\mathbb Q}\) as six lines
\[
x+iy=0,\quad x-iy=0,\quad x-z=0,\quad x+z=0,\quad y-z=0,\quad y+z=0.
\]
No three are concurrent. Thus the branch arrangement has fifteen ordinary nodes, \(Y\) has fifteen \(A_1\) singularities, and its minimal resolution is a K3 surface (the degree-six double cover has trivial canonical class, and the \(A_1\) resolutions are crepant).

On \(Y\), the identity
\[
(m-\kappa)(m+\kappa)=m^2-\kappa^2=SQ
\]
splits the divisors of \(S,Q,m-\kappa,m+\kappa\). Write \(S_\pm\) for the two components of \(S=0\) distinguished by \(\kappa=\pm m\), and \(Q_\pm\) similarly for \(Q=0\). In Weil-divisor notation on the normal K3 model,
\[
\operatorname{div}(S)=S_++S_-,\quad
\operatorname{div}(Q)=Q_++Q_-,
\]
\[
\operatorname{div}(m-\kappa)=S_++Q_+,\quad
\operatorname{div}(m+\kappa)=S_-+Q_-.
\]
Let \(D_m=\operatorname{div}(m)\), the sum of the three coordinate-line preimages. Since \(m,S,m-\kappa\) have weighted degrees \(3,2,3\), the rational section
\[
f=\frac{mS}{m-\kappa}
\]
has degree \(2\), and
\[
\boxed{\operatorname{div}(f)=D_m+S_--Q_+\sim 2H.}
\]
The double-cover extension defining the cuboid root \(A\) is \(A^2=f\). Its reduced odd branch divisor is therefore
\[
B=D_m+S_-+Q_+.
\]
Since \(B-\operatorname{div}(f)=2Q_+\), one obtains
\[
\boxed{B\sim 2(H+Q_+).}
\]
Thus the associated double-cover line bundle is \(L=H+Q_+\), which is big: \(H\) is ample on the finite double-cover model \(Y\), and \(Q_+\) is effective. Since \(K_Y=0\), the standard double-cover canonical formula predicts
\[
K_{X'}=\rho^*(K_Y+L)=\rho^*(H+Q_+),
\]
which is big.

**What remains to make this a theorem:** the divisor identities are on the singular K3 model in Weil-divisor notation. Resolve the fifteen \(A_1\) points, track the exceptional corrections to \(Q_+\) and \(B\), and verify that the resolved branch divisor is simple normal crossings (or compute the singularities of the normalized double cover and prove they are canonical). Only then is the bigness of the canonical divisor on a smooth projective resolution established. The expected outcome is a surface of general type birational to the residual cuboid branch.

If this canonical-bigness step is completed, Vojta predicts that the rational points on this residual surface are not Zariski dense. Every hypothetical cuboid gives a rational point on it, so the cuboid points would lie in a proper algebraic curve (or a finite union of curves and points). This is a genuine global reduction, but **not yet a contradiction**: the exceptional curves must be classified and their rational points handled. The candidate conductor curve from §5 is genus three and has finitely many rational points by Faltings; other curves remain to be analyzed.
