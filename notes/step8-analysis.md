# Step 8 (L(ψ,1) ≠ 0, equivalently rank J₀(ℚ) = 0): what descent can and cannot do

> **CORRECTION (supersedes the conjectural Bernoulli criterion below, which is FALSE).**
> Local analysis at `p`: `J₀` has potentially good reduction with all layers of Raynaud slope
> `1/2`, so a unit eigencomponent of level `c` is in the flat image iff `c ≥ p/2`. Every
> `c ≡ 2 (mod 6)` with `(p+1)/2 ≤ c ≤ p-1` then contributes a forced cyclotomic-unit class to
> the π-Selmer group: `N_p = #{c ≡ 2 (6) : (p+1)/2 ≤ c ≤ p-1}` classes, which is never `0` for
> `p ≥ 13`. `N_p` is even for `p ≡ 1, 7 (mod 24)` and odd for `p ≡ 13, 19 (mod 24)`, i.e. it has
> the parity of the root number. `N_7 = 0` (`X₀(49)`, rank 0), `N_19 = 1` (rank 1).
> The forced classes are real: **`J₀(ℚ)` is infinite for all `p ∉ {7,13,37}`**. See
> `rank-positive.md`.

## A precise descent bound (proved, given Theorem A's setup)

**θ is ϖ⁻¹.** `J₀[𝔭] ⊂ Jac(C)[𝔭 O_K] = Jac(C)[λ³]`, whose layers are `1, ϖ⁻¹, ϖ⁻²`.
`Jac(C)[λ]` is the rational cuspidal class, so its layer is the trivial character. The
constraint `θ² ∈ ϖ⟨ϖ³⟩` (Theorem A, Step 4) selects `θ = ϖ⁻¹`. Hence
`J₀[p]^{ss} = ⊕_{k ≡ 2 (3)} ϖ^k`, with `k` running over the `(p-1)/3` residues `≡ 2 (mod 3)`
mod `p-1`.

**Isogeny chain.** `J₀ = A₀ → A₁ → ⋯ → A_e ≅ J₀` (quotients by `J₀[𝔭^i]`, all defined over `ℚ`)
composes to `[p]`. Since `J₀(ℚ)[p] = 0`,
`rank J₀(ℚ) = dim J₀(ℚ)/p ≤ Σ_k dim Sel^{(k)}`, with `Sel^{(k)} ⊂ H¹(ℚ_{\{p,∞\}}/ℚ, 𝔽_p(ϖ^k))`.
By Kummer theory over `ℚ(ζ_p)`, that `H¹` is the `ϖ^{1-k}`-part of
`O_S^×/p ⊕ Cl[p]`:

| layer | unit part | class-group part | bound |
|---|---|---|---|
| `k` even (`k ≡ 2 mod 6`) | 0 (odd character, `≠ ϖ`) | `A(ϖ^{1-k})`, `≠ 0 ⇔ p ∣ B_k` (Herbrand–Ribet) | `[p ∣ B_k]` |
| `k` odd (`k ≡ 5 mod 6`) | **1** (cyclotomic unit) | `A(ϖ^{1-k}) ≤ A(ϖ^k)` (Leopoldt reflection), `≠ 0 ⇒ p ∣ B_{p-k}` | `u_k + [p ∣ B_{p-k}]` |

Both Bernoulli families are `B_m` with **`m ≡ 2 (mod 6)`** (`p - k ≡ 2` for `k ≡ 5`). So

> `rank J₀(ℚ) ≤ U + 2 · Σ_{m ≡ 2 (6), 2 ≤ m ≤ p-5} dim A(ϖ^{1-m})`

(both class-group terms are the eigenspace `ϖ^{1-m}`, since `ϖ^{p-m} = ϖ^{1-m}`; it is nonzero iff `p ∣ B_m`),

where `U ≤ (p-1)/6` counts the odd-`k` layers whose cyclotomic-unit class satisfies the
**local condition at `p`**.

Unconditional special cases: the top layer (`k = 2`) contributes nothing (`p ∤ B₂`), and
the bottom layer (`k = -1`) has no class-group part.

**The open local question.** If the local Selmer condition at `p` excludes the
cyclotomic-unit classes (`U = 0`), or excludes them under a Bernoulli condition in the
same class, then:

> *(Conjectural criterion)* `p ≡ 1 (mod 6)`, `p > 7`, and `p ∤ B_m` for all
> `m ≡ 2 (mod 6)` ⇒ `rank J₀(ℚ) = 0` ⇒ `FLT_p`.

That would use about one sixth of Kummer's Bernoulli numbers. Among irregular
`p ≡ 1 (mod 6)` below 1200, **21 of 30** have no irregular index `≡ 2 (mod 6)`, e.g. 103,
271, 463, 607, 727 (`≡ 7 mod 24`) (`scripts/irreg.py`). Deciding `U` needs the local
structure of `J₀` over `ℚ_p` (tame reduction: McCallum–Tzermias' criterion
`q(ω^ω) = 0`; stable reduction per Coleman–McCallum, Crelle 1988). That is the next
concrete computation. Novelty of such a criterion: unknown; compare Gross–Rohrlich,
Faddeev, McCallum.

## Why descent cannot finish step 8 uniformly

This is barrier 5(a) of the brief, now made precise. The bound involves the Bernoulli
numbers `B_m`, `m ≡ 2 (mod 6)`. When `p` divides one of them, the Selmer group can be
nonzero while the rank is 0 (Sha: McCallum's phenomenon). A uniform proof must therefore
come from the L-value side (or a non-descent rank argument). The analytic routes in the
brief are blocked by scale (degree ~p, conductor ~p^{p/3}). Congruence routes need a
modulus that works for every `p`; mod 2 fails (`p = 463`), and a naive mod-3 count fails
already at `p = 31` (`3 ∣ h(K')`).
