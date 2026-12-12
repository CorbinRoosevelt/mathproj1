# 70. Sign-uniform infinity-chart cancellation and conditional rank-one tail

Date: 2026-12-12

## Scope and correction

This note proves a useful geometric fact: the infinity-chart local-height difference is even in the parameter, has zero constant and linear terms under the displayed invariant-differential normalization, and the proof is uniform over all eight sign choices.

**Correction to the earlier version:** the claimed unconditional coefficient bound
\[
v_p([s^N]\rho)\ge -1-2\lfloor\log_p(N+1)\rfloor
\]
and the resulting first-omitted-degree-20 cutoff were based on the invalid inference that p-integrality of both \(h_p(G)\) and \(\log_p(G)\) bounds \(h_p(G)/\log_p(G)^2\). It does not: the logarithm may be more highly p-divisible. Those scalar and cutoff conclusions are withdrawn.

The valid coefficient statement is conditional on the actual scalar budget
\[
c=\max\{0,-v_p(\alpha_B),-v_p(\alpha_C)\},
\]
as in [doc 66](66_scalar_valuation_adaptive_tail_cutoff.md). The infinity cancellation and finite-disk geometry below remain valid.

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

For
\[
E_{ij}:Y^2=X(X+d_i^2)(X+d_j^2),\qquad
P_{ij}=(T^2,T y_i y_j),
\]
the elliptic formal parameter is
\[
t_{ij}=-X/Y=-\frac{z}{s_i(z)s_j(z)}.
\]
For
\[
E_A:Y^2=(X+U^2)(X+V^2)(X+W^2),\qquad
P_A=(T^2,y_Uy_Vy_W),
\]
it is
\[
t_A=-X/Y=-\frac{z}{s_U(z)s_V(z)s_W(z)}.
\]

Every parameter is \(z\) times an even integral unit. The ratio of any two parameters occurring in one of the eight rank-one quotient pairs is
\[
\frac{t_B}{t_C}=\varepsilon u(z),
\qquad
\varepsilon\in\{\pm1\},\quad
u(z)\in1+z^2\mathbb Z_p[[z^2]].
\tag{1}
\]

The normalized good-ordinary sigma functions have the form
\[
\sigma_i(t)=tS_i(t),\qquad
S_i(t)\in1+t^2\mathbb Z_p[[t^2]].
\]
Consequently
\[
\frac{\sigma_B(t_B)}{\sigma_C(t_C)}
=\varepsilon U(z),
\qquad U(z)\in1+z^2\mathbb Z_p[[z^2]].
\]
For odd p, \(\log_p(\varepsilon)=0\). Therefore
\[
\lambda_B(P_B(z))-\lambda_C(P_C(z))
=-2\log_p U(z)
\in z^2\mathbb Q_p[[z^2]].
\tag{2}
\]
This proves for all eight sign triples simultaneously that the local-height difference is even in \(z\) and has zero constant and linear terms.

The abelian formal logarithms are odd in their formal parameters. Since each \(t_i(z)\) is odd, \(L_i(P_i(z))\) is odd and its square is even with order at least two. Thus
\[
\rho(0)=\rho'(0)=0
\]
for the displayed model/differential normalization. No separate sign-by-sign expansion is needed.

The calculation uses the canonical invariant differentials \(dX/(2Y)\) on the displayed quotient models. If the package uses p-adically unit-isomorphic minimal models, positive-degree coefficient bounds are unchanged; the constant unit in (1) must be transported explicitly for the exact boundary constant. Under the displayed normalization it is \(\pm1\), so its p-adic logarithm is zero.

## 2. Finite and branch charts

For each of the 19 fiber/prime pairs in Table (14), [doc 69](69_general_rank_one_height_scalar_integrality_criterion.md) records exact checks that:
- the genus-five source curve has good reduction;
- each quotient curve used has good ordinary reduction;
- \(p\nmid\#E(\mathbb F_p)\).

Let \(\bar P\) be any point of the source curve over \(\mathbb F_p\), and let \(\bar Q\) be its image on a quotient elliptic curve. The order \(m\) of \(\bar Q\) divides \(\#E(\mathbb F_p)\), so \(p\nmid m\). The prime-to-p torsion scheme is étale, and the sigma zero and division-polynomial zero cancel to an integral unit. The general prime-to-p version of this argument is recorded in [doc 67](67_integral_sigma_unit_and_scalar_invariance.md).

The quotient maps
\[
P_{ij}=(T^2,T y_i y_j),\qquad
P_A=(T^2,y_Uy_Vy_W)
\]
are integral on the finite affine source model. Pullback of an integral analytic unit remains an integral analytic unit even at ramification points.

For the abelian logarithm, on a disk with local parameter \(s\), multiplication by the prime-to-p integer \(m\) gives
\[
u(s)=t([m]P(s))\in p\mathbb Z_p+s\mathbb Z_p[[s]].
\]
The formal-log coefficient lemma gives
\[
v_p([s^N]L_i(P_i(s)))\ge-\lfloor\log_p(N+1)\rfloor,
\]
and hence
\[
v_p([s^N]L_i(P_i(s))^2)
\ge-2\lfloor\log_p(N+1)\rfloor.
\tag{3}
\]
The local sigma-unit logarithms have the one-log bound
\[
v_p([s^N]\log U(s))\ge-\lfloor\log_p N\rfloor.
\tag{4}
\]

## 3. Correct conditional all-order coefficient bound

Suppose the actual scalar budget on a given quotient pair is certified:
\[
v_p(\alpha_B),v_p(\alpha_C)\ge-c.
\]
Then (3) bounds the squared-log terms by
\[
-c-2\lfloor\log_p(N+1)\rfloor.
\]
The local-height terms satisfy the stronger one-log estimate (4). Thus on every finite chart, and by (2) on every infinity chart,
\[
\boxed{
v_p([s^N]\rho)\ge
-c-2\lfloor\log_p(N+1)\rfloor.
}
\tag{5}
\]
This is precisely the hypothesis used by the adaptive tail criterion in doc 66. The local geometry no longer requires separate branch-point expansions; the unresolved input is the scalar budget itself.

## 4. Tail consequence only after c is certified

After \(T=pz\) and multiplication by \(p^3\), the degree-\(N\) term has valuation at least
\[
F_{p,c}(N)=N+3-c-2\lfloor\log_p(N+1)\rfloor.
\]
Use the exact two-endpoint test in [doc 66](66_scalar_valuation_adaptive_tail_cutoff.md) to choose the first omitted degree. The published choice \(c=4,N_0=23\) gives the stated \(p^{20}\) tail. No improved cutoff is claimed until the actual scalar valuation (or a valid upper bound on the logarithm valuation) is known.

## 5. Classification and remaining work

**Established:** sign-independent infinity cancellation; vanishing constant and linear terms in the displayed normalization; integral finite/branch quotient-map pullbacks; all-order formal-log and sigma-unit coefficient estimates; and the conditional bound (5).

**Unresolved:** the actual \(v_p(\alpha_i)\) budget, including an upper bound for \(v_p(\log_p(G_i))\), and exact transport of any package differential/model constants. The finite retained-polynomial precision is a separate issue.
