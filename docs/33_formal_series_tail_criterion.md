# 33. A formal-series criterion for the uniform height-tail bound

Dec 8, 2026.

## Purpose

The target all-order estimate in the Cipollini height sieve is

\[
v_p(c_N)\ge -4-2\lfloor\log_p(N+1)\rfloor.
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
