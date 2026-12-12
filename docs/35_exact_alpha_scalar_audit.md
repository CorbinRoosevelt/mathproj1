# Exact scalar audit for the (38,29) height-tail test

Date: 2026-12-08

## Purpose and decision

The next load-bearing arithmetic check is the pair of rank-one scalars
\[
\alpha_{UV,p}=\frac{h_p(G_{UV})}{\log_p(G_{UV})^2},
\qquad
\alpha_{UW,p}=\frac{h_p(G_{UW})}{\log_p(G_{UW})^2},
\]
for the quotient curves
\[
E_{UV}: y^2=x(x+603^2)(x+2204^2),\qquad
E_{UW}: y^2=x(x+603^2)(x+2285^2),
\]
at \(p=11,13\). The sufficient input used in the conditional all-order argument is
\[
v_p(\alpha_{UV,p})\ge -4,\qquad
v_p(\alpha_{UW,p})\ge -4.
\]
This document records exactly what must be computed and how the result is to be certified. **No numerical valuation is asserted here:** the public companion repository exposes the ZIP artifact but does not expose the deferred proof or generator records as individually fetchable text files, and the available repository search returned no indexed generator data. The values must not be guessed from rank-one status or finite-field data.

## Why this is the next bottleneck

The finite-disk geometry for (38,29) at 11 and 13 is already checked in [the quotient-reduction script](../scripts/check_38_29_quotient_reductions.py). The conditional coefficient proof in [the sigma-tail note](34_elliptic_sigma_local_height_tail.md) reduces the all-order estimate to:

1. integral local sigma/division-polynomial units in the precise models and differential conventions;
2. compatible global/local height normalization; and
3. the valuations of the two fixed alpha-scalars.

The third item is arithmetic data, not a consequence of the formal logarithm lemma. If \(\log_p(G)\) has extra p-divisibility, it can lower \(v_p(\alpha)\). Therefore this calculation should precede any further high-degree Taylor experiments.

## Required source data

For each quotient and each prime, the audit record must identify:

- the exact global minimal Weierstrass equation used by the companion computation, including any change of variables from the displayed model;
- the invariant differential (and its scaling relative to \(dx/(2y)\));
- the exact rational coordinates of the chosen rank-one generator \(G\), plus the rank-one certificate or reference to it;
- the exact definition of \(h_p\) used by the package, including the factor/sign relative to MST06, Bianchi, or Sage's padic_height_via_multiply;
- the exact definition and branch/normalization of \(\log_p(G)\);
- the Sage 10.9 call path, precision, and any normalization factors applied after the routine returns.

The generator must be the same point in both numerator and denominator. A change of invariant differential can alter the logarithm and height normalization; it must be transported explicitly rather than silently treated as a p-adic unit.

## Valuation certificate

For each row \((E,p)\), compute
\[
H=h_p(G),\qquad L=\log_p(G),\qquad A=H/L^2.
\]
Record certified lower precision and the first nonzero p-adic digit for \(H\) and \(L\), not just decimal approximations. If
\[
H=p^a u_H+O(p^{a+r}),\quad
L=p^b u_L+O(p^{b+s}),
\]
with \(u_H,u_L\in\mathbb Z_p^\times\), then
\[
v_p(A)=a-2b.
\]
This is certified only after the leading unit residues are proved nonzero at the stated precision. If either value is zero to the available precision, increase precision; do not report its valuation as exact.

The audit table to complete is:

| Curve | Prime | Generator coordinates | v_p(H) | v_p(L) | v_p(A)=v_p(H)-2v_p(L) | Meets -4? |
|---|---:|---|---:|---:|---:|---|
| E_UV | 11 | not exposed | — | — | — | unresolved |
| E_UW | 11 | not exposed | — | — | — | unresolved |
| E_UV | 13 | not exposed | — | — | — | unresolved |
| E_UW | 13 | not exposed | — | — | — | unresolved |

## Reproducibility protocol

Once the exact generator and model data are recovered:

1. Reconstruct each curve from the companion's exact model, not merely the isomorphic displayed equation.
2. Verify good ordinary reduction and minimality at the prime.
3. Recompute the rank-one generator independently where feasible; otherwise verify its supplied Mordell--Weil certificate and check that the point is non-torsion.
4. Evaluate L and H at successively increased p-adic precision, using the exact Sage 10.9 routine recorded by the package.
5. Reconcile the routine's convention with the local sigma expression. Bianchi's convention is -2p times MST06, while Harvey's stated convention is +2p times MST06; this published comparison differs by sign, not by a factor of p. The sign does not affect valuations, but a factor of p introduced elsewhere would.
6. Apply any differential or normalization conversion to both quantities as dictated by the height equation, then compute a-2b.
7. Cross-check at a second precision and, ideally, with a second implementation or an independently derived height formula.

A script that prints a floating-point approximation, or a p-adic value without a precision certificate and normalization record, is not sufficient.

## Decision rules

- If all four valuations are at least -4, the scalar-budget hypothesis for this representative fiber is certified. The all-order argument still needs the exact integral-unit and chart-normalization checks documented in [docs/34](34_elliptic_sigma_local_height_tail.md).
- If one valuation is below -4, the current sufficient bound is not established. Replace the fixed scalar budget by the actual minimum valuation and rederive the coefficient bound and tail cutoff. Do not infer that the sieve fails until this revised bound is compared with the required modulus.
- If H=0 or L=0, investigate the mathematical meaning (including torsion/kernel or normalization issues); do not divide by a numerically unresolved value.
- Only after this representative calculation closes should the same audit be replicated across the remaining rank-one terminal rows. A successful (38,29) calculation alone does not prove uniformity over all fibers.

## Source-access finding

The public repository search for PROOF_UNIFORM_HEIGHT_UPGRADES, 38_29, and generator/height/logarithm terms returned no indexed text matches. Direct fetch attempts for the README, deferred proof path, and root manifest did not return file contents; the repository is therefore currently available through its binary ZIP rather than individually inspectable source paths in this workflow. This is an access limitation, not evidence that the generator data are absent from the archive.

## Research-method checkpoint

Further formal-series expansions, finite-degree coefficient tables, or repeated finite-field enumerations will not resolve this scalar question. The next productive input is the exact generator/model/height record from the companion artifact, after which a short certified p-adic computation decides the threshold. Until that data are exposed, the honest status is **unresolved**, not pass and not counterexample.


## 2026-12-12 refinement: the named generator is not essential

The scalar
\[
\alpha_p(P)=h_p(P)/\log_p(P)^2
\]
is independent of the chosen non-torsion rational point on a rank-one elliptic curve. If \(P=nG+T\) with \(T\) torsion, then the p-adic logarithm kills torsion and is additive, while the quadratic p-adic height kills torsion and its associated bilinear pairing pairs torsion trivially. Thus
\[
\log_p(P)=n\log_p(G),\qquad h_p(P)=n^2h_p(G),
\]
and the ratio is unchanged.

Accordingly, the actual computational input can be any exact rational non-torsion point, not necessarily the companion's named generator or a saturated generator. The rank-one hypothesis remains essential: without it, two non-torsion points need not lie in the same rational rank-one direction. This refinement reduces the data-recovery burden but does not supply the missing point or any of the four p-adic valuations. See [docs/67](67_integral_sigma_unit_and_scalar_invariance.md) for the proof and the integral finite-disk sigma-unit lemma.


## 2026-12-12 refinement: an exact lower bound may replace the four scalar computations

The arithmetic and local-height decomposition in [docs/68](68_p_integrality_bound_for_rank_one_height_scalar.md) give a stronger route than evaluating the four exact scalar valuations. For these two curves, the bad-prime component-group exponents have no factor 11 or 13; the good-prime local height and the p-adic elliptic logarithm are both in p Z_p. Under the standard global height normalization this gives
\[
v_p(h_p(P))\ge1,\qquad v_p(\log_p(P))\ge1,
\qquad v_p(\alpha_p(P))\ge-1.
\]
The documented \(\pm2p\) normalization only improves this bound. Even allowing one inverse factor of p would give \(v_p(\alpha)\ge-2\), still above the required -4.

Therefore the exact four valuations in the table are no longer necessary to establish the scalar-budget inequality, provided the package's normalization is matched to the stated global decomposition and the component-correction denominator convention. They remain useful only if an exact scalar value is independently desired. The arithmetic inputs are reproducible with [scripts/check_38_29_p_integrality_data.py](../scripts/check_38_29_p_integrality_data.py). This is a conditional lower-bound proof, not an exact scalar evaluation.
