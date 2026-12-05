/-
Copyright (c) 2026. All rights reserved.
-/
import Mathlib

/-!
# Orbit symmetries of the Kummer slot sums

`S p m t = ∑_{k=1}^{p-1} k^m t^k` in `ZMod p`. These are exact facts behind
`notes/orbit-decomposition.md`:

* `S_inv`: for even `m` and `t ≠ 0`, `S(t⁻¹) = t⁻¹ S(t)`. So the Kummer conditions at `t` and
  `1/t` coincide (palindromy), and an `S₃`-orbit gives only three independent conditions.
* `S_neg_one`: for even `m > 0` and odd `p`, `S(-1) = 0`. So the point `t = -1` carries no
  information, and the orbit `{-1, 2, 1/2}` (the case `x ≡ y mod p`) gives a single condition.
-/

namespace Orbit

open Finset

/-- The Kummer slot sum `∑_{k=1}^{p-1} k^m t^k`. -/
def S (p m : ℕ) (t : ZMod p) : ZMod p := ∑ k ∈ Ico 1 p, (k : ZMod p) ^ m * t ^ k

theorem S_inv (p : ℕ) [hp : Fact p.Prime] (m : ℕ) (hm : Even m) (t : ZMod p) (ht : t ≠ 0) :
    S p m t⁻¹ = t⁻¹ * S p m t := by
  unfold S
  rw [mul_sum]
  refine sum_nbij' (fun k => p - k) (fun k => p - k) ?_ ?_ ?_ ?_ ?_
  · intro k hk; simp only [mem_Ico] at hk ⊢; omega
  · intro k hk; simp only [mem_Ico] at hk ⊢; omega
  · intro k hk; simp only [mem_Ico] at hk; omega
  · intro k hk; simp only [mem_Ico] at hk; omega
  · intro k hk
    simp only [mem_Ico] at hk
    have hkp : k ≤ p := hk.2.le
    have hcast : ((p - k : ℕ) : ZMod p) = -(k : ZMod p) := by
      rw [Nat.cast_sub hkp, ZMod.natCast_self, zero_sub]
    have key : t ^ (p - k) * t ^ k = t := by
      rw [← pow_add, Nat.sub_add_cancel hkp, ZMod.pow_card]
    have hk' : t ^ k ≠ 0 := pow_ne_zero _ ht
    have e : t⁻¹ * t ^ (p - k) = t⁻¹ ^ k := by
      calc t⁻¹ * t ^ (p - k) = t⁻¹ * t ^ (p - k) * (t ^ k * (t ^ k)⁻¹) := by
            rw [mul_inv_cancel₀ hk', mul_one]
        _ = t⁻¹ * (t ^ (p - k) * t ^ k) * (t ^ k)⁻¹ := by ring
        _ = t⁻¹ ^ k := by rw [key, inv_mul_cancel₀ ht, one_mul, inv_pow]
    rw [hcast, hm.neg_pow, ← e]
    ring

theorem S_neg_one (p : ℕ) [hp : Fact p.Prime] (hp2 : p ≠ 2) (m : ℕ) (hm : Even m) :
    S p m (-1) = 0 := by
  have h := S_inv p m hm (-1) (by
    intro h
    have : (1 : ZMod p) = 0 := by simpa using congrArg Neg.neg h
    exact one_ne_zero this)
  rw [inv_neg, inv_one] at h
  have h2 : (2 : ZMod p) * S p m (-1) = 0 := by linear_combination h
  have hne : (2 : ZMod p) ≠ 0 := by
    intro h0
    have : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h0
    rw [ZMod.natCast_eq_zero_iff] at this
    have := (Nat.prime_dvd_prime_iff_eq hp.out Nat.prime_two).1 this
    exact hp2 this
  exact (mul_eq_zero.1 h2).resolve_left hne

end Orbit
