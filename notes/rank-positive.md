# J₀(ℚ) is infinite for every prime p ≡ 1 (mod 3), p ∉ {7, 13, 37}

**This kills the brief's main line.** The conditional theorem in `conditional-theorem.md`
("`L(ψ,1) ≠ 0 ⇒ FLT_p`") goes through `J₀(ℚ)` finite. For every `p ≡ 7 (mod 24)` with
`p ≥ 31`, `J₀(ℚ)` is **infinite**, unconditionally. So:

* `J₀(ℚ)` finite never holds. Corollary C (torsion-step.md) is true but vacuous.
* `L(ψ,1) = 0` (contrapositive of Zhang's Theorem A, *if* it applies as checked in step 7).
  Either way the conditional theorem has a hypothesis that is never satisfied.

The descent analysis (step8-analysis.md, corrected) predicted this: the π-Selmer group
contains `N_p ≈ (p-1)/12` forced classes, and `N_p` has the parity of the root number.

## Theorem

Let `p ≡ 1 (mod 3)` be prime, `p ∉ {7, 13, 37}`, and use the setting of `torsion-step.md`
(`C : y^p = x^ω(1-x)`, `ρ` of order 3 over `ℚ`, `π : C → C' = C/⟨ρ⟩`, `J₀ = Jac C'`, cusp
`P₀`). Let `Q₁', Q₂' ∈ C'` be the two branch points of `π`. Then
`D = Q₁' + Q₂' - 2P₀` is a `ℚ`-rational divisor class of **infinite order**. In particular
`rank J₀(ℚ) ≥ 1`.

## Proof

1. **Fixed points of ρ.** Riemann–Hurwitz for `π` (`g = (p-1)/2`, `g' = (p-1)/6`):
   `p - 3 = 3(2g' - 2) + 2·#Fix`, so `#Fix(ρ) = 2`. ρ covers `x ↦ 1/(1-x)`, whose fixed
   points are the roots of `x² - x + 1`. The cusp orbit `{0,1,∞}` is free. ρ is defined over
   `ℚ` and complex conjugation swaps the two roots, so there is exactly one fixed point over
   each root. Each is therefore fixed by `G_{ℚ(√-3)}`, and conjugation swaps them. So `Q₁' + Q₂'`
   is a `ℚ`-rational divisor, `Q₁' ≠ Q₂'`, and both differ from `P₀`.
   **[Num]** `scripts/fixpts.py`: with the actual ρ (sign `ε = -1`), there is exactly one
   fixed point over each root of `x²-x+1` over `𝔽_ℓ` for `ℓ = 373, 1117, 1303` (`p = 31`) and
   `ℓ = 229, 457, 571` (`p = 19`). With `ε = +1` there are none.
2. **Torsion exponent divides 2.** For a prime `ℓ ≡ -1 (mod p)`, `Frob_ℓ² = [-ℓ]` on `J₀/𝔽_ℓ`
   (brief step 6, Stickelberger), so `(ℓ+1)` kills `J₀(ℚ)_tors`, which injects into `J₀(𝔽_ℓ)`
   for odd `ℓ` of good reduction. Over all such `ℓ`, `gcd(ℓ+1) = 2p`. Theorem A
   (`J₀(ℚ)[p] = 0`) leaves exponent `| 2`.
3. **`2D ≠ 0`.** If `2D = 0`, there is a function `f` with `div f = 2Q₁' + 2Q₂' - 4P₀`, i.e. `4`
   is a non-gap at `P₀`. But `4` is a gap (below).
4. Hence `D` is not killed by `2`, so it is not torsion. ∎

**4 is a gap at `P₀` for `p ∉ {7,13,37}`.** By the dictionary of Theorem B
(`ord_{P₀} w_O = p - 1 - max O`), gap `4` ⇔ the orbit `{-4, -4ω, -4ω²}` is holomorphic with
maximum `⟨-4⟩ = p-4`. Put `b = ⟨-4ω⟩`. Since `-4ω² = 4 - (-4ω)`, this is
`8 < b < p - 4`. It fails iff `-4ω ≡ c` with `c ∈ {-4,…,8}`, i.e.
`p ∣ c² - 4c + 16 ∈ {12,13,16,21,28,37,48}`, i.e. `p ∈ {7, 13, 37}`.
**[Lean: `GapFour.gap_four_orbit`]**, standard axioms only.
**[Num]** `scripts/gap4scan.py`: for all 207 primes `p ≡ 1 (mod 6)` below 3000, the
exceptions are exactly `7, 13, 37`. `scripts/gapcheck.py`: at `p = 31`, the explicit orders of
invariant differentials give gaps `{1,2,3,4,8}`, matching the formula.

## Consistency checks

* `p = 7`: excluded. `C' = X₀(49)`, rank 0. ✓
* `p = 19`: rank `≥ 1` predicted. McCallum–Tzermias found rank 1. ✓
* `p = 31`: `W = +1` and rank `≥ 1`, so rank `≥ 2` is expected. The descent predicts `N₃₁ = 2`
  forced classes. ✓

## Novelty and status

> **REDISCOVERY.** This is a special case of Gross–Rohrlich, Invent. Math. 44 (1978), Theorem
> 2.1. There `P, P̄ = (η, η⁻¹)` (η a primitive 6th root of unity) are the fixed points of the
> order-3 automorphism `(X,Y) ↦ (-Y/X, 1/X)` of the Fermat curve, and `φ_s(P + P̄ - 2c)` has
> infinite order on **every** quotient `J_s(p)(ℚ)`, `p > 7`, except the hyperelliptic class
> `(1,1,p-2)`. Our `Q₁', Q₂'` are the images of `P, P̄`. Only the Lean gap-4 lemma and the
> exceptional set `{7, 13, 37}` for this particular argument are our own.
> (Read via GDZ's OCR of the Inventiones scan.)

Original text, kept for the record:

Not established. Points from the branch points of `C → C'` are a natural construction, and
the Gross–Rohrlich / Tzermias literature may contain this. Tzermias, Trans. AMS 356 (2004),
"Low-degree points on Hurwitz–Klein curves", treats exactly `C₀ = F_{p,r}/⟨ρ⟩`, but its text was
not reachable here (www.ams.org is blocked). Steps 1–4 are by hand. The arithmetic of the gap
is in Lean.

## What survives

* Theorems A, B and Corollary C remain correct, but C's hypothesis fails.
* Any route through "`J₀(ℚ)` finite" is closed for these `p`. A route that tolerates positive
  rank is needed: Chabauty–Coleman (rank `< g' = (p-1)/6`; this is McCallum's territory for
  Fermat curves, a known path with known limits), or a different quotient / character with
  `L ≠ 0` and no forced points.
