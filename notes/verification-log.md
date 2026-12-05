# Verification log

Status keys: **[Lean]** machine-checked · **[Lit]** checked against the source text ·
**[Num]** numerical test (evidence, not proof) · **[Hand]** argued by hand, needs write-up.

## Root number (brief §3.1)

- **[Lit]** Yanagihara, arXiv:2503.22991 **v5 (10 Oct 2026)**, Theorem 1.3. With N = δ = 1:
  `W = W_∞ · W_ℓ`, `W_∞ = i^{-(ℓ-1)/2}`, and
  `W_ℓ = -(rst·c₀ / ℓ) · i^{(ℓ-1)/2}` if `v = 1`, `W_ℓ = (2/ℓ) · i^{(ℓ-1)/2}` if `v > 1`,
  where `x = r^r s^s (r+s)^t`, `v = ord_ℓ(x^{ℓ-1} - 1)`, `c₀ = -(x^{ℓ-1}-1)/ℓ^v`.
  The powers of `i` cancel, giving the brief's formula. No Wieferich hypothesis is needed;
  the brief's "p not base-2 Wieferich" remark is unnecessary. Conductor exponent at ℓ is
  `ℓ - 2 + f`, with `f = 2` (`v = 1`) or `f = 1` (`v > 1`).
  The root number is that of the Hecke character φ of ℚ(ζ_ℓ); `L(s, Jac C) = L(s - 1/2, φ)`
  over ℚ.
- **[Num]** The Witt-carry reformulation `W(u) = -χ(u(u+1)Q(u))`, or `(2/p)` if `Q(u) ≡ 0`,
  agrees with Theorem 1.3 for all 1,769,127 pairs `(r, s)` with `r + s < ℓ`, `5 ≤ ℓ < 400`
  (`scratch: rootnum.py`). It should be an identity of Fermat quotients; a proof is still owed.
- **[Lean]** `Mathproj/HurwitzKlein.lean`: `Q(ω) ≡ 0` for primitive cube roots `ω`; then
  `(2/p) = 1 ⇔ p ≡ 1, 7 (mod 24)` for `p ≡ 1 (mod 3)`.

## Zhang 2001 (brief §3.2 step 4)

- **[Lit]** arXiv:math/0101269, Introduction. Hypotheses of Theorem A: `F` totally real;
  `f` a newform on `GL₂(𝔸_F)` of **parallel weight 2**, level `K₀(N)`, **trivial central
  character**; **either `[F:ℚ]` odd or `ord_v(N) = 1` for some finite `v`**. Then for **any**
  abelian variety `A/F` with `L(s, A) = ∏_σ L(s, f^σ)` (up to factors at `N`), if
  `ord_{s=1} L(s, f) ≤ 1` then `rank A(F) = [O_f : ℤ] · ord_{s=1} L(s, f)` and Ш(A) is finite.
  Zhang notes that "`ord_v(N)` odd" would suffice if Lemma 5.2.3 could be extended.
  CM forms are **not excluded**. The proof uses an auxiliary `E/F` with `L_E(f, s)` of
  order 1 (citing Bump–Friedberg–Hoffstein / Waldspurger), then Kolyvagin's method, which
  Zhang says "applies directly … without any new difficulty" (§7.2).
- Consequence for the brief: step 4 needs
  (a) `L(J₀/F, s) = ∏_σ L(θ(ψ)^σ, s)` (up to bad factors), where `θ(ψ)` is the theta lift
  to `GL₂/F`;
  (b) `θ(ψ)` has trivial central character (step 5);
  (c) `[F:ℚ] = (p-1)/6` odd, i.e. `p ≡ 7 (mod 12)` **[Lean]**.
  Then `J₀(ℚ) ⊂ J₀(F)` is finite.
- **[Hand]** On (a): over `F` the ℓ-adic representation of `J₀` is
  `⊕_{g ∈ Gal(F/ℚ)} Ind_{K'}^{F} (ψ∘g)`, and `L(ψ∘g, s) = L(ψ, s)` for every `g`.
  Dimension count: `dim J₀ = (p-1)/6 = [F:ℚ]`. This forces the `θ(ψ∘g)` to be Galois
  conjugates `θ(ψ)^σ`, with Hecke field of degree `[F:ℚ]`. **To write up carefully.**
- Still to check: Yuan–Zhang–Zhang and Nekovář may remove the odd-degree restriction,
  which would extend the target theorem to `p ≡ 1 (mod 24)`.

## Steps 5–6 (central character; exponent of J₀(ℚ))

- **[Hand]** For `𝔞` an ideal of `F`, `ψ(𝔞 O_{K'}) = N(𝔞) · χ(𝔞)` with `χ = ±1`. The central
  character of `θ(ψ)` is `χ · ε_{K'/F}`, so it is trivial ⇔ `ψ(𝔮 O_{K'}) = -N𝔮` for `𝔮`
  inert in `K'/F`. For `p ≡ 3 (mod 4)` and `q` odd, `𝔮` inert ⇔ `f = ord_p(q)` even ⇔
  `q^{f/2} ≡ -1 (mod p)`. In that case Stickelberger's pure Gauss sums give
  `J = (-1)^{f/2-1} q^{f/2} = +q^{f/2}` (since `f ≡ 2 mod 4`), so the eigenvalue is
  `-J = -q^{f/2}`. The prime `q = 2` splits **[Lean: `odd_orderOf_two`]**.
- **[Num]** `p = 31`, `(r, s) = (5, 1)`: `J(χ^{5j}, χ^{j}) = +q` for all `j` over `F_{q²}`,
  with `q = 61` and `q = 433`. A direct point count over `F_{61²}` gives `#C = 5552 = q²+1+30q`,
  confirming that Frobenius acts by `-J`. So `Frob_{ℓ²} = -ℓ` on all of `H¹` for `ℓ ≡ -1 (mod 31)`.

## The Hecke character ψ at p = 31 (PARI 2.19, `scripts/split.py`, `match.py`, `pick.py`)

- **[Num]** For split `q = 311, 373`, the 30 eigenvalues `-J(χ^{5j}, χ^j)` take exactly
  **10 distinct values, each 3 times**. This corroborates step 1 (the Jacobi character is
  invariant under the order-3 automorphism).
- **[Num]** In `gcharinit(K', 𝔭²)` (`K'` = degree-10 subfield of `ℚ(ζ₃₁)`, `h(K') = 3`),
  exactly 15 characters reproduce those Euler factors: 5 conjugate CM types × 3 twists by `η`.
  Exactly one twist has rational Euler factors at `q = 2, 3, 5, 7`:
  **ψ = `[48,0,-1,2,1,0,-1,0,0,0,0,-1/2]~`**.
- **[Num]** At `q = 3` (inert in `K'/F`), the Euler factor is `1 + 3⁵ T¹⁰`, i.e.
  `ψ(3O_{K'}) = -N_F(3)`: trivial central character, as step 5 requires.
- **Correction to the brief:** `cond(ψ) = 𝔭` (norm 31), so the conductor of `J₀` is
  `d_{K'} · 31 = 31¹⁰`, **not** `31¹¹`.
- **L(ψ,1) not computed.** `lfuncost` needs 4.4·10¹⁰ Dirichlet coefficients at 20 bits
  (degree 10, conductor 31¹⁰), which is infeasible here. Options: Hecke's integral over a
  10-dimensional lattice (cost governed by the lattice, not by √N), or Katz/Damerell-type
  Eisenstein values at the `h = 3` CM points.

## Step 7(ii): non-hyperellipticity of C′ (`scripts/hyper.py`)

- Method: `ρ: (x, y) ↦ (1/(1-x), -y^k / (x^{a₀}(1-x)^{b₀}))` with `rk ≡ 1 (mod p)` maps
  monomial differentials to monomial differentials. The `(p-1)/2` holomorphic monomial
  differentials on `C` (the count is checked) give `(p-1)/6` invariant ones, which are the
  canonical series of `C′`. By Noether's theorem, for `g ≥ 3`, `C′` is non-hyperelliptic ⇔
  `Sym² H⁰(K) → H⁰(2K)` has rank `3g-3` (it would be `2g-1` if hyperelliptic).
- **[Num, exact rational linear algebra]** Rank `= 3g-3`, so non-hyperelliptic, for
  `p = 19, 31, 37, 43, 79, 103`. (`p = 7, 13` have genus 1, 2.)
  A proof for all `p` is still owed.

## Step 7 closed (see `notes/torsion-step.md`)

- **Theorem A [Hand + Lean coset lemma]:** `J₀(ℚ)[p] = 0` for every prime `p ≡ 1 (mod 3)`,
  `p > 7`. `J₀[p]^{ss} = θ·⟨ϖ³⟩`, the Weil pairing forces `θ² ∈ ϖ⟨ϖ³⟩`, so the trivial
  character cannot occur.
  **[Num]** At `p = 31`: `31 ∣ #J₀(𝔽_ℓ) ⇔ 3 ∤ ord₃₁(ℓ)` for all 59 primes `ℓ < 300`
  (`scripts/torsion_test.py`). `#J₀(𝔽₅) = 5⁵` certifies `J₀(ℚ)[31] = 0` directly.
  **Correction to the brief:** "p divides #J₀(𝔽_ℓ) for every ℓ" is false.
- **Theorem B [Hand + Lean `GapTwo.gap_two_orbit`]:** `2` is a Weierstrass gap at the cusp
  `P₀`, which replaces non-hyperellipticity. **[Num]** The gaps at `P₀` for `p = 31` are
  `{1, 2, 3, 4, 8}`.
- **Corollary C:** for `p ≡ 1 (mod 6)`, `p > 7`: `J₀(ℚ)` finite ⇒ `C'(ℚ) = {P₀}` ⇒ `FLT_p`.

## The main line is vacuous (`notes/rank-positive.md`)

- **[Lean]** `GapFour.gap_four_orbit`: `4` is a gap at `P₀` for every prime `p > 8` with
  `ω²+ω+1 = 0`, `p ∉ {13, 37}`. **[Num]** The exceptions below 3000 are exactly `7, 13, 37`.
- **[Hand]** With torsion exponent `| 2`, `D = Q₁'+Q₂'-2P₀` (branch points of `C → C'`, over
  `x² - x + 1 = 0`) has infinite order. **[Num]** The fixed points of ρ are confirmed
  (`scripts/fixpts.py`).
- **[Hand]** Local descent: there are `N_p` forced Selmer classes, with parity equal to the root
  number, and they are consistent with `p = 7, 19`. The earlier Bernoulli criterion is false.
- Consequence: `J₀(ℚ)` is infinite, so the conditional theorem is vacuous.

## Literature read via GDZ / arXiv (the routes are closed)

- **[Lit]** Gross–Rohrlich 1978 (GDZ OCR): Thm 1.1 (`J_{r,s}(ℚ)_tors = ℤ/p`, `p ≠ 7`); Thm 2.1
  (points of infinite order on every non-hyperelliptic quotient, `p > 7`). `rank-positive.md`
  is a rediscovery of a special case.
- **[Lit]** McCallum–Tzermias (math/0210483): `Ш[p^∞]` large for many quotients;
  Koblitz–Rohrlich: `J_{a,b,c}` is non-simple iff it is the Hurwitz–Klein class.
- **[Num]** `W(1,1) = (q₂/p)` for `p ≡ 3 (mod 4)`; it is `-1` for 163/337 primes below 5000. At
  those `p` every Fermat-quotient `L(ψ,1)` vanishes.
