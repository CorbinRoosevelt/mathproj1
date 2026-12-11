# 19. Transfer to the Kani–Schanz quotients: genus ≤ 1 curves on B must be rigid downstairs

Dec 7, 2026 (Idaho time). Ledger row 14. Target: Kani's (*) / Stoll–Testa Q7.5, "every genus ≤ 1 curve
on B is one of the 92 known curves (equivalently, modular or cuspidal)". Together with Lang's
conjecture, this gives finitely many perfect cuboids (Kani 2014).

**Why a new route.** docs/11 used the degree-8 cover ψ : B → X(4)² = P¹ × P¹. That cover is branched
along *curves*, so the constraints were messy ramification counts, and docs/11 stalled at
a + b + 4 ≤ M ≤ 2(a + b). Here we use quotients that are branched only at **points**.

## Proposition 1 (quasi-étale S₄-covers; proved)
- Let G = Γ(4)/Γ(8) = {I + 4M} ⊂ SL₂(Z/8). For each r ∈ {1, 3, 5, 7} let Z_{8,r} be the Kani–Schanz
  surface Δ_ε\(X(8) × X(8)) with ε = diag(1, r).
- Then B = Δ_G\(X(8)²) → Z_{8,r} is a Galois cover with group PSL₂(Z/8)/G ≅ PSL₂(Z/4) ≅ S₄, of degree 24,
  **branched only at finitely many points**.

*Proof.*
- **B covers Z_{8,r}.** ε ≡ I (mod 2), so ε(I + 4M)ε⁻¹ ≡ I + 4M (mod 8). Hence Δ_G ⊂ Δ_ε, and G is
  normal.
- **Fixed points are isolated.** Suppose (g, εgε⁻¹)·(k, k), with k ∈ G, fixes a point of X(8)².
  - If k⁻¹g ≢ ±1, its first component has finitely many fixed points on X(8), so the fixed set is
    finite.
  - If k⁻¹g ≡ ±1, then the second component k⁻¹εgε⁻¹ = ε(k⁻¹g)ε⁻¹ ≡ ±1 too (G is centralised by ε),
    so the element acts trivially on B. ∎

**Control (independent invariants).** All invariants should scale with the degree of the cover:
- e(X(8)²) = 64, so e_orb(B) = 8 and e_orb(Z_{8,r}) = 1/3 = 8/24 ✓.
- K²(X(8)²) = 128, so K_B² = 16, matching Kani/Stoll–Testa's c₁²(B̃) = 16 ✓ (the nodes are canonical).
  Likewise K_Z² = 2/3 = 16/24 ✓.

**Geometry of the quotients** (Kani–Schanz 1998, Thm 4, as quoted in Frengley arXiv:2408.09830, Thm 1.2):
- Z̃_{8,1} is **rational**.
- Z̃_{8,3} and Z̃_{8,5} are **elliptic K3**.
- Z̃_{8,7} is **elliptic with κ = 1**.

B is a common quasi-étale cover of all four.

## Proposition 2 (lifting criterion; proved, orbifold Riemann–Hurwitz)
- Let C ⊂ Z = Z_{8,r} be an irreducible curve of geometric genus g_C.
- At each cone point p that C passes through, let m_i be the order of the local monodromy of the cover
  on that branch of C. It divides the order of the stabiliser, and the stabiliser orders in S₄ are
  1, 2, 3 or 4.
- Every component D of the preimage of C has
  2g_D − 2 = (deg D → C) · (2g_C − 2 + Σ_i (1 − 1/m_i)).
- Hence **g_D ≤ 1 iff** one of:
  - (a) g_C = 1 and every m_i = 1;
  - (b) g_C = 0 with spherical signature: (m), (m, m), (2, 2, n), (2, 3, 3) or (2, 3, 4);
  - (c) g_C = 0 with Euclidean signature: (2, 2, 2, 2), (3, 3, 3) or (2, 4, 4).
  - (d) g_C = 0 with empty signature (C avoids the branch points); then every connected component is an unramified cover of P¹ and has degree one, hence genus zero.
  (There is no element of order 5 or 6 in S₄. Here m_i is the inertia/ramification order on the chosen connected component after base change; it may be smaller than the ambient point-stabilizer order).

## Proposition 3: **FALSE as stated (refuted by the control, Dec 7; see the end of this file)**

~~Proposition 3 (rigidity; the new constraint)~~
*If C ⊂ Z satisfies (a), (b) or (c) and moves in a positive-dimensional family {C_t}, then B is covered
by curves of genus ≤ 1.* The reason: for generic t, C_t meets the same exceptional components with the
same multiplicities, so it keeps the same m_i.
- That is impossible, because B is of general type.
- **So the image of every genus ≤ 1 curve on B is rigid in each of the four quotients.**

Consequences:
- **On the rational surface Z̃_{8,1}.**
  - A rational curve in class C̃ moves in a family of dimension ≥ −K·C̃ − 1.
  - So the image of every genus ≤ 1 curve satisfies **−K_{Z̃}·C̃ ≤ 1**. For a smooth rational image
    this gives C̃² = −2 − K·C̃ ≤ −1, i.e. a **negative curve**.
  - A genus-1 image of type (a) moves in a family of dimension ≥ −K·C̃ ≥ 1 when −K·C̃ > 0, so
    such images are also confined to K·C̃ ≥ 0.
- **On the K3 surfaces Z̃_{8,3} and Z̃_{8,5}.**
  - Curves of geometric genus 1 move in 1-dimensional families. *This is standard for immersed curves:
    N_f ≅ ω_C gives h⁰ = g. The case with cusps needs a check.*
  - So **type (a) cannot occur**: every genus-1 curve on B maps to a *rational* curve on Z_{8,3} with
    Euclidean signature (c).
  - Rational curves on a K3 are rigid anyway, so (b) and (c) give no extra constraint there.
- **On Z̃_{8,7} (κ = 1).** Smooth fibers of the elliptic fibration move. So a genus-1 image of type (a)
  cannot be a smooth fiber, and must be a rigid horizontal genus-1 curve or a singular-fiber component.

## The resulting finite program (uniform, no case-by-case)
Kani's (*) reduces to:
1. Get an explicit model of Z̃_{8,1} with its Picard lattice, K, the exceptional configuration over the
   cone points, and the local monodromy of each exceptional component. Sources: Chen (arXiv:1405.6385)
   gives equations for the Z_{8,r} families; Kani's tables give invariants.
2. Transfer the degree bound: Stoll–Testa's deg ≤ 176 for rational curves on B becomes a bound on
   −K·C̃ and H·C̃ downstairs.
3. **Enumerate the classes C̃ in Pic(Z̃_{8,1})** that satisfy −K·C̃ ≤ 1, the degree bound, and a
   spherical or Euclidean signature. That is a finite lattice computation.
4. Lift each class and compare with the 92 known curves.
5. Rational images of genus-1 curves are covered by the same enumeration, through Euclidean signatures.
   Rigid genus-1 images of type (a) need the condition K·C̃ ≥ 0 on Z̃_{8,1}, cross-checked on Z̃_{8,7}.

**Built-in control (before step 3).** Each of the 92 known curves must map to a rigid curve of type (b)
or (c) on Z̃_{8,1}. If one maps to a moving curve, Proposition 3 or the model is wrong.

## Filter verdicts and honesty check
- **F1:** a geometric statement. It serves the Lang-conditional route (docs/18). It does not touch SC
  and does not claim to.
- **F3:** a uniform, finite lattice enumeration. **F5:** it uses B's own group action, not maps out of
  B. **F6:** it reaches every curve, not just a special locus.
- **F4 exception:** it imports theorems about the quotient surfaces (deformation theory on rational
  and K3 surfaces), not about rational points.
- **Equivalence check:** Proposition 3 is a *new constraint*, rigidity, that the ψ-route never had. It
  is not merely a restatement.

## Control result (Dec 7): Proposition 3 is refuted; Propositions 1–2 stand
`scripts/verify/verify_quotient_transfer.py` computes genera by pure group theory on X(8) → X(1).
- **Hecke-graph curves on B:** D_α = X(8)/C_G(α), for α ∈ PSL₂(Z/8).
- **Their images on Z_{8,r}:** X(8)/H_β, with H_β = {g : βgβ⁻¹ = ±g} and β = α⁻¹·diag(1, r).

**Independent check.** The code reproduces Kani's criterion, g(D_α) ≤ 1 ⇔ ord α | 8, for all 192 α ✓.

| ord α | g(D) on B | g(image) on Z_{8,1}, Z_{8,3}, Z_{8,5}, Z_{8,7} | # α |
|---|---|---|---|
| 1 | 0 | 0, 0, 0, 0 | 1 |
| 2 | 0 | 0, 0, 0, 0 | 7 |
| 2 | 1 | 0, 0, 1, 0 | 4 |
| 2 | 1 | 0, 1, 0, 1 | 16 |
| 2 | 1 | 0, 1, 1, 1 | 4 |
| 4 | 0 | 0, 0, 0, 0 | 24 |
| 4 | 1 | 1, 0, 0, 0 | 4 |
| 4 | 1 | 1, 1, 0, 1 | 4 |
| 4 | 1 | 1, 1, 1, 1 | 16 |
| 8 | 1 | 0, 0, 0, 1 | 16 |
| 8 | 1 | 0, 1, 0, 0 | 16 |
| 8 | 1 | 0, 1, 0, 1 | 16 |

**Prediction violated.** 96 elliptic D_α have a *genus-1* image on the K3 quotients Z_{8,3} or Z_{8,5}.
Proposition 3 says this is impossible.

**Diagnosis.** Proposition 3 assumed that a deforming image C_t keeps the local monodromies m_i of C.
That is false.
- m_i = 1 at a cone point occurs when the branch of C is the image of a germ upstairs that is *not*
  preserved by the stabiliser. Downstairs, this is a special contact condition with the exceptional
  curve: at an A₁ point, two lifted germs give contact 2 with E.
- A generic deformation splits the contact into transverse crossings, each with m = 2.
- So "same signature" is a **closed** condition. With the correct orbifold deformation count, rigidity
  "among curves with the same contact data" is equivalent to D being rigid on B. That holds
  automatically, since B is of general type. **The rigidity constraint is vacuous.**

**What survives.**
- Proposition 1: B → Z_{8,r} is a quasi-étale S₄-cover for every r.
- Proposition 2: the lifting criterion.
- The genus table above, which is new data.
  - On Z_{8,1} (rational), the images of the elliptic D_α are rational for ord α = 2 and 8, and of
    genus 1 for ord α = 4.
  - In the K3 quotients, the genus-1 images must be fibers of elliptic pencils that pass through the
    cone points with special contact.
- The program reduces to an enumeration on the explicit rational surface Z̃_{8,1}, with contact data
  and Stoll–Testa's degree bound. That is finite, as it already was on B. The gain is practical (an
  explicit rational surface), not a new constraint.
- Status: **a reformulation with a computational advantage, not a reduction.**
