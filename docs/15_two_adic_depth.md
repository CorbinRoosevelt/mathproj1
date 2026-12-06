# 15. The 2-adic depth of near-cuboids: the problem lives at exactly level 8

Dec 6, 2026, ~2:10 PM MST. Script: `scripts/experiments/nearcuboid_depth.gp`.

## Idea tested (a "random but not ruled out" attempt)
Suppose every near-cuboid (Euler brick, Colman-type point) had 2-adic congruence depth *exactly* d, while
a perfect cuboid over Q could be shown to need depth > d. Then a uniform obstruction at the
**fixed prime 2** would finish the problem. This is not a twist condition, so barrier B1 does not apply.
**Uniform statement aimed at:** near-cuboid pairs (E_s, E_{s'}) have depth exactly d for one universal d.

## A lemma that changes the old data (elementary; folklore)
Let E, E′ have full 4-torsion over a number field F, and let P be a good prime of F.
- Frob_P acts on T₂ by M = I + 4N, so
  - a_P = tr M = 2 + 4 tr N, and
  - N(P) = det M = 1 + 4 tr N + 16 det N.
- Hence **a_P = N(P) + 1 − 16 det N.** In particular a_P ≡ a′_P (mod 16) for *every* such pair.
  The old "16-congruence" evidence (docs/08 LS1, §6; docs/09) was therefore **vacuous**.
- If E[8] ≅ E′[8] as G_F-modules, conjugation preserves det(N mod 2), so **a_P ≡ a′_P (mod 32)**.
  - No sign ± can occur: a quadratic twist χ with χ(P) = −1 would break M ≡ I (mod 4).
- If E[16] ≅ E′[16], then det N ≡ det N′ (mod 4), so **a_P ≡ a′_P (mod 64)**.

Trace depth v₂(a_P − a′_P) is therefore 4 for generic pairs, ≥ 5 under an 8-congruence and ≥ 6
under a 16-congruence. These are genuine tests.

## Data (primes p ≡ 1 mod 4 split completely in F = Q(i, √D, C), both signs of √D)
s = l(B + Ci), s′ = l(B − Ci), l = (A + √D)/(B² + C²), D = A² + B² + C².

| pair | primes | min v₂(a − a′) | # at 5 / 6 / ≥ 7 |
|---|---|---|---|
| Colman (63, 60, √−3344), both edge orders | 1106 (p < 20000) | **5** | 446 / 282 / 378 |
| brick (44, 117, 240), all 3 orders | 1076 | **5** | 500 / 264 / 312 |
| bricks (85,132,720), (140,480,693), (160,231,792), (240,252,275), (187,1020,1584), (429,880,2340) | ≈ 470–510 each (p < 8000) | **5** each | — |
| controls: s, t ∈ Q(i) unrelated (3 pairs) | ≈ 1120 | **4** | — |

- **Every near-cuboid has depth exactly 5**: compatibly 8-congruent, and *not* 16-congruent (the mod-64
  test fails at hundreds of primes).
- **Source of the old "depth exactly 4".** LS1 used Colman's s = 30 ∓ 2√209 over Q(√209) at *all*
  split primes, with ±.
  - At p ≡ 1 (mod 4) the minimum is 5.
  - At p ≡ 3 (mod 4) it is 4 (206 primes). There E[4] is not rational and the congruence holds only over
    F(i), so these primes are not evidence of anything. This is a new instance of B3 (artifact).

## Corrections to earlier files
- docs/08 §6 LS1 and "Structural by-products", and docs/09: **"Level 16 is automatic" is false.**
  - Correct statement: a cuboid over any field gives an 8-congruence (already known). The traces of
    any full-4-torsion pair agree mod 16 for trivial reasons.
  - LS1 stays killed, now more sharply: the tower stops at 8, not at 16.
- docs/14 addendum 2 assumes "E_s[16] ≅ Ē_s[16] under ψ". For near-cuboids this is false. The
  argument there (non-isogeny keeps the problem on a surface) only needs level 8 and stands with
  16 → 8.

## The new dead end (D-level)
The idea needs some 2-adic level that a perfect cuboid must reach and that near-cuboids miss. But:
- a perfect cuboid over Q, viewed over Q(i), requires exactly E[8] ≅ Ē[8]: depth ≥ 5;
- near-cuboids over every field tested reach exactly that depth, and no more.

So **near-cuboids saturate the necessary 2-adic condition exactly.** There is no higher 2-adic shadow:
- Nothing in the 2-adic tower (levels 16, 32, …) distinguishes a perfect cuboid from a near-cuboid,
  because a perfect cuboid need not reach level 16.
- Any 2-adic argument must work at level 8 itself, which is B (= X(8)×X(8)/Δ). Back to the start.

**What this says the problem is about.** The whole 2-adic content of the cuboid condition is one
level-8 congruence, and that congruence is realised over many quadratic fields. Every 2-adic depth
statement either is automatic (≤ 4), holds for all near-cuboids (= 5), or is not required (≥ 6).
The obstruction to a Q-cuboid, if any, is **not 2-adic**. It must come from the real place or from
odd primes; the latter run into B1.

## Literature check
Searched "elliptic curves congruent mod 8 full 4-torsion traces congruent mod 32" (Dec 6, 2026). Found
Chen's 8-congruent families ([arXiv:1405.6385](https://arxiv.org/abs/1405.6385)) and nothing on depth
gaps for near-cuboids. The mod-32 lemma is elementary.
