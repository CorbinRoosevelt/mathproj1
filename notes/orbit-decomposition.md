# Orbit decomposition of the first case: where the difficulty actually lives

**Set-up.** Kummer's congruences hold at **all six** points of the S₃-orbit of t = −x/y, and B_{2n} does not
depend on the orbit point. A_m is palindromic, so the conditions at τ and 1/τ coincide.
So a slot n (m = p−1−2n) with p ∤ B_{2n} needs simultaneous zeros at the orbit points modulo inversion.
There are three kinds of orbit on P¹(F_p) \ {0, 1, ∞}:

| orbit type | independent conditions per slot | status |
|---|---|---|
| generic (size 6) | 3: zeros at t, 1−t and t/(t−1) | open; **never observed** for p ≤ 601 (scripts/orbitzero.py) |
| {−1, 2, 1/2}, i.e. two of x, y, z congruent mod p | 1: a zero at 2 (A_m(−1) = 0 identically) | open; equivalent to **p ∣ a_m**, the Fubini number (verified on 2044 cells, 0 mismatches) |
| primitive 6th roots {t, 1/t} | 1: a zero at t | **proved impossible**, notes/smallorder-theorem.md (d = 6) |

The small-order theorem also removes generic orbits that contain an element of order 3 or 4.

**Consequence (a clean, t-free reformulation).** Let
- U_gen(p) = #{slots with a common zero at t, 1−t, t/(t−1) for some generic t};
- U_fub(p) = #{even m ≤ p−3 : p ∣ a_m}.
Then the first case holds at p whenever both U_gen(p) and U_fub(p) are < (p−3)/2 − log_p h⁻(ℚ(ζ_p)),
which is about p/4 + 0.92·p/ln p. The reason: every other slot is forced to have p | B_{2n}, so i(p) would exceed log_p h⁻.

**Data:**
- p ≤ 601: U_gen = 0 every time.
- p ≤ 601: U_fub ∈ {0, 1, 2}, against a threshold of about p/4.
- Heuristic accident probabilities per slot: generic about p·p^{−3} = p^{−2}; Fubini about 1/p.

**What this buys.** The pointwise-in-t problem (E) splits into:
1. **(G)** a *triple-coincidence* problem: three polynomials A_m(t), A_m(1−t), A_m(t/(t−1)) sharing a root in F_p.
   This is heuristically very rare. Over ℚ these polynomials are pairwise coprime, since the roots of A_m are real
   and negative, which places the roots of A_m(1−t) in (1, ∞).
2. **(F)** a *single explicit sequence*: the Fubini (ordered Bell) numbers a_m = Σ_i S(m,i)·i! mod p.
   "First case with x ≡ y (mod p)" needs p ∣ a_m for at least p/4 − o(p) of the even m ≤ p−3.

**Open target (F), new as stated as far as I found.** Show that #{even m ≤ p−3 : p ∣ a_m} < p/4 for all p.
- Known structure: a_m = Σ_k k^m / 2^{k+1}, so a_m = ½·Li_{−m}(½).
- Mod p, a_m ≡ φ_m(½), and the sequence is periodic in m with period p−1.
- Its zero count is the number of vanishing multiplicative-Fourier coefficients of k ↦ 2^{−k} on F_p^*.
  This is the same kind of object as (E), but for **one specific, rational** t. That may allow p-adic L-function tools:
  Li_{−m}(½) is a value of a p-adic polylogarithm at a rational point, but not at a root of unity, so the
  cyclosplit/class-number tool does **not** apply directly.

## Round 2 (loop): Fubini form, pair coincidences, and a counting escape from barrier 2

**Everything in Fubini variables.** With s = t/(1−t), the slot condition at t is F_m(s) = 0, where
F_m(s) = Σ_i S(m,i)·i!·s^i is the Fubini polynomial (round 1 of sparsity-loop). The S₃-orbit acts by:
- t ↔ 1−t corresponds to s ↔ 1/s;
- t ↦ t/(t−1) corresponds to s ↦ −s/(1+s).
So:
- **(G) pairs:** F_m(s) = F_m(1/s) = 0, i.e. s is a common root of F_m and its reciprocal polynomial.
  Over ℝ the roots of F_m lie in [−1, 0) and those of the reciprocal lie in (−∞, −1], so the two are coprime over ℚ.
- **(F):** t = 1/2 ↔ s = 1, so the condition is F_m(1) = a_m ≡ 0. That is the Fubini-number case.

**Data (scripts/paircount.py):**
- Generic pair coincidences {S_m(t) = S_m(1−t) = 0}: 30 events in total over all 77 primes 11 ≤ p < 420.
  That is about 0.39 per prime; the Poisson heuristic gives about 0.5. There is **no rigidity**: pairs happen at the random rate.
- Triple coincidences, which is what (G) actually needs: **none**, for any p tested (scripts/orbitzero.py).

**Escape from barrier 2 (new observation).** For a single orbit point, the total deficit Σ_t (slots − N(t)) is about p/2,
which exceeds the about p/4 room. So no *counting* bound can give the pointwise statement (E). That is why (E) sits behind barrier 2.
For the generic case (G) things are different: the **total** number of pair coincidences over all (m, t) is heuristically
O(1), while the room is about p/4. So a *deterministic counting bound*
  T₂(p) := #{(m, s) : F_m(s) = F_m(1/s) = 0, s ∈ F_p generic} = o(p)
already implies (G) for all large p, with no pointwise information needed.
- The trivial (degree) bound is T₂ ≤ Σ_m m ≈ p²/4. The target needs a saving of about a factor of p over trivial.
- That is a "large sieve for common roots of a structured polynomial family" problem. It is not obviously out of reach,
  because F_m has an explicit generating function 1/(1 − s(eᶻ − 1)).
- (F) has no such escape: it is a single sequence, and its expected zero count is about 1/2, again ≪ p/4.
  But a pointwise statement about one explicit sequence is needed.

**Map of the first case after this loop:**
1. Small-order t (orders 3, 4, 6): **proved**. This includes the whole non-free orbit of 6th roots.
2. Generic orbits: follow from **T₂(p) = o(p)**, a counting statement (heuristically T₂ = O(1); observed ≤ 4).
3. x ≡ y (mod p) orbit: equivalent to **#{even m ≤ p−3 : p ∣ a_m} < p/4 + 0.92·p/ln p**, a statement about the
   ordered Bell numbers mod p (observed ≤ 2). The literature (Gross, Poonen, Asgari–Jahangiri, Schreyer) has
   periodicity results only, nothing on zero counts.
No elliptic curves are used anywhere. Items 2 and 3 are open research problems that look far smaller than
the original (E).

## Loop 3, round 1: formalization and Fubini statistics
- **Lean (`Mathproj/Orbit.lean`, compiles cleanly):**
  - `S_inv`: S_m(t⁻¹) = t⁻¹·S_m(t) for even m (palindromy, so the conditions at t and 1/t coincide).
  - `S_neg_one`: S_m(−1) = 0 for even m and odd p, so the orbit {−1, 2, 1/2} gives exactly one condition.
  Together these formalize the "3 conditions / 1 condition" counting in the orbit table.
- **Fubini zeros (scripts/fubinizeros.py, all 300 primes 7 ≤ p < 2000):**
  - 140 zeros in total, mean 0.467 per prime.
  - Per-prime histogram {0: 192, 1: 81, 2: 22, 3: 5}. Poisson(½) predicts {182, 91, 23, 4}.
  - **Zero** coincidences with irregular slots (p | B_{p−1−m}).
  - No visible correlation with q₂ = Fermat quotient of 2.
  So the x ≡ y (mod p) case behaves like independent 1/p accidents. The maximum number of zeros seen is 3,
  against a needed ≈ p/4.
- **CM pattern test (scripts/jinvariant_test.py).** The S₃-orbit of t is exactly a fibre of the j-map
  j(t) = 256(t²−t+1)³/(t²(t−1)²). The degenerate orbits are j = 1728 (x ≡ y) and j = 0 (6th roots), which are both
  CM values. Do the generic pair coincidences prefer *other* CM j-invariants?
  - 15 distinct pair events for p < 420; 2 of them sit at CM values (p = 71: j ≡ −3375, D = −7; p = 281: j ≡ 287496, D = −16).
  - Chance predicts ≈ 1.5. **Not significant.** No CM pattern.
- **Overall pattern verdict:** outside multiplicative orders 3, 4, 6, every statistic examined behaves like independent 1/p accidents:
  single zeros, pairs, triples (none seen), Fubini zeros, correlations with irregular slots, q₂, and CM j-values.
  The only structured phenomena are the small-order ones, and those are now proved.
