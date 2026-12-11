# 09: Write-up of what is established (Dec 5, 2026, Idaho time)

A self-contained summary for readers outside this project.
- Nothing here has been refereed. Every result is tagged by how it was obtained.
  - **[PROVED]**: a written argument in this repo, unreviewed.
  - **[COMPUTED]**: rigorous computation with our code (PARI/GP via cypari2, mwrank), not independently re-run in Magma or Sage.
  - **[NEGATIVE]**: an approach shown not to work, with the reason.
- The perfect cuboid problem itself remains **open**.

## 1. Setting and dictionary
- A perfect cuboid has integer edges a, b, c, face diagonals and space diagonal d.
- Put K = Q(i) and s = (b + ci)/(d − a). Up to scaling:
  - edges: (|s|² − 1)/2, Re s, Im s;
  - space diagonal: (|s|² + 1)/2;
  - face diagonals: |s|, |s² − 1|/2, |s² + 1|/2.
- **Reformulation [PROVED].** A perfect cuboid is the same as s ∈ Q(i), off 9 "mirror" lines (degenerate boxes), with |s|, |s² + 1| and |s² − 1| all rational.
  - Equivalently, the square classes of s, s² + 1, s² − 1 in K*/K*² are all rational. This triple c = (c1, c2, c3) is the **twist class**.
- **Curves per class [PROVED].** For each c, the solutions are K-points of a curve D_c, a twist of the modular curve X(8) (genus 5): the (Z/2)³ Kummer cover of P¹_s branched at {0, ∞, ±1, ±i}.
  - Level-2 refinements Y_k (genus 17) are twists of X(16).
- **Elliptic curves [PROVED].** Let E_s: y² = x(x − 1)(x − λ), λ = −(s² − 1)²/(4s²). E_s has full 4-torsion over K.
  - A cuboid is equivalent to E_s[8] ≅ Ē_s[8] (conjugate curve), compatibly with the level-4 structures.
  - The surface of all such s, with s̄ replaced by an independent t, is the box variety B ≅ (X(8) × X(8))/Δ(Z/2)³ (Freitag–Salvati Manni; Horie–Yamauchi). It is a Kani–Schanz modular diagonal quotient surface of general type with 48 nodes.

## 2. Positive results

### 2.1 Non-isogeny (docs/04, docs/01 step 2)
**Theorem A [PROVED].** For a non-degenerate perfect cuboid, every isogeny E_s → Ē_s, over any field, has square degree.
- Key lemma: 3 always divides two edges, so s reduces mod 3 to a cusp, and E_s has multiplicative reduction at 3.
- The Tate-curve valuation formula v(q′) = v(q)·δ/ε, together with v(q′) = v(q), forces deg = δ².

**Theorem B [PROVED].** If E_s ~ Ē_s, then E_s is cyclically d-isogenous over K (d odd, d ≥ 3) to the curve of a **mirror (degenerate) point** of the same twist class (up to i-twists).
- Even degrees are excluded by Lemma E, a hand proof (docs/04 addendum; sign caveat closed in docs/12). The enumeration `scripts/level8_centralizer.py` remains as a check.
- So "a perfect cuboid gives a curve over Q(i) that is 8-congruent but not isogenous to its conjugate" holds except for an explicit Hecke condition linking the point to a mirror point.

**Theorem D [PROVED, docs/10] (non-isogeny, unconditional).** For a non-degenerate perfect cuboid, E_s is never isogenous to Ē_s. Theorem B plus split Cartan curves: ℓ ≥ 11 by Bilu–Parent–Rebolledo and Balakrishnan et al. (ℓ = 13); ℓ = 3 by a norm argument; ℓ = 7 by descent on X_0(49); ℓ = 5 via the twisted X_0(50) and its rank-0 quotient (the CM count is exact). Independently re-verified without PARI in docs/12; the ℓ = 7 step is re-proved by a local 2-divisibility argument.

### 2.2 Rational curves on the box variety (docs/03)
**Theorem C [PROVED].** In the unramified case (both projections étale), the only rational curves on B are the 32 known conics t ∈ {±s, ±1/s}.
- The proof uses the commensurator of the (2,3,8) triangle group. It identifies Δ(3,3,4) = O¹/{±1} for a maximal order O in the quaternion algebra (−3, √2) over Q(√2), by a covolume check.
- A local count of cusp-to-cusp incidences then shows that a Hecke correspondence of level n ≠ 1 has too few.
- Stoll–Testa Lemma 7.7 only excludes M = 6. The general (ramified) case is still open and is part of Stoll–Testa's Question 7.5.

**Theorem C′ [PROVED, docs/03 addendum].** In the unramified case there are no curves of genus 1 on B. A curve of genus g ≥ 2 either comes from an automorphism (and is then rational) or has Hecke degree a ≤ 5(g − 1).

### 2.3 Twist classes with small entries (docs/01, 06, 07) [COMPUTED]
- A "funnel" kills twist classes one by one, using:
  - local solvability;
  - the three j = 1728 quotients (congruent-number twists);
  - level-2 2-descent;
  - a mirror certificate;
  - the Mordell–Weil sieve;
  - rank-1 elliptic Chabauty over Q(i) on the level-2 covers.
- For the rank-1 Chabauty step, a non-divisibility certificate replaces saturation.
- **Result:** among all classes with entries ≤ 200, only 4 relabelling orbits remain open: (14,33,65), (3,35,37), (15,91,109), (33,85,157). Each carries known degenerate points.
- This is case-by-case and cannot settle the problem. It is retained only as a test bed.

### 2.4 Structural facts
- **Exactly level 8 (corrected, docs/15).** The earlier "level 16 is automatic" was an artifact: under full 4-torsion, a_P ≡ N(P)+1 (mod 16) for every curve. Near-cuboid pairs (Colman, 7 Euler bricks) have trace depth exactly 5: 8-congruent, not 16-congruent. Unrelated control pairs have depth 4. The curves are non-isogenous [COMPUTED].
- **Mirror points are Q-forms.** Mirror points of D_c are the rational points of the real forms of the twisted X(8), i.e. elliptic curves over Q realising the mod-8 module V_c.
- **Beauville's twist.** Beauville's double cover X → B lifts a point (s, t) over K(√(s(s⁴ − 1))). So the twist is d = c1c2c3, landing on C_d × C_d with C_d: d y² = s⁵ − s (genus 2).
- **Gluing.** A cuboid gives a Frey–Kani-type gluing of E_s with Ē_s, defined over Q: a simple abelian surface over Q that splits over Q(i).
- **Uniformity across matchings [COMPUTED, search].**
  - For all 24 octahedral matchings γ, the equations "Kummer classes of s and γ(s̄) agree" have no non-mirror solutions up to height 16.
  - There are no non-trivial pairs on B over Q(i) up to height 10.

## 3. Negative results: uniform strategies that cannot work [NEGATIVE]
Each entry gives the reason, so that nobody repeats it. Details are in docs/08.

| Strategy | Why it fails |
|---|---|
| Étale covers, Chevalley–Weil, Faltings | B is simply connected (arXiv:2310.12710), so it has no étale covers. |
| Any dominant map from B to a curve of genus ≥ 1, to Sym²C, or to an abelian variety | q(B) = 0, so such a map would have to pull back nonzero 1-forms, and B has none. |
| Beauville's double cover to C × C | Branched at the nodes. The twist is c1c2c3, which is unbounded. |
| Minkowski (Q has no unramified extensions) | The twist ramifies exactly at the support of c, which is arbitrary. |
| Brauer–Manin | Degenerate rational points exist. The Brauer–Manin set is open in B(A_Q) and cannot isolate them. |
| Uniform local obstruction | Locally solvable classes with points exist at every size. |
| Modular method (Frey curve, level lowering) | No large prime exponent; mod-8 congruences are abundant (Chen). |
| 2-adic lifting: 8-congruence ⇒ 2^∞ ⇒ isogeny | Colman's Q(√−209) cuboid is 16- but not 32-congruent, and not isogenous. |
| Positivity / real place; the Hamilton quaternion algebra (−1,−1) | Euler bricks are perfect cuboids over real quadratic fields. |
| Infinite descent | Surfaces of general type have no dominant self-maps of degree > 1 (Kobayashi–Ochiai). |
| Uniform congruent-number obstruction | Open classes have positive rank on all three j = 1728 quotients. |
| Patterns in the space diagonal of Euler bricks | All are explained by local arithmetic. |
| Uniform Chabauty in the fibrations | Fibre ranks are unbounded. |

**The lesson.** Cuboids exist over quadratic fields: Colman's example, and every Euler brick. So any proof must use a property **specific to Q**, and must explain how that property restricts the twist classes c. No currently known unconditional method gives finiteness of rational points on a simply connected surface of general type that has rational points.

## 4. Open questions that would be genuine progress
1. The ramified case of Theorem C (rational and elliptic curves on B; Stoll–Testa Q7.5).
2. ~~Make Theorem B finite.~~ Done: Theorem D (docs/10).
3. Find a Q-only property that constrains c. Its kill test: the argument must fail over Q(√−209) (Colman) and over real quadratic fields (Euler bricks).
4. Independent verification. Theorem D: done (docs/12, PARI-free plus Cremona tables; ℓ = 7 step re-proved). Theorems A–C: arithmetic inputs verified (docs/12); group-theoretic steps of C re-read only.

## References
- Freitag, Salvati Manni, arXiv:1303.6495; Horie, Yamauchi, arXiv:2512.22520 (box variety as a modular surface).
- The fundamental group of surfaces parametrizing cuboids, arXiv:2310.12710.
- Stoll, Testa, "The surface parametrizing cuboids".
- Colman, Fibonacci Quart. 32 (1994) (Gaussian perfect cuboid).
- Chen, arXiv:1405.6385; Fisher, arXiv:1105.1706 (congruences).
- Peschmann, arXiv:2604.28072; Cipollini, arXiv:2609.14526 (bounded-fibre results).
- Full literature log: `docs/02_literature.md`.
