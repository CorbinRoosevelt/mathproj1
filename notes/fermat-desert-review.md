# Review: Bartolomé–Mihăilescu, "Beyond and slightly aside of the Fermat Desert"

arXiv:2108.08572 **v4 (22 Sep 2025)**, "Submitted, under review". It claims a cyclotomic (no
elliptic curves) proof that `(xᵖ+yᵖ)/(x+y) = pᵉzᵖ` (Gras–Quême's *Strong Fermat*, SFLT) has
no coprime solutions for `p > 3`, which implies FLT. Version 1 (2021, 25 pp.) used a different
argument; the D-ideal argument below is new in v4. No published critique was found.

## Structure of the v4 argument

* `α = y + ζx`, `A = (α, z)`, `Aᵖ = (α)`. For `t ∈ J_k` (positive Stickelberger elements of
  relative weight `2k` with `ζᵗ = 1`): `β(t)ᵖ = αᵗ`, `β(t)` a Jacobi number generating `Aᵗ`.
* Lemma 3: `K = xy(x+y)` divides `αᵗ - σ(αᵗ)`. Lemma 4: factor `w' ∈ {x', y', (x+y)'}` along
  `δ_c = β(t) - ζ^c σβ(t)`; `D` = the part of `w'` where `β ≡ σβ` for all `σ`.
* **Lemma 5: `D = 1`.** Lemma 6 (using Lemma 5): every prime dividing `K'` is totally split in
  `K⁺`, so `r ≡ ±1 (mod p)`. Since `2 | K'`, contradiction for `p > 3`.

## The gap (Lemma 5)

Proof as written: set `β(t) - zᵏ = D·χ`. With `t = t₁ + t₂`, `ς(tᵢ) = k`, and
`zᵏ = β(tᵢ)β̄(tᵢ)`, one gets `β(t) - zᵏ = β(t₁)(β(t₂) - β̄(t₁))`. Since
`(β(tᵢ), D) = 1`, `β(t₁) | χ`, and symmetrically `β(t₂) | χ`. **Then "there is thus `χ'` with
`χ = β(t)χ'`".** That needs `(β(t₁), β(t₂)) = 1`.

1. `β(tᵢ)` generates `A^{tᵢ} = ∏_c σ_c⁻¹(A)^{n_c^{(i)}}`, `n_c^{(i)} ≥ 0`,
   `n_c^{(i)} + n_{p-c}^{(i)} = k`. The supports are disjoint only if `t₁ = k·1_S`,
   `t₂ = k·1_{S^c}` (S a half-system), i.e. `t = kN`.
2. `t = kN` is exactly the case the final contradiction excludes: it needs
   `β(t)^{2p} = α^{2t} ∉ ℤ`, false for `t = kN`, since `α^{kN} = z^{pk}`.
3. So whenever the argument is used, `β(t₁), β(t₂)` share prime factors and the inference
   `β(t₁) | χ ∧ β(t₂) | χ ⇒ β(t) | χ` is unjustified.
4. **The inferred statement is false for every genuine solution:** it yields `β(t) | zᵏ`, i.e.
   `Aᵗ | (zᵏ)`. But `(z) = ∏_c σ_c(A)` with pairwise coprime factors (their Lemma 1), and
   `t ∉ ℤN` forces some `n_c > k`. So `Aᵗ ∤ (zᵏ)` whenever `A ≠ (1)`, and `|z| ≥ 2p+1`
   (their remark). The step fails before the Fermat hypothesis is used.
5. **`D ≠ 1` is never used.** The argument only needs `(β(tᵢ), D) = 1`, which holds for
   `D = 1`. If the step were valid, the same lines with `D = 1` would prove SFLT in one
   paragraph, without Lemma 6. The closing remark "if `D = 1`, the original congruences modulo
   `D` are void, so there is no contradiction" overlooks this.

Lemma 6 invokes Lemma 5 (`D(θ) = 1`), so Proposition 1 and Theorem 1 are unproven as written.
This shows the **proof** is incomplete. It does not show Lemma 5's **statement** is false; that
remains open.

**[Num]** `scripts/bmcheck.py`: for `p = 5…43`, every `t = t₁+t₂ ∈ J₁` (Fueter conjugates,
`φ(t) = 0`) other than `N` has some `n_c = 2` (so `Aᵗ ∤ (z)`), and no such decomposition has
disjoint supports.

**Second issue (p = 5).** Fact 1's construction `θ = ψ₁ + σ_cψ₂` gives, at `p = 5`, `c = 2`
and `θ = ψ₁ + σ₂ψ₂ = N` (by hand: `ψ₁ = σ₃⁻¹+σ₄⁻¹`, `σ₂ψ₂ = σ₁⁻¹+σ₂⁻¹`). The enumeration finds
no element of `J₁` other than `N` at `p = 5`. Fact 1 ("`J_k ≠ ∅`") is true but only trivially
there, so the argument has no usable `t` at `p = 5` (`k = 1`).

## Why this matters for us

* The **Strong Fermat equation** is a natural elliptic-free target. Per the authors, the Frey
  curve plus Ribet descent does **not** settle it, so it is open even after Wiles. FLT follows
  from it via Barlow–Abel.
* The surviving parts (Lemmas 1–4: `Aᵖ = (α)`, `β(t)ᵖ = αᵗ`, the `K`-factorization) are sound,
  and form a clean cyclotomic toolkit. Repairing Lemma 5 would need control of
  `gcd(β(t₁), β(t₂))`, i.e. of the common conjugates `σ_c(A)`, or a choice of `t` making the
  overlap harmless.
* Before contacting the authors, this should be re-read by a human expert. Our reading may
  miss an implicit argument.

## Task 2: testing the *statement* of Lemma 5 (`scripts/lemma5model.py`)

**Abstract model.** Keep everything Lemma 5's proof uses except the Fermat input: `A = 𝔮` a
degree-1 prime over `q` (conjugates pairwise coprime), `z = q`, and `β(t)` the normalized
Jacobi number (computed exactly in `ℤ[ζ]` by counting, `ββ̄ = q²`, `β ≡ 1 mod λ²`) for
`t ∈ J₁ \ {N}`. Look for primes `r ∤ pq` with `β(t) ≡ σβ(t) ≡ zᵏ (mod r)` for all `σ`.

* `p = 7`: in **every** case (40 primes `q`, both `t`), `β(t) ≡ 1 ≡ zᵏ (mod 2)`.
* `p = 11`: `D ⊇ (2)` for 7 of 25 primes `q` (all 10 `t`); `r = 3` also occurs.

So Lemma 5 **does not follow** from the hypotheses its proof uses. Any proof must use
`α = y + ζx`, `β(t)ᵖ = αᵗ` and `w | xy(x+y)`.

**Why (Eisenstein reciprocity).** `β(t)` is primary and `2 ∤ β`, so
`∏_{R|2} (β/R)_p = (β/2)_p = (2/β)_p = (2/A)_p^{φ(t)} = 1`, since `φ(t) = Σ n_c/c = 0` for `t` in
the Fermat ideal.
* `2` inert (`p = 11, 13`): a single symbol, so `β(t)` is a `p`-th power mod 2. **[Num]**
  confirmed in all cases.
* `p = 7`: the primes above 2 are `R, ȷR`. Since `ββ̄ = z^{2k}` with `z` rational and
  `(z^{2k}/R)_p = 1`, we get `(β/ȷR)_p = (β/R)_p`, so `(β/R)_p² = 1`, so `(β/R)_p = 1`. As
  `𝔽₈^× = μ₇`, `β(t) ≡ 1 (mod R)`. **[Num]** confirmed.
* `p = 17, 31` (more primes above 2): only the product is constrained, and `β ≢ 1 (mod 2)` in
  the data.

**Consequence for the real setting at `p = 7`.** In any genuine solution, `z` is odd (coprime
to `K`, which is even), `β(t)` is primary, and one of `x, y, x+y` is even. Take that one as `w`.
Then every `R | 2` divides `w'`, and `β(t) ≡ 1 ≡ σβ(t) (mod R)` for all `σ`, so `R | D` and
`D ≠ 1`. **Lemma 5 at `p = 7` is therefore equivalent to SFLT₇:** it cannot be an intermediate
step, since it already carries the whole theorem. In general, the local information that
reciprocity gives at primes `r | K` is Furtwängler-type, and Furtwängler's criterion is known
not to exclude Wieferich primes (1093, 3511). The claimed Proposition 1 (`r ≡ ±1 mod p` for
all `r | K'`) is far stronger than anything reciprocity yields.

## Task 1: can the gap be repaired?

* The specific step cannot be patched: `β(t) | χ` with `χ = (β(t) - zᵏ)/D` and
  `(β(t), D) = 1` is equivalent to `β(t) | zᵏ`, which is false for any genuine solution
  (`Aᵗ ∤ (zᵏ)`, see above). So Lemma 5 needs a new proof, not a fix.
* By task 2, at `p = 7` that new proof would be a proof of SFLT₇ itself. The paper's
  architecture (Lemma 5 ⇒ Lemma 6 ⇒ Prop. 1) adds no leverage there.
* What survives: Lemmas 1–4 (`Aᵖ = (α)`, `β(t)ᵖ = αᵗ`, `K | Ψ_t - σΨ_t`, the `D_a`
  factorization of `w'`) plus Eisenstein reciprocity. Together they give Furtwängler-type
  local constraints at every prime `r | xy(x+y)`. They do not reach `r ≡ ±1 (mod p)`.

**Verdict:** the claimed proof does not go through. Its weak point is not a local slip but
the place where all the difficulty of the theorem sits. Not repairable by the paper's own
means.

## Addendum: Mihăilescu, arXiv:2509.18275 ("The Strong Fermat–Catalan equation", v1, Sep 2025)
Claim: (xᵖ+yᵖ)/(x+y) = pᵉz^q has no coprime solutions for p > 3 and distinct odd primes q ≠ p.

- **Same gap.** Its Lemma 5 (D = 1) reproduces the step from v4 of Bartolomé–Mihăilescu:
  - It gets β(t₁) | χ and β(t₂) | χ, then writes χ = β(t)χ′ with β(t) = β(t₁)β(t₂), without
    showing β(t₁) and β(t₂) coprime.
  - The divisibility of χ by β(t₂) uses z^k = β(t₂)^{1+ȷ}. Swapping the roles needs
    z^k = β(t₁)^{1+ȷ} as well; this is asserted but not justified.
  - The argument again never uses D ≠ 1. With D = 1 it would show β(t) | z^k, which is
    absurd. The same objection as in the main review applies.
- **Statement as written admits (x,y,z) = (1,1,1), e = 0**, because (1+1)/(1+1) = 1 = 1^q.
  The proof's endgame (some w ∈ {x, y, x+y} is even, so 2 ≡ 1 mod q) would apply to this
  triple too. So some step must use that the solution is nontrivial. I did not locate where;
  this is a red flag, not by itself a proof of error.
- Verdict: the Lemma 5 gap is unresolved here as well, so the result is not established.
