# Mordell–Weil-refined descent: four open orbits closed

Status: **computed, with two independent checks**, 2026-12-05 (Idaho time, MST).
Scripts: `scripts/mw_kummer_check.py` (the clean argument) and `scripts/mw_sieve.py` (an independent Mordell–Weil sieve).

## Result
For the following classes, D_c(K) has **no non-cuspidal points**. Hence no perfect cuboid has these twist classes:

| orbit (representative) | how |
|---|---|
| (31, 82, 59) | E_A Kummer class outside the MW image for all 4 Selmer elements; the MW sieve also empties at modulus 2 |
| (31, 82, 83) | E_A outside the MW image for all 4 Selmer elements (E_B too for two of them) |
| (31, 82, 115) | E_A outside the MW image for all 4 Selmer elements |
| (41, 62, 127), the orbit of (31, 82, 254) | E_A outside the MW image for all 4 Selmer elements |

**All four share c1·c2 = 2542 (31·82 = 41·62).** So they share the curve E_A : y² = x³ + 2542² x. The 2-Selmer group of E_A over K = Q(i) is larger than the image of E_A(K)/2E_A(K). The extra Selmer classes are exactly what let this family through the level-2 descent: the descent uses only local conditions, so it cannot tell Selmer from Mordell–Weil.

Two more orbits are closed by the full MW sieve (`scripts/mw_sieve.py`, both curves, 584 places). It empties both **at modulus 4**:

| orbit | survivors at modulus 2 | at modulus 4 |
|---|---|---|
| (37, 38, 77) | 16 | **0** |
| (37, 65, 33) | 32 | **0** |

Validation (`scripts/validate_mw_sieve.py`), run at the same depth:
- **30 classes with known K-points**: all survive, 0 wrongly emptied.
- **6 descent-killed classes**: all come out empty, consistent with the descent.

**Open orbits with all entries ≤ 150: 14 → 8.** All 8 that remain have explicit degenerate (real-s) K-points:
(1,17,15), (1,82,5), (1,97,65), (14,33,65), (15,11,61), (3,35,37), (87,83,13), (15,91,109).
To close them, one must show that the known points are the only ones. That is a Chabauty or Mordell–Weil-sieve-plus-Chabauty argument, not an emptiness argument.

## The argument
- **Setup.** Let s be a non-cuspidal K-point of D_c, i.e. s = c1 A², s² + 1 = c2 B², s² − 1 = c3 C². Its descent datum (u1, ui) = (class(s−1), class(s−i)) lies in the level-2 Selmer set S(c) (`cuboid/descent.py`).
- **The point on E_A.** P_A = (dA s, dA² AB) lies on E_A : y² = x(x − i dA)(x + i dA), where dA = c1 c2.
- **Its Kummer class.** The class of P_A in E_A(K)/2E_A(K) ⊂ (K*/K*²)³ has (x − i dA)-coordinate dA(s − i), i.e. class **dA·ui**.
- **Same for E_B.** For E_B : y² = x(x − dB)(x + dB) with dB = c1 c3, the (x − dB)-coordinate is **dB·u1**.
- **Conclusion.** If, for every (u1, ui) in S(c), dA·ui is not in the image of E_A(K) (or dB·u1 is not in the image of E_B(K)), then no such s exists.

## The inputs, and why they are rigorous
- **E(Q).** `ellrank` returns lo = hi, so the rank is proved. The returned points are saturated at primes ≤ 50 by `ellsaturation`. Only the 2-part matters here.
- **E(K).** For y² = x³ ± d² x, [i] : (x, y) ↦ (−x, iy) is defined over K, and the −1 twist is Q-isomorphic to E. So E(K) ⊇ E(Q) + [i]E(Q) + E(K)_tors with 2-power index (2P = (P + σP) + (P − σP)).
- **2-saturation over K.** This is checked exhaustively (`ellisdivisible` on every combination mod 2, replacing generators until none is divisible). It was needed: for d = 17, P + [i]P is divisible by 2.
- **The image.** It is spanned by the classes of the generators; the image has size 2^(rank_K + 2). Membership is tested by `nfroots(x² − a)` over K, with no factorisation needed.

## Checks
- **Classes with points survive.** Ten classes with known K-points are **not** killed: (1,17,15), (3,35,37), (87,83,13), (14,33,65), (15,11,61), (1,82,5), (1,97,65), (15,91,109), (7,2,3) and (22,5,13).
- **The sieve agrees.** The independent MW sieve (`mw_sieve.py`) uses two j = 1728 quotients, primary-part projections at 586 split places, and incremental moduli. On (31,82,59) it empties at modulus 2. On (1,17,15) and (10,29,21), which have points, survivors persist.
- **Bugs caught by self-checks along the way.** PARI's `ellgroup` generators need not have orders matching `cyc`, and the second basis vector needed correcting. Both are now asserted.

## Next
- Add this MW-refined descent as a funnel layer before the mirror certificate. It is cheap.
- The 8 orbits with real-s points need Chabauty/Mordell–Weil-sieve "all points are known" arguments, not emptiness.

## Iteration 5: per-Selmer-element bookkeeping
`scripts/sieve_by_element.py` maps each surviving MW coset (mod 2) to its descent datum (u1, ui) through the Kummer classes. `scripts/mirror_points.py` lists the points on all 9 mirrors, including Im s < 0; this corrects an earlier map that missed half of them.

**Result for the 8 point orbits ≤ 150.**
- In **every Selmer element that survives**, exactly one known degenerate point (up to the obvious symmetries) is present. The Selmer elements without a point are all killed:
  - (14,33,65): elements with u1 ∈ {(56,∓7), (1,8), (−1,8)} are not in the E_B Kummer image.
  - (1,82,5): the 4 point-free elements (ui ∈ {(1,1), (41,41), (−1,1), (−41,41)}) lie in the MW image but die in the sieve at modulus 4. The 4 elements with points keep 16 → 128 cosets up to modulus 240.
  - The other six orbits have Selmer size 4 and 4 points, one per element.
- So the 2-descent plus the MW sieve is **sharp** on these orbits. What remains is exactly the "only the known points" question on each element's covering curve. That is a Chabauty/Mordell–Weil-sieve problem of the classical kind (cf. Bruin–Stoll).

**New orbits from the 150–200 shell.**
- (77,179,37): the MW sieve empties at modulus 2, so it is **closed**.
- (1,193,143): empty at modulus 4, so it is **closed**. At modulus 2 some cosets survived locally but mapped to no Selmer element.
- (7,195,197): 4 points, s = ±14i, ±i/14.
- (33,85,157): 4 points, s = ±11i/6, ±6i/11.
- For both, all 4 Selmer elements survive the sieve to modulus 4 (32 resp. 64 cosets each). Cosets mapping to no Selmer element (label −1) are discarded. The point-to-element assignment for these two has not yet been checked one by one.

**Status.** Open orbits with entries ≤ 200: 10. In each, the descent and the sieve can no longer separate anything from the known points.

**Next.** The decisive step for these orbits is a local argument around the known points: residue-class Chabauty on the genus-5 D_c, or on a quotient with rank < genus, near each degenerate point. Alternatively, a uniform proof that a point whose residue disc lies in a degenerate (mirror) point's MW coset modulo every M must be that point.
