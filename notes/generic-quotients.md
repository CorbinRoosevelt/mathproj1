# Generic Fermat quotients for p ≡ 3 (mod 4): closed except for one class

> **STATUS (after reading Gross–Rohrlich 1978).** GR Theorem 2.1: for `p > 7`, every quotient
> Jacobian `J_{r,s}(ℚ)` has a point of infinite order **except the hyperelliptic class
> `(1,1,p-2)`** (`y^p = x(1-x)`, i.e. `w² = 1 - 4yᵖ`). By Zhang (step 4), `L(ψ_{r,s},1) = 0` for
> all those classes. For `(1,1)`, `u = 1` and `W(1,1) = (q₂/p)` for `p ≡ 3 (mod 4)`, where
> `q₂ = (2^{p-1}-1)/p` (checked for every `p < 5000` except the Wieferich prime 3511, where
> `q₂ ≡ 0` and `W = (2/p)`). So:
>
> * **When `(q₂/p) = -1` (163 of 337 primes `p ≡ 3 mod 4` below 5000: 19, 23, 31, 47, 59, 131, …),
>   every Fermat-quotient central value vanishes. The conditional theorem is vacuous at these
>   `p`.**
> * When `(q₂/p) = +1` (11, 43, 67, 71, 79, 83, 103, 107, …), the single remaining candidate is
>   `L(ψ_{1,1},1)`. GR (Introduction): "It seems likely that all p − 2 factors have rational
>   points of infinite order when p > 11." If so, the route is dead for all `p > 11`.
> * GR also prove `J_{r,s}(ℚ)_{tors} = ℤ/p` for `p ≠ 7` (Thm 1.1), which covers part of step 5.
> * McCallum–Tzermias (math/0210483, Thm 1.4): for regular `p ≥ 19`, `p ≡ 3 (mod 4)`, many tame or
>   wild non-split quotients have `|Ш[p^∞]| ≥ p³`, so descent cannot prove rank 0 either.

Original text, kept for the record:

**Why.** The Hurwitz–Klein route died (`rank-positive.md`) because its extra automorphism
`ρ` gives forced points. A generic quotient `C_{r,s} : yᵖ = xʳ(1-x)ˢ` has no such automorphism,
and for `p ≡ 3 (mod 4)` it does not need one: its real-multiplication field already has odd
degree.

## Conditional theorem (assembled; status per step)

> Let `p ≡ 3 (mod 4)`. If `L(ψ_{r,s}, 1) ≠ 0` for **some** `(r,s)` (`ψ_{r,s}` the Jacobi-sum
> Hecke character of `ℚ(ζ_p)`, `L(J_{r,s}/ℚ, s) = L(ψ_{r,s}, s)`), then `FLT_p` holds.

| Step | Statement | Status |
|---|---|---|
| 1 | `O_F ⊂ End_F(J_{r,s})`, `F = ℚ(ζ_p)⁺`, `dim J = (p-1)/2 = [F:ℚ]`: `GL₂`-type over `F` | [Hand]: `Gal(Q̄/F)` acts on `ℤ[ζ]` through `{1, c}`; fixed ring `= O_F` |
| 2 | `[F:ℚ]` odd | iff `p ≡ 3 (mod 4)` |
| 3 | central character trivial | [Hand]: same Stickelberger argument as `conditional-theorem.md` step 5. `𝔮` inert in `K/F` ⇔ `f = ord_p q` even; then `f/2` is odd, so `J = +q^{f/2}` and `ψ = -N` |
| 4 | Zhang 2001 Thm A ⇒ `J_{r,s}(F)` (hence `J_{r,s}(ℚ)`) finite | [Lit] as before |
| 5 | `J_{r,s}(ℚ)` finite ⇒ `C_{r,s}(ℚ)` = cusps | **to verify in the literature**: Gross–Rohrlich 1978 / Coleman's torsion packets (the torsion exponent divides `2p` by the `Frob_ℓ² = -ℓ` argument; the remaining step is that rational torsion points on the curve are cusps). Texts not reachable here |

## Evidence

* Root numbers (`scripts/wdist.py`, Witt-carry formula verified against Yanagihara): every
  `p ≡ 3 (mod 4)` up to 107 has classes with `W = +1`. For `p ≡ 1 (mod 3)` one of them is the
  Hurwitz–Klein class, which has positive rank (`rank-positive.md`), so it must be excluded.
* `p = 7` (`scripts/famL.py`): both classes have `W = +1`, `L(1) = 0.97639…` for `(1,1)` and
  `0.51615…` for `(1,2)`. The functional equation checks to 32–38 bits. Rank 0, consistent
  with Gross–Rohrlich.
* `p = 11`: the character for `(1,1)` was identified, but the conductor is `11¹¹` and PARI needs
  `6·10⁸` coefficients even at 8 bits. Infeasible here. A dedicated lattice-sum code over
  `O_{ℚ(ζ₁₁)}` (`h = 1`) could do it.
* Generic and `r = s` classes have no forced points from automorphisms: the involution
  `x ↦ 1-x` of `C_{r,r}` has quotient `ℙ¹`, so its fixed points give only 2-torsion.

## The real obstacle

"Some `L(ψ_{r,s},1) ≠ 0`" is equivalent (via Zhang plus BSD expectations) to "some Fermat
quotient has rank 0". This is Gross–Rohrlich's original target. The family has about `p/6`
members, while the analytic conductor is `≈ pᵖ`, so moment methods (family size `≫`
conductor^δ) cannot work. Possible tools: congruence or nonvanishing-mod-`ℓ` of algebraic
parts (Damerell/Katz/Hida style; Katz's `p`-adic L-function needs `ℓ` split in `ℚ(ζ_p)`, i.e.
`ℓ ≡ 1 mod p`), or Selmer-group vanishing via `λ`-descent (but that reproduces Kummer-type
class-number criteria, a known stall).

Novelty: not established. Zhang (2001) postdates Gross–Rohrlich; whether anyone recorded
"`p ≡ 3 mod 4`: one nonvanishing Jacobi-sum L-value ⇒ `FLT_p`" is unknown.
