# Verification report on the prior findings (`00_prior_findings.md`)

December 2026. Everything here was recomputed from scratch in this repository:
`cuboid/` (library), `scripts/` (runs), `tests/` (checks), `results/` (records).
Tools: PARI/GP 2.15.4 (via cypari2), eclib `mwrank`, SymPy, own code for local
solvability over Q(i). No Magma/Sage. Status tags follow the prior document.

## Summary

| Item | Prior claim | This recomputation |
|---|---|---|
| Locally solvable twist classes, c_j <= 60 | 1,704 | 1,705 (one extra class, killed by the Fermat layer) |
| Killed by the Fermat layer | 1,200 | 1,201 |
| Killed by level-2 descent (empty Selmer set) | 420 | **420** (exact match) |
| Killed by the mirror certificate | 71 | **72**: also kills **(33, 41, 23)** |
| Open | 13 | **12** |
| Level-2 Selmer sizes | 0, 4, 8, ... | 0 (420), 4 (79), 8 (5); and 16 for (277,326,161), 8 for (46,47,79) |
| L(E_{-44597}, 1) | ~22.02 | 22.01914683... (2-Selmer bound 2, root number +1) |
| Kummer classes of E_s[8] (section 6) | 1,044/1,044 numerical checks | **proved symbolically for all s** |
| Non-isogeny theorem (section 6) | proved, one step to review | **even-degree step verified; n ≡ 5 (mod 8) closed (degree is a square, `04_isogeny_degree.md`); n = d², d odd ≥ 3, reduced to a mirror-point dichotomy** |
| Unramified rational-curve case (section 8) | finite Hecke check pending | **settled: only the 32 conics** (see `03_unramified_rational_curves.md`) |

Net effect on the open list: the 13 open classes become 12, namely the orbits
- 17/15: (1,17,15), (2,15,17), (15,34,1), (17,30,2), (30,1,34), (34,2,30)
- 35/37: (3,35,37), (6,37,35)
- 41: (5,41,1), (10,1,41), (41,2,10)
- (59,41,31)

---

## Step 1: the funnel (section 4), rebuilt

### 1a. Dictionary and twist classes [verified]
- The dictionary was checked on the body cuboid (104, 153, 672; 697). One detail: with
  edges a = (|s|^2-1)/2, b = Re s, c = Im s, the face diagonal on edges (a, b) is
  |s^2+1|/2 and the one on (a, c) is |s^2-1|/2. The prior list was correct as a set.
- "Class rational <=> |z| rational": if N(z) = n^2 then z = n w/w-bar = n w^2/N(w) with
  w = z + n (Hilbert 90 made explicit), so class(z) = class(n N(z+n)).
  This is used to compute the twist class of any point (`tests/test_points_consistency.py`).
- Relabelling the edges acts on classes by
  (b c): (c1,c2,c3) -> (2c1, c3, c2);  (a b): -> (c3, 2c2, c1);  (a c): -> (2c2, 2c1, 2c3)
  (squarefree parts). This was derived from explicit boxes. The locally solvable set is invariant
  under it, and the orbits reproduce every open-class orbit listed in the prior document.

### 1b. Local solvability [verified, 1 class differs]
`cuboid/local.py` decides whether a cover {kappa_j * prod(s - rho) = square} has a
K_v-point, by exact recursion on residue discs. The 2-adic place uses the fact that
1 + (1+i)^5 Z_2[i] lies in the squares. The test suite compares it with an independent brute-force
point search on 300 random covers at the primes above 2, 3, 5 and 13 (0 mismatches).
Places checked: the primes above 2 and above c1 c2 c3, plus every place of norm < 100
(genus 5: Hasse-Weil forces a point once q + 1 > 10 sqrt q).

Result: 1,705 classes, against 1,704 in the prior document. After the Fermat layer both have exactly
504 survivors, so the extra class is one the Fermat layer kills. The prior pipeline
probably did not count a trivial class such as (1,1,1), which contains cusp points.

### 1c. Fermat layer [verified]
The three j = 1728 quotients of D_c and their Jacobians over Q:
A: c1c2 Y^2 = s^3+s (y^2 = x^3 + d^2 x), B: c1c3 Y^2 = s^3-s (y^2 = x^3 - d^2 x),
C: c2c3 Y^2 = s^4-1 (y^2 = x^3 + 4d^2 x). Each is isomorphic over K to its twist by -1,
so the K-rank is twice the Q-rank. The implementation adds a check the prior summary does not
mention: when the rank is 0, the number of K-points over cusps must equal #E(K)_tors
(PARI `elltors` over Q(i)). Otherwise an extra torsion point could hide a non-cusp
point. It never failed. Rank 0 was certified by PARI `ellrank` (1,162 cases) or by
L(E,1) != 0 plus Coates-Wiles (39 cases).

### 1d. Level-2 descent [verified, exact match]
Y_k: s = c1 a^2, s-1 = u1 b^2, s+1 = c3 u1 e^2, s-i = ui f^2, s+i = c2 ui g^2 (genus 17).
- Support of u1: (1+i), the unit i, and the primes over c1 c3. Proof: an odd prime with odd
  order in s-1 is either a pole of s (so divides c1) or a zero of s^2-1 (so divides c3).
- Support of ui: likewise, with c1 c2.
- Places: the bad places plus every place of norm < 1156 (Hasse-Weil for genus 17).
- Result: Selmer sets are empty for exactly 420 classes; the others have sizes 4 (79) and 8 (5).

### 1e. Mirror certificate [verified, with the proof reconstructed; one new kill]
The prior summary gives only the idea. The argument as implemented (`cuboid/mirror.py`):
1. A j = 128 piece y^2 = g(s) whose branch set B is preserved by an octahedral
   mirror mu = m o conj. Check that mu lifts to a sigma-semilinear tau
   (g(m(z))/g^sigma(z) is a square psi^2 in K(z)) with **tau^2 = 1**. That is checked as
   psi(m^sigma z) psi^sigma(z) = 1; the value -1 would mean no descent datum.
2. Take as origin a branch point r0 fixed by mu. Then E(K) (x) Q = E^tau(Q) (x) Q + E^{iota tau}(Q) (x) Q,
   and the two Q-forms are the twists E_e, E_{-e} of y^2 = x^3 + 2x^2 + 2x. Here e is computed
   from c4, c6, and a rational e must exist.
3. If one Q-form has rank 0 then P -/+ tau P is torsion for every P. **Require E(K)_tors = E[2]**
   (checked with PARI); then tau P = +-P + T with T a tau-fixed 2-torsion point. Hence
   mu(s) = m_T(s): s is fixed by m_T^{-1} o mu.
4. Every such anticonformal map is checked to be one of the 9 octahedral mirrors. The
   tau-fixed 2-torsion is {0, T}, with T attached to the other mu-fixed branch point. So every
   K-point of Y_k has s on mu or on the perpendicular mirror: a degenerate box.

On the 84 classes with nonempty Selmer sets this certifies 72 and leaves 12 open.

**New: (33, 41, 23) is killed.** All 8 Selmer elements are certified by the piece
{0, 1, i, -i} or {0, -1, i, -i} (|S| = 4) or the corresponding |S| = 3 pieces. The mirror is Im s = 0, with partner mirror
|s+-1|^2 = 2 (this is |a| = |b|, an isosceles box), and the rank-0 Q-form is E_1353 (1353 = 3*11*41):
- PARI `ellrank`: upper bound 0;
- L(E_1353, 1) = 2.39009774... != 0, so rank 0 by Kolyvagin;
- mwrank alone only bounds the rank by 2, hence "rank 0 despite Selmer bound 2", as in the
  prior document's (277,326,161) example.

The prior document lists this class as open. This report has no access to the earlier code,
so it cannot say why the class was missed. **Treat this as a new result that needs an independent
check.**

### 1f. End-to-end consistency test [passed]
`tests/test_points_consistency.py` enumerates every s = (a+bi)/d with |a|, |b|, d <= 90
whose three classes are rational with entries <= 60: 204 non-cusp points in 51 classes.
For each point:
- its class is in the locally solvable set;
- its class is not Fermat-killed (a Fermat-killed class may only contain cusps);
- its (u1, ui) is in the computed Selmer set, which tests the descent's completeness;
- if that Selmer element was certified, s lies on one of the certificate's two mirrors
  (160 points checked).

No failures. Flat-box points exist in 8 of the 12 open classes (in the remaining 4 via the
relabelling orbit or not at all: (59,41,31) has none among real or imaginary s up to height 400).

### 1g. Kummer classes of E_s[8] (section 6) [upgraded to PROVED]
`scripts` computation (SymPy, symbolic in s): the six x-coordinates of the 4-torsion of
E_s: y^2 = x(x-1)(x-lambda), lambda = -(s^2-1)^2/(4s^2), are
+-i(s^2-1)/(2s), 1 +- (s^2+1)/(2s), lambda +- (s^4-1)/(4s^2). All the differences x - e_j factor
over Q(i) with odd-multiplicity factors among {s, s+-1, s+-i} and constants in
{+-2, +-2i, +-4}. So the Kummer group is exactly <s, s^2+1, s^2-1, 2> (with 2 ~ i), for
**every** s, not just at sampled points.

---

## Step 2: the non-isogeny theorem (section 6)

The prior summary lists only the ingredients, not the proof. The review below
checks each ingredient and then the overall logic.

| Ingredient | Status |
|---|---|
| E_s has full 4-torsion over K | PROVED: -lambda = ((s^2-1)/2s)^2, 1-lambda = ((s^2+1)/2s)^2, -1 = i^2, so all 2-torsion halves |
| bad reduction at both primes above 5 | PROVED: residue field F_5, Hasse bound 6 + 2 sqrt 5 < 16 |
| semistable away from 2 | PROVED (Raynaud: E[m] rational, m >= 3) |
| j(E_s) in Q forces a degenerate box | PROVED. If j is real then lambda(s-bar) = g(lambda(s)) with g in S_3, so s-bar = h(s) with h in the normalizer of the Klein group {+-s, +-1/s}, i.e. the octahedral group. s is fixed by h^{-1} o conj, and the octahedral anticonformal maps with fixed points are exactly the 9 mirrors. Also: CM j-invariants in Q(i) are rational, so E_s has no CM. |
| K(E_s[8]) abelian over Q for a cuboid | PROVED (1g). Conversely, abelian implies all classes rational, so this is equivalent to being a cuboid |
| even-degree centralizer step | **VERIFIED by exhaustive computation** (below) |
| odd degree n > 1 | **NOT COVERED**: see below |

**Setup (reconstructed).** Let phi: E -> E-bar have degree n (cyclic WLOG), let alpha be
complex conjugation E[8] -> E-bar[8] (equivariant because K(E[8])/Q is abelian, and it
inverts the Weil pairing), and set theta = alpha^{-1} phi on E[8]. A point the prior summary
does not state: **theta is the restriction of the antiholomorphic endomorphism rho = c o phi
of C/L, rho(z) = a z-bar.** Hence
- sigma(phi) o phi = rho^2 = [|a|^2] = **+n** (never -n, over an imaginary quadratic field);
- tr(theta) = 0 and det(theta) = -n (mod 8);
- theta commutes with the Galois image H = {I + 4A : A in V}, where V is a subspace of M_2(F_2)
  containing a trace-1 element (because sqrt 2 = zeta_8-adjoint lies in K(E[8])).

`scripts/level8_centralizer.py` enumerates GL_2(Z/8) and M_2(Z/8) for **all 51 possible V**:
- **Even n:** no theta exists with a cyclic kernel for any V. The even-degree step holds.
- **Odd n:** solutions exist exactly for **n = 1 or 5 (mod 8)**, for every V. Example with
  full image: theta = [[3,2],[0,5]] has trace 0 mod 8, det = 7 = -1, theta^2 = I. So the
  level-8 data cannot exclude an odd-degree isogeny of degree n = 1 (mod 8). Degree 1 is the
  isomorphism case (excluded by the j-argument); degrees 9, 17, 41, ... and 5, 13, 21, ... are
  not excluded by any listed ingredient. The Tate-curve data at the primes above 5 only give
  "n v_p(q) v_pbar(q) is a square", which is not a contradiction.

**Verdict.** As summarised, the non-isogeny theorem is **not proved**: the odd-degree case
n = 1, 5 (mod 8), n > 1, needs an argument that is not among the listed ingredients. If the
original chat had one, it should be written down and checked. The Frey-Kani consequence
(section 6, last item) depends on this and should be marked conditional.

---

## Step 3: the unramified rational-curve case (section 8)

### What "unramified" means (reconstructed and proved)
A rational curve on the box variety is x -> (s(x), t(x)), with deg s = a and deg t = b, such that
st, (s^2+1)(t^2+1) and (s^2-1)(t^2-1) are squares in C(x). At each x, the parity vector of s
(odd order at {0,oo}, at {+-i}, at {+-1}) must equal that of t. Let M be the number of points with a
nonzero vector.

- **Lemma (new, sharper).** M >= 2 max(a, b) + 4. Proof: Riemann-Hurwitz for s gives
  ramification at most 2a-2 over the 6 cusps (total multiplicity 6a), so at least 4a+2 points lie over
  cusps; points of even index have index >= 2, so the number of odd-index points is
  >= 2a+4. Those points are exactly the points with a nonzero vector. Equality holds iff s ramifies
  only over cusps, with index exactly 2 there.
- The prior document's bounds a + b + 4 <= M <= 2(a+b) are weaker on the left and **fail on the
  right for the known conics** (a = b = 1, M = 6). So the upper bound must carry a hypothesis
  that was not recorded.
- Let W be the (Z/2)^3-cover of P^1_x cut out by sqrt s, sqrt(s^2+1), sqrt(s^2-1). Then
  2g(W) - 2 = 4M - 16, and W -> X(8) (via s) has degree a. Riemann-Hurwitz gives
  4M - 16 >= 8a, with equality iff W -> X(8) is **unramified**. So "unramified case" = M = 2a+4
  = 2b+4 (in particular a = b): both maps W -> X(8) are étale.

### Reduction to the (2,3,8) triangle group (proved)
X(4) with its 6 cusps made into cone points of order 2 is the orbifold H/Gamma_6, where
Gamma_6 is normal in Delta(2,3,8) with quotient S_4 (and X(8) = H/Lambda, Lambda in Gamma_6 of index 8;
Riemann-Hurwitz: |PSL_2(Z/8)| = 192 = 8/(1 - 1/2 - 1/3 - 1/8)). In the unramified case s and t are
orbifold coverings (P^1_x, 2a+4 cone points of order 2) -> H/Gamma_6, i.e. a genus-0 subgroup
Pi of index a in Gamma_6. Uniqueness of the hyperbolic structure on P^1_x forces
t = s o gamma with gamma in the commensurator of Gamma_6 and Pi inside Gamma_6 ∩ gamma^{-1} Gamma_6 gamma.
Because Pi has genus 0, the Hecke intersection must have genus 0 as well. Since Delta(2,3,8) is arithmetic (invariant trace field
Q(sqrt 2)), the remaining check is to **list the Hecke intersections of genus 0**.

### Done here
- **Degree 1** (`scripts/degree_one_curves.py`): the Moebius maps preserving the cusps are the
  24 octahedral rotations. Exactly t in {s, -s, 1/s, -1/s} preserve the Kummer data, giving
  4 x 8 = **32 rational curves, the 32 known conics**.

### Not done (and why)
Finiteness is plausible, for two reasons:
- If Gamma_6 is a congruence subgroup, genus-0 congruence arithmetic groups are finite up to
  conjugacy (Long-Maclachlan-Reid).
- More concretely, a genus-0 Hecke intersection of index a needs 2a+4 cone points, but the order-2
  elliptic points among the Hecke neighbours of a fixed elliptic point grow like a divisor function
  of the level, not like its norm. That suggests only Hecke levels of norm <= ~4 can occur.

Turning this into a proof needs explicit arithmetic in the quaternion algebra over Q(sqrt 2)
(Hecke operators and the congruence status of Gamma_6), which PARI's `alg*` functions do
not support conveniently and which was not attempted here. If the bound a <= 3 can be proved,
Stoll-Testa's classification of curves of low degree would finish the case only when the stabiliser
H is all of G (then deg D = 2a <= 6). Smaller stabilisers give larger degrees.

---

## Recommended next steps
1. Independent check of the (33, 41, 23) certificate (ideally in Magma). Then the 12 open
   classes are the frontier for c_j <= 60.
2. Find or construct the odd-degree argument for the non-isogeny theorem (n = 1, 5 mod 8).
3. Quaternion-algebra computation for genus-0 Hecke intersections of Gamma_6.

---

## Addendum (loop iteration 1)

**Open-class rank survey** (`c_j <= 60`). Each uncertified Selmer element has exactly 4
mirror-descending j = 128 pieces. The ranks of their two Q-forms are always (1,2), (2,1) or (2,2):
the K-rank of every descending piece is >= 3. Rank-0 certificates and naive Chabauty bounds
cannot reach these classes. New ideas are needed (e.g. a Mordell-Weil sieve + Chabauty on the
finitely many degenerate points of each Y_k; note that each Y_k has only finitely many
points on any mirror, since those are points of a genus-17 curve over Q).

**Heuristic for the unramified rational-curve case.** The 24 order-8 cone points of X(8)
(the cusps) are CM points by O_L, L = Q(zeta_8) = Q(sqrt 2)(i), class number 1. A genus-0 quotient
of a Hecke correspondence of degree a needs (a+2)/3 cusp-to-cusp incidences per cusp on
average (4M = 8a + 16 incidences over 24 cusps). A level-n Hecke correspondence sends a CM point to
at most r(n) = #{O_L-ideals of relative norm n} points with CM by O_L, and r(n) <= d(n) is much smaller than
psi(n). For every n != 1 this suggests (a+2)/3 > r(n), i.e. only the 32 degree-1 conics. A proof
needs the explicit maximal order of the (2,3,8) quaternion algebra over Q(sqrt 2) and the level
structure Lambda < Gamma_6 < Delta(2,3,8). This is the planned next step.

**Literature** (`02_literature.md`): Peschmann's citation is genuine; bounded-fibre theorems
(Peschmann, Cipollini), per-square-class finiteness (Asiryan), the L-function of the cuboid
surface (Horie-Yamauchi). The question of which curves of genus <= 1 lie on the cuboid
surface is still open in the literature.

## Addendum (iteration 2): funnel extended to c ≤ 100

`scripts/run_funnel.py 100` (run time about 45 min) gave these counts, stored in `results/funnel100.json`:

| layer | survivors |
|---|---|
| everywhere locally solvable | 6573 |
| after Fermat layer | 4800 |
| after level-2 descent | 1513 |
| after mirror certificate | 221 |
| **open** | **39** |

Consistency checks:
- The layer assigned to each class is invariant under the relabelling group.
- Every class with c ≤ 60 gets the same verdict as in `funnel60.json`.

The 39 open classes form 11 relabelling orbits (one representative each):
(1,17,15), (1,82,5), (1,97,65), (14,33,65), (15,11,61), (3,35,37), (31,82,59),
(31,82,83), (37,38,77), (37,65,33), (87,83,13).

## Addendum (iteration 3): the shell 100 < max(c) <= 150

Run with `scripts/run_funnel_shell.py 100 150`. It computes one class per relabelling orbit, skipping orbits that
meet c <= 100, and stores results as JSON lines in `results/funnel_shell_100_150.jsonl`.
- **Validation.** On the shell 40–50 the runner reproduced `funnel60.json` exactly: 4045 orbits, 0 mismatches.
- **Bugs fixed along the way. None of them changes earlier results:**
  - `gauss.places_with_norm_below` built p²-element residue tables for every inert p < 1156 before filtering. This cost several GB per process.
  - `mirror.sp_to_pari` used `nsimplify`, which can produce spurious radicals. All 260 mirror/open classes of `funnel100.json` were rechecked with the exact version: 0 changes.
  - `ec.rank_Q` now falls through to mwrank when `lfun` overflows the PARI stack.

| layer | orbits | classes with 100 < max <= 150 |
|---|---|---|
| not locally solvable | 199530 | 401666 |
| Fermat | 4131 | 8737 |
| descent | 1076 | 2192 |
| mirror | 101 | 229 |
| **open** | **3** | **8** |

New open orbits:
- (15, 91, 109)
- (31, 82, 115)
- (41, 62, 127), which is the orbit of (31, 82, 254)

Together with the 11 orbits from c ≤ 100, there are 14 open orbits with all entries ≤ 150. The family (31, 82, x) recurs: x = 59, 83, 115, and 254 via (41, 62, 127).

## Addendum (iteration 4): Mordell–Weil-refined descent
`docs/06_mw_sieve.md` closes the four open orbits with c1·c2 = 2542, i.e. (31,82,59), (31,82,83), (31,82,115) and (41,62,127).
The 2-Selmer group of y² = x³ + 2542² x over Q(i) exceeds its Mordell–Weil image, and no descent datum survives
once restricted to actual Mordell–Weil points. The full MW sieve also closes (37,38,77) and (37,65,33). **Open orbits with entries ≤ 150: 8**, all with degenerate real-s points.

## Addendum (iteration 5): shell 150 < max ≤ 200
The run used `scripts/run_funnel_shell.py 150 200` (spawn pool; resumed once after an OOM-killed worker). Output: `results/funnel_shell_150_200.jsonl.gz`.

| layer | orbits |
|---|---|
| not locally solvable | 385246 |
| Fermat | 6493 |
| descent | 1709 |
| mirror | 168 |
| **open** | **4** |

New open orbits: (1,193,143), (7,195,197), (33,85,157) and (77,179,37). See `docs/06_mw_sieve.md`, iteration 5: the MW sieve kills (1,193,143) and (77,179,37). The other two carry degenerate (Re s = 0) points.

**Open orbits with all entries ≤ 200: 10.** All carry known degenerate points, and every surviving Selmer element contains one of them.

## Addendum (iteration 6)
`docs/07_cover_chabauty.md` closes six point-carrying orbits by rank-1 elliptic Chabauty over Q(i) on the level-2 covers: (1,17,15), (1,97,65), (1,82,5), (15,11,61), (87,83,13) and (7,195,197).
**Open orbits with all entries ≤ 200: 4**, namely (14,33,65), (3,35,37), (15,91,109) and (33,85,157).
