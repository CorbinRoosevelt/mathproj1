# 08: Strategy reset (Dec 5, 2026, ~9:45 PM MST): only uniform arguments

**Decision (per the user).** Case-by-case closing of twist classes, orbits or shells is stopped. It is never-ending and cannot give a finite proof. Docs 06–07 (MW sieve, cover Chabauty) are retained as tools for *testing* uniform conjectures only. See `CLAUDE.md` for the start-of-run checklist.

## 1. Structure of the problem (literature, checked Dec 5, 2026)
- **Modular description.** Freitag–Salvati Manni (arXiv:1303.6495) and Horie–Yamauchi (arXiv:2512.22520): the box variety B is isomorphic over Q(i) to (X(8) × X(8))/ΔG, where G = ker(PSL2(Z/8) → PSL2(Z/4)) ≅ (Z/2)³. B has 48 nodes.
- **Moduli interpretation.** This is a Kani–Schanz modular diagonal quotient surface: its points are pairs of elliptic curves with isomorphic mod-8 representations, with level-4 structure.
- **Beauville's double cover.** Beauville's X → B is branched only at the 48 nodes, and X = (X8 × X8)/ΔG′. It maps with degree 4 onto C × C, where C = X8/G′ is the genus-2 curve y² = s(s⁴−1) (our docs/05 genus-2 piece).
- **Our D_c.** D_c is the (Z/2)³ Kummer cover of X(4) = P¹_s branched at the 6 cusps {0, ∞, ±1, ±i}, i.e. a twist of X(8) → X(4) over K. The twist classes c ∈ H¹(K, (Z/2)³) are infinitely many.

## 2. Uniform reformulations (all cases at once)
1. **Elliptic curves.** A perfect cuboid gives E = E_s/Q(i) (Legendre λ = −(s²−1)²/(4s²), with full 4-torsion over K), and E[8] ≅ Ē[8] compatibly with the level-4 structures. This holds because the cuboid forces the twist class c to be rational, i.e. conjugation-invariant.
   - The **isogenous case** E ~ Ē is reduced to mirror (degenerate) points, uniformly: docs/04, Theorems A and B.
   - **Remaining uniform statement (≡ the perfect cuboid problem):** an E_s over Q(i) with full 4-torsion that is compatibly 8-congruent to its conjugate is isogenous to it.
2. **Rational distances.** Equivalently, there is s ∈ Q(i), off the 9 mirrors, with |s|, |s² + 1| and |s² − 1| all rational. Equivalently, w = s² is at rational distance from −1, 0 and 1, and |w| is a rational square.
   - Each norm condition corresponds to one face diagonal. Check on the integer-diagonal box (104, 153, 672; 697), which has two rational face diagonals: in every orientation exactly two of the three moduli are rational.
   - Literature check: no source found stating this exact form. Nearest is J. Love, arXiv:2310.02534 (rational configuration problems).

## 3. Uniform strategies ruled out (do not retry)
- **Étale cover + Chevalley–Weil + Faltings.** B (and its resolution) is **simply connected** (arXiv:2310.12710), so q = 0 and there are no étale covers. Beauville's double cover maps to C × C and would give finiteness, but it is branched at the nodes. Rational points can reduce to a node mod p for any p, so the twists needed are unbounded. This is exactly why finiteness is only known conditionally on Bombieri–Lang.
- **Modular method (Frey curve and level lowering).** The equations involve only squares, so there is no large prime exponent; mod-8 congruences are abundant (Chen, arXiv:1405.6385, gives infinitely many non-isogenous 8-congruent pairs over Q).
- **Uniform local obstruction.** Impossible: locally solvable twist classes with points exist in every shell (docs/01).
- **Uniform Chabauty in the fibrations.** Fibre ranks are unbounded; uniform Mordell bounds (Dimitrov–Gao–Habegger) depend on the rank.
- **Case-by-case closing of classes or fibres.** Never terminates. Peschmann and Cipollini (2026) do this for m ≤ 100.

## 4. What a finite proof would require
A new uniform idea for the rational points on a simply connected surface of general type with q = 0. No such unconditional technique is known for any surface of this kind that has rational points. The most specific handle is reformulation 2.1, a statement purely about mod-8 Galois representations of curves over Q(i).

Long-shot line, with a kill criterion:
- **The idea.** A proof that compatible 8-congruence E[8] ≅ Ē[8] (together with full 4-torsion and the cuboid shape of the Kummer data) forces a 16-congruence, and inductively 2^∞, would imply E ~ Ē by Faltings' isogeny theorem.
- **Kill criterion.** Search for non-isogenous examples in relaxations that keep the full level-4 structure and the conjugate pairing. If they exist, the lifting idea is false as stated, and any proof must use whatever the relaxation dropped.

## 5. Falsification experiments for uniform conjectures (not case-by-case proofs)
- **Relaxed matchings** (`scripts/relaxed_congruences.py`). For each of the 24 octahedral Möbius maps γ permuting the six X(4)-cusps, search s ∈ Q(i) with Kummer classes of s and γ(s̄) equal (s·g, (s²+1)(g²+1), (s²−1)(g²−1) squares; g = γ(s̄)).
  - The mirrors (fixed loci of s ↦ δ(s̄)) give trivial solutions and are excluded.
  - **Result:** 0 non-trivial solutions for all 24 γ, up to height 16 (6516 non-mirror candidates). The "only mirror points" phenomenon is uniform across all matchings, not special to the cuboid one (γ = id).
- **No conjugation** (`scripts/gaussian_box_pairs.py`). Search pairs s ≠ t in Q(i) with identical Kummer classes and t not in the octahedral orbit of s, i.e. points of the box variety over Q(i) off the trivial curves.
  - **Result:** none up to height 10 (1646 multi-point buckets, all orbit-related).
- **Literature: Colman, Fibonacci Quart. 32 (1994).** A *perfect cuboid in Gaussian integers*: edges 63, 60, √−3344; face diagonals 87, 25, 16; space diagonal 65. This is a non-degenerate point over Q(√−209), with s = (60 − √3344)/2 ∈ Q(√209) real.
  - **Consequence:** non-trivial points exist over some quadratic fields. Any uniform proof must use something specific to Q, the rationality of all four lengths. A purely geometric or Galois argument valid over all small-degree fields cannot work.
  - **Kill test for the long-shot lifting line (§4):** the argument must fail for Colman's point, so identify which step uses Q-rationality.

## 6. Long-shot log (each idea gets a literature check and a kill test)

**LS1: 2-adic lifting (8-congruence ⇒ 2^∞ ⇒ isogeny). KILLED.**
- Colman's cuboid over F = Q(√−209): s = 30 + 2√−209·i = 30 − 2√209 and σ(s) = 30 + 2√209. All three norm conditions hold in every edge ordering.
- E_s and E_{σs} (over Q(√209)) at 1982 good split primes: a_P ≡ ±a'_P (mod 16) at every one (minimum 2-adic depth exactly 4). But a_P ≠ ±a'_P at 1718 of them, so they are **not isogenous**.
- So a cuboid automatically gives a 16-congruence, consistent with Y_k (genus 17) being twists of X(16). The congruence does not lift to 32, so no Galois-tower argument can work without Q-specific input.
- **[Corrected Dec 6, docs/15]:** mod-16 trace agreement is automatic under full 4-torsion. The depth-4 primes were p ≡ 3 (mod 4). At split primes of Q(i, √209), a ≡ a′ (mod 32) always (the 8-congruence) and not mod 64: **no 16-congruence**. LS1 stays killed (the tower stops at 8).

**LS2: archimedean / positivity obstruction. KILLED.** Any Euler brick (e.g. 44, 117, 240) is a perfect cuboid with positive real edges over the real quadratic field Q(√(a²+b²+c²)).

**LS3: obstruction from the ramification of (−1,−1) at {2, ∞}. KILLED** by the same real-quadratic Euler-brick cuboids, over which the algebra stays ramified at both real places.

**Lesson.** A cuboid over a quadratic field is cheap: one non-square is absorbed. Any proof must use that **all** seven quantities are squares in Q, presumably through arithmetic special to Q, such as unique factorisation in Z[i] and in the Hurwitz quaternions. Note that Q(√−209) has class number > 1.

**LS4: infinite descent via Hurwitz-quaternion and Gaussian factorisation. KILLED in principle.**
- Literature: only unrefereed "proofs" (e.g. arXiv:2005.07514).
- A descent needs a height-decreasing self-correspondence of solutions defined over Q. A surface of general type has no dominant rational self-maps of degree > 1 (Kobayashi–Ochiai). The Hecke correspondences of the modular surface (X8 × X8)/ΔG move rational points to points over extensions.
- Any descent must therefore pass through auxiliary objects with a group law, which is exactly what the funnel's descent already does.

**LS5: uniform congruent-number obstruction (one of c1c2, c1c3, c2c3 always non-congruent). KILLED by data.** The open classes have positive ranks on all three j = 1728 quotients (docs/05, 06).

**LS6: arithmetic of the space diagonal of Euler bricks. KILLED (explained by local reasons).**
- Literature: classical divisibility facts for Euler bricks (an edge divisible by 4, 16, 3, 9, 5, 11) are known. No uniform obstruction on the squarefree part of a²+b²+c² was found.
- Uniform target tested: a fixed prime or congruence class always divides the squarefree part r of d² = a²+b²+c² for primitive bricks, which would make d² never a square.
- Data (`bricks.py`, scratch; 29 primitive bricks with edges ≤ 20000): r ≡ 1 mod 8, r ≡ 1 mod 3, all prime factors of r ≡ 1 mod 4, no prime common to all r, and r can be a single prime (e.g. 313921).
- Each pattern is forced by local arithmetic: d² = f² + c² (f the face diagonal) is a sum of two coprime squares, and the classical parities and 3-adic facts fix r mod 24. A perfect cuboid has no local obstruction (docs/08 §3), so no pattern of this kind can give a proof.

**Queue item (b), CM halving: KILLED on inspection.** log_v(iP) = ι·log_v(P) holds for every point of every CM curve. It is an identity, not a constraint, and is already used by the Z[i]-module Chabauty in docs/07. It cannot rule out points uniformly in c.

**Queue item (c), shape of c / "two Q-curves": KILLED (only a reformulation).**
- Literature (Dec 5, 2026, ~10:45 PM MST): Frey–Kani gluing; Fité–Guitart arXiv:2212.11102 (gluing a curve over a quadratic field with its conjugate); Bruin–Doerksen arXiv:0902.3480 ((4,4)-split Jacobians); arXiv:2502.09753 (gluing along ℓ-torsion). None treats Q(i)-conjugate pairs at level 8 or 16, or cuboids.
- A non-mirror point gives E_s over K, not a second curve over Q, so the premise of (c) is wrong. The correct Q-object is A = Res_{K/Q} E_s, a simple abelian surface with End = Z. When V_c extends to G_Q (e.g. via a mirror curve E0/Q), A[8] ≅ V_c ⊕ V_c ⊗ χ₋₁ ≅ E0[8] × E0^(−1)[8]. Equivalently, a cuboid is a Frey–Kani-type gluing of E_s and its conjugate, defined over Q.
- This is the Kani–Schanz/Horie–Yamauchi moduli description restated over Q, so it adds no new constraint. The same structure exists for Colman's point, with Q(√209) in place of Q(i) (LS1), so it cannot yield a contradiction by itself.
- **Beauville map, re-checked.** B ⇢ (C × C)/ι would give finiteness via Faltings only if the genus-2 curve C were untwisted. It is twisted by c (docs/05), so §3 stands.

**LS7: Brauer–Manin obstruction on B. KILLED in principle.**
- B(Q) contains the degenerate (mirror/trivial) points, so B(A_Q)^Br ≠ ∅.
- B(A_Q)^Br is open and closed in B(A_Q). The adelic points of the degenerate curves have empty interior there, so the Brauer–Manin set strictly contains them and cannot isolate them.
- So no Brauer–Manin computation, transcendental classes included, can prove that every rational point is degenerate.

**LS8: finiteness via a map from B to something with 1-forms (Sym² of a curve, a subvariety of an abelian variety, Faltings). KILLED in principle.**
- q(B̃) = 0 and B is simply connected. Any dominant rational map B ⇢ Y pulls back nonzero holomorphic 1-forms from Y if h⁰(Ω¹_Y) > 0, which is impossible.
- So B has no dominant map to a curve of positive genus, to Sym²C, or to any subvariety of an abelian variety. Faltings-type finiteness can only enter through correspondences B ← Z → Y. Here Z must be a cover of B, which is branched (B has no étale covers) and forces unbounded twists (§3). This closes the whole "map to something hyperbolic" family at once.

**LS9: Beauville's double cover with an explicit twist. KILLED (matches §3).**
- Q-specific hope: Minkowski's theorem (Q has no unramified extensions) forces the twist d_P of a rational point to be trivial. Then P lifts to X(Q) → (C × C)(Q), a finite set.
- Computation: X = (X8 × X8)/ΔG′ and X8/G′ = C: y² = s(s⁴ − 1). Over a point (s, t) of B, the fibre of X is defined over K(√(s(s⁴−1))). So d_P = s(s⁴−1) = c1·c2·c3 mod squares, the product of the Kummer classes.
- d_P is ramified exactly at the primes in the support of c, which is arbitrary, so Minkowski gives nothing. The lift lands on C_d × C_d with d = c1c2c3: the docs/05 genus-2 layer again, one twist per class.

**LS10: class-number-one arithmetic (Z[i] is a PID) as the Q-specific input. KILLED (genus theory).**
- Checklist: no literature found linking cuboids to class groups. The uniform target: "a cuboid over a quadratic F forces 2 | h(F(i)), and h(Q(i)) = 1."
- Data (`scripts/experiments/`):
  - **Quadratic cuboids with one irrational edge** (a, b ≤ 3000, `edgecub.py`): 15 fields. The smallest |r| is 209 (Colman); the others are 589, 962, −1869, −2929, …
  - **One irrational face diagonal** (edges ≤ 10⁵, `bodycub.py`): 96 fields, all with r ≥ 610.
  - **Over Q(√2)**, where Z[ζ8] is a PID (`sqrt2cub.py`, coefficients ≤ 40): 108 Euler bricks, no perfect cuboid. Inconclusive, as over Q.
  - **Class numbers of F(i) for the 12 smallest fields:** 10, 8, 24, 12, 56, 40, 40, 64, 160, 208, 256, 180, all even.
- **Why it dies:** the evenness is forced by genus theory. h(Q(i, √p)) is even for every prime p ≡ 1 mod 8 tested (17, …, 457). The local constraints (LS6) force exactly such r, so the pattern is local in origin. The would-be mechanism ("the Kummer data gives an unramified extension, impossible over Q(i)") fails: K(√c_j)/K may ramify at the primes of c (LS9).

**LS11: automorphic translation (Bianchi modular forms). KILLED (reformulation only).**
- Literature (Dec 5, 2026, ~11:40 PM MST): Caraiani–Newton arXiv:2301.10509 prove that every elliptic curve over Q(i) is modular. Nothing was found on Bianchi newforms congruent to their own conjugate f^σ.
- Translation: a cuboid gives a non-CM, non-base-change rational Bianchi newform f over Q(i) with f ≡ f^σ mod 16 (compatibly) and f ≢ f^σ mod 32.
- **Why it dies:**
  - The residual representation mod 2 is trivial (full 2-torsion). Serre-type and level-lowering tools work mod a prime with irreducible residual representation, so they do not apply.
  - Congruence-module / Asai-L-value results (Hida, Ghate, Urban) give only a *necessary divisibility* 2^4 | (Asai congruence number) for each s, not a contradiction.
- Same information as reformulation 2.1, so no new lever.

**LS12: integral points and the Subspace theorem (Corvaja–Zannier degeneracy on surfaces). KILLED.**
- Corvaja–Zannier type theorems need S-integral points for a *fixed* S on the complement of a suitable divisor.
- Cuboids are rational points of B; primitive integer solutions on the affine cone carry the same information.
- On D_c the points are S-integral only for S ⊇ supp(c), which is unbounded (the same obstruction as LS9 and §3).

**Endless-cycle check (CLAUDE.md step 2), Dec 5, 2026, ~11:10 PM MST.** Nine long shots and three queue items are now dead. All the cheap uniform levers available on B fail for the same two structural reasons:
- B has no 1-forms and no étale covers.
- Quadratic-field cuboids exist.

Continuing to generate and kill ideas is becoming its own cycle. A further idea is worth pursuing only if it names a specific Q-only property (Minkowski, class number one of Z[i], the unique real place) *and* a mechanism by which that property restricts the classes c. LS9 shows that the most natural such mechanism does not work.

**Structural by-products worth keeping**
- **[FALSE, see docs/15: level 8 only]** ~~Level 16 is automatic.~~ A cuboid over any field gives a 16-congruence between E_s and its conjugate partner (Colman: depth exactly 4). The level-2 covers Y_k (genus 17) are twists of X(16).
- **Mirror points are Q-forms.** The mirror points of D_c are exactly the rational points of the real forms of the twisted X(8), i.e. elliptic curves *over Q* realising the mod-8 module V_c.
- The observed pattern "every surviving class carries mirror points" therefore says: whenever D_c(K) ≠ ∅, the G_Q-module V_c is realised by an elliptic curve over Q.
- The cuboid conjecture is: *every K-point of D_c with c rational is fixed by one of the 9 antiholomorphic involutions*.

**Queue of next long shots (literature check first)**
- (a) **Non-isogenous 16-congruences.** Is anything known on pairs (E, Ē) over imaginary quadratic fields, or on 16-congruences (Kani–Schanz N = 16, Fisher)? A cuboid needs a non-isogenous 16-congruent conjugate pair with full 4-torsion over Q(i).
- (b) **CM halving.** All Jacobian factors of D_c have CM: by Z[i] for the j = 1728 parts, by Z[√−2] for the genus-2 part. Look for a *uniform* consequence: e.g. the images of a point in the Z[i]-module structure satisfy an algebraic relation for every c at once (log_v(iP) = ι·log_v(P) at split v).
- (a), (b), (c): all killed (see above).
- Remaining open directions, all known to be hard: (i) Lang–Vojta for this surface (no unconditional technique exists, §4); (ii) a *Q-specific* arithmetic input, which every surviving idea must use since quadratic-field cuboids exist (Colman, Euler bricks).
- (c) **Shape of c.** Classify the rational classes c with D_c(K) ≠ ∅ via the mod-8 Q-form picture, and ask whether non-mirror points force V_c to be realised by *two* non-isomorphic Q-curves (a uniform contradiction?).

## 7. After docs/10 (Theorem D: E_s is never isogenous to its conjugate)
**The pattern behind LS1–LS12 (per the user, Dec 5).** Every dead idea needed a handle that varies with the twist class c, and supp(c) is unbounded. Theorem D worked because the Q-structure (a Q-curve) forced points onto *fixed* modular curves of bounded level. **Only test ideas of that bounded-level kind.**

**E1: edge permutations (experiment, Dec 6, ~12:20 AM MST).**
- Question: do the three parametrisations s_a (one per choice of "first" edge) give independent elliptic curves? If so, a cuboid would carry extra congruences.
- Colman's cuboid: s₆₃ = 30 + 2√209 and s₆₀ = (63 + 4√209)/5 (`scripts/experiments/edgeperm2.gp`, split primes < 3000).
  - All four curves E_{s₆₃}, Ē_{s₆₃}, E_{s₆₀}, Ē_{s₆₀} are pairwise ≥ 16-congruent.
  - |a_P(E_{s₆₃})| = |a_P(Ē_{s₆₀})| at all 420 primes, so the pair is **isogenous up to a quadratic twist**.
  - s for the third edge has the same j as s₆₃.
- **Conclusion:** edge permutations give no new isogeny classes. No extra constraint; recorded so it is not retried.

**H1: degree inequality for rational curves on B (attempt, not a result).**
- Setup: for a rational curve (s(x), t(x)) of bidegree (a, b), each j = 1728 quotient E_χ gives two maps φ_s, φ_t : W_χ → E_χ. For every unit u, φ_s − uφ_t sends each cusp-incidence point into E[1+i].
- Counting zeros gives Σ_x min(m_s(x), m_t(x)) ≤ 3(a + b) − √2 Σ_k |⟨φ_s, φ_t⟩_k|. Here the sum is over the points where s and t both lie at cusps of the same type, and m_s, m_t are the multiplicities.
- Equality holds for the trivial curves t = s. Combined with M ≥ 2 max(a, b) + 4 this gives no contradiction, so on its own it does not bound the degree.
- Stoll–Testa already bound rational curves by degree ≤ 176, and settle degree ≤ 4.

**The twist barrier (precise form of the pattern; Dec 6, ~12:30 AM MST).**
- Every quadratic near-cuboid (an Euler brick with an irrational diagonal, or Colman's cuboid) is a rational point of a twist B^(r) of B by a sign change.
- Any argument that depends only on twist-invariant data cannot tell B(Q) from B^(r)(Q). Such data include j(E_s), projective mod-N representations, isogeny classes, and the image in B/(signs).
- So such arguments can *constrain* cuboids but never exclude them. Theorem D (docs/10) is of this kind: it removes a sub-case but cannot finish.
- **A proof must be twist-sensitive and uniform in c.** The only known uniform twist-sensitive tools are density theorems for twist families (Smith's 2^∞-Selmer results).

**D1: density-one exclusion via Smith. Already in the literature (checklist step 1).**
- The idea: in docs/01 data, every class with some j = 1728 twist n_k ∈ {2c1c2, c1c3, c2c3} (squarefree part) ≡ 1, 2, 3 mod 8 is either killed by the Fermat layer or is one of Smith's density-zero exceptions. Classes with all three n_k ≡ 5, 6, 7 mod 8 (884 of 6573 for c ≤ 100) are never killed by Fermat.
- Asiryan, arXiv:2609.38650 ("Finiteness in square classes and weighted zero density of perfect cuboids", 2026) already proves a weighted zero-density statement with Smith's results. **Not pursued**; recorded in docs/02.

## 8. Feasibility verdicts (Dec 6, 2026, ~12:50 AM MST)
**#2: lowering Stoll–Testa's degree-176 bound for rational curves.**
- *Finite in principle*: rational curves on B have degree ≤ 176, i.e. a + b ≤ 176 in our (s, t) model.
- *No feasible route*:
  - Enumerating pairs of rational functions with matching odd-cusp sets up to degree about 88 means searching Hurwitz spaces whose passport counts are astronomical.
  - Lowering the bound needs a rigidity statement for ramified correspondences. None is known: H1 and the (1−i)-congruence φ_s ≡ φ_t mod (1−i)·Hom(J_W, E) are both satisfied with equality by the conics, so they give no bound.
- Verdict: an open-ended process in practice, not pursued.

**#3: twist-sensitive and uniform in c. Candidate screen; none passes.**
| Candidate | Verdict |
|---|---|
| Uniform Chabauty bounds for twists (Stoll; Katz–Rabinoff–Zureick-Brown) | Needs rank J(D_c)(K) < 10 for all c. Open classes have descending pieces of K-rank ≥ 3 each (docs/01), and the ranks are unbounded. |
| Parity / root numbers in twist families | Can only force rank ≥ 1, never rank 0. Cannot exclude points. |
| Abelian division fields (González-Jiménez–Lozano-Robledo, transferred to A = Res E_s with Q(A[8]) abelian) | Q(A[8]) abelian ⇔ the classes c are rational, so this is B(Q) again (circular). |
| A uniform Selmer-set contradiction (level-2 descent for all c at once) | Refuted by data: open classes pass every layer. |
| Density over c (Smith) | Done in the literature: Asiryan arXiv:2609.38650. |

**Conclusion.** Under the twist barrier, the only uniform twist-sensitive tools are density theorems, and those cannot settle every case. I see no idea that "may work" in the sense of CLAUDE.md. Settling the problem appears to need a genuinely new uniform method for rational points in twist families of a fixed curve, which is currently out of reach. The finite, valid results of this phase are Theorem D (docs/10), Lemma E (docs/04) and Theorem C′ (docs/03).

## 9. Frontier assessment (Dec 6, 2026, ~2:45 PM MST)
Checklist run. The arXiv listing for cuboids/Euler bricks is unchanged since literature check 11; all recent
papers are already logged in docs/02. Candidate next targets, each with its finiteness verdict:

| Candidate | Verdict |
|---|---|
| **Conjecture Y** (docs/11), Theorem-C method | The étale case for Y is the same condition (r = M = 2a + 4) as Theorem C, so nothing is new. The ramified case has no group-theoretic description. |
| Conjecture Y, **orbifold-étale extension** (s, t orbifold coverings of the (2,3,8) orbifold with the *same* pulled-back orbifold on P¹_x) | Theorem C's argument would go through, but this covers only a measure-zero family. The B-condition does not force equal ramification over the order-2 and order-3 cone points. Low value; not pursued. |
| Conjecture Y, **degree-8 search** (new territory beyond Stoll–Testa's degree ≤ 6) | Degree bookkeeping: b ≤ 3a − 2 (from r ≥ 2b + 4 and r ≤ 6a), so a + b = 8 means (3,5) or (4,4). Brute force over F₁₃ needs ≈ 10¹⁰ keys (memory-infeasible). The solve-for-t route needs a Gröbner system for each of ≈ 3·10⁴ orbit representatives. Not finite in practice. |
| **Q3: a Q-only property constraining c**, from Theorem D's non-isogeny | Forced multiplicative primes (3 by Lemma 1, and others from the classical divisibilities 5, 7, 11, 19 \| edge) give local Tate-curve conditions. Those conditions are exactly the local content of the twist class c. That is the twist barrier again. |
| **Gluing H_s** (genus-2 curve over Q with J ~ Res E_s) | Known construction (Fité–Guitart). The twist depends on c. |
| Bombieri–Lang-free finiteness for B | Needs an unconditional technique for simply connected general-type surfaces with K² < c₂: Bogomolov fails, there is no Albanese, and Lawrence–Venkatesh-type methods are not uniform over the base. None is known. |

**Conclusion.** Every remaining line either repeats a settled case, is not finite, or meets the twist barrier.
The project has reached the frontier of known technique. The two finite open items that remain are both
reviews, not discoveries:
1. Expert review of Theorem C's group-theoretic steps (docs/12).
2. ~~A rigorous identification E′ ~ 50b.~~ Done: E′ ≅ 50b1 exactly (docs/12 addendum 3); the
   last a_p-based link in Theorem D is gone.
