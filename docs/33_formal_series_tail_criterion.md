# 33. A formal-series criterion for the uniform height-tail bound

Dec 8, 2026.

## Purpose

The target all-order estimate in the Cipollini height sieve is

\[
v_p\\(c_N\\)\ge -4-2\lfloor\log_p(N+1)\rfloor.
\]

This note isolates a sufficient algebraic criterion for that estimate. It does **not** claim that the specific \((38,29)\) chart expressions have yet been put into this form.

## Lemma: coefficients of a logarithm

Let \(A(T)\in 1+T\mathbf Z_p[[T]]\). Write

\[
\log A(T)=\sum_{N\ge1} a_NT^N.
\]

Then

\[
v_p(a_N)\ge -\lfloor\log_p N\rfloor.
\]

**Proof.** Put \(U=A-1\in T\mathbf Z_p[[T]]\). In
\[
\log(1+U)=\sum_{k\ge1}(-1)^{k+1}U^k/k,
\]
the coefficient of \(T^N\) receives contributions only from \(1\le k\le N\). Every coefficient of \(U^k\) is integral, and
\[
v_p(k)\le\lfloor\log_p N\rfloor
\]
for those k. The non-Archimedean triangle inequality gives the claim.

## Corollary: products of two logarithms

If \(A,B\in1+T\mathbf Z_p[[T]]\), then the coefficient of \(T^N\) in \(\log A(T)\log B(T)\) has valuation at least
\[
-2\lfloor\log_p(N+1)\rfloor.
\]
Indeed, each contributing product has degrees \(i,j\ge1\), \(i+j=N\), and each logarithm coefficient has valuation at least \(-\lfloor\log_p(i)\rfloor\) or \(-\lfloor\log_p(j)\rfloor\). Both are bounded below by \(-\lfloor\log_p(N+1)\rfloor\).

Thus any expression
\[
\rho(T)=p^{-4}\bigl(G(T)+\sum_r u_r(T)\log A_r(T)
+\sum_s v_s(T)\log B_s(T)\log C_s(T)\bigr)
\]
with integral power series \(G,u_r,v_s\), and all \(A_r,B_s,C_s\in1+T\mathbf Z_p[[T]]\), satisfies the target coefficient bound. (Terms with one logarithm satisfy the stronger one-log bound.) Finite sums preserve the bound.

More generally, a prefactor of valuation at least -4 is enough; it need not literally be \(p^{-4}\).

## What this reduces the audit to

For each accepted chart of \(E_{UV}\) and \(E_{UW}\) at \((38,29)\), for p=11 and 13, extract from the companion proof:

1. The exact expression for the local height difference \(\rho(T)\).
2. The coordinate substitution from chart parameter to T, and proof it is integral (or its exact denominator valuation).
3. A factorization of each logarithm argument as a unit constant times an element of \(1+T\mathbf Z_p[[T]]\).
4. The total valuation of all fixed prefactors, including any denominators from changes of variables, local height normalizations, and component corrections.
5. Confirmation that no operation outside the lemma's closure class occurs (for example, division by a nonunit power series, an uncontrolled inverse, or a further integration).

The main burden is therefore an explicit chart-by-chart normal-form identity, not checking finitely many coefficients. Once that identity is established, the all-order estimate follows formally and no coefficient cutoff is needed.

## Scope and caveats

- This is a sufficient criterion, not a necessary one.
- It does not establish that the companion proof has the required representation.
- It does not replace the separate proof that every rational point under consideration lies in one of the accepted charts.
- It does not certify the finite \(\Omega\)-overapproximation or the global Kummer-state transitions.
- The previously proved truncation arithmetic then applies: for p>=11 and N>=23,
  \[
  N-1-2\lfloor\log_p(N+1)\rfloor\ge20,
  \]
  so the omitted terms after scaling T=pz and multiplying by p^3 vanish modulo p^20, provided the coefficient estimate has been proved.

## Literature context

Standard p-adic height constructions use local parameters and the p-adic sigma function; explicit power-series algorithms for these objects are available in the literature. Those constructions support the plausibility of deriving a chart normal form, but do not by themselves prove the particular factorization and prefactor bounds required here. See the discussion of the sigma function and formal parameter in *p-Adic Heights and Log Convergence*, and the explicit local-parameter series in *Efficient Computation of p-Adic Heights*.

## Status

- Formal logarithm coefficient lemma: proved here.
- Two-log product bound: proved here.
- Applicability to the exact Cipollini chart formulas: not yet established.
- All-order height-tail estimate for the target fibers: remains unverified pending the explicit normal-form extraction.


## Extension: formal logarithms and integral substitutions

The same denominator estimate applies to a broader class than literal logarithms of units.

**Primitive-series lemma.** If \(g(T)=\sum_{n\ge0}b_nT^n\in\mathbb Z_p[[T]]\), and
\[
F(T)=\int_0^T g(t)\,dt=\sum_{N\ge1}\frac{b_{N-1}}{N}T^N,
\]
then
\[
v_p([T^N]F)\ge-\lfloor\log_p N\rfloor.
\]
This is immediate from \(v_p(b_{N-1})\ge0\) and \(v_p(N)\le\lfloor\log_pN\rfloor\). In particular, the formal group logarithm has this bound whenever the invariant differential, expressed in an integral formal parameter on a good-reduction chart, has integral coefficients. Its square therefore satisfies the same two-factor bound as a product of two logarithms.

**Integral substitution.** If \(\phi(T)\in T\mathbb Z_p[[T]]\), then \(A(\phi(T))\in1+T\mathbb Z_p[[T]]\) for every \(A\in1+T\mathbb Z_p[[T]]\). Thus integral changes of chart preserve the logarithm lemma. The same is true for primitive series after composing the integral differential with an integral chart map and applying the chain rule.

These observations fit the standard local-height architecture: the canonical p-adic sigma function is  \(\sigma_p(t)=tS(t)\), with \(S(t)\in1+t\mathbb Z_p[[t]]\) on the formal group, so the nonsingular unit factor contributes \(\log S(t)\). The formal logarithm contributes a primitive series, and its square is a two-factor term. Harvey's thesis records the integral sigma expansion and the local height expression in terms of sigma; Mazur–Stein–Tate give explicit sigma-function computation. See [Harvey, *The canonical p-adic height*](https://www.sagemath.org/files/thesis/harvey-thesis-2008.pdf) and [Mazur–Stein–Tate, *Computation of p-adic heights and log convergence*](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/Computation-of-p-Adic-Heights-and-Log-Convergence.pdf).

**Important chart caveat.** This does not license treating \(\log t\) as a power series at \(t=0\): it is singular there. A chart whose sigma/local-height expression contains such a term must either stay on a unit chart, factor and remove the known zero/pole contribution exactly, or prove that the singular term cancels in the height difference. Likewise, a nonintegral chart substitution or division by a nonunit series changes the coefficient budget and must be accounted for explicitly. The chart normal form must display these operations, not hide them inside the phrase "analytic expansion."

## Sharpened test for the companion derivation

The useful target is now a slightly broader closure class:
- integral power series;
- primitives of integral power series (including formal group logarithms);
- logarithms of \((1+T\mathbb Z_p[[T]])\) units (including the sigma unit factor);
- products of at most two members of the latter two denominator-controlled classes;
- multiplication by integral series and finite sums;
- integral chart substitutions.

A total fixed prefactor valuation of at least \(-4\) then gives the target \(c_N\) bound. The companion proof must still show that every accepted chart belongs to this class, with all singular factors, denominators, and component corrections explicitly handled. This remains the missing application step, not a consequence of general sigma-function existence alone.


## 2026-12-08 literature check: a direct coefficient-bound precedent

A more directly relevant precedent surfaced than the sigma-normal-form route. Duque-Rosero, Hashimoto, and Spelier, *Geometric quadratic Chabauty and p-adic heights*, **Expositiones Mathematicae 41 (2023), 631–674**, Proposition 5.2, state a coefficient bound for the local height coordinates on a residue disk. In their notation, for the height coordinates (the last \(\rho-1\) components), the coefficient of \(\nu^n\) has valuation at least
\[
n-1-2\lfloor\log_p n\rfloor+v,
\]
where (v) is an explicit constant built from the filtration splitting and local geometric data. They explain that this follows from the analytic coefficient estimate for Nekovář heights in their cited Lemma 4.5, after the coordinate normalization; their Remark 5.3 computes (v=0) in an example and discusses when this may occur more generally.

This is strikingly close to the target in the Cipollini audit. If the companion's chart parameter is (T=p\nu), then a bound
\[
v_p([\nu^n]\rho(p\nu))\ge n-1-2\lfloor\log_p n\rfloor+v
\]
is equivalent to
\[
v_p([T^n]\rho(T))\ge -1-2\lfloor\log_p n\rfloor+v.
\]
Thus the target (-4-2\lfloor\log_p(n+1)\rfloor) would follow, up to the harmless (n) versus (n+1) index adjustment, if the relevant height coordinate has the same analytic construction and its explicit constant satisfies (v\ge-3).

**This is a genuine alternative to forcing the expression into the elementary two-log normal form.** The direct height theorem already handles the analytic height object and its coefficient growth. The audit should now first compare the Cipollini \(\rho(T)\) with the Nekovář-height coordinate covered by Proposition 5.2, identify the exact coordinate scaling, and calculate the corresponding constant (v). Only if the constructions do not match should we return to a chart-by-chart sigma expansion.

Important limitations:
- Proposition 5.2 is stated in the geometric quadratic Chabauty setting and does not automatically apply to Cipollini's elliptic quotient height differences.
- Its constant (v) depends on explicit data; the example with (v=0) is not a universal bound.
- The source's coefficient estimate is for its own chosen residue-disk coordinates. Any change of variable must be tracked exactly.
- It is not yet known whether Cipollini's (\rho\) is literally a Nekovář height coordinate, a difference of such coordinates, or a related elliptic local-height expression.

**Reference:** J. Duque-Rosero, S. Hashimoto, and P. Spelier, “Geometric quadratic Chabauty and (p)-adic heights,” *Expositiones Mathematicae* 41 (2023), 631–674, DOI 10.1016/j.exmath.2023.05.003, especially Proposition 5.2 and Remark 5.3.


## Addendum: the actual elliptic local-height decomposition (Dec 8, 2026)

The full Cipollini paper is now accessible. Its equation (9) writes the terminal series as
\[
\rho(T)=\lambda_B(P_B(T))-\lambda_C(P_C(T))
-\alpha_B L_B(P_B(T))^2+\alpha_C L_C(P_C(T))^2.
\]
This makes the elliptic sigma-function route more direct than a generic Nekovář-height comparison.

Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, arXiv:1904.04622v2, Proposition 2.5 and §4.1, records
\[
\lambda_p(P)=-2\log_p(\sigma_p(P)),\qquad
\lambda_p([m]P)=m^2\lambda_p(P)-2\log_p(f_m(P)).
\]
On a residue disk where the reduced point has order \(m\) prime to \(p\), the sigma function at \([m]P\) and the division polynomial \(f_m(P)\) have the same simple zero divisor. Their quotient is therefore an analytic unit after cancellation, giving a local height as a fixed scalar times the logarithm of an integral unit, once the integral-model hypotheses are checked. Bianchi explicitly uses this common-zero cancellation to replace double Coleman integrals by sigma functions and division polynomials.

For the (38,29) quotients at \(p=11,13\), the finite-field group orders are respectively \(8,16\) at 11 and \(16,16\) at 13. Thus all finite residue-point orders are prime to \(p\). This resolves the multiplication-index issue on finite charts. The remaining scalar budget is the exact condition \(v_p(\alpha_B),v_p(\alpha_C)\ge-4\), with all normalization factors included; branch-chart integrality and infinity cancellation also remain to be checked. See [docs/34](34_elliptic_sigma_local_height_tail.md) for the derivation and obligations.

The earlier Proposition 5.2 precedent of Duque-Rosero–Hashimoto–Spelier remains an independent conceptual cross-check, but it is no longer the primary path: the sigma/division-polynomial expression matches the elliptic terms that actually occur in \(\rho\).
