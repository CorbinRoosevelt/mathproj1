# All-order tail: what standard sigma theory supplies, and the remaining proof obligations

Date: 2026-12-08

## New source check

Sage 10.10's reference manual documents that the canonical p-adic sigma
function is an integral series t + ... in Z_p[[t]] at a good ordinary prime.
It also documents that the optimized routine `padic_sigma_truncated` has
degree-dependent precision: the coefficient of t^j is correct only modulo
p^(N - 2 + (3-j)(lambda+1)). This confirms that high-precision finite
expansions are not an all-degree estimate.

Source:
https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_rational_field.html
See `padic_sigma_truncated`, lines 6131-6155 in the rendered manual.
The underlying canonical sigma construction is Mazur-Tate / Mazur-Stein-Tate;
the manual identifies Harvey's algorithm as an optimization of that
construction.

## A concise route to the claimed coefficient bound

The proposed estimate
  v_p([s^N] rho) >= -4 - 2 floor(log_p(N+1))
would follow from three genuinely all-order inputs on every accepted chart:

1. **Logarithm composition.** For the formal elliptic logarithm
   ell(t)=sum b_n t^n/n with b_n integral and
   u(s) in p Z_p + s Z_p[[s]], the coefficient of s^N in ell(u(s))
   has valuation at least -floor(log_p(N+1)). This is an all-order
   formal-series estimate, not a numerical extrapolation.

2. **Local-height unit.** After multiplying by m prime to p to enter the
   formal group, the local-height expression must be written as the
   logarithm of a power-series unit in Z_p[[s]] (up to a constant).
   The needed statement is that the sigma zero and division-polynomial zero
   cancel with unit linear coefficient. Then positive-degree coefficients
   of its logarithm lose at most floor(log_p(N)).

3. **Exact scalar control.** For each rank-one quotient, the exact
   alpha=h_p(G)/L(G)^2 must satisfy v_p(alpha) >= -4 (the supplied summary
   reportedly proves >= -3). Combining this with the squared-log estimate
   gives the stated -4 bound for rho.

The chart map must preserve integrality and send the chosen center into
p Z_p in the formal parameter after multiplication by m. This must be
checked separately for ordinary finite centers, branch centers, t=0,
infinity, and origin/two-torsion charts. Ramification is not itself an
obstruction if the substituted parameter remains integral; it changes
orders but does not introduce denominators.

## What is now clear, and what is not

- Standard sigma theory supplies integrality of the formal sigma series.
- The documented Sage precision profile explains why computed truncations
  cannot certify the infinite tail.
- The elementary logarithm-composition estimate gives a plausible
  transparent proof of the logarithmic coefficient loss.
- The most delicate bridge is the local-height quotient being an integral
  unit uniformly on every chart, together with the exact scalar valuation.
- The companion proof must also handle finite low degrees and propagate
  precision in the retained coefficients. The asymptotic coefficient bound
  alone does not prove that the computed degree-22 polynomial is known
  modulo p^20.

## Research decision

Do not compute more sigma coefficients. The next audit should inspect the
companion proof for the three all-order inputs above and the finite-precision
bridge. If those are explicit, the tail argument may be repairable as a short
lemma package; if any one is merely inferred from finite expansions, the
completeness claim remains open.
