# 07: Chabauty budget on the level-2 covers

The 10 open orbits with entries ≤ 200 all carry degenerate (mirror) points, and the descent plus the MW sieve is sharp on them (docs/06): every surviving Selmer element contains a known point. To close an orbit we must show that, on each surviving element's cover, the known points are all the points.

## Structure of the cover
Fix c and a Selmer element (u1, ui). The cover Y is the (Z/2)^5 Kummer cover of P¹_s given by square roots of the 5 factors, whose square classes are

    s ~ c1,  s−1 ~ u1,  s+1 ~ c3·u1,  s−i ~ ui,  s+i ~ c2·ui.

The characters are the nonempty subsets T of the 5 factors. The branch points of a character are T, plus ∞ when |T| is odd. Hence:
- |T| = 1, 2: 15 genus-0 quotients;
- |T| = 3, 4: 15 elliptic quotients E_T: δ_T y² = ∏_{f∈T} f(s), where δ_T is the product of the classes in T;
- |T| = 5: one genus-2 quotient, d y² = s⁵ − s (docs/05).

Check: 15·1 + 2 = 17 = g(Y), so J(Y) ~ ∏ E_T × J(genus 2).

Every E_T has full 2-torsion with roots among 0, ±1, ±i. For |T| = 4, it is reduced to that form by s = 1/t, or by s = (t+1)/(t−1) for T = {±1, ±i}. The reductions are checked by comparing point counts over F_p for 6 split primes and all quartic types, with 0 mismatches.

## Complete 2-descent over Q(i) (`cuboid/ksel.py`)
- The 2-Selmer group of δ y² = (x−r1)(x−r2)(x−r3) is computed with the exact local-solvability code `cuboid/local.py`. The bad places are (1+i) and the primes dividing δ.
- Validated on y² = x³ − n²x for 15 values of n: Selmer rank over K = 2·rank_Q in every case. The one exception is n = 17, where E_17 is the classical case with Sha[2] ≅ (Z/2)².

## Restriction-of-scalars Chabauty budget (`scripts/chabauty_budget.py`)
- For a subgroup H of characters, the quotient Z_H has J(Z_H) ~ ∏_{χ∈H} J(χ).
- Siksek's restriction-of-scalars Chabauty over K ([K:Q] = 2) needs rank J(Z_H)(K) ≤ 2(g(Z_H) − 1). Equivalently, the budget Σ_{χ∈H} (2g(χ) − rank χ) must be ≥ 2.
- Ranks are bounded above by 2-Selmer ranks, so "PASS" is rigorous as a dimension count. It is the necessary condition, not yet the Chabauty computation itself.
- No E_T has Selmer rank 0, as expected, because the known point of the element maps to a non-torsion point.

Results over all surviving Selmer elements:

| orbit | elements passing | best budget | typical H |
|---|---|---|---|
| (1,17,15) | 4/4 | 2 | E_{s∓1, s−i}, E_{s∓1, s+i} (rank 1 each) and the conic {s±i} |
| (1,82,5) | 8/8 (4 already sieved out) | 3 | |
| (1,97,65) | 4/4 | 2 | |
| (15,11,61) | 4/4 | 4 | |
| (87,83,13) | 4/4 | 4 | |
| (7,195,197) | 4/4 | 2 | |
| (14,33,65) | only the 4 point-free elements (already killed) | 0 on the point elements | |
| (3,35,37) | 0/4 | 0 | |
| (15,91,109) | 0/4 | 0 | |
| (33,85,157) | 0/4 | 0 | |

- **6 of the 10 open orbits are within Chabauty range** on every surviving element. The typical Z_H has genus 2 with J ~ E1 × E2, where E1 and E2 have rank ≤ 1 over K. Two p-adic log equations (one per E_j, at the two places above a split p) cut the 2-dimensional set Z(K_v1) × Z(K_v2) down to finitely many points.
- **4 orbits fail** with 2-Selmer bounds. Their true ranks might be smaller (because of Sha[2]), or one might use quadratic Chabauty (as in Cipollini's bielliptic cases).

## Next
1. Prove rank E_T(K) = 1 for the rank-≤1 quotients by finding a point, for example the image of the known point.
2. Implement the two-equation p-adic test (elliptic logs at the two primes above a split p, via the embeddings i ↦ ±ι), and combine it with the MW sieve to show that the only K-points of Z_H are the images of the known degenerate points.
3. For the 4 failing orbits: run a second descent (Cassels–Tate / 4-descent) to see whether the Selmer ranks overestimate.

## Iteration 6: rank-1 elliptic Chabauty over Q(i) — six point-carrying orbits closed
Scripts: `scripts/cover_chabauty.py`, `scripts/cover_sieve.py`, `scripts/close_point_orbits.py`.

**Method**, for each surviving Selmer element with known (mirror) points:
1. **Two rank-1 quotients.** Pick two quotients E1 = E_T1 and E2 = E_T2 with 2-Selmer rank 1 over K, on which the known point P0 has infinite order (`ellorder` = 0). So rank E_j(K) = 1.
2. **The two equations.** Take a split prime p ∤ classes, with places v1, v2 (i ↦ ±ι). Every P ∈ E_j(K) satisfies log_v1(P)·log_v2(P0) = log_v2(P)·log_v1(P0). Applied to P_j(s) this gives two analytic equations F_1, F_2 in the coordinates (s_v1, s_v2). The two coordinates are separated: each F_j is φ_j(s_v1) − ψ_j(s_v2).
3. **Uniqueness in the known point's disc.** On the polydisc s = s0 + p·t, F(t) = p·A t + p²·(integral terms with separated variables), provided p ≥ 5, s0 and μ(s0) are v-integral, y(s0) and δ are v-units, and the logs are normalised by p^(−min v). If det A is a v-unit, F is injective on the polydisc, so s0 is the only K-point there.
4. **Exclude every other disc.** At v1 and v2 the full cover must be locally solvable in the residue disc (`cuboid/local._solve` per disc). The disc pair (s mod v1, s mod v2) must also lie in the images of Z·P0 + E_j(K)_tors in E_j(F_v1) × E_j(F_v2), for j = 1, 2.
   - Using Z·P0 is justified by a **non-divisibility certificate** in place of saturation: for every prime ℓ dividing the group orders used and every torsion τ, there is a split prime q with P0 + τ ∉ ℓE(F_q). So the index of Z·P0 + tors in E(K) is prime to ℓ.
   - PARI's `ellsaturation` over Q(i) segfaults on these curves, which is why the certificate is used.
   - Built-in consistency check: each known point's own disc must survive.
5. **Conclusion.** If the surviving disc pairs are exactly the known points' discs, one point per disc, and each has det A a unit, then the element's only K-points are the known degenerate points.

**Results**

| orbit | p | elements closed | notes |
|---|---|---|---|
| (1,17,15) | 13 | 4/4 | the local test alone leaves one disc per place |
| (1,97,65) | 17 | 4/4 | |
| (1,82,5) | 13 | 4/4 with points; 4 point-free elements killed by the MW sieve (docs/06) | |
| (15,11,61) | 13 | 4/4 | |
| (87,83,13) | 37 | 4/4 | points have height 54, so the search bound was raised to 60 |
| (7,195,197) | 17 | 4/4 | |

(See `close_point_orbits.py` output for the prime and the pair of quotients used for each element.)

**Open orbits with all entries ≤ 200: 10 → 4.** The remaining four are (14,33,65), (3,35,37), (15,91,109) and (33,85,157). Their point-carrying elements have no quotient of 2-Selmer rank ≤ 1, as expected from the budget table.

**What the proof relies on** (beyond PARI's exact arithmetic):
- completeness of the level-2 Selmer set (`cuboid/descent.py`, validated in docs/01);
- the local solvability code (`cuboid/local.py`);
- the complete 2-descent over Q(i) (`cuboid/ksel.py`, validated on y² = x³ − n²x);
- p-adic logs computed to precision p^30.

Independent re-verification (e.g. in Magma) is still desirable.

**Next for the last four.**
- Run a second descent (or a visible-Sha / Cassels–Tate check) to see whether some Selmer rank-2 quotients actually have rank ≤ 1.
- Use a higher-genus quotient Z with a rank budget ≥ 2. The budget table says none exists with 2-Selmer bounds, so true ranks are needed.
- Try quadratic Chabauty, as in Cipollini's bielliptic cases.

## Iteration 7: the last four orbits — Selmer-rank-3 quotients
- **Rank-2 quotients cannot help.** If the 2-Selmer rank is 2 and there is a point of infinite order, the rank is exactly 2 unless Sha is infinite: the Cassels–Tate pairing makes dim Sha[2] even when Sha is finite.
- **Rank-3 quotients might.** Their rank is 1 or 3 (`scripts/rank3_points.py`).
- **Search for (14,33,65), element 0.** Six quotients have Selmer rank 3. Up to height 15, two of them have 3 independent points. Of the remaining four, a search to height 45 finds 3 independent points on {s,s−1,s+1,s+i}. The other three still show only **one** independent point:
  - {s,s−1,s+1,s−i}, δ = 5005i;
  - {s,s−1,s−i,s+i}, δ = −1617+924i;
  - {s,s+1,s−i,s+i}, δ = −1617−924i.
- The other point elements of (14,33,65) show the same pattern up to height 15.
- **What would close the element.** If two of these have rank 1 (with Sha[2] = (Z/2)²), the rank-1 Chabauty of iteration 6 applies.
- **The tool needed.** To prove rank ≤ 1, run 2-isogeny descents over K (three isogenies per curve): rank ≤ dim Sel^φ + dim Sel^φ̂ − 2.
  - The φ-side homogeneous spaces are (t − r1) ~ δd, (t − r2)(t − r3) ~ d, which `cuboid/local.py` already handles.
  - The φ̂-side ones are general quartics, which need a new local solvability routine.
- PARI's `lfun` over Q(i) overflows a 2 GB stack on these curves, so analytic ranks are not available.
