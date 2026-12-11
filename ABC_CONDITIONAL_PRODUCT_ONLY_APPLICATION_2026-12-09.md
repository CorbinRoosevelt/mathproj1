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

- **Proved conditional consequences from abc:** the two displayed inequalities from pairwise-coprime triples. No radical upper bound strong enough to contradict them is known.
- **Derived Vojta geometry:** the product-only branch is birational to a double cover of the resolved K3 surface \(\widetilde Y\), with SNC branch divisor \(B'\sim2(H+\widetilde Q_+)\). The line bundle \(H+\widetilde Q_+\) is big; the double cover has only \(A_1\) singularities and its smooth resolution is of general type.
- **Conditional Vojta consequence:** rational points on that smooth projective general-type surface are not Zariski dense. Thus hypothetical product-only cuboids lie on a proper algebraic subset, a finite union of curves and points.
- **Not proved:** that the exceptional curves contain no cuboid points. The candidate conductor curve from §5 is genus three and has finitely many rational points, but every other possible exceptional curve remains to be analyzed.
- **Evidence level:** exact algebraic and local-coordinate derivation, not formally verified and not yet independently reviewed by an algebraic geometer. The branch SNC and canonical-singularity checks are written explicitly in §8.
- **Global status:** this is a substantial conditional reduction to curves, not a perfect-cuboid nonexistence proof.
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

**The required resolution and branch-singularity audit is carried out in §8: it identifies the three exceptional branch components, verifies the SNC crossings in local coordinates, and obtains a big canonical divisor on the smooth double-cover resolution. The remaining caveat is independent review of that algebraic-geometric derivation and the subsequent classification of the Vojta exceptional curves.

With the canonical-bigness step established in §8, Vojta predicts that the rational points on this residual surface are not Zariski dense. Every hypothetical cuboid gives a rational point on it, so the cuboid points would lie in a proper algebraic curve (or a finite union of curves and points). This is a genuine global reduction, but **not yet a contradiction**: the exceptional curves must be classified and their rational points handled. The candidate conductor curve from §5 is genus three and has finitely many rational points by Faltings; other curves remain to be analyzed.


## 8. Resolution audit of the K3 double cover and conditional Vojta consequence

The branch-resolution check can be made explicit.

The six lines in the branch sextic of \(Y\) have no triple point: the three same-family intersections are
\[
[0:0:1],\quad [0:1:0],\quad [1:0:0],
\]
and the twelve cross-family intersections are all distinct from these and from one another. Thus the only singularities of \(Y\) are the fifteen \(A_1\) points. Let \(\mu:\widetilde Y\to Y\) be their minimal resolution, with exceptional curves \(E_p\). Then \(\widetilde Y\) is a smooth K3 surface.

At the three coordinate nodes, use the following local models (units have been absorbed into the local coordinate \(w\)):
\[
\begin{array}{c|c|c|c}
p & \text{local equation of }Y & m & S\\ \hline
[0:0:1] & w^2=x^2+y^2 & xy & \text{unit}\\
[0:1:0] & w^2=x^2-z^2 & xz & \text{unit}\\
[1:0:0] & w^2=y^2-z^2 & yz & \text{unit}
\end{array}
\]
At each point \(m-\kappa\) has leading term \(-w\), so
\[
\operatorname{ord}_{E_p}(f)=
\operatorname{ord}_{E_p}\!\left(\frac{mS}{m-\kappa}\right)=1.
\]
At the other twelve \(A_1\) points, \(m,S,m-\kappa\) are all units, so the exceptional valuation of \(f\) is zero. Consequently the branch divisor on \(\widetilde Y\) is
\[
\boxed{B'=\widetilde D_m+\widetilde S_-+\widetilde Q_+
+E_{[0:0:1]}+E_{[0:1:0]}+E_{[1:0:0]}.}
\]

The components themselves become smooth on \(\widetilde Y\). For \(x=0\), the restricted double cover is
\[
\kappa^2=-y^2z^2(y^2-z^2),
\]
so after removing the square factor \(y^2z^2\), its normalization is a double cover of \(\mathbb P^1\) branched at \(y=\pm z\), hence rational; the \(y=0\) and \(z=0\) cases are analogous. The conic \(S=0\) is smooth. The quartic \(Q=0\) has exactly three ordinary nodes, at \([0:0:1],[0:1:0],[1:0:0]\): its partial derivatives are
\[
2x(z^2-y^2),\quad 2y(z^2-x^2),\quad 2z(x^2+y^2),
\]
and solving these together with \(Q=0\) gives precisely those three points. Its normalization is therefore genus zero (arithmetic genus three minus three nodes). Resolving the corresponding A1 points of \(Y\) separates these branches.

The SNC check is local and explicit. At \([0:0:1]\), the exceptional conic \(w^2=x^2+y^2\) is met by the strict transforms of the two local branches of \(D_x\) in directions
\([0:1:\pm1]\), of \(D_y\) in directions \([1:0:\pm1]\), and of \(Q_+\) in directions \([1:\pm i:0]\); these six points are distinct. At \([0:1:0]\), the corresponding directions are
\[
D_x:\ [0:1:\pm i],\quad
D_z:\ [1:0:\pm1],\quad
Q_+:\ [1:\pm1:0],
\]
again six distinct points. The \([1:0:0]\) case is symmetric. Thus the strict transforms meet each exceptional branch component transversely at distinct points. Away from these three nodes, the only intersections among the branch components are the six points
\[
x=0,\ y=\pm z;\qquad
y=0,\ x=\pm z;\qquad
z=0,\ x=\pm iy,
\]
where \(\widetilde S_-\) and the corresponding component of \(\widetilde D_m\) meet transversely. The curve \(\widetilde Q_+\) is smooth after resolving its three nodes at the coordinate points, and \(\widetilde S_-\) is smooth. Hence \(B'\) is a reduced simple-normal-crossings divisor.

Pulling back the divisor of \(f\) gives
\[
\operatorname{div}_{\widetilde Y}(f)
=\widetilde D_m+\widetilde S_--\widetilde Q_+
+E_{[0:0:1]}+E_{[0:1:0]}+E_{[1:0:0]}.
\]
Since \(f\) is a rational section of \(\mathcal O_{\widetilde Y}(2H)\), this divisor is linearly equivalent to \(2H\). Therefore
\[
B'-\operatorname{div}_{\widetilde Y}(f)=2\widetilde Q_+,
\qquad
\boxed{B'\sim2(H+\widetilde Q_+).}
\]
The double-cover line bundle is \(L=H+\widetilde Q_+\). The divisor \(H\) is nef and big (\(H^2=2\)), and \(\widetilde Q_+\) is effective, so \(L\) is big.

Let \(\rho:X'\to\widetilde Y\) be the double cover branched along \(B'\). Since \(B'\) is SNC, \(X'\) has only \(A_1\) singularities at branch crossings; these are canonical and their resolutions are crepant. The double-cover formula gives
\[
K_{X'}=\rho^*(K_{\widetilde Y}+L)=\rho^*L,
\]
which is big. Thus a smooth projective resolution \(\widetilde X\) is a surface of general type.

Every product-only cuboid gives a rational point on \(\widetilde X\): its \((x:y:z:\kappa)\) gives a rational point on \(Y\), and \(A^2=f\) gives the rational lift. The cuboid inequalities \(m>\kappa>0\), \(S>0\), \(Q>0\), and \(xyz\ne0\) put it away from the branch divisor, so the lift lies in the smooth open and is unaffected by the resolution.

**Conditional conclusion (assuming Vojta):** rational points on the smooth projective general-type surface \(\widetilde X\) are not Zariski dense. Hence all hypothetical product-only cuboids lie in a proper algebraic subset of \(\widetilde X\), a finite union of curves and points. This is a substantial global reduction, but not nonexistence: the curves in the Vojta exceptional locus still have to be classified, and rational points on any genus-zero or genus-one component remain possible until separately excluded.

The companion script verify_vojta_k3_double_cover.py was executed with SymPy and passed: it checked all 20 triple-line determinants, all 15 pairwise branch nodes (including the three coordinate nodes), the identity \(m^2-R=SQ\), the two quartic discriminants and gcd, and the distinct local tangent directions. This is an audited computational cross-check of the written algebra, not a formal proof. The divisor-theoretic and canonical-class calculations should still receive independent algebraic-geometry review.


## 9. Exact reduction of the Vojta exceptional-curve problem

Let \(D\subset\widetilde Y\) be an irreducible curve not contained in \(B'\), and let \(\bar D\) be its normalization. Define \(b(D)\) to be the number of points of \(\bar D\) at which the pullback of \(B'\) has odd multiplicity. Equivalently, these are the branch points of the induced double cover of \(\bar D\). The number \(b(D)\) is even.

Every irreducible curve on \(\widetilde X\) not contained in the ramification divisor maps to such a \(D\). If the induced double cover is connected and \(b(D)>0\), Riemann–Hurwitz gives
\[
\boxed{g(\bar C)=2g(\bar D)-1+\frac{b(D)}2.}
\]
If \(b(D)=0\), the cover is étale: over \(\mathbb P^1\) it splits into two copies of \(\mathbb P^1\); over a genus-one curve it is either a split pair or a connected genus-one étale cover.

Consequently, every non-boundary curve on \(\widetilde X\) of genus zero or one must lie over one of the following:
- a rational curve \(D\) on \(\widetilde Y\) with \(b(D)\in\{0,2,4\}\);
- an elliptic curve \(D\) on \(\widetilde Y\) with \(b(D)=0\).

All other lifts have genus at least two, so Faltings gives only finitely many rational points on each such curve. The twelve exceptional curves of \(\widetilde Y\) not included in \(B'\) have \(b(D)=0\), but they lie over the singular boundary points of the original \(Y\); cuboid points have \(R=\kappa^2>0\) and cannot map there. The ramification curves are also excluded by \(mS Q(m-\kappa)\ne0\) for cuboids.

Thus the remaining geometric bottleneck is precise: classify rational curves with at most four odd intersections with \(B'\), and elliptic curves disjoint from \(B'\), on this particular K3 surface. The Vojta exceptional set is not known effectively, so one cannot assume it is contained in the branch divisor or in the candidate genus-three conductor curve.


## Cross-program links (second-generation)

PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md and PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md provide the corrected arithmetic input; RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md and SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md classify two distinct low-genus curve families on the auxiliary K3; DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md supplies full-box-surface context. Do not transfer Picard bounds between models without an explicit map and branch-divisor pullback.
