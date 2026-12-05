/-
Copyright (c) 2026. All rights reserved.
-/
import Mathlib

/-!
# The Hurwitz–Klein sign lemma

For a prime `p`, the *Witt carry polynomial* is `Q(X) = (X^p + 1 - (X+1)^p) / p ∈ ℤ[X]`.
The root-number formula for quotients of the Fermat curve (Yanagihara, arXiv:2503.22991,
as reformulated in our research brief) says `W = (2/p)` exactly when `Q(u) ≡ 0 (mod p)`
for `u = r/s`.

Main results:
* `fermatPoly_dvd_C` : `p ∣ X^p + 1 - (X+1)^p` in `ℤ[X]`, so `Q` exists (and is unique).
* `wittCarry_eval_cubeRoot` : if `p ≡ 1 (mod 3)` and `ω² + ω + 1 = 0` in `ZMod p`,
  then `Q(ω) = 0` in `ZMod p` (Hurwitz–Klein quotient: the sign is `(2/p)`).
* `isSquare_two_iff_mod_24` : for such `p`, `(2/p) = 1 ↔ p ≡ 1 or 7 (mod 24)`.
* `odd_orderOf_two` : if `p ≡ 7 (mod 8)` then `2` has odd order mod `p` (used in step 5).
* `odd_degree_iff` : for `p ≡ 1 (mod 6)`, `(p-1)/6` is odd iff `p ≡ 7 (mod 12)` (step 4).
-/

open Polynomial

namespace HurwitzKlein

/-- `X^p + 1 - (X+1)^p ∈ ℤ[X]`. -/
noncomputable def fermatPoly (p : ℕ) : ℤ[X] := X ^ p + 1 - (X + 1) ^ p

/-- `p` divides `X^p + 1 - (X+1)^p` in `ℤ[X]`, so the Witt carry polynomial exists. -/
theorem fermatPoly_dvd_C (p : ℕ) [hp : Fact p.Prime] :
    C (p : ℤ) ∣ fermatPoly p := by
  rw [C_dvd_iff_dvd_coeff]
  intro i
  have h : (fermatPoly p).map (Int.castRingHom (ZMod p)) = 0 := by
    simp [fermatPoly, add_pow_char]
  have := congrArg (fun q => q.coeff i) h
  simp only [coeff_map, coeff_zero] at this
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).1 this

/-- The Witt carry polynomial is unique: `ℤ[X]` is a domain. -/
theorem wittCarry_unique (p : ℕ) [hp : Fact p.Prime] {g g' : ℤ[X]}
    (hg : C (p : ℤ) * g = fermatPoly p) (hg' : C (p : ℤ) * g' = fermatPoly p) : g = g' := by
  have hC : C (p : ℤ) ≠ 0 := by simpa using hp.out.ne_zero
  exact mul_left_cancel₀ hC (hg.trans hg'.symm)

/-- For odd `p ≡ 1 (mod 3)`, `X² + X + 1` divides `X^p + 1 - (X+1)^p` in `ℤ[X]`. -/
theorem cyclo_dvd_fermatPoly (p : ℕ) (hp3 : p % 3 = 1) (hodd : Odd p) :
    (X ^ 2 + X + 1 : ℤ[X]) ∣ fermatPoly p := by
  obtain ⟨m, rfl⟩ : ∃ m, p = 3 * m + 1 := ⟨p / 3, by omega⟩
  set q : ℤ[X] := X ^ 2 + X + 1 with hq
  have h3 : q ∣ (X ^ 3 - 1 : ℤ[X]) := ⟨X - 1, by rw [hq]; ring⟩
  have hpow : ∀ n : ℕ, q ∣ ((X : ℤ[X]) ^ 3) ^ n - 1 := fun n =>
    h3.trans (by simpa using sub_dvd_pow_sub_pow ((X : ℤ[X]) ^ 3) 1 n)
  -- `(X+1)^p - (-X²)^p` is divisible by `(X+1) - (-X²) = q`.
  have hA : q ∣ (X + 1 : ℤ[X]) ^ (3 * m + 1) - (-X ^ 2) ^ (3 * m + 1) := by
    have h := sub_dvd_pow_sub_pow (X + 1 : ℤ[X]) (-X ^ 2) (3 * m + 1)
    have e : (X + 1 : ℤ[X]) - -X ^ 2 = q := by rw [hq]; ring
    rwa [e] at h
  have hneg : ((-X ^ 2 : ℤ[X])) ^ (3 * m + 1) = -(X ^ (6 * m + 2)) := by
    rw [hodd.neg_pow, ← pow_mul]; ring_nf
  have key : fermatPoly (3 * m + 1) =
      X * ((X ^ 3) ^ m - 1) + q
        - ((X + 1) ^ (3 * m + 1) - (-X ^ 2) ^ (3 * m + 1))
        + X ^ 2 * ((X ^ 3) ^ (2 * m) - 1) := by
    rw [hneg, hq, fermatPoly]; ring
  rw [key]
  exact (((dvd_mul_of_dvd_right (hpow m) _).add dvd_rfl).sub hA).add
    (dvd_mul_of_dvd_right (hpow (2 * m)) _)

/-- **Hurwitz–Klein sign lemma.** Let `p ≡ 1 (mod 3)` be prime and let `Q ∈ ℤ[X]` be the
Witt carry polynomial, `p • Q = X^p + 1 - (X+1)^p`. If `ω² + ω + 1 = 0` in `ZMod p`, then
`Q(ω) = 0` in `ZMod p`. -/
theorem wittCarry_eval_cubeRoot (p : ℕ) [hp : Fact p.Prime] (hp3 : p % 3 = 1)
    {Q : ℤ[X]} (hQ : C (p : ℤ) * Q = fermatPoly p)
    {ω : ZMod p} (hω : ω ^ 2 + ω + 1 = 0) :
    (Q.map (Int.castRingHom (ZMod p))).eval ω = 0 := by
  have hodd : Odd p := hp.out.odd_of_ne_two (by rintro rfl; norm_num at hp3)
  obtain ⟨h, hh⟩ := cyclo_dvd_fermatPoly p hp3 hodd
  set q : ℤ[X] := X ^ 2 + X + 1 with hq
  -- reduce mod p: `0 = q̄ * h̄`, and `q̄ ≠ 0`, so `h̄ = 0`, i.e. `p ∣ h`.
  have hmap : (q.map (Int.castRingHom (ZMod p))) * h.map (Int.castRingHom (ZMod p)) = 0 := by
    rw [← Polynomial.map_mul, ← hh, ← hQ, Polynomial.map_mul]
    simp
  have hqne : q.map (Int.castRingHom (ZMod p)) ≠ 0 := by
    intro h0
    have := congrArg (fun r => r.coeff 2) h0
    simp [hq, coeff_X, coeff_one] at this
  have hh0 : h.map (Int.castRingHom (ZMod p)) = 0 :=
    (mul_eq_zero.1 hmap).resolve_left hqne
  have hpdvd : C (p : ℤ) ∣ h := by
    rw [C_dvd_iff_dvd_coeff]
    intro i
    have := congrArg (fun r => r.coeff i) hh0
    simp only [coeff_map, coeff_zero] at this
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).1 this
  obtain ⟨h', rfl⟩ := hpdvd
  -- cancel `p`: `Q = q * h'`.
  have hC : C (p : ℤ) ≠ 0 := by simpa using hp.out.ne_zero
  have hQq : Q = q * h' := mul_left_cancel₀ hC (by rw [hQ, hh]; ring)
  rw [hQq, Polynomial.map_mul, eval_mul]
  simp [hq, hω]

/-- Existence of a primitive cube root of unity mod `p` when `p ≡ 1 (mod 3)`. -/
theorem exists_cubeRoot (p : ℕ) [hp : Fact p.Prime] (hp3 : p % 3 = 1) :
    ∃ ω : ZMod p, ω ^ 2 + ω + 1 = 0 := by
  have h3 : 3 ∣ Fintype.card (ZMod p)ˣ := by
    rw [ZMod.card_units_eq_totient, Nat.totient_prime hp.out]; omega
  obtain ⟨g, hg⟩ := exists_prime_orderOf_dvd_card 3 h3
  refine ⟨(g : ZMod p), ?_⟩
  have hg3 : (g : ZMod p) ^ 3 = 1 := by
    rw [← Units.val_pow_eq_pow_val, ← hg, pow_orderOf_eq_one, Units.val_one]
  have hg1 : (g : ZMod p) ≠ 1 := by
    intro h1
    have : g = 1 := Units.ext h1
    rw [this, orderOf_one] at hg; norm_num at hg
  have : ((g : ZMod p) - 1) * ((g : ZMod p) ^ 2 + g + 1) = 0 := by
    rw [← sub_eq_zero.2 hg3]; ring
  exact (mul_eq_zero.1 this).resolve_left (sub_ne_zero.2 hg1)

/-- For `p ≡ 1 (mod 3)`: `2` is a square mod `p` iff `p ≡ 1` or `7 (mod 24)`. -/
theorem isSquare_two_iff_mod_24 (p : ℕ) [hp : Fact p.Prime] (hp3 : p % 3 = 1) :
    IsSquare (2 : ZMod p) ↔ p % 24 = 1 ∨ p % 24 = 7 := by
  have hp2 : p ≠ 2 := by rintro rfl; norm_num at hp3
  rw [ZMod.exists_sq_eq_two_iff hp2]
  omega

/-- For `p ≡ 1 (mod 6)`, the degree `(p-1)/6 = [K'⁺ : ℚ]` is odd iff `p ≡ 7 (mod 12)`. In
particular among `p ≡ 1, 7 (mod 24)` (sign `+1`) it is odd exactly for `p ≡ 7 (mod 24)`. -/
theorem odd_degree_iff (p : ℕ) (hp6 : p % 6 = 1) : Odd ((p - 1) / 6) ↔ p % 12 = 7 := by
  rw [Nat.odd_iff]; omega

/-- If `p ≡ 7 (mod 8)` then the multiplicative order of `2` mod `p` is odd, so `2` splits
in the relevant CM extension (step 5 of the brief). -/
theorem odd_orderOf_two (p : ℕ) [hp : Fact p.Prime] (hp8 : p % 8 = 7) :
    Odd (orderOf (2 : ZMod p)) := by
  have hp2 : p ≠ 2 := by rintro rfl; norm_num at hp8
  have hsq : IsSquare (2 : ZMod p) := (ZMod.exists_sq_eq_two_iff hp2).2 (Or.inr hp8)
  have h2 : (2 : ZMod p) ≠ 0 := by
    intro h
    have : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
    rw [ZMod.natCast_eq_zero_iff] at this
    have := (Nat.prime_dvd_prime_iff_eq hp.out Nat.prime_two).1 this
    exact hp2 this
  have heul : (2 : ZMod p) ^ (p / 2) = 1 := (ZMod.euler_criterion p h2).1 hsq
  have hdvd : orderOf (2 : ZMod p) ∣ p / 2 := orderOf_dvd_of_pow_eq_one heul
  exact Odd.of_dvd_nat (by rw [Nat.odd_iff]; omega) hdvd

end HurwitzKlein
