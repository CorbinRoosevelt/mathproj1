# Pattern search, a new tool (cyclosplit), and a small-order theorem

## 1. Pattern search (scripts/zeroscope.py, all p < 400, about 1.75M (t, slot) cells, correct parity)
Slot n at t: S_n(t) = Σ_{k=1}^{p−1} k^m t^k, with m = p−1−2n **even**, and S_n(t) = t(1−t)^{p−1−m} A_m(t).
| statistic | observed | random model |
|---|---|---|
| roots of A_m in F_p \ {0, ±1}, per (p, m) | mean 0.965; 0, 2, 4, 6, 8, 10 roots with frequencies 61.5%, 30.2%, 6.9%, 1.1%, 0.16%, 0.01% | Pairs t ↔ 1/t (A_m is palindromic). #pairs ~ Poisson(1/2) predicts 60.7%, 30.3%, 7.6%, 1.3%, 0.16%, … |
| zero rate on irregular slots (p ∣ B_{2n}) | 0.0030 (16/5310) | 0.0038 overall: no correlation |
| simultaneous zeros at t and 1−t | 96 vs 31.7 expected | the excess is **entirely** from primitive 6th roots, where 1−t = 1/t (trivial pairing) |
| adjacent slots m, m+2 | at the random rate | no rigidity from the Eulerian recurrence |
| rate vs ord(t) | flat once normalized by 1/p, **except** ord(t) ∈ {3, 4, 6} | see §2 |

**Reading:** A_m mod p behaves like a random palindromic polynomial. That is consistent with Gal(A_m/ℚ)
being the full hyperoctahedral group, so Chebotarev applies, but only on average (barrier 2).
The only structured deviation is at t of small order. That is where a tool can bite.

## 2. New tool: cyclosplit (Bernoulli-at-fractions evaluation)
**Identity (proved; mod p; d = ord(t), 2 ≤ m ≤ p−3):**
  S_n(t) ≡ (t−1)·d^m/(m+1) · Σ_{j=0}^{d−1} t^j B_{m+1}(j/d).
- Proof: write k = j + id. Faulhaber gives Σ_i (i + j/d)^m = (B_{m+1}(j/d + (p−1)/d) − B_{m+1}(j/d))/(m+1).
  Shifting the argument by p/d does not change B_{m+1} mod p, because the coefficients are p-integral for m+1 < p−1.
  Then telescope.
- This trades a sum of length p for one of length d.
- Equivalently S_n(t) ∝ Li_{−m}(ζ_d). Since m is even, only **odd** Dirichlet characters mod d contribute.

For d with a single odd character (d = 3, 4, 6), using B_{odd}(1/2) = 0, reflection, and the 2-distribution relation:
- d = 3: S_n(t) = 0 ⇔ p | B_{p−2n, χ_{−3}}
- d = 4: S_n(t) = 0 ⇔ p | B_{p−2n, χ_{−4}} (this is the Euler-number criterion, cf. Vandiver)
- d = 6: S_n(t) = 0 ⇔ p | (2^{p−2n} + 1)·B_{p−2n, χ_{−3}}

scripts/cyclosplit.py confirms all three on every (p, t, n) cell with ord(t) ∈ {3, 4, 6} and p < 260:
8656 cells, 0 mismatches.

## 3. Theorem (small-order exclusion), conditional only on the two Parseval constants below
**Claim.** Let p ≥ 5 and let x^p + y^p = z^p with p ∤ xyz.
None of the six ratios in the S₃-orbit of t = −x/y mod p has multiplicative order 3, 4, or 6.
Equivalently, none of x² ± xy + y² and x² + y², or their analogues for the other pairs, is ≡ 0 mod p.

**Proof.** Take d = 3; d = 4 and d = 6 are the same with the changes noted.
1. Kummer's congruences hold at t: for each n = 1..(p−3)/2, p | B_{2n} or S_n(t) ≡ 0.
   By §2, S_n(t) ≡ 0 means p | B_{p−2n, χ_{−3}}. So i(p) + i_χ(p) ≥ (p−3)/2, where
   i_χ = #{n : p | B_{p−2n,χ_{−3}}}.
2. Generalized Kummer congruence (Washington, Cor. 5.15): p | B_{p−2n,χ} ⇔ 𝔭 | B_{1, χω^{−2n}}.
   Also p | B_{2n} ⇔ 𝔭 | B_{1, ω^{2n−1}}. These are distinct odd characters of conductor dividing 3p.
3. h⁻(ℚ(ζ_{3p})) = Q·w·∏_{χ odd}(−½ B_{1,χ*}). p splits completely in the field of values, ℚ(μ_{p−1}).
   The factor of p in w cancels B_{1,ω^{−1}}. Galois orbits give norms.
   Hence v_p(h⁻) ≥ i(p) + i_χ(p).
4. AM–GM over the two character families, with the exact Parseval identities:
   - Σ_{j odd} |Σ_{a<p} ω^j(a) a|² = p(p−1)²(p−2)/12 (derived);
   - Σ_{j even, ≠0} |Σ_{a mod 3p} χ_{−3}ω^j(a) a|² = 2p²(p−1)² (and 4p²(p−1)² for χ_{−4}).
     The second identity is **fitted with PARI and verified for all tested p**. It is a polynomial identity
     by Faulhaber, but its closed-form derivation is not yet written out.
   Together these give log_p h⁻ ≤ (p−1)/2 − (p/4)(ln 24 + ln(4/κ_f))/ln p + O(1), with κ_3 = 4/9 and κ_4 = 1/2.
5. Margin = (p−3)/2 − e(p) − (that bound). For d = 6, e(p) counts the Euler-factor zeros 2^{2n−1} ≡ −1,
   and e(p) ≤ (p−3)/ord_p(2) + 1.
   - For p < 2000: margin > 0, checked with exact e(p) (scripts/smallorder_bound.py). Minimum margin about 1, at p = 5.
   - For 2000 ≤ p ≤ 10^12: margin > 0 on a grid, increasing, using the worst case ord_p(2) ≥ log₂(p+1)
     (scripts/smallorder_margin_closed.py).
   - Asymptotically the margin is about 1.34·p/ln p (d = 3), 1.31·p/ln p (d = 4), 0.65·p/ln p (d = 6).
   So i(p) + i_χ(p) (+ e(p)) < (p−3)/2, a contradiction. ∎

**Status and honesty notes.**
- Gaps: the step-4 Parseval constant needs its closed-form derivation, and above 10^12 positivity rests on the
  stated asymptotic, not on a written analytic proof.
- Not formalized in Lean.
- **Novelty unverified.** The ingredients (Kummer congruences, generalized Bernoulli numbers, analytic h⁻ bounds)
  are all classical. Results excluding x² + xy + y² ≡ 0 mod p in the first case may exist (Cauchy/Liouville-era
  or later); searches so far found no statement either way.
- **This does not approach FLT.** It removes only t of order 3, 4, 6. Why it stops there: for d with φ(d) ≥ 4,
  a slot condition is a *linear combination* of several generalized Bernoulli numbers vanishing mod 𝔭.
  That forces no individual divisibility, so the class number gets no grip. The general case remains (E).

## 4. What the tool suggests next
- **Push the class-number method to all t whose order d is bounded.** It needs a replacement for "single
  character ⇒ divisibility", for example a determinant or resultant over the φ(d)/2 odd characters, using all
  slots at once. A rank argument might show that the vectors (B_{1,χω^m})_χ cannot lie in a fixed hyperplane for
  more than about i_{total} values of m. This is the next concrete target.
- The obstacle for large d is unchanged: when d is about p there are about p characters and no compression.


## Cross-branch scope boundary

This repository also contains a separate perfect-cuboid research stream. The two lines share broad tools (Kummer theory, character decompositions, local congruences, and class-group methods), but their arithmetic objects and proof obligations differ. No theorem transfer is established. The branch-by-branch scope audit is here: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/BRANCH_REFRESH_AUDIT_2026-12-10.md. This note's small-order exclusion remains conditional on the unresolved Parseval derivation and asymptotic positivity proof described above.
