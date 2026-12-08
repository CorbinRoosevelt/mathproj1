# 20. Status of the project (Dec 7, 2026): what is proved, reduced and excluded

## Setup
- A perfect cuboid is equivalent to s ∈ Q(i), off the 9 mirrors, with the Kummer classes of
  (s, s² + 1, s² − 1) equal to those of s̄.
- Equivalently, E_s[8] ≅ Ē_s[8] compatibly, where E_s is the Legendre curve with full 4-torsion.
- The parameter surface is B ≅ (X(8) × X(8))/Δ(Z/2)³: of general type, with q = 0 and π₁ = 1.

## Proved (with independent verification scripts)
- **Theorem D (docs/10, docs/12):** E_s is never isogenous to Ē_s. The isogenous locus is closed. The
  verification is exact, including the curve identifications E′ ≅ 50b1 and 784h1.
- **Theorems A, B, C, C′ and Lemma E (docs/04, docs/03):** they exclude, respectively:
  - odd-degree and even-degree isogenies;
  - the étale correspondences;
  - all unramified rational curves on B other than the 32 conics.
- **Y ⇒ R (docs/11):** Conjecture Y (only the 24 octahedral graphs) implies Conjecture R (only the 32
  conics).
- **Level 8 exactly (docs/15):**
  - With full 4-torsion, a_P = N(P) + 1 − 16·det N. So "16-congruence" evidence is vacuous.
  - Near-cuboid pairs have trace depth exactly 5: 8-congruent and not 16-congruent. Unrelated pairs
    have depth 4.
- **Quasi-étale transfer (docs/19, Props 1–2):** B is a degree-24 S₄-cover, branched only at points, of
  all four Kani–Schanz surfaces Z_{8,r} (rational, K3, K3, κ = 1). This comes with a lifting criterion
  and a genus table for the Hecke-graph curves (script-verified; reproduces Kani's criterion).
- **Twist dictionary (ledger row 18):** supp(c₁) ⊂ primes of 2·gcd(A, D)·gcd(B, C). The twist primes
  are the primes at which the cuboid's right sub-triangles are non-primitive.

## Reductions (honestly labelled)
- **Unconditional.** Finiteness ⇔ SC (a uniform upper bound on the twist primes). This is a
  *reformulation*: every unconditional method (Faltings, Chabauty, Lawrence–Venkatesh, Corvaja–Zannier,
  the determinant method) needs SC, and none can supply it.
- **Conditional.** Lang's conjecture plus Stoll–Testa Q7.5 (equivalently Kani's (*): every genus ≤ 1
  curve on B is modular or cuspidal) gives finitely many perfect cuboids (Kani 2014). Q7.5 is a finite
  problem (rational curves have degree ≤ 176), now reducible to an enumeration on the rational surface
  Z̃_{8,1}. This is a real reduction, but it **cannot decide existence**.

## Excluded approaches (docs/14, docs/16; one line each)
- **F1 / B2′:** perfect cuboids exist over fields of every degree ≥ 2 (Euler bricks, Colman, Bremner).
  So no field-uniform, Galois or local property can work.
- **F2:** patterns in near-miss data are satisfied trivially by d = 1.
- **F3 / B1:** finiteness that holds per twist, per S or per group fails, because each cuboid
  generates its own data.
- **F4:** re-encodings (Galois images, Kani gluing, Bianchi forms, GSp₄) land back on B.
- **F5 / B8:** q = 0 and π₁ = 1 rule out Mazur-type methods, Chabauty, descent, period maps and
  symmetries.
- **F6 / B4:** special-locus methods cannot reach the generic point.
- **F7:** counting bounds never reach 0.
- **F8:** size and abc bounds are blind to the Galois condition (abc gives only |c| ≫ H^{2−ε}).
- **F9:** the genericity fallacy (it is what killed docs/19 Prop 3).

## Open problems that would move the project
1. **Upper-bound the twist primes** (bound the non-primitivity primes of the sub-triangles). This needs
   a new global technique; none is known for simply connected surfaces of general type.
2. **Q7.5 via Z̃_{8,1}:** finite, conditional; a side result.
3. **Colman's question** (Fibonacci Quart. 1994): is there a perfect cuboid over Q(i) with all seven
   lengths nonzero? None exists with coordinates ≤ 200, but about 0.11 were expected, so this is
   uninformative.

## Verdict
- The conditional finiteness route uses Lang's conjecture together with Q7.5; neither is established here, and that route does not decide existence.
- Separately, unconditional finiteness is equivalent to SC, a reformulation of the open problem rather than a reduction.
- A resolution appears to require new input on rational points of this simply connected surface of general type; bounding twist-prime support is the main obstruction identified by the methods surveyed here, not a proved necessary condition for every conceivable approach.
