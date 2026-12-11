# Perfect cuboid: findings so far (handoff summary)

Context for a Claude Code project. This summarizes work done in a long research chat
(Dec 2026). **Nothing here has been independently verified** (no PARI/Magma/Sage
cross-check, no expert review). Every item carries a status tag:

- **[PROVED]**: argument written out in the chat; believed correct, unreviewed.
- **[COMPUTED]**: established by our own Python code (code lived in an ephemeral
  sandbox and is *not* included; it must be re-implemented to be trusted).
- **[LIT]**: taken from published literature (references at the end).
- **[REFUTED]**: something we claimed earlier and later disproved. Do not reuse.
- **[OPEN]**: not established.

Goal of the overall project: decide whether a perfect cuboid exists (integer edges,
face diagonals and space diagonal). Status: **[OPEN]**. No result below settles it.

---

## 1. Core dictionary (the parametrization everything uses)

- **[PROVED]** Write s = (b + c·i)/(d − a) ∈ ℚ(i), with a, b, c the edges and d the space
  diagonal. Then, up to scaling:
  - edges: (|s|² − 1)/2, Re s, Im s
  - space diagonal: (|s|² + 1)/2
  - face diagonals: |s|, |s² − 1|/2, |s² + 1|/2

  Checked numerically on the body cuboid (104, 153, 672; diagonal 697).
- **[PROVED]** A perfect cuboid exists iff some s ∈ ℚ(i) (not on a degenerate locus)
  has the square classes of s, s² + 1 and s² − 1 in ℚ(i)*/ℚ(i)*² all **rational**.
  Call those rational classes c = (c1, c2, c3): the **twist class**.
- **[PROVED]** Degenerate (flat or isosceles) boxes correspond to s on the 9 octahedral
  "mirrors": Im s = 0, Re s = 0, |s| = 1, Re s = ±Im s, and |s ∓ 1|² = 2, |s ∓ i|² = 2.
  These give real rational points of the cuboid surface, e.g. (3, 4, 0; 5, 4, 3, 5).
- **[PROVED]** Over ℂ, replacing s̄ by an independent t gives the **box variety** as the
  (ℤ/2)³ cover of P¹_s × P¹_t obtained by adjoining √(st), √((s²+1)(t²+1)) and
  √((s²−1)(t²−1)). It is branched along the 12 lines s, t ∈ {0, ∞, ±1, ±i}.

## 2. Curves attached to a twist class

- **[PROVED]** For each c, the condition defines a twist D_c of the modular curve X(8)
  (genus 5) over ℚ(i). Model of X(8): v² = u⁴ + 1, w² = u⁴ − 1 with s = u².
- **[PROVED]** A level-2 refinement (classes u1 = class(s − 1), ui = class(s − i))
  gives a genus-17 curve Y: the (ℤ/2)⁵ cover of X(4) branched at the 6 cusps.
  Its Jacobian splits up to isogeny into 15 elliptic curves plus one genus-2 piece:
  - 3 elliptic pieces with j = 1728 (congruent-number curves, the "Fermat pieces"),
    with twists 2c1c2, c1c3, c2c3;
  - 12 elliptic pieces with j = 128, all quadratic twists of
    E_t : y² = x(x² + 2t·x + 2t²).
- **[PROVED]** The two ℚ-forms of each mirror-symmetric j = 128 piece are E_t and E_{−t}.
  Their ranks are the two "eigen-ranks" of the piece.

## 3. Local constraints (odd primes and 2)

- **[PROVED]** Tangential principle: locally at a prime, s lies close to one cusp r,
  and class(s − r′) = class(r − r′) for every other cusp r′. This reproduces all the
  residue laws.
- **[PROVED]** Edge law: primes ≡ 3 mod 8 must all divide the same c_j.
- **[PROVED]** The edge class is a sum of two squares.
- **[PROVED]** For a prime ℓ, (1+i / 𝔭) = (1+√2 / ℓ) holds iff ℓ = x² + 32y².
  Such primes are 41, 113, 137, 257, 313, 337, 353, … and recur in the hard cases.
- **[COMPUTED]** At 2: the tangential classes plus one extra unramified shell.

## 4. Global obstructions per twist class (the "funnel")

These layers are applied in order:
1. **Fermat layer**: a j = 1728 piece of rank 0 forces s to be a cusp. Rank 0 is
   certified by 2-descent, or by Tunnell's criterion plus Coates–Wiles. **[PROVED]**
   method.
2. **Level-2 descent**: the Selmer set of Y is empty. **[COMPUTED]**
3. **Mirror certificate (generator-free)**: if a mirror-symmetric j = 128 piece has
   one ℚ-form of rank 0, every point lies on a mirror, i.e. the box is degenerate.
   Rank 0 is certified by Selmer bound 0, or by L(E_t, 1) ≠ 0 plus
   Gross–Zagier–Kolyvagin. **[PROVED]** method; piece identification checked
   72/72 by point counts and 10/10 negative controls **[COMPUTED]**.

Results:
- **[COMPUTED]** All twist classes with c_j ≤ 30 contain no perfect cuboid. The 87 local
  survivors were killed by descent, the mirror lemma, a sieve, or two-piece Chabauty.
- **[COMPUTED]** For c_j ≤ 60 there are 1,704 locally solvable classes:
  - 1,200 killed by the Fermat layer;
  - 420 killed by level-2 descent;
  - 71 killed by the mirror certificate;
  - **13 open**.

  The open classes fall into relabelling orbits:
  - the 17/15 orbit, e.g. (1, 17, 15) and (15, 34, 1) (its c ≤ 30 members were
    killed by Chabauty earlier);
  - the 35/37 orbit, e.g. (3, 35, 37);
  - the 41 orbit, e.g. (5, 41, 1), (10, 1, 41), (41, 2, 10);
  - (33, 41, 23) and (59, 41, 31).
- **[COMPUTED]** Open classes such as (3, 35, 37) contain genuine flat-box points in every
  Selmer class. Descent or sieves can never empty such classes.
- **[COMPUTED]** The "odd cone": classes where 2c1c2, c1c3 and c2c3 are all ≡ 5, 6, 7 mod 8
  (every Fermat piece has root number −1). These make up 241 of the 1,704 classes and
  are immune to the Fermat layer.
- **[COMPUTED]** (277, 326, 161): 16 Selmer elements, all certified by the
  generator-free mirror certificate, using L(E_{−44597}, 1) ≈ 22.02 (rank 0 despite
  Selmer bound 2).

## 5. Symmetry / coherence structure

- **[PROVED]** conj(k)/k = (N(u1), c2·N(ui)) for a level-2 class k.
- **[PROVED, then corrected]** Mirror symmetry of a Selmer class is governed by a
  Rédei-type matrix of residue symbols. Incoherence (no fixing mirror) needs an
  "unlinked" pair of split primes inside one c_j, **or the 2-adic place**.
- **[COMPUTED]** Incoherent examples:
  - (29041, 1, 31), where 29041 = 113·257;
  - (46, 47, 79), which is incoherent purely 2-adically, with 8 Selmer elements.
- **[REFUTED]** "Every surviving Selmer element carries a flat box or a prime
  x² + 32y²". Broken by (46, 47, 79).
- **[REFUTED]** "Mirror-symmetric open elements always carry flat boxes". Broken by the
  41-families.
- **[REFUTED]** "Level-2 Selmer sizes are 0 or 4". Sizes of 2, 8 and 16 occur.

## 6. Elliptic-curve / Galois structure of a hypothetical cuboid

- **[PROVED]** Set λ(s) = −(s² − 1)²/(4s²). Then E_s : y² = x(x − 1)(x − λ) has full
  4-torsion over ℚ(i).
- **[COMPUTED]** The 8-torsion Kummer classes of E_s lie in the span of s, s² + 1, s² − 1, 2
  and the units (1,044/1,044 checks). Hence a perfect cuboid is equivalent to
  ℚ(i)(E_s[8]) = ℚ(i)(√c1, √c2, √c3, √2), which is abelian over ℚ.
- **[PROVED]** Consequently complex conjugation gives an anti-isometry E_s[8] ≅ Ē_s[8].
- **[PROVED; one step needs expert review]** **Non-isogeny theorem**: for a
  non-degenerate perfect cuboid, E_s is not isogenous to its conjugate Ē_s.
  Ingredients:
  - j(E_s) ∈ ℚ forces a degenerate box;
  - E_s has bad reduction at both primes above 5 (16 points can't fit under the
    Hasse bound);
  - semistability via Raynaud's criterion;
  - an even-degree centralizer argument (**the step to review**).
- **[PROVED, conditional on the above]** Frey–Kani gluing gives a smooth genus-2 curve
  C/ℚ with J(C) simple over ℚ and split over ℚ(i) into E_s × Ē_s. Flat boxes give
  ℚ-split Jacobians instead.

## 7. Pruning theorems (approaches shown NOT to work)

- **[PROVED]** No finite set of Brauer classes, and no abelian descent, can rule out
  non-degenerate cuboids uniformly. Reason: Harari's formal lemma, plus a smooth
  rational flat-box point on the boundary.
- **[PROVED]** A level-16 congruence is not forced: flat boxes with E_s/ℚ would make
  ℚ(E[16]) abelian, which González-Jiménez–Lozano-Robledo rule out. Level 8 is the
  top of their list.
- **[PROVED]** Classifications of Galois images (e.g. Rouse–Zureick-Brown) are blind to
  the cuboid condition. The condition is a field-of-definition (twist) condition.
- **[PROVED]** Every class-by-class method fails to be uniform, because families
  containing flat boxes have rational points.

## 8. Geometry of the box variety (toward Stoll–Testa)

- **[LIT]** The box variety is (X(8) × X(8))/G with G = (ℤ/2)³ acting diagonally. It
  has 48 nodes. Pic of the resolution has rank 64. The quotient by one face-diagonal
  sign is a Kummer K3.
- **[LIT]** Stoll–Testa: every curve of geometric genus ≤ 1 of degree ≤ 4 (and all
  integral curves of degree ≤ 6) are known. The open question is whether all genus ≤ 1
  curves are the 140 known curves (32 conics, 60 elliptic, 48 exceptional).
- **[COMPUTED]** Exactly 3 involutions in G have fixed points on X(8), each fixing 8 of
  the 24 cusps. That gives 192 fixed points on X(8)², i.e. 48 nodes.
- **[PROVED]** Cusp-saturation lemma: a genus-g (g ≤ 1) curve on the box variety lifts
  to D′ ⊂ X(8)² with stabilizer H, projection degrees d1, d2, and k = number of
  fixed-point involutions in H. Then

      8·max(d1, d2) ≤ |H|(2g − 2) + 8k·min(d1, d2).

  Consequences:
  - fibers give exactly the 12 boundary elliptic curves;
  - rational curves need k ≥ 2;
  - the bound is sharp on the known conics.
- **[PROVED]** Degree formula: deg(D) = 8(d1 + d2)/|H|. It matches all known families.
- **[PROVED]** No split modular symmetric differential F·dzᵃ·dwᵇ is holomorphic on the
  resolution. This answers negatively a remark by Freitag–Salvati Manni.
- **[PROVED]** Rational-curve case reformulated: s, t ∈ ℂ(x) whose Kummer data
  (s, s² + 1, s² − 1) and (t, t² + 1, t² − 1) agree. Equivalently, two Legendre curves
  over ℂ(x) with full 4-torsion and E1[8] ≅ E2[8] (a level-8 Frey–Mazur problem
  over ℂ(x)).
  - "Proportional" case: closed via Lattès maps.
  - Unramified case: reduces to Hecke correspondences of the (2,3,8) triangle group,
    a finite check that is **still pending**.
- **[OPEN]** The remaining gap: with M = number of matched corner incidences and
  a, b the degrees of s, t, every inequality tried gives only
  a + b + 4 ≤ M ≤ 2(a + b).
  This is the small-level case of Bakker–Tsimerman (whose proof needs a large prime level).

## 9. Side results and tools

- **[PROVED]** For every prime p, the group G_p = F₂/Φ_p(Φ_p(F₂)) has a class-preserving
  outer automorphism. Ш = ℤ/p exactly for p = 2, 3. This is a new explicit family,
  not a solved open problem: Burnside answered the existence question in 1913.
- **[PROVED/COMPUTED]** Analytic rank-0 certifier for quadratic twists of a fixed curve.
  It fits the conductor exponent and root number by the functional equation. The
  functional-equation check caught one wrong a_p (p = 953), so a_p must be computed by
  exact point-order arithmetic, not a naive baby-step giant-step match.
- **[PROVED]** Generator-free mirror certificate (section 4, layer 3).

## 10. Honest status

- No open conjecture has been resolved.
- The strongest candidate contribution is the non-isogeny theorem (section 6), which
  needs independent verification first.
- Suggested next steps:
  1. Re-implement and cross-check in PARI/Sage or Magma: the funnel (section 4), the
     L-value certificates, and the cusp computations (section 8).
  2. Have the non-isogeny theorem's even-degree centralizer step reviewed.
  3. Finish the finite Hecke check for the unramified rational-curve case.

## References

- Freitag, Salvati Manni, *Parametrization of the box variety by theta functions*
  (arXiv:1303.6495).
- Stoll, Testa, *The surface parametrizing cuboids* (arXiv:1009.0388).
- Bakker, Tsimerman, *p-torsion monodromy representations of elliptic curves over
  geometric function fields*, Annals 2016 (arXiv:1403.7168).
- Harari's formal lemma, as stated in arXiv:1210.4190, Lemma 3.1.
- Harari, Skorobogatov, *Descent theory for open varieties*.
- González-Jiménez, Lozano-Robledo, *Elliptic curves with abelian division fields*
  (arXiv:1511.08578).
- Kani; Frey–Kani gluing (reducibility criterion).
- Peschmann (arXiv:2604.28072): partial nonexistence on 1,072 fibers.
