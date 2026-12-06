# 10: The isogenous case is closed: E_s is never isogenous to its conjugate

Date: Dec 5, 2026, about 11:50 PM MST (Idaho time). Status: **PROVED here (unreviewed)**. It combines docs/04 (Theorems A and B), the even-degree exclusion (now proved by hand, docs/04 addendum Lemma E) and published theorems on split Cartan curves. Scripts: `scripts/isogenous_case/`.

**Why this was done (CLAUDE.md step 3, the uniform target).** The target: *for every non-degenerate perfect cuboid, E_s is not isogenous to Ē_s*. This is one statement covering all cases. It closes the gap left in docs/04 ("not yet finite, because d is unbounded") using fixed modular curves of bounded level, so it is not subject to the unbounded-twist obstruction that killed LS1–LS12.
- **Literature check (CLAUDE.md step 1).** Quadratic Q-curves of degree N are parametrised by X_0^+(N); Bilu–Parent–Rebolledo arXiv:1104.4641 treat X_0^+(p^r). No source applying this to cuboids was found.

## Theorem
Let s ∈ Q(i) come from a non-degenerate perfect cuboid. Then E_s is not isogenous to Ē_s over Q̄.

Consequently, **a perfect cuboid exists iff some E_s over Q(i) (full 4-torsion, s off the 9 mirrors) is compatibly 8-congruent to Ē_s.** The isogenous alternative never occurs. Every perfect cuboid therefore gives a genuinely non-isogenous 16-congruent conjugate pair.

## Proof
**Step 0: reduction to prime-level split Cartan points.** Suppose E_s ~ Ē_s.
- By docs/04 (Theorem B, with Theorem A and the even-degree exclusion), there are a cyclic K-isogeny E_s → E'' of odd degree d ≥ 3 and a curve E'' with j(E'') ∈ Q.
- Let E''_0/Q be a Q-form of E''. Let C ⊂ E''_0 be the (K-rational, cyclic, order d) kernel of the dual isogeny E'' → E_s, and let σ be complex conjugation acting through E''_0.
- C ∩ σC is G_Q-stable. Replace E''_0 by E''_1 = E''_0/(C ∩ σC), which is again over Q, and C by its image C′, of order d′. Now C′ ∩ σC′ = 0.
- If d′ = 1, then E_s ≅ E''_1 over Q̄, so j(E_s) ∈ Q. By docs/01 step 2 the box is then degenerate, a contradiction. So d′ ≥ 3 is odd.
- Take any prime ℓ | d′. C′[ℓ] ≠ σC′[ℓ], and both are G_K-stable. So E''_1[ℓ] = C′[ℓ] ⊕ σC′[ℓ], the image of G_Q mod ℓ lies in the normaliser of a split Cartan, and G_K lands in the Cartan itself.
- So E''_1 gives a Q-point on the **twist of X_sp(ℓ) by the swap involution and the character of Q(i)**. Equivalently, a point P ∈ X_0(ℓ²)(K) with P̄ = w_{ℓ²}(P). This point is non-cuspidal, and non-CM because E_s has no CM (docs/01 step 2).
- Also, E''_1 is odd-isogenous over K to E_s, which has full 2-torsion over K. So the image of G_Q mod 2 for E''_1 has order ≤ 2, and **E''_1 has a rational 2-torsion point**.

**Step 1: ℓ ≥ 11.** The point maps to a non-cusp, non-CM point of X_sp+(ℓ)(Q) = X_0^+(ℓ²)(Q).
- None exist for ℓ ≥ 11, ℓ ≠ 13: Bilu–Parent–Rebolledo, Ann. Inst. Fourier 63 (2013).
- None exist for ℓ = 13: Balakrishnan–Dogra–Müller–Tuitman–Vonk, Ann. of Math. 189 (2019), the split Cartan curve of level 13.

**Step 2: ℓ = 3.** X_0(9) has Hauptmodul t = (η(τ)/η(9τ))³, with w_9 : t ↦ 27/t. This is exact: η(−1/(9τ)) = √(9τ/i)·η(9τ) and η(−1/τ)… give t(w_9 τ) = 27/t(τ). Also checked numerically in `x09_norm.gp`.
- The condition P̄ = w_9(P) becomes t·t̄ = 27, i.e. N_{K/Q}(t) = 27.
- This is impossible in Q(i): 3 is inert, so every norm has even 3-adic valuation. PARI `bnfisnorm` confirms it.

**Step 3: ℓ = 7.** X_0(49) is the elliptic curve 49a1, with cusp ∞ = O and cusp 0 = T, the rational 2-torsion point.
- X_0^+(49) has genus 0, so w_49(P) = T − P. The condition becomes P + P̄ = T in E(K).
- **E(K):** rank E(Q) = 0 and rank E^(−1)(Q) = 1 (curve 784.?, `ellrank` [1,1]). E(K)_tors = Z/2 = ⟨T⟩. G = (0, −i) is anti-invariant.
- **⟨G, T⟩ has odd index in E(K).** None of G, T, G + T lies in 2E(K) (`ellisdivisible`), and #E(K)/2E(K) = 4.
- **Every trace is zero.** The trace P + P̄ vanishes on ⟨G, T⟩. For any P, some odd o has oP ∈ ⟨G, T⟩, so o·trace(P) = O, and since trace(P) ∈ E(Q) = {O, T} has order ≤ 2, trace(P) = O.
- So no P has trace T, and no point exists (`x049_trace.gp`).

**Step 4: ℓ = 5.** Use the rational 2-torsion point. The data (E''_1, C₂, the ordered Cartan pair) is a Q-point of Z, the twist of X_0(50) by w_25 and the character of Q(i). So Z(Q) = {P ∈ X_0(50)(K) : P̄ = w_25(P)}.
- **Model.** X_0(50): y² = x⁶ − 4x⁵ − 10x³ − 4x + 1. Checked: its Frobenius characteristic polynomials equal those of 50a × 50b for all p < 40, p ≠ 5 (`x050_model.gp`).
- **The involution w_25.** The involutions (x, y) ↦ (1/x, ±y/x³) are w_2 and w_25. w_25 is ι : (x, y) ↦ (1/x, −y/x³), because its quotient is isogenous to 50b, on which w_25 = +1.
- **The quotient.** E′ : Y² = (X − 2)(X³ − 4X² − 3X − 2), with X = x + 1/x and Y = y(1 − x)/x². E′ has conductor 50, rank 0 and exactly 5 rational points: the 2 points at infinity, (0, ±2) and (2, 0) (`x050_quotient_points.gp`).
- **Fibres.** A point of Z(Q) maps to E′(Q). Working through the fibres, Z(Q) has exactly 6 points:
  - (x, y) = (1, ±4i): the fixed points of w_25, which are CM;
  - (±i, ∓(1 ± i)) and their w_25-images, over (0, ±2).
- **Exact CM count.** At least 6 distinct CM points lie in Z(Q), so they exhaust it:
  - **j = 1728.** E: y² = x³ − x, CM by Z[i]. Take C₂ ∈ {E[1+i], ⟨(1,0)⟩} (⟨(1,0)⟩ ~ ⟨(−1,0)⟩ via [i]) and C₂₅ ∈ {E[(2+i)²], E[(2−i)²]}. Each (E, C₂ + C₂₅) is a K-point of X_0(50).
    - w_25 sends it to (E/C₂₅, …). Via the endomorphism (2+i)², whose kernel is C₂₅, this is ≅ (E, (2+i)²C₂, E[(2−i)²]).
    - (2+i)² = 3 + 4i ≡ 1 mod 2 acts trivially on E[2], so (2+i)²C₂ = C₂.
    - C₂ is Q-rational and conjugation sends E[(2+i)²] to E[(2−i)²]. Hence P̄ = w_25(P).
    - Aut(E) = μ₄ fixes both C₂₅ and only identifies ⟨(1,0)⟩ with ⟨(−1,0)⟩. That leaves **4 distinct points**.
  - **j = 287496.** E′ has CM by Z[2i]. Take C₂ = ker(E′ → E), the Q-rational 2-isogeny. The same argument applies, since 3 + 4i ∈ Z[2i] and 3 + 4i ≡ 1 mod 2Z[2i]. That gives **2 more points**.
  - Together that is 6 distinct points of Z(Q), all CM. Since #Z(Q) = 6, **every point of Z(Q) is CM.** This is exact.
  - Numerical confirmation (`x050_param.gp`, `x050_cm_check.gp`): with x = (f_a + f_b)/(f_b − f_a), solving x(τ) = i gives only quadratic τ (j = 1728, 287496).
- **Cross-check.** A direct search in Zywina's N_sp(5) family found exactly j = 1728 (t = −2) and j = 287496 (t = −4). The family is j = (t+5)³(t²−5)³(t²+5t+10)³/(t²+5t+5)⁵, and its Cartan field is Q(√(t² − 20)) (`sp5_cartan_field.gp`, `sp5_search.gp`).
- So the twisted X_sp(5) with level-2 structure has only CM points.

Every prime ℓ | d′ is excluded, a contradiction. □

## What it relies on
- docs/04 Theorems A and B, and Lemma E (even degree; hand proof in the docs/04 addendum, with `scripts/level8_centralizer.py` as a check).
- docs/01 step 2: j(E_s) ∈ Q forces a degenerate box, and E_s has no CM.
- Published theorems: Bilu–Parent–Rebolledo (ℓ ≥ 11, ℓ ≠ 13) and Balakrishnan et al. (ℓ = 13).
- PARI computations for ℓ = 3, 5, 7: ranks, torsion and 2-divisibility, all via exact algebraic methods. The CM identification at ℓ = 5 is now an exact count; the numerics are only a cross-check.

## Consequence for the main problem
- **Reformulation 2.1 is now unconditional.** A perfect cuboid is exactly a non-isogenous, compatibly 8-congruent conjugate pair (E_s, Ē_s) over Q(i) with full 4-torsion.
- **The useful extra property.** Because the pair is non-isogenous, the 2-adic representations of E_s and Ē_s are distinct. Any proof can now use that **E_s is not a Q-curve**. For example, Res_{K/Q} E_s is a simple abelian surface over Q with End = Z (needed for LS-type gluing arguments), and the mod-ℓ representations of E_s and Ē_s are independent for large ℓ.
- **The method may generalise.** It handled the isogenous case uniformly via split Cartan curves of bounded level. The same template ("a Q-structure forces a point on a fixed modular curve of bounded level") should be tried on the open problems in docs/09 §4.
