/-
Copyright (c) 2026. All rights reserved.
-/
import Mathlib

/-!
# Small-order exclusion for the first case of FLT: the elementary core

These are machine-checked pieces of `notes/smallorder-theorem.md`. They are exactly the steps
that were first found numerically or by fitting, and later derived by hand:

* `telescope`: the algebraic skeleton of the cyclosplit identity (Step 1). Given `τ ^ d = 1`
  and a `d`-periodic `F`, `∑ τ^(j+1) (F j - F (j+1)) = (τ - 1) ∑ τ^j F j`.
* `moment_one`: the second moment of the family `F₁ = {ω^j : j odd}` (Step 4),
  `6 ∑_{a<p} a (2a - p) = p (p-1) (p-2)`.
* `group3`, `group4`: the regrouping `G(r) = p · g(r mod f)` for the family `F₂` (Step 4).
* `periodic_sum3`, `periodic_sum4`, and the moment identities `moment_two_f3` and `moment_two_f4`.
  These are the exact constants `c₃ = 2` and `c₄ = 4`.
* `count_or`: the pigeonhole step `i + i_χ ≥ #slots` (Step 3).

Cited, not formalized: Kummer's congruences, the generalized Kummer congruence, the analytic
class number formula, orthogonality of Dirichlet characters as used in Step 4, and the final
real-analytic margin estimate.
-/

namespace SmallOrder

open Finset

/-! ## Step 1: telescoping skeleton of cyclosplit -/

/-- Generic telescoping identity, valid for any `d`. -/
theorem telescope_aux {R : Type*} [CommRing R] (τ : R) (F : ℕ → R) (d : ℕ) :
    ∑ j ∈ range d, τ ^ (j + 1) * (F j - F (j + 1)) =
      (τ - 1) * ∑ j ∈ range d, τ ^ j * F j + F 0 - τ ^ d * F d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [sum_range_succ, ih, sum_range_succ]
    ring

/-- Cyclosplit skeleton: if `τ ^ d = 1` and `F d = F 0`, the telescoped sum equals
`(τ - 1) ∑_{j<d} τ^j F j`. -/
theorem telescope {R : Type*} [CommRing R] (τ : R) (F : ℕ → R) (d : ℕ)
    (hτ : τ ^ d = 1) (hF : F d = F 0) :
    ∑ j ∈ range d, τ ^ (j + 1) * (F j - F (j + 1)) =
      (τ - 1) * ∑ j ∈ range d, τ ^ j * F j := by
  rw [telescope_aux, hτ, hF]
  ring

/-! ## Step 4, family `F₁`: the exact second moment -/

lemma sum_id_two (n : ℕ) : 2 * ∑ a ∈ range n, (a : ℤ) = n * (n - 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih]
    push_cast
    ring

lemma sum_sq_six (n : ℕ) : 6 * ∑ a ∈ range n, (a : ℤ) ^ 2 = (n - 1) * n * (2 * n - 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih]
    push_cast
    ring

/-- `6 ∑_{a<p} a (2a - p) = p (p-1) (p-2)`. With the odd-character orthogonality relation this gives
`∑_{j odd} |∑ ω^j(a) a|² = p (p-1)² (p-2) / 12`. -/
theorem moment_one (p : ℕ) :
    6 * ∑ a ∈ range p, (a : ℤ) * (2 * a - p) = (p : ℤ) * (p - 1) * (p - 2) := by
  have h1 := sum_id_two p
  have h2 := sum_sq_six p
  have : ∑ a ∈ range p, (a : ℤ) * (2 * a - p) =
      2 * ∑ a ∈ range p, (a : ℤ) ^ 2 - p * ∑ a ∈ range p, (a : ℤ) := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib]
    refine sum_congr rfl fun a _ => ?_
    ring
  rw [this]
  linear_combination (2 : ℤ) * h2 - (3 * (p : ℤ)) * h1

/-! ## Step 4, family `F₂`: regrouping `G(r) = p · g(r mod f)` -/

/-- The character `χ_{-3}` on `ℤ`. -/
def chi3 (n : ℤ) : ℤ := if n % 3 = 1 then 1 else if n % 3 = 2 then -1 else 0

/-- `g` for `f = 3` and `p ≡ 1 (mod 3)`: `g = (-1, -1, 2)` on residues `0, 1, 2`. -/
def g3 (c : ℤ) : ℤ := if c % 3 = 2 then 2 else -1

theorem group3 (p r : ℤ) (hp : p % 3 = 1) :
    ∑ k ∈ range 3, chi3 (r + k * p) * (r + k * p) = p * g3 r := by
  simp only [sum_range_succ, sum_range_zero, chi3, g3]
  push_cast
  split_ifs <;> omega

/-- The character `χ_{-4}` on `ℤ`. -/
def chi4 (n : ℤ) : ℤ := if n % 4 = 1 then 1 else if n % 4 = 3 then -1 else 0

/-- `g` for `f = 4` and `p ≡ 1 (mod 4)`: `g = (-2, -2, 2, 2)` on residues `0, 1, 2, 3`. -/
def g4 (c : ℤ) : ℤ := if c % 4 = 2 ∨ c % 4 = 3 then 2 else -2

theorem group4 (p r : ℤ) (hp : p % 4 = 1) :
    ∑ k ∈ range 4, chi4 (r + k * p) * (r + k * p) = p * g4 r := by
  simp only [sum_range_succ, sum_range_zero, chi4, g4]
  push_cast
  split_ifs <;> omega

/-! ## Periodic sums over `r = 1, …, p - 1` with `p - 1 = f M` -/

theorem periodic_sum3 (h : ℤ → ℤ) (M : ℕ) :
    ∑ r ∈ range (3 * M), h (((r : ℤ) + 1) % 3) = M * (h 0 + h 1 + h 2) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [show 3 * (M + 1) = 3 * M + 1 + 1 + 1 by ring, sum_range_succ, sum_range_succ,
      sum_range_succ, ih]
    have a1 : (((3 * M : ℕ) : ℤ) + 1) % 3 = 1 := by push_cast; omega
    have a2 : (((3 * M + 1 : ℕ) : ℤ) + 1) % 3 = 2 := by push_cast; omega
    have a3 : (((3 * M + 1 + 1 : ℕ) : ℤ) + 1) % 3 = 0 := by push_cast; omega
    rw [a1, a2, a3]
    push_cast
    ring

theorem periodic_sum4 (h : ℤ → ℤ) (M : ℕ) :
    ∑ r ∈ range (4 * M), h (((r : ℤ) + 1) % 4) = M * (h 0 + h 1 + h 2 + h 3) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [show 4 * (M + 1) = 4 * M + 1 + 1 + 1 + 1 by ring, sum_range_succ, sum_range_succ,
      sum_range_succ, sum_range_succ, ih]
    have a1 : (((4 * M : ℕ) : ℤ) + 1) % 4 = 1 := by push_cast; omega
    have a2 : (((4 * M + 1 : ℕ) : ℤ) + 1) % 4 = 2 := by push_cast; omega
    have a3 : (((4 * M + 1 + 1 : ℕ) : ℤ) + 1) % 4 = 3 := by push_cast; omega
    have a4 : (((4 * M + 1 + 1 + 1 : ℕ) : ℤ) + 1) % 4 = 0 := by push_cast; omega
    rw [a1, a2, a3, a4]
    push_cast
    ring

/-- `F₂` moment for `f = 3`. Over `r = 1..p-1` (`p - 1 = 3M`), with `G(r) = p g(r)` and the mirror
`G(p - r) = p g((1 - r) mod 3)`: `∑ G(r) (G(r) + G(p - r)) = 12 M p²`. Times the orthogonality
weight `(p-1)/2 = 3M/2` this is `18 M² p² = 2 p² (p-1)²`, i.e. `c₃ = 2`. -/
theorem moment_two_f3 (p : ℤ) (M : ℕ) :
    ∑ r ∈ range (3 * M),
      (p * g3 (((r : ℤ) + 1) % 3)) *
        (p * g3 (((r : ℤ) + 1) % 3) + p * g3 ((1 - (((r : ℤ) + 1) % 3)) % 3)) =
      12 * M * p ^ 2 := by
  have := periodic_sum3 (fun c => (p * g3 c) * (p * g3 c + p * g3 ((1 - c) % 3))) M
  rw [this]
  simp [g3]
  ring

theorem moment_two_f4 (p : ℤ) (M : ℕ) :
    ∑ r ∈ range (4 * M),
      (p * g4 (((r : ℤ) + 1) % 4)) *
        (p * g4 (((r : ℤ) + 1) % 4) + p * g4 ((1 - (((r : ℤ) + 1) % 4)) % 4)) =
      32 * M * p ^ 2 := by
  have := periodic_sum4 (fun c => (p * g4 c) * (p * g4 c + p * g4 ((1 - c) % 4))) M
  rw [this]
  simp [g4]
  ring

/-- The `j = 0` term vanishes: `∑ g = 0` over full periods. -/
theorem sum_g3_zero (M : ℕ) : ∑ r ∈ range (3 * M), g3 (((r : ℤ) + 1) % 3) = 0 := by
  rw [periodic_sum3]; simp [g3]

theorem sum_g4_zero (M : ℕ) : ∑ r ∈ range (4 * M), g4 (((r : ℤ) + 1) % 4) = 0 := by
  rw [periodic_sum4]; simp [g4]

/-! ## Step 3: pigeonhole -/

theorem count_or {α : Type*} [DecidableEq α] (S : Finset α) (P Q : α → Prop) [DecidablePred P] [DecidablePred Q]
    (h : ∀ n ∈ S, P n ∨ Q n) :
    S.card ≤ (S.filter P).card + (S.filter Q).card := by
  calc S.card = (S.filter (fun n => P n ∨ Q n)).card := by
        rw [filter_true_of_mem h]
    _ = (S.filter P ∪ S.filter Q).card := by rw [filter_or]
    _ ≤ _ := card_union_le _ _

end SmallOrder
