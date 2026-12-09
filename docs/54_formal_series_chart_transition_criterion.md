# 54. Formal-series chart-transition criterion for the tail audit

Date: 2026-12-08

## Novelty gate

- **Question:** Which local coordinate changes preserve an already-proved logarithmic coefficient lower bound without a new coefficient calculation?
- **Prior art checked:** docs/34, docs/38, docs/43, docs/53, and the paper's stated bound on every accepted chart. This is elementary non-Archimedean formal-series algebra, not claimed as a new theorem.
- **Known:** The paper states the bound separately on every accepted chart but does not list the chart transition data in the paper body.
- **Delta:** Give a precise sufficient criterion that distinguishes harmless zero-centred integral reparametrizations from translations and infinity changes that cannot be justified by formal composition alone.
- **Value:** Reduces the companion-proof audit to checking a finite list of chart transition hypotheses; prevents silently transporting a bound across a nonzero centre.
- **Pruning:** If the companion proof already gives direct coefficient bounds for every chart, this lemma is only a consistency check and no further generalization is needed.
- **Effort cap:** Prove the elementary criterion and list its limits; no numerical coefficient experiments.

## Coefficient bound and zero-centred composition

Let \(p\) be a prime, \(c\in\mathbb R\), and
\[
f(T)=\sum_{n\ge0}a_nT^n,\qquad
v_p(a_n)\ge -c-2\lfloor\log_p(n+1)\rfloor.
\]
Let
\[
\phi(u)=\sum_{j\ge1}c_ju^j\in\mathbb Z_p[[u]]
\]
have zero constant term. Then
\[
f(\phi(u))=\sum_{N\ge0}b_Nu^N
\]
satisfies the same bound:
\[
v_p(b_N)\ge -c-2\lfloor\log_p(N+1)\rfloor.
\]

**Proof.** Since \(\phi(0)=0\), the coefficient of \(u^N\) in \(\phi(u)^n\) is zero for \(n>N\). Hence
\[
b_N=\sum_{n=0}^{N}a_n [u^N]\phi(u)^n.
\]
Every \([u^N]\phi(u)^n\) is \(p\)-integral. For \(n\le N\),
\[
-c-2\lfloor\log_p(n+1)\rfloor
\ge -c-2\lfloor\log_p(N+1)\rfloor.
\]
The non-Archimedean triangle inequality gives the claimed bound.

Consequences:
- Integral changes \(T=u+\cdots\) with zero constant preserve the bound.
- Ramified changes \(T=u^e h(u)\), with \(e\ge1\), \(h(u)\in\mathbb Z_p[[u]]\), also preserve it.
- Integral unit changes of the local parameter and multiplication by \(p^r\) do not worsen it; the latter improves degree-\(N\) coefficients by \(rN\).

## What the lemma does not justify

1. **Translation to a unit centre.** Substituting \(T=b+u\) with \(b\in\mathbb Z_p^\times\) gives a coefficient involving infinitely many \(a_n\), not the finite sum above. The original lower bound alone does not even guarantee convergence of that translated series at \(b\). A local expansion at that centre, with its own convergence and coefficient estimates, is required.
2. **A centre with only one factor of \(p\).** If \(v_p(b)=1\), the composition is better behaved, but the simple finite-composition proof no longer applies. A separate quantitative estimate on the infinite coefficient sums is needed; do not assume the same constant \(-c\) without proving it.
3. **Infinity.** The substitution \(T=1/u\) is Laurent, not a zero-centred formal power-series substitution. After cancellations and re-expansion, the coefficient bound must be established for the infinity chart itself.
4. **Nonintegral transitions.** If coefficients of \(\phi\) have negative valuation, the composition can lose precision. The loss must be computed explicitly.
5. **Scalar multiplication and chart normalization.** A factor \(p^{-r}\), a nonunit derivative, or a normalization of a differential/logarithm can shift the coefficient bound. These are separate hypotheses, not harmless coordinate changes.

## Application to the Cipollini chart audit

The source lists finite ordinary charts, branch charts, the \(T=0\) chart, and infinity charts as accepted local disks, but the body does not publish their explicit transition series.

For each companion chart, record:
- its local base parameter \(T\) and centre;
- whether the coefficient bound is proved directly in that centred parameter;
- the transition \(T=\phi(u)\);
- whether \(\phi(0)=0\) and \(\phi\in\mathbb Z_p[[u]]\);
- any ramification order, nonunit scaling, or denominator;
- whether the chart is infinity/Laurent and therefore needs a separate estimate.

A branch substitution of the form \(T=u^e h(u)\) preserves a bound already proved in the centred \(T\)-parameter. It does **not** create that centred bound from an estimate at a different unit centre. Similarly, the ordinary chart \(t=b+u\) needs its own local expansion unless the proof already establishes the bound at \(t=b\).

This criterion therefore does not verify any specific Cipollini chart by itself. It identifies exactly which chart records must be inspected and prevents a false inference from one chart to another.

## Status

- **Classification:** elementary reusable audit criterion; not a new theorem.
- **Independently checked:** proof above.
- **Unresolved:** whether the companion file proves the coefficient bound directly in each required centred parameter and controls every nonintegral/infinity transition.
- **Next useful step:** once the companion proof is available as text, classify each chart transition under the cases above. Stop if the proof already supplies direct all-order bounds for every chart.
