# 13. Gaussian perfect cuboids: a stronger uniform conjecture, and data

Date: Dec 6, 2026 (Idaho time).

Scripts:
- `scripts/experiments/bk_points.py` (over Q(i));
- `scripts/experiments/bq_points.py` (over Q).

## Checklist
1. **Literature** (Dec 6, 2026). An extended web search for perfect cuboids over Q(i) or the
   Gaussian integers found nothing beyond Colman's Q(√−209) example (docs/08 §5). The
   formulation below appears to be new.
2. **Not case-by-case.** The statement covers all points at once. The computation is an
   experiment testing it.
3. **Uniform statement aimed at:** the conjecture below.

## The observation
Over K = Q(i), the box variety B (coordinates s, t) is isomorphic to Stoll–Testa's surface S̄_K.
So **K-points of B off the known curves are exactly non-degenerate perfect cuboids whose 7
lengths all lie in Q(i)** ("Gaussian perfect cuboids").
- Real perfect cuboids are the special case t = s̄.
- A K-point is a pair s, t ∈ K with the same Kummer triple κ = classes of (s, s² + 1, s² − 1) in
  (K*/K*²)³.
- Equivalently, it is a pair of elliptic curves over Q(i) with full rational 4-torsion, E_s[8] ≅ E_t[8]
  compatibly with the level-4 structures.
  - By docs/12 the 8-torsion field is K(ζ₈, √s, √(s² + 1), √(s² − 1)), and the data is exactly κ.

**Gaussian cuboid conjecture (GC).** κ : P¹(Q(i)) ∖ {0, ∞, ±1, ±i} → (K*/K*²)³ is injective modulo
V4 = {s, −s, 1/s, −1/s}. Equivalently:
- B(Q(i)) lies on the 32 conics (the other known curves contribute no further Q(i)-points);
- two elliptic curves over Q(i) with full rational 4-torsion and compatibly isomorphic 8-torsion are
  isomorphic.

GC is strictly stronger than "no perfect cuboid", since it contains the case t = s̄.

## Data
**Over Q(i)** (exact Z[i] arithmetic; class function tested on 20 000 random products and squares):

| height H (s = α/β, coords of α, β ≤ H) | distinct s | multi-point buckets | non-octahedral pairs |
|---|---|---|---|
| 10 | 32 292 | 8 072 | 0 |
| 16 | 196 708 | 49 176 | 0 |
| **40** | **7 144 708** | **1 786 176** | **0** |

The previous record was height 10 (docs/08 §5).
- Buckets have average size 4.0, i.e. they are V4 orbits.
- Not even the non-V4 octahedral coincidences occur. Those would be points on the 48 genus-1
  components, whose Q(i)-points are only cusps.

**Over Q** (s, t ∈ Q; the trivial set is {±s, ±1/s}): up to height 2000 (4 866 348 fractions),
**0** nontrivial pairs.

## Where GC fails: the field matters
**Colman's Gaussian-type cuboid** (edges 63, 60, √−3344) gives s = (60 − 4√209)/2 and its
conjugate s′ = (60 + 4√209)/2. These satisfy κ(s) = κ(s′) over F = Q(i, √209), with s′ not an
octahedral image of s. So **injectivity fails over the quartic field Q(i, √209)**, and over the
fields Q(i, √d) attached to Euler bricks (real quadratic d).

GC is therefore an arithmetic statement about Q(i), not a geometric one. Bombieri–Lang predicts
finitely many points off curves over any field; GC says that number is zero over Q(i) and Q.

## Why GC is a useful reformulation
- **No twist class.** Over Q the cuboid problem needs conjugation, which twists B into a family of
  forms indexed by c. That is the twist barrier of docs/08.
- **GC concerns a single fixed surface over a single field.** B_{Q(i)} carries all of its level
  structure and needs no conjugation. A proof of GC would not have to bound c at all: it is the
  "untwisted" problem.
- **Tools that GC opens up** but that the twisted problem lacks:
  - the K-rational points of the three j = 1728 Kummer quotients, where both s and t become
    x-coordinates on the *same* twist E_χ^{(d)}(K);
  - the genus-2 quotient Y (docs/11) over K, whose rational points are pairs on the same twist
    C^{(d)} of the Bolza curve.
- **Kill test for any proof of GC.** It must fail over Q(i, √209), so it must use something true of
  Q(i) but false there. Candidates are class number 1, the unit group, and the size of 2-Selmer
  groups. Q(i, √209) has a large class group, so **class-group-based descent** is a live option,
  unlike real quadratic fields with class number 1.
  - The Euler-brick fields Q(i, √d) still need to be tested. If some Euler-brick field has class
    number 1, class-group descent is also killed.

## Next finite step
Compute the class numbers of Q(i, √d) for the fields carrying Euler bricks, together with Colman's
field Q(i, √209). If every field where GC fails has a nontrivial 2-part of its class group, the
uniform conjecture becomes:

> **GC_h.** Over a number field F ⊇ Q(i) whose class group has trivial 2-part, κ is injective
> modulo V4.

That would be a candidate Q-specific property of exactly the kind docs/09 Q3 asks for.

## Result of the next step: class groups of the failure fields (Dec 6, 2026, ~2:10 PM MST)
Scripts:
- `scripts/experiments/brick_classgroups.py` (Euler bricks with edges ≤ 20 000);
- `scripts/experiments/edgecub_all.py` (edge type, as in Colman);
- `scripts/experiments/facecub_all.py` (face-diagonal type);
- `scripts/experiments/nearcuboid_classgroups.py`.

Class groups use PARI `bnfinit`, which assumes GRH; the 2-ranks are also forced by genus theory.

| near-cuboid type (the one irrational length) | fields Q(i, √D) | with odd class number |
|---|---|---|
| body diagonal (Euler bricks) | 29 | 0 |
| edge (Colman type, D = −209, −2929, …) | 15 | 0 |
| face diagonal | 47 | 0 |

So GC fails over 91 fields plus Colman's, and **every one of them has even class number**.

**But this is very likely genus theory, not a mechanism.**
- Every D observed has ≥ 2 prime factors, e.g. 209 = 11·19, 589 = 19·31, 3826 = 2·1913.
- Genus theory for F/Q(i) then forces a nontrivial 2-part.
- A direct analysis of a point with t = σ(s) shows no class-group input:
  - κ(s) = κ(σs) gives s/σ(s) ∈ F*² with norm ±1;
  - Hilbert 90, using −1 = N(i), gives **s ∈ K*·F*²**, and the same for s² ± 1;
  - this is a pure Galois-descent condition, with no ideals involved.

**Verdict on GC_h** ("odd class number ⇒ injectivity").
- It is not refuted: no counterexample among 92 fields.
- It is unsupported by any mechanism, and plausibly an artifact of D always being composite.
- The decisive test would be a near-cuboid with D = ±p or ±2p (few ramified primes), where genus
  theory gives no 2-part. None occurs in these ranges.
- GC_h is recorded as a weak heuristic, not pursued further. **GC over Q(i)** stays the main new
  formulation of this file.

**New structural fact (Galois descent of near-cuboid points).** For any quadratic F = K(√D) and any
B-point (s, σs) over F, each of s, s² + 1, s² − 1 lies in K*·F*².
- So such a point is a K-point of a **twist of B by D-classes**, which brings back the twist barrier.
- In other words, quadratic near-cuboids are points of twists of B over K, matching the twist-barrier
  description in docs/08.
