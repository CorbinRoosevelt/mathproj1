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
