# 70. Infinity-chart cancellation and improved all-order tail for the eight rank-one pairs

Date: 2026-12-12

## Scope

This note combines the all-order formal-series estimates with the scalar lower bound of [doc 69](69_general_rank_one_height_scalar_integrality_criterion.md). It treats the eight rank-one quotient pairs in Table (14), not the other Proposition-5 variants.

The result is an all-order coefficient bound on every finite and infinity chart, conditional on the standard sigma/height normalization being the one used in the height equation:
\[
\boxed{
v_p([s^N]\rho)\ge -1-2\lfloor\log_p(N+1)\rfloor
\quad(N\ge1).
}
\tag{1}
\]
This is three p-adic valuation units stronger than the published \(-4\) scalar budget. It implies that after \(T=pz\) and multiplication by \(p^3\), every omitted term of degree \(N\ge20\) is in \(p^{20}\mathbb Z_p\). Thus retaining degrees 0 through 19 is sufficient for the tail alone; the original degree-22 retention is more conservative.

## 1. The infinity signs cancel uniformly

Write the eight points at infinity using
\[
z=1/T,\qquad
y_i=T s_i(z),\qquad
s_i(z)=\epsilon_i\sqrt{1+d_i^2z^2},
\quad \epsilon_i\in\{\pm1\}.
\]
Since \(p\) is odd and \(d_i\in\mathbb Z_p\),
\[
s_i(z)=\epsilon_i u_i(z),\qquad
u_i(z)\in1+z^2\mathbb Z_p[[z^2]].
\]

For the pairwise quotient
\[
E_{ij}:Y^2=X(X+d_i^2)(X+d_j^2),\qquad
P_{ij}=(T^2,T y_i y_j),
\]
the elliptic formal parameter is
\[
t_{ij}=-X/Y=-\frac{z}{s_i(z)s_j(z)}.
\]
For the three-factor quotient
\[
E_A:Y^2=(X+U^2)(X+V^2)(X+W^2),\qquad
P_A=(T^2,y_Uy_Vy_W),
\]
it is
\[
t_A=-X/Y=-\frac{z}{s_U(z)s_V(z)s_W(z)}.
\]

Thus every one of these parameters is \(z\) times an even integral unit. More importantly, the ratio of any two parameters occurring in a rank-one pair is
\[
\frac{t_B}{t_C}=\varepsilon\,u(z),
\qquad
\varepsilon\in\{\pm1\},\quad
u(z)\in1+z^2\mathbb Z_p[[z^2]].
\tag{2}
\]
This is immediate from the displayed formulas: the common factors cancel and the remaining factor is a product or quotient of some \(s_i\).

The normalized good-ordinary sigma functions are odd and have the form
\[
\sigma_i(t)=tS_i(t),\qquad
S_i(t)\in1+t^2\mathbb Z_p[[t^2]].
\]
Consequently
\[
\frac{\sigma_B(t_B)}{\sigma_C(t_C)}
=\varepsilon\,U(z),
\qquad U(z)\in1+z^2\mathbb Z_p[[z^2]].
\]
For odd p, \(\log_p(\varepsilon)=0\). Therefore
\[
\lambda_B(P_B(z))-\lambda_C(P_C(z))
=-2\log_p U(z)
\in z^2\mathbb Q_p[[z^2]].
\tag{3}
\]
This proves, for all eight sign triples simultaneously, that the local-height difference is even in \(z\) and has zero constant and linear terms.

The abelian formal logarithms are odd in their formal parameters. Since each \(t_i(z)\) is odd, \(L_i(P_i(z))\) is odd and its square is even with order at least two. Thus the full \(\rho(z)\) is even and
\[
\rho(0)=\rho'(0)=0.
\]
No separate sign-by-sign expansion is required.

The calculation uses the canonical invariant differentials \(dX/(2Y)\) on the displayed quotient models. If the companion uses p-adically unit-isomorphic minimal models, positive-degree coefficient bounds are unchanged; the constant unit in (2) must be transported explicitly for the exact boundary constant. Under the displayed normalization it is \(\pm1\), so its p-adic logarithm is zero.

## 2. Finite and branch charts

For each of the 19 fiber/prime pairs in Table (14), doc 69 and its checker verify:
- the genus-five source curve has good reduction (\(U,V,W\) are nonzero and their squares are pairwise distinct mod p);
- each quotient curve used has good ordinary reduction;
- \(p\nmid\#E(\mathbb F_p)\).

Let \(\bar P\) be any point of the source curve over \(\mathbb F_p\), and let \(\bar Q\) be its image on a quotient elliptic curve. The order \(m\) of \(\bar Q\) divides \(\#E(\mathbb F_p)\), so \(p\nmid m\). Bianchi's residue-disk identity therefore applies on every finite disk, without enumerating its individual points. The sigma zero and division-polynomial zero cancel to an integral unit; the prime-to-p torsion scheme and primitive division-polynomial normalization give unit linear coefficients, as proved in [doc 67](67_integral_sigma_unit_and_scalar_invariance.md).

The quotient maps
\[
P_{ij}=(T^2,T y_i y_j),\qquad
P_A=(T^2,y_Uy_Vy_W)
\]
are integral on the finite affine source model. Pullback of an integral analytic unit remains an integral analytic unit even at ramification points. Thus the finite-disk local-height terms are logarithms of integral units.

For the abelian logarithm, on a disk with local parameter \(s\), multiplication by the prime-to-p integer \(m\) gives
\[
u(s)=t([m]P(s))\in p\mathbb Z_p+s\mathbb Z_p[[s]].
\]
The formal logarithm coefficient lemma gives
\[
v_p([s^N]L_i(P_i(s)))\ge-\lfloor\log_p(N+1)\rfloor.
\]
The constant term is in \(p\mathbb Z_p\), so squaring preserves the bound
\[
v_p([s^N]L_i(P_i(s))^2)
\ge-2\lfloor\log_p(N+1)\rfloor.
\tag{4}
\]

The local sigma-unit logarithms have the one-log bound
\[
v_p([s^N]\log U(s))\ge-\lfloor\log_p N\rfloor.
\tag{5}
\]

## 3. Combine with the scalar-integrality theorem

For every quotient/prime pair in the eight rank-one rows, doc 69 proves
\[
v_p(\alpha_i)\ge-1
\]
under the standard global p-adic height normalization. The documented \(\pm2p\) normalization only improves this.

The two squared-log terms in \(\rho\) therefore satisfy the coefficient bound
\[
-1-2\lfloor\log_p(N+1)\rfloor.
\]
The local-height terms satisfy the stronger one-log bound (5). Taking the minimum of the four summands proves (1) on every finite chart. Equations (2)–(3) and the same logarithm estimate prove it on every infinity chart.

This covers all quotient pairs used in Table (14):
\[
(UV,UW),\ (UW,VW),\ (UV,VW),\ (UV,A).
\]

## 4. Improved tail cutoff

After \(T=pz\), multiplication by \(p^3\) makes the degree-\(N\) term have valuation at least
\[
F_p(N)=N+3-1-2\lfloor\log_p(N+1)\rfloor
=N+2-2\lfloor\log_p(N+1)\rfloor.
\]
For \(p\ge11\) and \(N\ge20\), this is at least 20.

Proof: put \(r_0=\lfloor\log_p(21)\rfloor\), so \(r_0=1\) for \(p=11,13,17,19\) and \(r_0=0\) for the larger sieve primes. At the first omitted degree,
\[
F_p(20)=22-2r_0\ge20.
\]
Within each interval on which the logarithmic floor is constant, \(F_p\) increases by one per degree. The next jump is at \(N=p^{r_0+1}-1\), where the value is \(p^{r_0+1}+1-2(r_0+1)\): this is \(p^2-3\ge118\) when \(r_0=1\), and \(p-1\ge22\) when \(r_0=0\). At each later jump \(N=p^j-1\), the value is \(p^j+1-2j\), which increases with \(j\) because the successive difference is \((p-1)p^j-2>0\). Hence no later degree drops below 20.

Therefore the all-order tail is in \(p^{20}\mathbb Z_p\) if degrees 0 through 19 are retained. This is only a tail statement: it does not assert that the retained coefficients are already known to the needed precision, and it does not recompute any terminal state intersection.

If the final normalization audit allowed one inverse factor of p, the scalar budget would be \(-2\), giving
\[
F_p(N)=N+1-2\lfloor\log_p(N+1)\rfloor;
\]
then \(N\ge21\) suffices. The published \(-4\) bound and cutoff remain valid regardless.

## 5. Classification and remaining work

**New derived all-order lemma/application:** the scalar coefficient budget is controlled uniformly across all 38 curve/prime instances in the eight rank-one rows; the infinity cancellation is sign-independent; and the resulting analytic tail cutoff can be reduced from first omitted degree 23 to 20 under the standard normalization.

**Remaining finite checks:** match the exact package model/differential normalization (especially any constant unit at infinity), and certify the retained polynomial coefficients and precision propagation. The present note proves the analytic all-order tail, not the finite terminal-state computations.
