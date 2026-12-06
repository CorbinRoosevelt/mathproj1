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
