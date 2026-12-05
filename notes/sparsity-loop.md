# Loop: a lower bound beyond √p on the sparsity of the polynomial for k ↦ t^k mod p

## Precise question
For t ∈ F_p, t ≠ 0, ±1, let f_t ∈ F_p[X] (deg < p) satisfy f_t(k) = t^k for k = 0..p−1 (integer k).
- Kummer slots: the even-degree coefficients a_{2n}, for 2n = 2..p−3.
  Up to units, a_{2n} = −Σ_k k^{−2n} t^k = −φ_{p−1−2n}(t).
- N(t) = #{n : a_{2n} ≠ 0}, with slots = (p−3)/2.
- A first-case solution with t = −x/y forces max over the S₃-orbit of N ≤ i(p) ≤ log_p h⁻ ≈ p/4.
- t = −1 is degenerate: the even part vanishes identically. It is covered by the orbit
  {−1, 2, 1/2}, and x = y is impossible anyway.

## Round 1 (2026-12-05)

### Data (scripts/sparsity.py, t ≠ −1)
| p | slots | min_t N(t) | max deficit | min_t orbit-max N | mean deficit |
|---|---|---|---|---|---|
| 37 | 17 | 15 | 2 | 15 | 0.47 |
| 101 | 49 | 47 | 2 | 48 | 0.53 |
| 199 | 98 | 95 | 3 | 96 | 0.62 |
| 307 | 152 | 149 | 3 | 149 | 0.48 |
| 503 | 250 | 247 | 3 | 249 | 0.48 |
| 701 | 349 | 345 | 4 | 347 | 0.42 |

- The mean deficit is about 1/2: each slot vanishes with probability about 1/p.
- The maximum deficit grows like the maximum of about p Poisson(1/2) variables, i.e. about log p / log log p.
- **Conjecture (data-supported):** N(t) ≥ (p−3)/2 − O(log p).
  This is vastly more than the p/4 needed.

### Reformulations (verified numerically for p ≤ 23)
- **Eulerian form:** φ_m(t) = (t d/dt)^m (1−t)^{p−1} = Σ_i S(m,i) i! t^i (1−t)^{p−1−i} in F_p[t],
  using 1 − t^p = (1−t)^p. For t ≠ 1, (1−t)^{p−1} = 1, so φ_m(t) = F_m(s) with s = t/(1−t),
  where F_m(s) = Σ_i S(m,i) i! s^i is the ordered-Bell (Fubini) polynomial.
  Mirimanoff polynomials are Eulerian/Fubini polynomials mod p. This is presumably classical.
- **Truncated-log form:** f_t(X) = Σ_i binom(X,i) u^i with u = t − 1, and
  a_j = [ℓ(u)^j]_{deg ≤ p−1} / j!, where ℓ(u) = Σ_{i<p} (−1)^{i−1} u^i/i = ((1+u)^p − 1 − u^p)/p
  is the truncated logarithm. It is a Fermat-quotient object.
  Vanishing of a_j is vanishing of a truncation of ℓ(u)^j at a point. Truncation does not
  commute with evaluation, which is the core difficulty.

### Tools, and what each gives
- **Multiplicative uncertainty principle** (|supp f|·|supp f̂| ≥ p−1 on F_p^*): N ≥ 1.
  It is weak because p − 1 is composite (subgroups, e.g. X^{(p−1)/2}).
- **Average over t** (a_j is a polynomial in w = 1/(1−t) of degree p−1−j, so it has ≤ p−1−j roots):
  the mean of N is ≥ (p−3)/2 − p/4 + O(1), about p/4. This is an average, so it hits barrier 2,
  and it is borderline even on average.
- **Multiplier relation:** f(2k) = f(k)² for 1 ≤ k ≤ (p−1)/2, and f(2k) = t^{−1} f(k)² above that.
  So P = f(2X) − f(X)² is nonzero, has at most w + w(w+1)/2 terms (w = sparsity of f), and vanishes on the
  whole interval [1, (p−1)/2].
  - With the Canetti–Friedlander–Konyagin–Larsen–Lieman–Shparlinski sparse root bound
    (#roots ≲ 2 p^{1−1/(T−1)} C^{1/(T−1)}), this gives only w ≳ √(log p).
  - With the (unproved) *interval conjecture* below, it gives w ≳ √p.

### Why √p is a natural wall for this approach (new observation)
Every exact relation satisfied by k ↦ t^k is one of two kinds:
1. **Additive** (f(X+1) = t f(X) + R): linear in f, but the shift X ↦ X+1 destroys sparsity.
2. **Multiplicative-compatible** (f(mX) vs f(X)^m on intervals): it preserves the
   monomial support, but it is **nonlinear** in f, so the sparsity bound gets raised to the power m ≥ 2.
Any argument of the form "a sparse auxiliary polynomial built from f cannot vanish on an interval"
therefore caps at w ≳ (interval bound)^{1/2} ≤ √p.
**Beating √p needs a relation that is both linear and support-preserving, and none exists.**
Or it needs a non-relational input, for example arithmetic of the coefficients as polynomials in t.

### Interval conjecture (crux for even √p)
*A nonzero polynomial over F_p with T monomials of exponent < p−1 cannot vanish on [1, L]
unless T > c·L.*
- Over ℝ this is Descartes' rule: at most T − 1 positive roots.
- Mod p it says that the T×T minors of (k^{e_i})_{k ≤ L} do not all vanish. These minors are
  generalized Vandermonde determinants V·s_λ(k), whose Schur values are positive integers.
- Unknown to me whether this is proved. Search next round:
  "sparse polynomial zeros in an interval mod p", "Descartes rule finite field",
  and "rank of generalized Vandermonde at consecutive integers mod p".
