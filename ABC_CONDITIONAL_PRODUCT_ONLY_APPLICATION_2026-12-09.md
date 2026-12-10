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

**Important obstruction to a naive adjunction argument:** this projective scheme is not the clean complete-intersection surface one might first expect. The identity
\[
R-m^2=S\bigl(x^2y^2-x^2z^2-y^2z^2\bigr)
\]
shows that \(F_1=F_2=0\) contains the entire degenerate locus
\[
S=0,\qquad \kappa=m,
\]
with \(A\) free. This is a two-dimensional component of the projective scheme. It is excluded from the cuboid branch by \(m>\kappa\), but it invalidates an unqualified use of the complete-intersection adjunction formula on the unsaturated scheme.

There is nevertheless a useful local fact: every actual cuboid point lies in the open set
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

**Vojta target:** saturate the homogeneous ideal \((F_1,F_2)\) by the cuboid-open factors (at least \(m-\kappa\), and as needed \(m,Q,A,\kappa\)); identify the residual projective surface and its boundary. Then resolve its boundary/singularities and compute whether \(K_{\widetilde X}+D\) is big. Only after that can Vojta be applied to rational cuboid points. Its exceptional Zariski-closed set must then be analyzed component by component; Vojta does not automatically give finiteness if all relevant points lie on an exceptional curve.

No general-type or Vojta finiteness conclusion is claimed here. The saturated geometry is the next real bottleneck.

## 6. Research status

- **Proved conditional consequences:** the two displayed abc inequalities, from pairwise-coprime triples.
- **Not proved:** a radical upper bound strong enough to contradict either inequality.
- **Vojta:** a weighted projective model and smoothness at all cuboid points are identified; the unsaturated model has a degenerate surface component, so its naive adjunction argument is invalid. Saturation, resolution, log-canonical bigness, and exceptional-locus analysis remain open.
- **Global coverage:** all statements are necessary conditions on the hypothetical product-only cuboid branch; none eliminates it.
