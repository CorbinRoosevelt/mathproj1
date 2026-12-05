/-
Copyright (c) 2026. All rights reserved.
-/
import Mathlib

/-!
# Arithmetic core of the "gap 2" lemma and the torsion coset lemma

Let `p > 7` be prime, `p ≡ 1 (mod 3)`, and `ω² + ω + 1 = 0` in `ZMod p`. On the
Hurwitz–Klein quotient `C : y^p = x^ω (1-x)` the eigen-differentials are indexed by
`m ∈ (ZMod p)ˣ`, and `m` is holomorphic iff `⟨m⟩ + ⟨ωm⟩ + ⟨ω²m⟩ = 2p` (`⟨·⟩` = `ZMod.val`).
The `ρ`-invariant differential built from the orbit of `m` vanishes at the cusp `P₀` of
`C' = C/⟨ρ⟩` to order `p - 1 - max(⟨m⟩, ⟨ωm⟩, ⟨ω²m⟩)`.

`gap_two_orbit` shows the orbit of `m = -2` is holomorphic with maximum `p - 2`. So a
holomorphic differential on `C'` vanishes to order exactly `1` at `P₀`, i.e. `2` is a
Weierstrass gap at `P₀`. (The geometric dictionary is in `notes/torsion-step.md`; only the
arithmetic is machine-checked here.)
-/

namespace GapTwo

private lemma mod_of_lt_two_mul {n p : ℕ} (h : n < 2 * p) :
    n % p = if n < p then n else n - p := by
  split_ifs with h1
  · exact Nat.mod_eq_of_lt h1
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

/-- If `q = 0` in `ZMod p` for a small natural `q`, then `p ∣ q`. -/
private lemma dvd_of_zero {p q : ℕ} (h : (q : ZMod p) = 0) : p ∣ q :=
  (ZMod.natCast_eq_zero_iff q p).1 h

/-- The case analysis, over `ℕ`. -/
private lemma arith (p a : ℕ) (hp7 : 7 < p) (hpo : p % 2 = 1) (halt : a < p) (e1 : 2 * a ≠ p - 1)
    (e2 : 2 * a ≠ p - 3) (e3 : 2 * a ≠ p + 1) (e4 : a ≠ p - 2) (e5 : a ≠ p - 1) (e6 : a ≠ 0)
    (e7 : a ≠ 1) :
    (if 2 * p - 2 * a < p then 2 * p - 2 * a else 2 * p - 2 * a - p) + (p - 2) +
        (if 2 + 2 * a < p then 2 + 2 * a else 2 + 2 * a - p) = 2 * p ∧
      (if 2 * p - 2 * a < p then 2 * p - 2 * a else 2 * p - 2 * a - p) < p - 2 ∧
      (if 2 + 2 * a < p then 2 + 2 * a else 2 + 2 * a - p) < p - 2 := by
  split_ifs <;> omega

/-- `((p - n : ℕ) : ZMod p) = -n` for `n ≤ p`. -/
private lemma cast_sub_self {p n : ℕ} (h : n ≤ p) : ((p - n : ℕ) : ZMod p) = -(n : ZMod p) := by
  rw [Nat.cast_sub h, ZMod.natCast_self, zero_sub]

theorem gap_two_orbit (p : ℕ) [hp : Fact p.Prime] (hp7 : 7 < p)
    (ω : ZMod p) (hω : ω ^ 2 + ω + 1 = 0) :
    (-2 : ZMod p).val = p - 2 ∧
    (-2 * ω).val + (-2 : ZMod p).val + (-2 * ω ^ 2).val = 2 * p ∧
    (-2 * ω).val < p - 2 ∧ (-2 * ω ^ 2).val < p - 2 := by
  set a := ω.val with ha
  have haω : ((a : ℕ) : ZMod p) = ω := ZMod.natCast_zmod_val ω
  have halt : a < p := ZMod.val_lt ω
  -- if `2ω = c` then `p ∣ c² + 2c + 4` (`= 4(ω²+ω+1)`); if `ω = c` then `p ∣ c² + c + 1`.
  have key2 : ∀ c : ℤ, 2 * ω = (c : ZMod p) → (p : ℤ) ∣ c ^ 2 + 2 * c + 4 := by
    intro c hc
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]; push_cast; rw [← hc]
    linear_combination (4 : ZMod p) * hω
  have key1 : ∀ c : ℤ, ω = (c : ZMod p) → (p : ℤ) ∣ c ^ 2 + c + 1 := by
    intro c hc
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]; push_cast; rw [← hc]; exact hω
  have small : ∀ k : ℤ, 0 < k → k < p → ¬ (p : ℤ) ∣ k := fun k hk hkp h =>
    absurd (Int.le_of_dvd hk h) (by omega)
  have two_a : (2 : ZMod p) * ω = ((2 * a : ℕ) : ZMod p) := by push_cast; rw [haω]
  -- exclusions
  have e1 : 2 * a ≠ p - 1 := fun h => small 3 (by norm_num) (by omega)
    (by simpa using key2 (-1) (by rw [two_a, h, cast_sub_self (by omega)]; simp))
  have e2 : 2 * a ≠ p - 3 := fun h => small 7 (by norm_num) (by omega)
    (by simpa using key2 (-3) (by rw [two_a, h, cast_sub_self (by omega)]; simp))
  have e3 : 2 * a ≠ p + 1 := fun h => small 7 (by norm_num) (by omega)
    (by simpa using key2 1 (by rw [two_a, h]; push_cast; simp))
  have e4 : a ≠ p - 2 := fun h => small 3 (by norm_num) (by omega)
    (by simpa using key1 (-2) (by rw [← haω, h, cast_sub_self (by omega)]; simp))
  have e5 : a ≠ p - 1 := fun h => small 1 (by norm_num) (by omega)
    (by simpa using key1 (-1) (by rw [← haω, h, cast_sub_self (by omega)]; simp))
  have e6 : a ≠ 0 := fun h => small 1 (by norm_num) (by omega)
    (by simpa using key1 0 (by rw [← haω, h]; simp))
  have e7 : a ≠ 1 := fun h => small 3 (by norm_num) (by omega)
    (by simpa using key1 1 (by rw [← haω, h]; simp))
  -- the three residues
  have v1 : (-2 : ZMod p).val = p - 2 := by
    rw [← neg_neg (-2 : ZMod p), neg_neg, show (-2 : ZMod p) = -((2 : ℕ) : ZMod p) by simp,
      ← cast_sub_self (by omega), ZMod.val_natCast, Nat.mod_eq_of_lt (by omega)]
  have v2 : (-2 * ω).val = (2 * p - 2 * a) % p := by
    have : (-2 * ω : ZMod p) = ((2 * p - 2 * a : ℕ) : ZMod p) := by
      rw [Nat.cast_sub (by omega)]; push_cast; rw [haω]; simp
    rw [this, ZMod.val_natCast]
  have v3 : (-2 * ω ^ 2).val = (2 + 2 * a) % p := by
    have : (-2 * ω ^ 2 : ZMod p) = ((2 + 2 * a : ℕ) : ZMod p) := by
      push_cast; rw [haω]; linear_combination (-2 : ZMod p) * hω
    rw [this, ZMod.val_natCast]
  rw [v1, v2, v3, mod_of_lt_two_mul (n := 2 * p - 2 * a) (p := p) (by omega),
    mod_of_lt_two_mul (n := 2 + 2 * a) (p := p) (by omega)]
  refine ⟨rfl, ?_⟩
  exact arith p a hp7 (Nat.odd_iff.1 (hp.out.odd_of_ne_two (by omega))) halt e1 e2 e3 e4 e5 e6 e7

/-- The coset lemma used for `J₀(ℚ)[p] = 0`: if `3 ∣ n` then no character `ω^{3i}` of order
dividing `n` equals `ω^1`, i.e. `n ∤ 3i - 1`. -/
theorem not_dvd_three_mul_sub_one {n : ℕ} (h3 : 3 ∣ n) (i : ℤ) : ¬ (n : ℤ) ∣ 3 * i - 1 := by
  intro h
  have : (3 : ℤ) ∣ 3 * i - 1 := (Int.natCast_dvd_natCast.2 h3).trans h
  omega

end GapTwo
