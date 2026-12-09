# 31. Audit of the uniform p-adic height tail bound

**Date:** 2026-12-08  
**Status:** proof obligation isolated; no independent proof of the all-order coefficient bound yet.

## 1. Target and conditional truncation

The Cipollini bounded-fiber paper, arXiv:2609.14526v1, states an all-order estimate for the coefficient \(c_N\) of the local height-difference expansion on each accepted chart:
\[
v_p(c_N)\ge -4-2\lfloor\log_p(N+1)\rfloor.
\]
After putting \(T=pz\) and multiplying the series by \(p^3\), the \(N\)-th term has valuation at least
\[
N-1-2\lfloor\log_p(N+1)\rfloor.
\]
For \(p\ge 11\) and \(N\ge23\), this is at least 20. Indeed it is enough to prove
\(2\lfloor\log_{11}(N+1)\rfloor\le N-21\). If
\(k=\lfloor\log_{11}(N+1)\rfloor\), then for \(k=1\) this follows from \(N\ge23\); for \(k\ge2\), \(N\ge11^k-1\), so \(N-21\ge11^k-22\ge2k\). Thus the claimed coefficient bound, if established on every accepted chart, is sufficient for the claimed mod-\(p^{20}\) tail truncation.

This is a conditional implication, not a proof of the coefficient estimate.

## 2. What Naskręcki–Verzobio actually supplies

B. Naskręcki and M. Verzobio, “Common valuations of division polynomials,” *Proceedings of the Royal Society of Edinburgh A* **155** (2025), 1646–1660, DOI [10.1017/prm.2024.7](https://doi.org/10.1017/prm.2024.7), prove a precise formula for the common/cancellation valuation
\[
k_{v,n}=\min\{v(\psi_n(P)^2),v(\phi_n(P))\}.
\]
For a minimal Weierstrass model and a point singular modulo \(v\), their Theorem 1.1 gives
\[
k_{v,n}=n^2c_v(P)-c_v(nP),
\]
where \(c_v(P)\) depends only on the component of the Néron model met by \(P\), and the correction term is periodic along the multiples \(nP\). For nonsingular reduction they give
\(k_{v,n}=\min\{0,n^2v(x(P))\}\).
Their Lemma 3.3 also gives, when \(nP\ne O\),
\[
\widehat\lambda_v(nP)
=n^2\widehat\lambda_v(P)+v(\psi_n(P))
-\frac{n^2-1}{12}v(\Delta).
\]
These are strong pointwise identities for a fixed elliptic curve and a fixed point over a discrete valuation field. The paper also recalls
\(x(nP)=\phi_n(P)/\psi_n(P)^2\) and the division-polynomial recurrence identities.

**Important limitation:** these results do not, by themselves, bound the valuations of every Taylor coefficient of a *varying analytic family* \(P=P(T)\), nor do they establish uniformity over all accepted residue disks/charts. A pointwise bound in the multiplication index \(n\) is not automatically a coefficientwise bound in the chart parameter \(T\). A separate analytic/formal-group argument is required to pass from the local-height/division-polynomial identities to the claimed \(c_N\) estimate.

## 3. Exact proof obligations for the (38,29) test case

The first independent test should be the two quotient curves named in the paper's terminal row for (38,29), \(E_{UV}\) and \(E_{UW}\), at the stated good primes \(p=11,13\). For each quotient and each accepted chart, record:

1. The minimal Weierstrass model over \(\mathbb Q_p\), its discriminant valuation, and the reduction type.
2. The chart's explicit analytic point \(P(T)\), its parameter normalization, and the exact disk/domain of convergence.
3. The local height-difference function \(\rho(T)\), including all component/correction terms and the sign convention.
4. An explicit coefficient formula or recurrence for \(c_N\), derived from the chart expansion (not inferred only from sampled values).
5. A proof of the uniform lower bound for all \(N\), including denominators and cancellations.
6. A proof that the same estimate holds on every accepted chart, including any exceptional/branch/infinity charts.

Finite coefficient calculations through \(N=50\) are a useful falsification screen, but cannot prove an all-order estimate. A single counterexample coefficient would refute the proposed bound on that chart; passing the finite screen is not a proof.

## 4. Current evidence and interpretation

- The user's supplied independent \(\Omega\)-overapproximation certificate for (38,29) reports PASS_INDEPENDENT_EXHAUSTIVE_OMEGA_OVERAPPROXIMATION, ten bad primes, no depth-limit exclusions, and conservative retention of unknown square tests. This supports the finite bad-prime state computation as advertised, but it does not establish the good-prime height-series tail.
- The paper's (38,29) terminal row is reported as a global Kummer/height-state reduction \(4\to1\to0\), with the bad-prime \(\Omega\) stage separate from the good-prime height sieves at 11 and 13. These are state counts, not rational-point counts.
- The machine-generated Pith review of arXiv:2609.14526v1 identifies the deferred all-order tail estimate as a major audit target. It is not a human referee report and is not itself evidence that the estimate is false.
- The five-quotient/fifth-quotient route is not a substitute for auditing this claimed proof. Reconstruct the published \(\Omega\to4\to1\to0\) chain first; only pursue an additional quotient if it gives a demonstrably independent restriction.

## 5. Decision rule

Do not mark the 968-fiber theorem disproved or verified on the basis of this audit. The tail estimate remains a load-bearing conditional proof obligation until its derivation is reconstructed. If the coefficient bound is derived, test it on (38,29) and then audit chart uniformity. If it fails, identify exactly which of the 52 height-sieve fibers depend on the affected chart/lemma before revising any global conclusion.

## References

- Cipollini, “Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem,” arXiv:2609.14526v1 (2026), [arXiv](https://arxiv.org/abs/2609.14526), especially §3, Proposition 5, and the terminal-fiber table.
- Naskręcki–Verzobio, “Common valuations of division polynomials,” *Proc. R. Soc. Edinburgh A* 155 (2025), 1646–1660, [DOI](https://doi.org/10.1017/prm.2024.7).


## 6. New direct local-height route for (38,29) (Dec 8, 2026)

The paper's equation (9) makes the target series explicit:
\[
\rho=\lambda_{UV}(P_{UV})-\lambda_{UW}(P_{UW})
-\alpha_{UV}L_{UV}(P_{UV})^2+\alpha_{UW}L_{UW}(P_{UW})^2.
\]
Bianchi's sigma/division-polynomial identities give a local normal form for each finite-disk height:
\[
\lambda_p(P)=-\frac{2}{m^2}
\log_p\!\left(\frac{\sigma_p(t([m]P))}{f_m(P)}\right),
\]
where \(m\) is the order of the reduction of \(P\), provided \(p\nmid m\). The quotient is an integral analytic unit after cancellation of its common simple zero divisor. The abelian logarithm terms are formal-group logarithms after the same prime-to-\(p\) multiplication.

For (38,29), exact point counts and a complete enumeration of the affine genus-five \(\mathbb F_p\)-points give:
- \(p=11\): 8 affine points; the \(UV\) and \(UW\) quotient points all have order 2.
- \(p=13\): 16 affine points; \(UV\)-orders are 2 (8 points) and 4 (8 points); all \(UW\)-orders are 2.
- The eight points at infinity are handled separately: with \(z=1/T\), \(t_{ij}=-z/(s_i s_j)\), so the ratio of the two sigma functions is an analytic unit and the singular local-height terms cancel.

The finite/branch disks are therefore much closer to settled than the earlier checklist suggested. The quotient maps \(P_{ij}=(T^2,T y_i y_j)\) are integral on the finite affine model, so the local unit and formal logarithm pull back integrally even at ramification points. The smoothness check is \(U,V,W\not\equiv0\) and \(U^2,V^2,W^2\) pairwise distinct mod \(p\), which holds at 11 and 13.

The remaining decisive numerical obligation is the normalization-aware valuation of \(\alpha_{UV},\alpha_{UW}\): the current sufficient bound is \(v_p(\alpha_i)\ge-4\). Exact local-height/differential normalizations must be included. If these pass, the sigma-unit terms lose at most one logarithmic factor and the squared formal logarithms lose at most \(2\lfloor\log_p(N+1)\rfloor\), yielding the target all-order estimate. Full derivation and reproducible finite-field script are in [docs/34](34_elliptic_sigma_local_height_tail.md) and [scripts/check_38_29_quotient_reductions.py](../scripts/check_38_29_quotient_reductions.py).

Method review: this is now the preferred path because it matches the actual elliptic-height decomposition in equation (9), rather than trying to force the whole expression into an abstract Nekovář-height theorem. It is not a metric-driven detour: the finite-field checks establish the exact prime-to-\(p\) hypotheses needed by the sigma identity. Do not generalize to the other seven terminal fibers until the (38,29) alpha and infinity checks are closed.


## 7. Exact literature formula now identified (Dec 8, 2026)

Bianchi, §4.1 equation (11), gives exactly the residue-disk identity needed for the local-height summands:
\[
\lambda_p(Q)=-\frac{2}{m^2}\log_p\left(
\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}
\right),\qquad m\overline Q=O,\quad p\nmid m.
\]
The sigma numerator and division polynomial have the same simple zeros, so their quotient extends analytically across the disk. Bianchi's footnote 7 explicitly allows \(m\) to be the order of the reduced point. In the ordinary case \(\sigma_p^{(\gamma)}\) is the Mazur–Tate sigma function for the unit-root splitting. This is a direct statement about the entire local height \(\lambda_p\), not just its formal-group restriction.

The exact \((38,29)\) residue-order enumeration therefore supplies the prime-to-\(p\) multiplication indices required by this theorem on every finite disk: \(m=2\) at 11, and \(m=2,4\) at 13. The remaining coefficient estimate is then the sum of (i) one logarithm of an integral unit for each local-height summand, and (ii) the two squared formal-logarithm terms with prefactors \(\alpha_{UV},\alpha_{UW}\). The sufficient scalar condition remains \(v_p(\alpha_i)\ge-4\). The sigma formula does not remove the need to verify these global rank-one scalars.

The eight infinity points are not covered by the finite residue-disk formula with a finite elliptic point; their local-height difference is handled by the formal-parameter ratio in docs/34. See docs/34 §7 for the normalization and integrality caveats.


### Scalar-budget caution

The bound \(v_p(\alpha_i)\ge-4\) is a sufficient condition for the two global rank-one correction terms. It is not a consequence of rank one alone. Since
\[
\alpha_i=\frac{h_p(G_i)}{\log_p(G_i)^2},
\]
the valuation depends on the actual generator and the normalization of both the global height and elliptic logarithm. The fact that \(h_p(G_i)\) and \(\log_p(G_i)\) are \(p\)-adically integral (or divisible by \(p\)) does not bound the ratio unless one also controls the valuation of the logarithm. Thus the exact package generator and height data, rather than a generic integrality argument, are needed to close this step.


## 8. Conditional all-order coefficient proof now explicit

Docs/34 §8 proves the needed coefficient lemmas. If \(u(s)\in p\mathbb Z_p+s\mathbb Z_p[[s]]\) and \(\ell(t)=\sum b_nt^n/n\) is an integral formal-group logarithm, then
\[
v_p([s^N]\ell(u(s)))\ge-\lfloor\log_p(N+1)\rfloor.
\]
If \(U(s)\in1+s\mathbb Z_p[[s]]\), then
\[
v_p([s^N]\log U(s))\ge-\lfloor\log_p N\rfloor.
\]
These are all-order statements, not finite precision observations. Applying them to the local sigma quotient and the two squared elliptic logarithms proves the desired tail estimate on each finite chart, and the sigma-ratio argument gives the same result at infinity, provided the exact integral-unit and normalization conditions hold and \(v_p(\alpha_i)\ge-4\).

Thus the remaining question is now sharply localized: certify the two scalar valuations and verify that the companion's chosen invariant differentials and p-adic height conventions give the integral units/logarithms used in docs/34. The geometric and coefficient-growth parts are otherwise reduced to explicit lemmas.


A further exact refinement: the finite \(T\)-support is only \(T=0\) (eight points) at \(p=11\), and \(T=0\) (eight points) plus \(T=\pm2\) (four points each) at \(p=13\). The latter are precisely the two rational \(W\)-branch disks. Thus there are no generic finite \(T\)-residue disks to audit at either sieve prime. At \(T=\pm2\), \(y_W\) is a local parameter; the \(UW\) quotient map is unramified and the \(UV\) map has tame ramification index 2. The script asserts this exact \(T\)-support.


One coefficient detail was checked explicitly in docs/34: on a finite disk the abelian logarithm need not have zero constant term. Its constant is nevertheless in \(p\mathbb Z_p\), because the reduced quotient point is killed by \(m_i\) and \(m_iP_i\) lies in the formal group. Splitting \(L_i=c_i+\widetilde L_i\) with \(c_i\in p\mathbb Z_p\) preserves the same two-logarithm coefficient bound for \(L_i^2\). This avoids an implicit zero-constant assumption in the product estimate.
