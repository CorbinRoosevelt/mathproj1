/-
Copyright (c) 2026. All rights reserved.
-/
import Mathlib

set_option linter.unusedTactic false
set_option linter.unreachableTactic false

/-!
# `4` is a Weierstrass gap at the cusp (arithmetic core)

Same setting as `Mathproj/GapTwo.lean`. The orbit of `m = -4` is holomorphic with maximum
`⟨-4⟩ = p - 4` iff `8 < ⟨-4ω⟩ < p - 4`; this fails only when `p ∣ c² - 4c + 16` for some
`c ∈ {-4, …, 8}`, i.e. only for `p ∈ {7, 13, 37}`.

Consequence (see `notes/rank-positive.md`): for every prime `p ≡ 1 (mod 3)` with
`p ∉ {7, 13, 37}`, the divisor `Q₁ + Q₂ - 2P₀` (ramification points of `C → C'`) has infinite
order in `J₀(ℚ)`, so `J₀(ℚ)` is infinite.
-/

namespace GapFour

/-- `p ∤ n` for the finitely many values `c² - 4c + 16` that occur. -/
private lemma not_dvd_small (p n : ℕ) (hp : p.Prime) (h8 : 8 < p) (h13 : p ≠ 13) (h37 : p ≠ 37)
    (hn : n = 12 ∨ n = 13 ∨ n = 16 ∨ n = 21 ∨ n = 28 ∨ n = 37 ∨ n = 48) (hd : p ∣ n) : False := by
  have hn0 : 0 < n := by omega
  have hle := Nat.le_of_dvd hn0 hd
  have hle' : p ≤ 48 := by omega
  interval_cases p <;> rcases hn with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    first | omega | (norm_num at hp)

private lemma cast_sub_self {p n : ℕ} (h : n ≤ p) : ((p - n : ℕ) : ZMod p) = -(n : ZMod p) := by
  rw [Nat.cast_sub h, ZMod.natCast_self, zero_sub]

theorem gap_four_orbit (p : ℕ) [hp : Fact p.Prime] (hp8 : 8 < p) (h13 : p ≠ 13) (h37 : p ≠ 37)
    (ω : ZMod p) (hω : ω ^ 2 + ω + 1 = 0) :
    (-4 : ZMod p).val = p - 4 ∧
    (-4 * ω).val + (-4 : ZMod p).val + (-4 * ω ^ 2).val = 2 * p ∧
    (-4 * ω).val < p - 4 ∧ (-4 * ω ^ 2).val < p - 4 := by
  set b := (-4 * ω).val with hbdef
  have hb : ((b : ℕ) : ZMod p) = -4 * ω := ZMod.natCast_zmod_val _
  have hblt : b < p := ZMod.val_lt _
  -- if `-4ω = c` then `p ∣ c² - 4c + 16` (`= 16(ω²+ω+1)`)
  have key : ∀ c : ℤ, -4 * ω = (c : ZMod p) → (p : ℤ) ∣ c ^ 2 - 4 * c + 16 := by
    intro c hc
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]; push_cast; rw [← hc]
    linear_combination (16 : ZMod p) * hω
  have bad : ∀ n : ℕ, (n = 12 ∨ n = 13 ∨ n = 16 ∨ n = 21 ∨ n = 28 ∨ n = 37 ∨ n = 48) →
      (p : ℤ) ∣ (n : ℤ) → False := fun n hn hd =>
    not_dvd_small p n hp.out hp8 h13 h37 hn (Int.natCast_dvd_natCast.1 hd)
  have lo : ∀ c : ℕ, c ≤ 8 → b ≠ c := by
    intro c hc h
    have := key c (by rw [← hb, h]; simp)
    interval_cases c <;> norm_num at this <;>
      first | exact bad 12 (by norm_num) (by exact_mod_cast this) | exact bad 13 (by norm_num) (by exact_mod_cast this) | exact bad 16 (by norm_num) (by exact_mod_cast this) | exact bad 21 (by norm_num) (by exact_mod_cast this) | exact bad 28 (by norm_num) (by exact_mod_cast this) | exact bad 37 (by norm_num) (by exact_mod_cast this) | exact bad 48 (by norm_num) (by exact_mod_cast this)
  have hi : ∀ d : ℕ, 1 ≤ d → d ≤ 4 → b ≠ p - d := by
    intro d hd1 hd4 h
    have := key (-(d : ℤ)) (by rw [← hb, h, cast_sub_self (by omega)]; simp)
    interval_cases d <;> norm_num at this <;>
      first | exact bad 12 (by norm_num) (by exact_mod_cast this) | exact bad 13 (by norm_num) (by exact_mod_cast this) | exact bad 16 (by norm_num) (by exact_mod_cast this) | exact bad 21 (by norm_num) (by exact_mod_cast this) | exact bad 28 (by norm_num) (by exact_mod_cast this) | exact bad 37 (by norm_num) (by exact_mod_cast this) | exact bad 48 (by norm_num) (by exact_mod_cast this)
  have b8 : 8 < b := by
    by_contra h; exact lo b (by omega) rfl
  have bp : b < p - 4 := by
    by_contra h
    have : b = p - (p - b) := by omega
    exact hi (p - b) (by omega) (by omega) this
  have v1 : (-4 : ZMod p).val = p - 4 := by
    rw [show (-4 : ZMod p) = -((4 : ℕ) : ZMod p) by simp, ← cast_sub_self (by omega),
      ZMod.val_natCast, Nat.mod_eq_of_lt (by omega)]
  have v3 : (-4 * ω ^ 2).val = p + 4 - b := by
    have : (-4 * ω ^ 2 : ZMod p) = ((p + 4 - b : ℕ) : ZMod p) := by
      rw [Nat.cast_sub (by omega)]; push_cast; rw [ZMod.natCast_self, hb]
      linear_combination (-4 : ZMod p) * hω
    rw [this, ZMod.val_natCast, Nat.mod_eq_of_lt (by omega)]
  rw [v1, v3]
  refine ⟨rfl, by omega, bp, by omega⟩

end GapFour
