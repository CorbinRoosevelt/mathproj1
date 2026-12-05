# Theorem: small-order exclusion for the first case (complete proof, modulo cited standard facts)

**Theorem.** Let p ≥ 5 be prime and x^p + y^p = z^p with p ∤ xyz. Then no element of the S₃-orbit
{t, 1/t, 1−t, 1/(1−t), t/(t−1), (t−1)/t} of t = −x/y mod p has multiplicative order 3, 4 or 6.
In particular x² + xy + y², x² − xy + y² and x² + y² are all ≢ 0 mod p, and likewise for the other pairs.

Standard facts used (no elliptic curves or modularity):
- **(K)** Kummer's congruences: B_{2n}·S_n(τ) ≡ 0 mod p for n = 1..(p−3)/2 and every τ in the orbit,
  where S_n(τ) = Σ_{k=1}^{p−1} k^{p−1−2n} τ^k (Ribenboim, *13 Lectures*, Lect. VIII).
- **(GK)** Generalized Kummer congruence (Washington, Cor. 5.15): for χ of conductor prime to p, k ≢ 0 mod p:
  B_{k,χ}/k ≡ B_{1,χω^{k−1}} mod 𝔭.
- **(CNF)** h⁻(ℚ(ζ_N)) = Q·w·∏_{χ odd mod N} (−½ B_{1,χ*}), and p-integrality of B_{1,ψ} unless ψ = θω^{−1}
  with θ of conductor prime to p (Washington §4–5).

## Step 1: cyclosplit identity (proved)
For τ of order d | p−1 and even m with 2 ≤ m ≤ p−3:
  Σ_{k=1}^{p−1} k^m τ^k ≡ (τ−1)·d^m/(m+1) · Σ_{j=0}^{d−1} τ^j B_{m+1}(j/d) (mod p).

Proof:
- Write k = j + id with 1 ≤ j ≤ d and 0 ≤ i < (p−1)/d.
- Faulhaber: Σ_i (i+x)^m = [B_{m+1}(x + (p−1)/d) − B_{m+1}(x)]/(m+1).
- The coefficients of B_{m+1} are p-integral (m+1 < p−1), so shifting by p/d does not change B_{m+1} mod p.
  Hence B_{m+1}(j/d + (p−1)/d) ≡ B_{m+1}((j−1)/d).
- Telescoping gives the result.
- Checked: 8656 cells, 0 mismatches (scripts/cyclosplit.py).

## Step 2: the slot conditions at small order (proved)
Write k = m+1 = p−2n, which is odd, and use B_k(½) = 0, B_k(1−x) = −B_k(x) and B_k(x/2) + B_k((x+1)/2) = 2^{1−k}B_k(x):
- d = 3: Σ_j τ^j B_k(j/3) = (τ−τ²)B_k(1/3), and B_{k,χ_{−3}} = 2·3^{k−1}B_k(1/3).
- d = 4: Σ = (τ−τ³)B_k(1/4), and B_{k,χ_{−4}} = 2·4^{k−1}B_k(1/4).
- d = 6: Σ = (τ+τ²)(B_k(1/6) + B_k(1/3)) = (τ+τ²)·2^{1−k}(2^k+1)B_k(1/3).
The prefactors are nonzero mod p, so S_n(τ) ≡ 0 ⇔ p | B_{p−2n,χ} (d = 3, 4), resp. p | (2^{p−2n}+1)B_{p−2n,χ_{−3}} (d = 6).

## Step 3: counting (proved, given (K), (GK), (CNF))
Suppose τ in the orbit has order d ∈ {3,4,6}. Let f = 3 (d = 3, 6) or f = 4, and χ = χ_{−f}.
- By (K) and Step 2, each slot n has p | B_{2n}, or p | B_{p−2n,χ}, or (d = 6 only) 2^{2n−1} ≡ −1 mod p.
  So i(p) + i_χ(p) + e(p) ≥ (p−3)/2.
- By (GK): p | B_{2n} ⇔ 𝔭 | B_{1,ω^{2n−1}}, and p | B_{p−2n,χ} ⇔ 𝔭 | B_{1,χω^{−2n}}.
  These are pairwise distinct odd characters mod fp.
- No χω^{2j} has the form θω^{−1}, so all of them are p-integral.
- p splits completely in ℚ(μ_{p−1}), the field of values. Products over Galois orbits are norms, and w's single
  factor p cancels B_{1,ω^{−1}}. Hence i(p) + i_χ(p) ≤ v_p(h⁻(ℚ(ζ_{fp}))) ≤ log_p h⁻(ℚ(ζ_{fp})).

## Step 4: explicit upper bound for h⁻(ℚ(ζ_{fp})) (proved)
Split the odd characters mod fp:
- F₁ = {ω^j : j odd}, (p−1)/2 characters;
- F₂ = {χω^j : j even, j ≠ 0}, (p−3)/2 characters;
- χ itself, with B_{1,χ} = −1/3 or −1/2.

AM–GM over each family, using the exact second moments:
- **F₁.** Σ_{j odd} |Σ_{a<p} ω^j(a)a|² = (p−1)/2 · Σ_a a(2a−p) = p(p−1)²(p−2)/12.
- **F₂ (now derived; it was fitted before).** Group a mod fp by r = a mod p: G(r) = Σ_{k<f} χ(r+kp)(r+kp).
  - Since Σ_k χ(r+kp) = 0, G(r) = p·g(r mod f).
  - For p ≡ 1 mod f: g = (−1, −1, 2) for f = 3, and g = (−2, −2, 2, 2) for f = 4.
  - The even-j orthogonality relation gives Σ_{j even} |·|² = (p−1)/2 · Σ_r G(r)(G(r) + G(p−r)), which works out to
    2p²(p−1)² for f = 3 and 4p²(p−1)² for f = 4.
  - The j = 0 term is (Σ_r G(r))² = 0.
  - Hence mean₂ = 2c_f(p−1)²/(f²(p−3)), with c₃ = 2 and c₄ = 4. This matches the PARI fit.

Therefore:
  ln h⁻ ≤ ln(2w) + (p−1)/4·ln(mean₁/4) + (p−3)/4·ln(mean₂/4) + ln(|B_{1,χ}|/2),
with mean₁ = (p−1)(p−2)/(6p) ≤ p/6, mean₂ ≤ κ_f(p+2), κ₃ = 4/9, κ₄ = 1/2, and w = 2fp or fp.

## Step 5: the margin is positive for every p (proved)
- Dividing by ln p and simplifying gives
  margin := (p−3)/2 − e(p) − log_p h⁻ ≥ [(p−1)ln 24 + (p−3)(ln(4/κ_f) − 2/p)]/(4 ln p) − 3/2 − ln(8f)/ln p − e(p).
- For d = 3, 4 (e = 0) this is ≥ 1.3·p/ln p − 3, which is positive for p ≥ 13. The primes 5, 7, 11 were checked exactly.
- For d = 6: e(p) ≤ (p−3)/ord_p(2) + 1 ≤ p/log₂(p+1) + 1 ≤ 0.6932·p/ln p + 1.
  This leaves ≥ 0.65·p/ln p − 4, which is positive for p ≥ 60.
- For p < 2000 the margin was also computed exactly (scripts/smallorder_bound.py; minimum ≈ 1.0, at p = 5).
- So i + i_χ + e < (p−3)/2, which contradicts Step 3. ∎

## Remaining caveats
- Facts (K), (GK) and (CNF) are cited, not reproved.
- The Step-5 inequality chain is written but should be re-derived line by line by a second reader.
- Not formalized in Lean: Mathlib lacks the analytic class number formula and the generalized Kummer congruences.
- **Novelty unverified.** Gunderson (1948), Ribenboim and Gras do not show it in what I could access.
  Treat it as "possibly classical".

## Why this does not extend to other orders (a barrier, with a quantified reason)
- For τ of order d, Galois σ_c sends the slot-n quantity at τ to the slot-(cn) quantity at τ^c.
- When φ(d) = 2 the conjugates are τ^{±1}, and odd symmetry identifies them. So the product over all slots
  is already Galois-stable: it is h⁻.
- When φ(d) ≥ 4, the smallest Galois-stable product runs over all φ(d) primitive d-th roots.
  Its log_p is about (φ(d)/2)·(p/2), while the zeros we know about at τ number only about p/2.
  The bound loses by a factor φ(d)/2 ≥ 2.
- So this class-number method works exactly when φ(d) ≤ 2, i.e. d ∈ {3, 4, 6} (d = 1, 2 are trivial or degenerate).
- Going beyond needs a source of information about the *conjugate* ratios τ^c. A Fermat solution supplies none:
  its S₃-orbit is not Galois-stable.

## Formalization status (Lean 4 + Mathlib, `Mathproj/SmallOrder.lean`; compiles with no errors and no `sorry`)
Machine-checked:
- `telescope_aux` and `telescope`: the algebraic skeleton of the cyclosplit identity (Step 1).
- `moment_one`: 6·Σ_{a<p} a(2a−p) = p(p−1)(p−2), the F₁ second moment (Step 4).
- `group3` and `group4`: G(r) = p·g(r mod f) for all p ≡ 1 mod f and all r (Step 4).
- `periodic_sum3`, `periodic_sum4`, `moment_two_f3` (= 12·M·p²) and `moment_two_f4` (= 32·M·p²): these give the
  exact constants c₃ = 2 and c₄ = 4. `sum_g3_zero` and `sum_g4_zero` show the j = 0 term vanishes.
- `count_or`: the pigeonhole step (Step 3).

Still on paper:
- Faulhaber + p-integrality (Step 1, the mod-p part);
- the Bernoulli reflection and duplication steps (Step 2);
- character orthogonality wiring (Step 4);
- the cited facts (K), (GK), (CNF);
- the real-analytic margin (Step 5).

## Extra validation
- scripts/cyclosplit_general.py checks the Step-1 identity for **every** t (every order d) for p ≤ 29: 0 mismatches.
- A fixed small integer t (t = 2, 3) shows the random zero rate (113 and 111 zeros vs about 116 expected, p < 1500).
  So the structured zeros really are confined to small multiplicative order.
