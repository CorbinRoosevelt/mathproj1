# Eichler/Kummer gap: first case via N(t) > i(p)

Status: open reduction, **not** a proof. Records what was checked and where it stops.

## Reduction (classical, unconditional)
- Suppose p ∤ xyz and x^p + y^p = z^p. Put t = −x/y mod p.
- Kummer's congruences give B_{2n} φ_{p−2n}(t) ≡ 0 (mod p) for n = 1..(p−3)/2,
  where φ_m(t) = Σ_{k=1}^{p−1} k^{m−1} t^k. The same holds for every t in the S₃-orbit
  {t, 1/t, 1−t, 1/(1−t), t/(t−1), (t−1)/t}.
- Let N(t) = #{n : φ_{p−2n}(t) ≢ 0}. Each such n forces p | B_{2n}, so N(t) ≤ i(p),
  the index of irregularity.
- p^{i(p)} | h⁻ gives i(p) ≤ log_p h⁻ ≈ (p/4)(1 − 2 log(2π)/log p).
- Eichler: the first case holds if i(p) < √p − 2. That is, the known lower bound on
  max over the orbit of N(t) is only of order √p.

## Reformulation
- φ_{p−2n}(t) is (up to a unit) the coefficient a_{2n} of the polynomial f_t of degree
  less than p that interpolates k ↦ t^{ℓ(k)} on F_p, where ℓ is the integer lift.
- So N(t) is essentially the linear complexity (Blahut) of the even part
  g(k) = t^{ℓ(k)} + t^{1−ℓ(k)}.
- f satisfies f(X+1) − t f(X) = (1−t)(1 − (X+1)^{p−1}). Hence a_j is a polynomial in
  w = 1/(1−t) of degree p−1−j, and f = Σ_j (t−1)^j binom(X, j).

## Data (scripts/kummerN.py, p < 120)
min over t of N(t), against slots = (p−3)/2:
- p = 37: 15/17 (i = 1)
- p = 71: 29/34
- p = 113: 53/55
The deficit looks Poisson-like and small. Empirically N(t) ≫ log_p h⁻, which would
prove the first case for all p. Nobody has proved it.

## Characteristic-0 lift (scripts/groupdet.py): dead
- Idea: the sums G(j) = Σ ω(x)^{−j}(ξ^{ℓ(x)} + ξ^{ℓ(−x)}), with ξ the Teichmüller lift of t,
  reduce mod p to the φ's. If each G(j) ≠ 0 in C, one could hope to transfer size bounds.
- Result: G(j) = 0 exactly for some t and some even j, for every p from 7 to 43.
  Exact vanishing in characteristic 0 already happens, so nonvanishing mod p cannot
  be inherited this way.

## The gap
- The proved lower bound on N is about √p (Eichler). The bound needed is about p/4.
- No sublinear unconditional upper bound on i(p) was found in the literature.
  Probabilistically i(p) ~ Poisson(1/2), but nothing better than log_p h⁻ is proved.
- Beating √p here is a square-root-barrier problem for the sparsity of a polynomial
  attached to an exponential sequence.
- Screen against barrier 2 (counting): the argument must give the pointwise inequality
  N(t) > i(p) for every t, not an average.

## Leads not yet exhausted
- Moree, "The elusive Bernoulli numbers" (survey).
- Luca–Pizarro-Madariaga–Pomerance on irregular primes.
- Lynch (Irish Math. Soc. Bull. 70): a conjectured bound on roots of Mirimanoff polynomials.
  That is the same object as φ.
- Linear complexity of Fermat-quotient sequences: Ostafe–Shparlinski (arXiv 1001.1504)
  and Chen–Ostafe–Winterhof. These bound complexity from below by about √p or p^{1/2+ε}.
  They may be the right tools, but none reaches about p/4 for every t.

## Would GRH help? (checked 2026-12-05, after news of the Alpöge–Claude RH/GRH claim)
- Status of the claim: search results (Nov 2026) report an announced Lean proof. Sources disagree on
  whether independent verification is complete. The primary pages were not reachable from
  here (DNS blocked). Below, GRH is treated as a *hypothesis*, not a theorem.
- Eichler gap: GRH gives no information on which B_{2n} are divisible by p.
  The bound i(p) ≤ log_p h⁻ is unchanged, and so is the lower bound on N(t). No help.
- AHB/Fouvry route: Lemma 1 needs primes q = 2kp+1 with k small, since #T_k = O(k²) must be
  below about p. GRH gives the least such q at most (p log p)², i.e. k ≈ p log² p, which is
  far too large. No help for *all* p.
- Kummer-descent sieve: GRH gives effective Chebotarev, so auxiliary primes q exist early.
  But the obstruction was that the trivial classes survive every local test (barrier 1),
  not that q's are hard to find. No help.
- Conclusion: none of the routes in this repo becomes a proof of FLT under GRH alone.
