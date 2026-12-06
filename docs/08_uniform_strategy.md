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

**LS2: archimedean / positivity obstruction. KILLED.** Any Euler brick (e.g. 44, 117, 240) is a perfect cuboid with positive real edges over the real quadratic field Q(√(a²+b²+c²)).

**LS3: obstruction from the ramification of (−1,−1) at {2, ∞}. KILLED** by the same real-quadratic Euler-brick cuboids, over which the algebra stays ramified at both real places.

**Lesson.** A cuboid over a quadratic field is cheap: one non-square is absorbed. Any proof must use that **all** seven quantities are squares in Q, presumably through arithmetic special to Q, such as unique factorisation in Z[i] and in the Hurwitz quaternions. Note that Q(√−209) has class number > 1.
