# The torsion-index star code across the three primitive derived triangles

**Date:** 2026-12-10  
**Scope:** exact local corollary of the physical support-to-torsion theorem, the three matching-derived primitive triangles, and the q_B/q_C normalization refinement. This is not a new overarching theorem family and not a global perfect-cuboid obstruction.

## 1. Three primitive triangles, one common area class

Write
\[
T_A=\left(\frac{AD}{K_A},\frac{BC}{K_A},\frac{EF}{K_A}\right),\quad
T_B=\left(\frac{BD}{K_B},\frac{AC}{K_B},\frac{EG}{K_B}\right),\quad
T_C=\left(\frac{CD}{K_C},\frac{AB}{K_C},\frac{FG}{K_C}\right),
\]
where
\[
K_A=uvq_Bq_C,\qquad K_B=veq_Aq_C,\qquad K_C=ueq_Aq_B.
\]
Each is a primitive integer Pythagorean triangle. Their areas have the same squarefree class
\[
[N]=[ABCD/2].
\]
This is the M-76 / three-matching construction.

The six ordered leg positions will be denoted
\[
(T_A^1,T_A^2)=(AD/K_A,BC/K_A),\quad
(T_B^1,T_B^2)=(BD/K_B,AC/K_B),\quad
(T_C^1,T_C^2)=(CD/K_C,AB/K_C).
\]

## 2. Star-code theorem

Assume a hypothetical primitive perfect cuboid and the all-odd rank-two Kummer-T branch. Let p be an odd prime dividing N, and write r_X=v_p(X). Then p divides exactly one leg of each of T_A,T_B,T_C. Moreover, the three selected legs form a three-edge star in the physical K_4 on (A,B,C,D), and the star center is determined by the unique nonunit torsion parameter:

| Unique nonunit | Additional condition | p-divisible normalized legs | Star center |
|---|---|---|---|
| t_1 | r_A>r_D | AD/K_A, AC/K_B, AB/K_C | A |
| t_1 | r_D>r_A | AD/K_A, BD/K_B, CD/K_C | D |
| t_2 | — | BC/K_A, BD/K_B, AB/K_C | B |
| t_3 | — | BC/K_A, AC/K_B, CD/K_C | C |

The two t_1 rows are exhaustive: t_1 support is on u-in, v-in, q_A, or singleton A; in the q_A case r_A and r_D are unequal because r_A+r_D is odd. On all other t_1 strata r_D=0<r_A.

Equivalently, the six-leg binary incidence pattern is one of four weight-three star codewords:
\[
\begin{aligned}
A &: (1,0,\ 0,1,\ 0,1),\\
D &: (1,0,\ 1,0,\ 1,0),\\
B &: (0,1,\ 1,0,\ 0,1),\\
C &: (0,1,\ 0,1,\ 1,0),
\end{aligned}
\]
where coordinates are ordered (T_A^1,T_A^2,T_B^1,T_B^2,T_C^1,T_C^2).

Thus the torsion index has a geometric interpretation across all three matching triangles: t_2 and t_3 identify the B- and C-stars, while t_1 identifies the A- or D-star according to the valuation leader on q_A.

## 2A. The star code is the cut space of the physical K4

The six normalized-leg positions are exactly the six physical K4 edges in the order
\[
(AD,BC,BD,AC,CD,AB).
\]
In this edge order, the four star vectors are the rows of the vertex-edge incidence matrix over \(\mathbb F_2\):
\[
B_{K_4}=
\begin{pmatrix}
1&0&0&1&0&1\\
0&1&1&0&0&1\\
0&1&0&1&1&0\\
1&0&1&0&1&0
\end{pmatrix},
\]
with rows A,B,C,D. Its rank is 3; the four rows sum to zero because every edge has two endpoints. Hence their span is precisely the three-dimensional cut space of K4. Its orthogonal complement is the three-dimensional cycle space, the same graph-theoretic space that appears in the repository's gcd-atom cycle/cut synthesis.

This is a useful exact bridge, but the two six-bit vectors must not be conflated: the old atom vector records which pairwise gcd atom contains p, while the new star vector records which normalized legs contain p after the three matching normalizations. The new theorem says the latter vector is always one of the four weight-three vertex cuts in the stated T branch. In this sense, the torsion index selects a prime-local cut, not merely a row in an unrelated lookup table.

## 3. Proof by support strata

For any prime p, the valuations of the six unnormalized legs are
\[
(a+d,\ b+c,\ b+d,\ a+c,\ c+d,\ a+b),
\]
where (a,b,c,d)=(r_A,r_B,r_C,r_D). The normalizer valuations are the minima in the three pairs:
\[
v_p(K_A)=\min(a+d,b+c),\quad
v_p(K_B)=\min(b+d,a+c),\quad
v_p(K_C)=\min(c+d,a+b).
\]
Subtracting these minima gives the six normalized-leg valuations.

The allowed support strata for odd p|N in the all-odd T branch are exactly those in M-23–M-25. The following table records the positive normalized-leg positions; an entry such as (1,2,2) means the first leg of T_A, the second of T_B, and the second of T_C.

| Physical support | Valuation condition | Unique nonunit | Positive leg positions |
|---|---|---|---|
| u=(A,C) | a>c | t_1 | (1,2,2) |
| u=(A,C) | c>a | t_3 | (2,2,1) |
| v=(A,B) | a>b | t_1 | (1,2,2) |
| v=(A,B) | b>a | t_2 | (2,1,2) |
| e=(B,C) | b>c | t_2 | (2,1,2) |
| e=(B,C) | c>b | t_3 | (2,2,1) |
| q_A=(A,D) | a>d | t_1 | (1,2,2) |
| q_A=(A,D) | d>a | t_1 | (1,1,1) |
| q_B=(B,D) | d=v_p(q_B)\le b | t_2 | (2,1,2) |
| q_C=(C,D) | d=v_p(q_C)\le c | t_3 | (2,2,1) |
| only A | a>0 | t_1 | (1,2,2) |
| only B | b>0 | t_2 | (2,1,2) |
| only C | c>0 | t_3 | (2,2,1) |

For u,v,e, the endpoint inequalities follow from M-18 because p|N makes the sum of the two positive endpoint valuations odd. For q_A, a+d is odd. For q_B and q_C, the additional inequalities d\le b and d\le c are the M-82/M-25 conclusion v_p(D)=v_p(q_i) on these strata; p|N then makes them strict. Singleton supports are immediate.

The star table follows by substituting each row into the six leg valuations and subtracting the three pairwise minima. The q_B/q_C rows are the only ones where the M-82 equality d=v_p(q_i) is essential. Without it, the T_A/T_B/T_C leg pattern need not be the stated T-branch pattern.

## 4. Why this is a useful new crosslink

This result sharpens the M-82 statement, which identifies the torsion index with one of the two legs of T_A alone:
\[
p\mid AD/K_A\iff t_1\text{ is selected},\qquad
p\mid BC/K_A\iff t_2\text{ or }t_3\text{ is selected}.
\]
The other two matching triangles separate t_2 from t_3 and resolve the q_A ambiguity in t_1:
- t_2 is exactly the B-star (BC,BD,AB);
- t_3 is exactly the C-star (BC,AC,CD);
- t_1 is the A-star or D-star, with the center determined by comparing r_A and r_D.

It also links three different objects that had previously been tabulated separately:
1. the unique nonunit half-angle coordinate;
2. the three perfect matchings of the physical K_4;
3. the six normalized legs of the three primitive congruent-number triangles.

The four stars are the four vertex-stars of the same physical K_4. The prime-local torsion state is therefore encoded as a weight-three codeword in the six-leg incidence space. The three triangles do not merely share a squarefree area class; their *leg positions* jointly recover the torsion-index label.

## 5. What this does not prove

- The result is restricted to odd p|N in the all-odd rank-two Kummer-T branch.
- It does not determine the sign of v_p(t_i), which still requires the Gaussian orientation character.
- It does not give a new Selmer obstruction, a height bound, or a global nonexistence result.
- It does not assert that arbitrary formal star patterns are globally realizable.
- No absolute literature-priority claim is made. The note records a repository-level synthesis; novelty outside the repository requires a targeted literature search.

## 6. Reproducibility

Run `python three_triangle_torsion_star_audit.py`. The audit enumerates all positive valuation patterns up to a fixed bound in each permitted support stratum, imposes the parity and M-82 q_B/q_C hypotheses, and verifies that the six normalized-leg valuation positions are exactly the predicted star codeword. This is a finite algebraic regression audit; the universal statement is proved by the support-stratum calculation above.

## 7. Crosslinks

- `THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md` — three matchings, complementary four-cycle normalizers, and their F2 observation rows.
- `TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md` — M-23 support-to-index restrictions.
- `ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md` and `DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md` — M-24/M-25 index selection.
- `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md` — M-32 exact weights.
- `THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md` — common squarefree area and half-angle classes.
- `QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md` — M-82 equality on q_B/q_C primes in N.
- `CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md` — complementary Kummer/E1 visibility table.
- `M_THEOREM_CONSOLIDATION_2026-12-10.md` — M-76/M-78/M-79 family map.


## Generalization: valuation-leader theorem without the T-branch hypothesis

The geometric star statement above now has a stronger, branch-independent form. For every odd p|N in any hypothetical primitive perfect cuboid, the three matching-triangle normalized legs divisible by p form the star at the unique vertex maximizing v_p among A,B,C,D. This follows from pairwise coprimality of the six physical gcd atoms and the oddness of v_p(ABCD/2); the T-branch assumptions are used only to label the star center by t1,t2,t3. See `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md` for the full statement, proof, singleton-D case, and finite audit. The original T-branch table remains the torsion-index refinement.

## Weighted star crosslink (M-83)

The star code is not only binary. The three positive normalized-leg valuations carry the profile (r+s, |r-s|, |r-s|) on a two-vertex atom support, with the sum on the supporting physical edge, and (r,r,r) on singleton support. This recovers the support atom and endpoint valuations before invoking the T-branch torsion label. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.
