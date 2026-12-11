# 11. Open-ended search for rational curves on B (genus-0 Stoll–Testa)

Started Dec 6, 2026 (Idaho time). This is a discovery tool, not a proof.

## Uniform statement aimed at

**Conjecture R.** Every rational curve on the box variety B is one of the 32 known conics
t ∈ {±s, ±1/s} (in the chart of `docs/00` §8).

Every known conic parametrises *isomorphic* pairs: λ(−s) = λ(1/s) = λ(s). The cuboid problem
needs an *irrational* point off the known curves, so Conjecture R is not the cuboid problem.
It is a useful tool because it is the genus-0 half of the Stoll–Testa question: are the
140 known curves all the curves of genus ≤ 1? Bombieri–Lang reduces the cuboid problem to
that question.

## Literature check 10 (Dec 6, 2026, ~4:50 AM MST): function-field Frey–Mazur at level 8

The question was whether a published function-field Frey–Mazur theorem settles
Conjecture R. Conjecture R is equivalent to: two non-isotrivial Legendre curves over C(x),
with full 4-torsion and E1[8] ≅ E2[8], are isomorphic.

- **Bakker–Tsimerman** (arXiv:1403.7168, Ann. of Math.). They classify curves up to
  isogeny by E[p], for primes p > M(gonality). The bound is non-explicit, and the
  theorem covers only prime levels.
- **Cojocaru–Saia, appendix with Bakker** (arXiv:2510.20910). They extend this to
  prime-power levels p^k ≤ N(g). The constant is non-explicit.
- **Sajadi** (arXiv:2610.21529, Oct 2026). They prove the result for composite N with
  (N, char) = 1 and N > C(genus), but only for **semistable** curves, and C is
  non-explicit.
  - Legendre curves E_s over C(x) have additive (I_n*) fibres over λ = ∞, so they are
    not semistable.

**Verdict.** None of these settles level 8. Each gives "N large ⇒ isogenous" with an
inexplicit N. Level 8 is far below any bound such methods produce. Moreover, at small
level the conclusion is false for general diagonal-quotient surfaces: Kani–Schanz list
rational Z_{N,ε} for small N. So Conjecture R must use the extra level-4/cuboid
structure of B. No paper found treats rational curves on B beyond Stoll–Testa's
degree ≤ 4 classification.

## Method (`scripts/rational_curves/ffsearch.py`)

Over F̄_p(x), being a square depends only on the parities of multiplicities. So x ↦ (s, t)
lands on B iff the odd parts (as binary forms, with the point at ∞) of N·D, N² + D² and
N² − D² agree for s = N/D and t = N′/D′. The script:

1. enumerates every s ∈ F_p(x) of degree ≤ dmax up to the common scalar of (N, D);
2. hashes each by this triple of odd parts;
3. reports pairs in a bucket that are not related by t ∈ {±s, ±1/s}.

A pair of degrees (a, b) gives a curve of degree a + b. So dmax = 4 reaches curve degree
8, beyond the degree ≤ 4 range that Stoll–Testa classify.

**Scope.** The search detects only curves (and parametrisations) defined over F_p. A
curve defined over a number field F reduces to one over F_p for primes splitting
completely in F. Any rational curve on B is defined over a number field, because B and
its Hilbert scheme components are over Q. So for every such curve the search finds it
for a positive density of p, once dmax ≥ its degrees. The required p need not be small.

## Results

| p | dmax | functions s | buckets | nontrivial pairs |
|---|------|-------------|---------|------------------|
| 5 | 2 | — | — | 0 |
| 5 | 3 | — | — | 0 |
| 13 | 2 | 371 280 | 92 820 | 0 |
| 17 | 2 | 1 419 840 | 354 960 | 0 |
| 5 | 4 | 1 953 120 | 488 160 | **1920**, a char-5 artifact (see below) |

**Double-cover variant** (`ffsearch_dc.py`). It looks for curves x ↦ (s(x²), t(x²)) with s, t of
degree ≤ dmax in y = x², by dropping the parity at y = 0 and y = ∞ from the key:

| p | dmax | nontrivial pairs |
|---|------|------------------|
| 5 | 2 | **192**, all char-5 artifacts |
| 13 | 2 | 0 |
| 17 | 2 | 0 |

### The p = 5 hits are artifacts of characteristic 5

Mod 5 the six special values {0, ∞, ±1, ±i} = {0, ∞, 1, 4, 2, 3} are **all of P¹(F_5)**.
So the whole group PGL₂(F_5) ≅ S₅ preserves the branch configuration, whereas in
characteristic 0 only the octahedral S₄ does.

- Every one of the 192 double-cover hits, and all 1920 hits of the degree-4 search,
  is the graph t = g(s) of some g ∈ PGL₂(F_5). The checker is
  `scripts/rational_curves/mob5.py`.
- Example: s = y/(y² + y + 1), t = 1/(2(1 + s)) mod 5. Here g = 1/(2s + 2) sends the axis
  pair {0, ∞} to {3, 0}, which is not an axis pair, so g is not octahedral mod 5.
- **Why these cannot lift to characteristic 0.** A characteristic-0 curve reducing to the
  graph of g would be a (1,1)-curve, i.e. the graph of a Möbius map h. Such an h must
  preserve S, hence be octahedral. Its reduction would then preserve the axis pairing,
  but g does not.
- The octahedral elements are defined over Q(i) ⊂ F_13 and F_17, so they are visible at
  p = 13 and 17. There, no nontrivial pair appears even in the double-cover variant.

Lesson: p = 5 must be excluded from such searches, since there S = P¹(F_p). Only primes
p ≡ 1 mod 4 with p ≥ 13 are meaningful.

In every run at p ≥ 13 each bucket is exactly an orbit of the 4-element group {s, −s, 1/s, −1/s}:
number of functions = 4 × number of buckets.

## Reading

*(Caveat added in check 11: these runs have a + b ≤ 4, which Stoll–Testa already classified. They are sanity checks, not new evidence.)*

The data are consistent with Conjecture R in a strong form: over F_13 and F_17,
the Kummer triple (odd parts of N·D, N² + D², N² − D²) **determines s up to the 4
trivial symmetries**, for all s of degree ≤ dmax. That is a uniform injectivity
statement, and it is the shape a proof would take:

> **Injectivity conjecture.** For s, t ∈ C(x) non-constant, if s·t, (s² + 1)(t² + 1) and
> (s² − 1)(t² − 1) are all squares in C(x), then t ∈ {±s, ±1/s}.

This is exactly Conjecture R. The finite-field evidence says there are no "accidental"
collisions even at the level of F_p-forms, where additional collisions could
a priori occur (characteristic p allows more square coincidences).

Caveat: the search proves nothing. It is evidence over small p and small degree only.

## Structural reformulation (monodromy form of Conjecture R)

- The six special values S = {0, ∞, ±1, ±i} are the vertices of an octahedron. The
  group V4 = {s, −s, 1/s, −1/s} is the kernel of the octahedral group acting on the 3 axes.
- The quotient by V4 is s ↦ λ = −(s² − 1)²/(4s²), branched with index 2 over the three
  points λ ∈ {0, 1, ∞}. So P¹_s − S → X(2) − {cusps} is an unramified V4-cover. Composing,
  X(8) − cusps → X(2) − cusps is Galois with group Γ(2)/±Γ(8) of order 32.
- The 24 cusps of X(8) are exactly the ramification points of X(8) → X(8)/G = P¹_s.
  Each lies over a point of S with index 2, and there are 6 · 4 = 24 of them.
- A rational curve x ↦ (s, t) on B therefore gives two holomorphic maps
  λ_s, λ_t : P¹_x − Σ → X(2) − cusps that lift through P¹_s. Their induced homomorphisms
  π₁ → F₂ ≅ Γ(2)/±1 agree modulo the index-32 normal subgroup ±Γ(8)/±1.
- **Conjecture R in this form:** they then agree exactly (λ_s = λ_t), i.e. E_s ≅ E_t.
  This is a rigidity statement, "congruence mod 8 of monodromy implies equality", for
  genus-0 sources with this extra lift structure.
- Riemann–Hurwitz applied to the pulled-back cover only reproduces the known inequality
  r ≥ 2·max(a, b) + 4. That inequality holds for each s separately, so a counting
  argument alone cannot prove Conjecture R. A proof needs the rigidity, i.e. hyperbolic
  geometry of X(8) beyond counting.

## Character decomposition, and a sharper conjecture on the Bolza curve

G = (Z/2)³ acts on X(8) with quotient P¹_s. Its 7 nontrivial characters χ correspond to
nonempty sets of axes, χ ↔ J ⊂ {1, 2, 3}. The double cover X(8)/ker χ → P¹_s is branched
over the axis pairs in J:

- |J| = 1: genus 0 (3 characters).
- |J| = 2: genus 1. These are y² = (s² − 1)(s² + 1), y² = s(s² − 1) and y² = s(s² + 1),
  all with j = 1728 (3 characters).
- |J| = 3: genus 2, the Bolza curve **C: y² = s(s⁴ − 1)**, with Aut(C) ≅ GL₂(F₃) of
  order 48 (1 character).

The genera sum to 0 + 3 + 2 = 5 = g(X(8)).

B is the fibre product over P¹ × P¹ of three double covers: two Kummer K3s Km(E × E)
with E = E_1728, and

    Y : w² = s(s⁴ − 1) · t(t⁴ − 1),   Y ≅ (C × C)/⟨(ι, ι)⟩   (ι hyperelliptic).

Y has general type, with K_Y the pullback of O(1,1). Every rational curve on B maps to a
rational curve on Y. The 24 octahedral Möbius graphs t = g(s) lie on Y.

**Conjecture Y (implies Conjecture R).** The only rational curves on Y that dominate
both factors of P¹ × P¹ are the 24 octahedral graphs t = g(s).

Equivalently: if a hyperelliptic curve D admits two maps to the Bolza curve C, each
commuting with the hyperelliptic involutions, then they differ by an automorphism of C.
This is a statement about **one fixed genus-2 curve**, with no level structure and no
twist class.

**Y ⇒ R [PROVED, `scripts/rational_curves/octahedral_preimages.gp`].**
A rational curve on B maps onto a rational curve on Y. If Conjecture Y holds, its image
in P¹ × P¹ is the graph of some octahedral g, so the curve is a component of the
preimage in B of that graph.

The components are the covers of P¹_s cut out by the classes κ(g(s))/κ(s). Exact
factorisation over Q(i) gives:

| g in the octahedral group | how many | rank of κ(g(s))/κ(s) | components in B | genus of each |
|---------------------------|----------|----------------------|-----------------|---------------|
| V4 = {±s, ±1/s} | 4 | 0 | 8 | 0 (the 32 conics) |
| order-4 and similar elements | 12 | 1 | 4 | 1 (48 elliptic curves) |
| the rest | 8 | 2 | 2 | 3 |

A non-constant map from P¹ cannot land on a component of positive genus. So only the
V4 graphs contribute, which proves Conjecture R. As a by-product, the 48 elliptic
components are presumably among Stoll–Testa's 60 elliptic curves.

**Evidence** (`ffsearch_Y.py`, key = odd part of N·D·(N⁴ − D⁴)):

| p | dmax | functions | buckets | nontrivial |
|---|------|-----------|---------|------------|
| 13 | 1 | 2 184 | 91 | 0 |
| 13 | 2 | 371 280 | 15 470 | 0 |

Every bucket is exactly an octahedral orbit (functions = 24 × buckets).

**Why this is a better target.** The Kummer factors have infinitely many rational curves
(K3 surfaces), so they cannot carry the proof. The whole obstruction sits in the
genus-2 factor Y.

- q(Y) = 0, because ι acts by −1 on H⁰(Ω¹_C). So Y has no Albanese, and the
  symmetric-square argument "the Jacobian is a torus, so there are no rational curves"
  does not apply.
- The difference and sum maps (P, Q) ↦ [P − Q], [P + Q − K] both send Y to the Kummer
  surface Km(J(C)), with J(C) ~ E′² and E′ the CM curve with j = 8000.
- A nontrivial rational curve on Y would therefore give **a pair of rational curves on
  Km(J(C)) that are linked by C**. That is the next thing to analyse.

*(Superseded by literature check 11 below: Y is Stoll–Testa's Z.)* Literature (Dec 6, 2026): searching for rational curves on (C × C)/(ι, ι) found only
results on symmetric squares and mixed quotients (arXiv:1708.01750, arXiv:2011.14649).
Nothing on this diagonal quotient.

## Literature check 11 (Dec 6, 2026, ~12:55 PM MST): what is already known about Y; status of Conjecture Y

Sources read: Stoll–Testa arXiv:1009.0388v3, "Curves on the surface of cuboids", from the
full PDF text, §§4, 5, 7; and Pakovich arXiv:2503.14413.

**Already in Stoll–Testa (not new here):**
- My Y is their **Z = S̄/G₀⁺**: the double cover of the quadric branched over a (6,6)
  divisor, doubly covered by C × C with C: y² = 2(x⁵ − x). They note it is of general type
  and go no further with it.
- **Degree.** On S̄ the hyperplane class is K_S = π*O(1,1). So a rational curve with
  parametrisation degrees (a, b) has degree K·C = a + b. Their classification covers all
  integral curves of degree ≤ 6, i.e. a + b ≤ 6.
  - Consequence: the p = 13, 17 runs above (a + b ≤ 4) and the Y run are **sanity checks
    inside the known range**, not new evidence. Only a + b ≥ 8 is new; odd degrees do
    not occur.
- **Lemma 7.7.** A rational curve that is not a conic meets the exceptional divisor with
  C·E ≥ 8; this recovers [GFU20]. Their proof uses the smooth double cover
  (X × X)/G₀⁺ → C × C: genus-2 curves there are graphs of automorphisms of C.
- **Automorphism-graph curves.** In their list, images of graphs of automorphisms of X
  give the 32 conics, 3 × 16 genus-1 curves, and 16 curves isomorphic to the Fermat quartic
  (genus 3).
  - My octahedral-preimage table (4 V4 graphs → 32 conics; 12 graphs → 48 genus-1 curves;
    8 graphs → 16 genus-3 curves) **reproduces exactly these numbers**. That independently
    validates `octahedral_preimages.gp`.
- **Question 7.5** (are all curves of genus ≤ 1 in their known set G?) is the open question.

**New here** (not stated in Stoll–Testa or elsewhere that I found):
- The reduction **Conjecture Y ⇒ (rational-curve half of Question 7.5)**, proved above.
  It sends the genus-0 problem from the level-8 surface B (K² = 16, c₂ = 80) to the
  genus-2 quotient Y. Invariants of Y: χ(O) = 5, p_g = 4, q = 0, K² = 4, c₂ = 56, with 36 A₁
  points.
- **Restatement.** For rational s, t, the odd-multiplicity parts of s⁻¹(S) and t⁻¹(S)
  agree as divisors (S = the 6 octahedral points), if and only if t = g∘s with g
  octahedral.

**Pakovich (arXiv:2503.14413).** For A⁻¹(K) = B⁻¹(K), the theorems need K **infinite**
(heights, Northcott). The paper says that for a finite set K the rational-function case
"remains largely unresolved". The only general result is Bellaïche's, which needs
infinitely many finite K. So no published tool covers one six-point set, even with
the stronger full-preimage condition.

### Finiteness assessment (checklist item 2)

Every available route to Conjecture Y is either non-uniform or blocked:
- **Bogomolov / Miyaoka effective bounds** need K² > c₂ on some cover where the curves have
  bounded genus. Y has 4 < 56 and B has 16 < 80.
  - C × C satisfies the inequality (K² = 8 > c₂ = 4), but rational curves on Y lift to
    curves on C × C of **unbounded** genus g_D (the r odd points give g_D = r/2 − 1).
    So it gives nothing uniform.
- **Lattice / degree-form arguments.** f₁ ± f₂ : D → J(C), and the elliptic characters
  give x(P ± Q) rational in x. These only reproduce deg(f₁ − f₂) + deg(f₁ + f₂) = 2(a + b)
  and the parity conditions already used, so they add no constraint.
- **Case-by-case in g_D** (g_D = 3 is étale double covers, g_D = 4, …) is the trap.
  Moreover a + b ≤ 6 is already done by Stoll–Testa.
- **Searches at a + b ≥ 8** with p ≥ 13 need about 13¹⁰ functions per side. That is
  only bound-raising.

**Decision.** Conjecture Y is the cleanest current form of the genus-0 problem, and the
reduction Y ⇒ R is the finite, new result of this run. I see no finite route to proving
Y, so I am stopping this line rather than computing more cases. Y is recorded as an
open problem.

**Same failure pattern as before.** Every tool here (Riemann–Hurwitz, degree forms,
parity counts) sees only *discrete ramification data*. Exactly as with the twist
barrier, that data is consistent with the expected-dimension count (all solutions are
unlikely intersections) but cannot exclude them. A proof needs a genuinely hyperbolic
input: an orbifold Miyaoka–Yau inequality strong enough for c₂ ≫ K², or a
Bakker–Tsimerman-type argument made effective at small level.
