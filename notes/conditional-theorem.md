# The conditional theorem, assembled

> **STATUS: VACUOUS.** `rank-positive.md` proves that `J₀(ℚ)` is infinite for every
> `p ≡ 7 (mod 24)`, `p ≥ 31` (indeed every `p ≡ 1 (mod 3)`, `p ∉ {7,13,37}`). So the hypothesis
> `L(ψ,1) ≠ 0` never holds (by Zhang), and the route through "`J₀(ℚ)` finite" is closed. The
> text below is kept as a record of what was verified.

> **Theorem.** Let `p ≡ 7 (mod 24)` be prime, `ω ∈ (0,p)` with `ω² + ω + 1 ≡ 0 (mod p)`,
> `C : y^p = x^ω(1-x)`, `ρ` its order-3 automorphism over `ℚ`, `C' = C/⟨ρ⟩`,
> `J₀ = Jac C'`. Let `ψ` be the Hecke character of `K' ⊂ ℚ(ζ_p)` (index 3) attached to
> `J₀`. If `L(ψ, 1) ≠ 0` (the central value of `L(J₀/ℚ, s)`), then
> `a^p + b^p = c^p` has no solution in positive integers.

No elliptic curve is used. Everything below is either proved in this repository or cited
from standard theory. What remains open is the hypothesis `L(ψ,1) ≠ 0`.

| # | Statement | Status |
|---|---|---|
| 1 | `O_{K'} ↪ End(J₀)`, defined over `K'`, with semilinear `G_ℚ`-action | proved (torsion-step.md, Thm A step 1) |
| 2 | `ψ` exists; `L(J₀/ℚ, s) = L(ψ, s)`; `ψ(𝔄^c) = \overline{ψ(𝔄)}`, `ψψ̄ = N` | Shimura–Taniyama, given 1 and `J₀/ℚ` |
| 3 | `J₀/F` is of `GL₂`-type, `O_F ⊂ End_F(J₀)`, `F = K'⁺` | from 1: `O_F` is fixed by `Gal(K'/F)` |
| 4 | `π(ψ)` is a cuspidal newform on `GL₂(𝔸_F)`, parallel weight 2, `L(π(ψ),s) = L(ψ,s)` | Jacquet–Langlands automorphic induction (`ψ ≠ ψ∘c`, since its infinity type is a CM type) |
| 5 | central character of `π(ψ)` is trivial | proved below (Stickelberger + Chebotarev); **[Num]** at `p = 31` |
| 6 | `[F:ℚ] = (p-1)/6` is odd | **[Lean]** `odd_degree_iff` (`p ≡ 7 mod 12`) |
| 7 | `L(ψ,1) ≠ 0 ⇒ J₀(F)` finite | Zhang 2001, Thm A (hypotheses checked against the text); Faltings for `J₀/F ~ A_f^n` |
| 8 | `J₀(ℚ)` finite ⇒ `FLT_p` | proved: torsion-step.md, Cor. C (uses Thms A, B) |
| 9 | `W(J₀/ℚ) = +1` (so the hypothesis is not vacuous for sign reasons) | Yanagihara Thm 1.3 + `W(J) = W(ψ)` (below) + **[Lean]** sign lemma |

## Step 3 in detail

`τ ∈ G_ℚ` acts on `End_{\bar ℚ}(J₀) ⊇ O_{K'}` by the restriction `τ|_{K'}`. So `α ∈ O_{K'}`
is defined over `\bar ℚ^{\{τ : τα = α\}}`. All of `O_{K'}` is defined over `K'`, and `O_F`
is defined over `F`. Since `dim J₀ = (p-1)/6 = [F:ℚ]`, `V_ℓ J₀` is free of rank 2 over
`F ⊗ ℚ_ℓ`, so `J₀/F` is of `GL₂`-type. Its `λ`-adic representation restricted to `G_{K'}`
is `ψ_λ ⊕ ψ_λ^c`, hence it is `Ind_{K'}^{F} ψ_λ`, and
`L(J₀/F, s) = ∏_{σ : T → ℂ} L(s, f^σ)^{[F:T]}`, where `f = π(ψ)` and `T ⊆ F` is its Hecke
field.

## Step 5 in detail

For an ideal `𝔞` of `F` prime to `p`, `ψ(𝔞O_{K'}) = N_F(𝔞) · χ(𝔞)` with `χ = ±1` (the value
is real since `ψ(𝔄^c) = \overline{ψ(𝔄)}`, and has absolute value `N_F 𝔞`). The central
character of `π(ψ)` (weight-2, arithmetic normalization) is `χ · ε_{K'/F}`.

* `𝔮` split in `K'/F`: `ψ(𝔔)ψ(𝔔^c) = |ψ(𝔔)|² = N𝔔`, so `χ(𝔮) = 1 = ε(𝔮)`.
* `𝔮 | q` inert, `q ≠ p` odd: the decomposition group of `q` in
  `Gal(K'/ℚ) = (ℤ/p)^×/μ₃` contains `-1`. Since `p ≡ 3 (mod 4)` (cyclic group of order
  `2·odd`), this happens iff `f = ord_p q` is even, iff `q^{f/2} ≡ -1 (mod p)`.
  Stickelberger's theorem on pure Gauss sums (Berndt–Evans–Williams, Thm 11.6.3) gives
  `g(χ_p) = (-1)^{f/2 - 1 + (q^{f/2}+1)/p} q^{f/2}` for every character of order `p` of
  `𝔽_{q^f}^×`. Here `(q^{f/2}+1)/p` is even and `f/2` is odd, so every Jacobi sum
  `J(χ^a, χ^b) = g g / g` equals `+q^{f/2}`. Frobenius `Frob_q^f` therefore acts on
  `V_ℓ(Jac C) ⊇ V_ℓ(J₀)` as the scalar `-q^{f/2}` (point counts: `#C(𝔽_{q^f}) = q^f + 1 - Σ(-J)`).
  With `f' = ` residue degree of `𝔮 O_{K'}` (`f' ∈ {f, f/3}`), `ψ(𝔮O_{K'})^{f/f'} = -q^{f/2}`.
  `ψ(𝔮O_{K'})` is real of absolute value `q^{f'/2}`, and `f/f'` is odd, so
  `ψ(𝔮O_{K'}) = -q^{f'/2} = -N_F(𝔮)`, i.e. `χ(𝔮) = -1 = ε(𝔮)`.
* So `χ ε` is a finite-order Hecke character of `F`, trivial at every odd unramified prime.
  By Chebotarev it is trivial. ∎

**[Num]** At `p = 31`: Euler factor at `q = 3` is `1 + 3⁵T¹⁰`. Jacobi sums over `𝔽_{61²}`
and `𝔽_{433²}` are all `+q`. Point count over `𝔽_{61²}` is `5552 = q²+1+30q`.

## Step 7 in detail

Zhang (Annals 153, 2001), Theorem A: `F` totally real; `f` a newform on `GL₂(𝔸_F)` of
parallel weight 2, level `K₀(N)`, trivial central character; `[F:ℚ]` odd (or `ord_v N = 1`
for some `v`). Then for an abelian variety `A/F` with `L(s,A) = ∏_σ L(s, f^σ)` (up to
factors at `N`), `ord_{s=1} L(s,f) ≤ 1` implies `rank A(F) = [O_f:ℤ] · ord_{s=1} L(s,f)`.
CM newforms are not excluded. The proof's auxiliary steps (choice of `E/F` with
`L_E(f,s)` of order 1, Kolyvagin's Euler system of CM points, §7.2) do not assume non-CM.

By Faltings' isogeny theorem and Step 3, `J₀/F ~ A_f^{[F:T]}`. So `L(ψ,1) ≠ 0 ⇒ rank J₀(F) = 0`,
hence `J₀(ℚ) ⊆ J₀(F)` is finite.

*Caveat to re-check with an expert:* Kolyvagin's argument in the CM case. For CM elliptic
curves over `ℚ` it is classical. Zhang asserts it "applies directly … without any new
difficulty", and nothing in §7.2 uses non-CM.

## Step 9 in detail

`L(Jac C/ℚ, s) = L(ψ,s) L(ψη,s) L(ψη²,s)`, with `η` the cubic character of `K/K'`.
`η∘c = η` (abelian), so `\overline{L(ψη, \bar s)} = L(\bar ψ η², s) = L(ψη², s)` (substitute
`𝔄 ↦ 𝔄^c`). Hence `W(ψη²) = \overline{W(ψη)}`, and `W(Jac C) = W(ψ)`. Yanagihara gives
`W(Jac C) = (2/p)` for the Hurwitz–Klein quotient (Witt carry vanishes, **[Lean]**), which is
`+1` for `p ≡ 7 (mod 8)`.

## What this theorem is and is not

* It is a **reduction**: for each `p ≡ 7 (mod 24)`, `FLT_p` follows from the nonvanishing of
  one explicit central L-value. It is in the spirit of Gross–Rohrlich (1978), with
  Gross–Zagier/Kolyvagin replaced by Zhang over the totally real field `F`.
* It does **not** prove FLT for any new exponent (FLT is known for `p < 4·10⁶`), and it
  does not prove `L(ψ,1) ≠ 0` for any `p`. At `p = 31` the value was not computed (degree
  10, conductor `31¹⁰`; PARI needs ~4·10¹⁰ coefficients).
* Novelty not established; see the literature caveats in `verification-log.md`.
