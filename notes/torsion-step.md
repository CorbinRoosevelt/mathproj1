# Closing step 7 of the brief: no rational p-torsion, and the gap at the cusp

Setting. `p ≡ 1 (mod 3)` is prime, `p > 7`, and `ω ∈ ℤ` satisfies `ω² + ω + 1 ≡ 0 (mod p)`,
`0 < ω < p`. Let `C : y^p = x^ω(1-x)` (the Hurwitz–Klein quotient of the Fermat curve,
`(r,s,t) ≡ (ω, 1, ω²)`). Let `ρ` be the order-3 automorphism over `ℚ` covering
`x ↦ 1/(1-x)`, `C' = C/⟨ρ⟩`, `π : C → C'`, `J = Jac C`, `J₀ = Jac C'`. Let
`K = ℚ(ζ_p) ⊃ K'` (index 3), `F = K'⁺`, `e = [K':ℚ] = (p-1)/3`, and let `ϖ` be the mod-`p`
cyclotomic character.

Results:

* **Theorem A.** `J₀(ℚ)[p] = 0`.
* **Theorem B.** `2` is a Weierstrass gap at the cusp `P₀ ∈ C'(ℚ)`.
* **Corollary C.** If `J₀(ℚ)` is finite, then `C'(ℚ) = {P₀}`, and `FLT_p` holds.

These hold for **every** prime `p ≡ 1 (mod 3)` with `p > 7`, not only `p ≡ 7 (mod 24)`.
They replace the brief's open items 7(i) and 7(ii). Non-hyperellipticity of `C'` is no
longer needed.

Status: proofs by hand below. **[Lean]** marks parts that are machine-checked
(`Mathproj/GapTwo.lean`, `Mathproj/HurwitzKlein.lean`). **[Num]** marks numerical
corroboration at `p = 31`. Novelty: **not established.** These are standard techniques
(cf. Gross–Rohrlich 1978; Coleman–McCallum 1988; Tzermias 2004), and the statements may
already be in the literature. Tzermias' Trans. AMS paper was not accessible from here.

---

## Theorem A: `J₀(ℚ)[p] = 0`

**Step 1 (CM by the maximal order of K′).** Let `σ(x,y) = (x, ζy)`. Then
`1 + σ + ⋯ + σ^{p-1} = 0` on `J`, because `C/⟨σ⟩ = ℙ¹`. So `ℤ[ζ] = O_K ↪ End(J)`. Also
`ρσρ⁻¹ = σ^k`, where `k` has order 3 in `(ℤ/p)^×`. Hence conjugation by `ρ` acts on `O_K` as
the generator of `Gal(K/K')`, and `O_{K'} = O_K^{Gal(K/K')}` commutes with `ρ`.

The degree-3 cover `π` is ramified (at two points), so `π^* : J₀ → J` is injective. Its
image `B = (1+ρ+ρ²)J` is stable under `O_{K'}`. Thus `J₀ ≅ B` over `ℚ`, and
`O_{K'} ↪ End_{\bar ℚ}(J₀)`.

Galois acts semilinearly: for `τ ∈ G_ℚ` and `α ∈ O_{K'}`, `τ ∘ [α] = [τ(α)] ∘ τ`, since
`τ σ τ⁻¹ = σ^{ϖ(τ)}` on points.

**Step 2 (T_p is free of rank one).** Here `dim J₀ = g(C') = (p-1)/6`, so
`dim_{ℚ_p} V_p J₀ = e = [K':ℚ]`. Since `p` is totally ramified in `K'`, `K' ⊗ ℚ_p = K'_𝔭`
is a field, so `V_p` is a 1-dimensional `K'_𝔭`-space. `O_{K'} ⊗ ℤ_p = O_𝔭` is a DVR, so
`T_p J₀` is free of rank 1 over `O_𝔭`. Hence
`J₀[p] ≅ O_𝔭/𝔭^e`, a uniserial module with layers `J₀[𝔭^{i+1}]/J₀[𝔭^i]` (`0 ≤ i < e`), each
of `𝔽_p`-dimension 1. All `J₀[𝔭^i]` are `G_ℚ`-stable, because `𝔭` is the only prime above
`p`.

**Step 3 (the layers as characters).** Let `θ : G_ℚ → 𝔽_p^×` be the character on `J₀[𝔭]`.
Let `ϖ_{K'}` be a uniformizer and `u_τ = τ(ϖ_{K'})/ϖ_{K'} ∈ O_𝔭^×`. Multiplication by
`ϖ_{K'}^i` maps layer `i` isomorphically onto `J₀[𝔭]`, and `τ(ϖ^i x) = u_τ^i ϖ^i τ(x)`, so
layer `i` is `θ · ū^{-i}`. Writing `ϖ_{K'} = (1-ζ)³ v` with `v ∈ O_K^×`: since
`τ(1-ζ)/(1-ζ) ≡ ϖ(τ) (mod 1-ζ)` and `τ(v) ≡ v` (the residue field is `𝔽_p`), we get
`ū_τ = ϖ(τ)³`. Hence

> `J₀[p]^{ss} ≅ ⊕_{i=0}^{e-1} θ ϖ^{-3i}`, which is the full coset `θ·⟨ϖ³⟩`, each character
> once (`ϖ³` has order exactly `e`).

**Step 4 (Weil pairing).** The principal polarization of `J₀ = Jac C'` gives a perfect
`G_ℚ`-equivariant pairing `J₀[p] × J₀[p] → μ_p`. So the Jordan–Hölder multiset is stable
under `χ ↦ ϖχ⁻¹`, and `θ⟨ϖ³⟩ = ϖθ⁻¹⟨ϖ³⟩`, i.e. `θ² ∈ ϖ⟨ϖ³⟩`.

**Step 5.** A nonzero `P ∈ J₀(ℚ)[p]` spans a trivial `G_ℚ`-submodule. The trivial
character would then be a Jordan–Hölder factor, so `θ ∈ ⟨ϖ³⟩`, hence `θ² ∈ ⟨ϖ³⟩`, hence
`ϖ ∈ ⟨ϖ³⟩`, i.e. `ϖ^{3i-1} = 1` for some `i`. That forces `(p-1) ∣ 3i - 1`, impossible since
`3 ∣ p-1` **[Lean: `GapTwo.not_dvd_three_mul_sub_one`]**. ∎

No hypothesis on `θ`, on good reduction, or on `p mod 24` was used.

**Testable consequence and correction to the brief.** For `ℓ ≠ p`, `p ∣ #J₀(𝔽_ℓ)` iff some
character of `θ⟨ϖ³⟩` is trivial on `Frob_ℓ`. With `θ = ϖ^j`, Step 4 gives `j ≡ 2 (mod 3)`,
and the condition becomes `3 ∤ ord_p(ℓ)`. The brief's remark "p divides #J₀(𝔽_ℓ) for every
ℓ" is therefore **false**: it fails whenever `3 ∣ ord_p(ℓ)`.
**[Num]** At `p = 31`, the prediction matches `#J₀(𝔽_ℓ) = P_ℓ(1)` from the Euler factors
of `ψ` for all 59 primes `ℓ < 300`. For example `#J₀(𝔽₅) = 3125 = 5⁵`, which by itself
certifies `J₀(ℚ)[31] = 0`.

## Theorem B: `2` is a gap at the cusp

The three points of `C` over `x = 0, 1, ∞` form one free `ρ`-orbit. Their image `P₀` is a
`ℚ`-point, and `π` is unramified there.

For `1 ≤ m < p` let `ω_m = x^{⌊ωm/p⌋}(1-x)^{⌊m/p⌋} dx / y^m`. Then `ω_m` is holomorphic
iff `⟨ωm⟩ + ⟨m⟩ + ⟨ω²m⟩ = 2p` (orders at `0, 1, ∞`; the `σ`-eigenspaces are at most
1-dimensional). `ρ^*` permutes these eigen-differentials along the orbits `{m, ωm, ω²m}`,
up to scalars. `H⁰(C', Ω) = H⁰(C, Ω)^ρ` has basis `w_O = Σ_{m∈O} ρ-translates`, one per
holomorphic orbit `O`.

At the point over `x = 0`, `x ~ t^p` and `y ~ t^ω`, so `ord(ω_m) = p - 1 - ⟨ωm⟩`. The three
components of `w_O` lie in distinct `σ`-eigenspaces, so their orders differ mod `p` and do
not cancel. Since `π` is unramified at the cusp,

> `ord_{P₀}(w_O) = p - 1 - max(O)`.

For `O` = orbit of `m = -2`: **[Lean: `GapTwo.gap_two_orbit`]**
`⟨-2⟩ + ⟨-2ω⟩ + ⟨-2ω²⟩ = 2p`, and `max = ⟨-2⟩ = p-2` for `p > 7`. So
`ord_{P₀}(w_O) = 1`, and `2` is a gap. ∎
**[Num]** The gap sequence at `P₀` for `p = 31` is `{1, 2, 3, 4, 8}`.

## Corollary C

Suppose `J₀(ℚ)` is finite. By the brief's step 6 (`ℓ ≡ -1 (mod p)`, `Frob_ℓ² = -ℓ`, which
holds for every `p ≡ 1 (mod 6)`; the sign was confirmed numerically at 31), the exponent
of `J₀(ℚ)` divides `2p`, and by Theorem A it divides `2`. For `P ∈ C'(ℚ)`,
`2(P - P₀) ~ 0`. If `P ≠ P₀`, there is `f` with `div f = 2P - 2P₀`, a function whose only
pole is a double pole at `P₀`, contradicting Theorem B. So `P = P₀`.

A nontrivial solution of `a^p + b^p = c^p` gives `X = a^p/c^p ∉ {0, 1, ∞}` and the point
`(X, a^ω b / c^{ω+1}) ∈ C(ℚ)`, which is not a cusp. Its image in `C'(ℚ)` is not `P₀`. ∎

## Effect on the conditional theorem

What remains for "`L(ψ,1) ≠ 0 ⇒ FLT_p` (`p ≡ 7 mod 24`)" is careful write-ups of steps 1–4:
the decomposition `J ~ J₀ × J₁₂`, `L(J₀/F) = ∏ L(θ(ψ)^σ)`, and the applicability of Zhang's
Theorem A, whose hypotheses were verified in `verification-log.md`. Step 8 (nonvanishing)
remains the real open problem.
