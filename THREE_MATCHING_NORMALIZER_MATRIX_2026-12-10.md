# The three derived-triangle normalizers as the perfect-matching matrix of the physical K4

**Date:** 2026-12-10  
**Scope:** exact crosslink of M-75–M-79, M-22, M-31, and the M-82 product-triangle refinement. This is a structural synthesis of existing gcd identities, not a new cuboid obstruction.

## 1. The K4 viewpoint

Take the four physical vertices (A,B,C,D), and label the six pairwise-coprime gcd atoms by the six edges:
[
u=AC,quad v=AB,quad e=BC,quad q_A=AD,quad q_B=BD,quad q_C=CD,
]
where each label means the corresponding gcd. The three perfect matchings of this (K_4) are
[
mathcal M_A={e,q_A}={BC,AD},quad
mathcal M_B={u,q_B}={AC,BD},quad
mathcal M_C={v,q_C}={AB,CD}.
]
These are exactly the leg pairs of the three derived right triangles:
[
(AD,BC,EF),quad (BD,AC,EG),quad (CD,AB,FG).
]
Their product identities are
[
(EF)^2=(AD)^2+(BC)^2,quad
(EG)^2=(BD)^2+(AC)^2,quad
(FG)^2=(CD)^2+(AB)^2.
]
The first is the product-diagonal identity used by M-54/M-82; the other two are its cyclic companions.

## 2. Each primitive normalizer is the complementary four-cycle

Let
[
K_A=gcd(AD,BC),quad K_B=gcd(BD,AC),quad K_C=gcd(CD,AB).
]
The exact formulas already proved in the derived-triangle gcd crosswalk are
[
K_A=uvq_Bq_C,qquad K_B=veq_Aq_C,qquad K_C=ueq_Aq_B.
]
Thus (K_i) is the product of the four K4 edges complementary to the matching (mathcal M_i). In particular, the normalized triples
[
left(rac{AD}{K_A},rac{BC}{K_A},rac{EF}{K_A}ight),quad
left(rac{BD}{K_B},rac{AC}{K_B},rac{EG}{K_B}ight),quad
left(rac{CD}{K_C},rac{AB}{K_C},rac{FG}{K_C}ight)
]
are primitive integer Pythagorean triples.

The pairwise intersections of the normalizers recover the *third* matching:
[
gcd(K_A,K_B)=vq_C,quad
gcd(K_A,K_C)=uq_B,quad
gcd(K_B,K_C)=eq_A.
]
Each pair on the right is a perfect matching of the physical K4. This is a useful duality: the three triangle normalizers are complementary four-cycles, while their pairwise gcds are the three omitted matchings.

Every physical atom occurs in exactly two of (K_A,K_B,K_C). Hence
[
oxed{K_AK_BK_C=(uveq_Aq_Bq_C)^2.}
]
This is the integer-level source of the square product, not just a squareclass coincidence.

## 3. The normalizer observation matrix is already in the physical row space

Order the atom parity vector as
[
x=(u,v,e,q_A,q_B,q_C)^Tinmathbb F_2^6.
]
The three physical length-incidence rows are
[
a=u+v+q_A,quad b=v+e+q_B,quad c=u+e+q_C.
]
The three derived-triangle normalizer rows are
[
k_A=u+v+q_B+q_C,quad
k_B=v+e+q_A+q_C,quad
k_C=u+e+q_A+q_B.
]
Directly,
[
oxed{k_A=b+c,qquad k_B=a+c,qquad k_C=a+b.}
]
Equivalently, with rows in the stated atom order,
[
M_K=
egin{pmatrix}
1&1&0&0&1&1\
0&1&1&1&0&1\
1&0&1&1&1&0
end{pmatrix}.
]
The matrix has rank two over (mathbb F_2), its three rows sum to zero, and
[
operatorname{row}(M_K)subseteqoperatorname{row}(M_{m physical}).
]
Therefore adding all three derived-triangle gcd-normalizer parities to the physical A/B/C incidence observations adds **zero** rank. This is consistent with M-77: the six-observation decoder is minimal, and the derived-triangle character rows are redundant observations of the same six atoms.

The square identity (K_AK_BK_C=K_0^2), where (K_0=uveq_Aq_Bq_C), is the multiplicative lift of the F2 row relation (k_A+k_B+k_C=0).

## 4. Crossed visibility: how the three matchings meet Kummer and E1

The Kummer dual-(K_4) correspondence of M-31 labels the potentially nonzero sum-edge state by
[
vmapsto BE,quad emapsto BG,quad
q_Amapsto GD,quad q_Bmapsto BD,quad q_Cmapsto ED,
]
while (u) gives zero sum-edge parity. Thus the three physical matching pairs map to
[
mathcal M_A={e,q_A}mapsto{BG,GD},quad
mathcal M_B={u,q_B}mapsto{0,BD},quad
mathcal M_C={v,q_C}mapsto{BE,ED}.
]
This makes the asymmetry visible: the (A)-matching consists of two Kummer-visible atoms; the (B)-matching pairs one Kummer-invisible atom with one visible atom; the (C)-matching consists of two visible atoms. This is a support-label correspondence only; it does not assert that the two edge states occur simultaneously at one prime.

The E1 decomposition of M-79 has a different partition:
- (q_A) is in an exclusive signed Gaussian channel;
- (q_B,q_C) form the common content (H=gcd(R,L));
- (e) is E1-invisible;
- (u,v) split according to their membership in the master gcd (g).

The matching description packages that asymmetry:
- (K_A=uvH), the normalizer of the M-82 product triangle;
- (K_B=veq_Aq_C) contains (q_C) from the common-content pair and (q_A) from the exclusive signed layer;
- (K_C=ueq_Aq_B) contains (q_B) from the common-content pair and the same (q_A) signed atom.

Thus the E1 common-content atoms are separated across the two normalizers (K_B,K_C), but both lie in (K_A). The product (K_AK_BK_C) then squares every physical atom exactly once per two normalizers.

## 5. The congruent-number connection

Each derived triangle has area
[
rac{ADcdot BC}{2}
=rac{BDcdot AC}{2}
=rac{CDcdot AB}{2}
=rac{ABCD}{2}.
]
After primitive normalization, the three integer triangle areas are
[
rac{ABCD}{2K_A^2},quad
rac{ABCD}{2K_B^2},quad
rac{ABCD}{2K_C^2}.
]
They therefore have the same squarefree class
[
[N]=[ABCD/2].
]
The normalizer square-product identity is precisely what makes the product of the three half-angle classes equal to ([N]), as in M-13/M-76. This note does not create a fourth congruent-number condition: it identifies the same three classes with the three perfect matchings of the physical K4.

## 6. What is and is not new

The three derived triangles, their exact gcd formulas, the common area, and the square product (K_AK_BK_C=K_0^2) are already present in the repository's derived-triangle notes. The present contribution is the explicit perfect-matching/complementary-four-cycle organization and its matrix-level composition with the M-22/M-77 decoder, M-31 dual Kummer edges, and M-79 E1 visibility layers.

No absolute novelty or priority claim is made. The literature audit already records the classical derived-triangle lineage; a broader literature search would be needed to claim the K4 organization is unprecedented. No new local obstruction, Selmer obstruction, or perfect-cuboid nonexistence result follows.

## 7. Reproducibility and crosslinks

Run `python three_matching_normalizer_matrix_audit.py`. It checks the F2 row identities/ranks, the three pairwise-normalizer gcd identities and the square product for all 729 exponent patterns on six pairwise-coprime prime-power atoms. This is an algebraic consistency audit, not a proof of the cuboid gcd formulas.

Related:
- `DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md` — exact (K_i) gcd formulas and quarter-character parity.
- `THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md` — common area, half-angle classes and rank-two Kummer consequences.
- `MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md` — minimal F2 atom decoder.
- `PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md` — physical support to dual quotient K4 edge.
- `CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md` — prime-stratum Kummer/E1 visibility.
- `QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md` — M-82 on the (K_A) product triangle and E1 common content.
- `M_THEOREM_CONSOLIDATION_2026-12-10.md` — active family M-75–M-81.


## 4A. The normalizer matrix forgets exactly the matching-pair distinction

The three-bit membership signature of an atom—whether it occurs in \(K_A,K_B,K_C\)—is constant on each perfect matching:
\[
u,q_B\mapsto(1,0,1),\quad
v,q_C\mapsto(1,1,0),\quad
e,q_A\mapsto(0,1,1).
\]
Thus the normalizer system does not distinguish the two edges in any one of the three physical perfect matchings. The other local systems split these pairs:

| Matching pair | Shared normalizer signature | Genus-five sum-edge image | E1/Gaussian role |
|---|---|---|---|
| \((u,q_B)\) | \((1,0,1)\) | \(u\mapsto0,\ q_B\mapsto BD\) | \(u\) splits into master-internal/external support; \(q_B\) is common content \(H\) and selects the conjugate Gaussian composition |
| \((v,q_C)\) | \((1,1,0)\) | \(v\mapsto BE,\ q_C\mapsto ED\) | \(v\) splits into master-internal/external support; \(q_C\) is common content \(H\) and selects the direct Gaussian composition |
| \((e,q_A)\) | \((0,1,1)\) | \(e\mapsto BG,\ q_A\mapsto GD\) | \(e\) is E1-invisible; \(q_A\) is E1-exclusive and its torsion sign selects \(G_+\) or \(G_-\) |

This table is the most useful new cross-system reading of the K4 matching organization. The normalizer layer sees only the three matching classes; the sparse Kummer layer and the Gaussian/E1 layer resolve different distinctions inside those classes. In particular, \(u\) and \(q_B\) have the same normalizer signature but different Kummer images; \(e\) and \(q_A\) have the same normalizer signature but different E1 roles. The combined observation systems are therefore strictly richer than the three normalizer bits.

The table is a composition of M-31, M-49/M-50, M-53, and M-79. It does not say that both atoms in a matching divide a given normalizer prime-by-prime at once; it records the formal atom-coordinate incidence signatures.

## Three-triangle torsion star-code crosslink

`THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` extends the first-triangle M-82 leg/index dictionary to all three primitive matching triangles. For p|N in the all-odd rank-two T branch, the unique nonunit t_i determines one p-divisible leg in each triangle; the three positions form the A-, B-, C-, or D-star of the physical K4. The t2 and t3 patterns are fixed B/C stars; t1 splits into A/D stars according to the q_A valuation leader. The q_B/q_C rows rely on M-82's exact equality d=v_p(q_i). This is a cross-family corollary, not an additional obstruction.

## Weighted valuation decoder crosslink (M-83)

The matching normalizers yield not just a binary incidence matrix but exact p-adic leg weights. On a two-vertex support edge, the unique sum-leg among the three legs incident to the valuation leader identifies that physical matching edge; the two remaining weights are the endpoint gap. The weighted star therefore refines the rank-two normalizer parity system without adding a new binary row. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.


## 7. Legacy twists and quarter-character normal form (M-97/M-100)

The three pairwise gcds of the derived-triangle normalizers are the physical opposite-edge classes:
\[
\gcd(K_A,K_B)=vq_C=Y,\quad
\gcd(K_A,K_C)=uq_B=X,\quad
\gcd(K_B,K_C)=eq_A=Z.
\]
M-97 therefore identifies the legacy twist triple with these three pairwise normalizer intersections:
\[
(c_1,c_2,c_3)=(2^\epsilon Z,Y,X).
\]
M-100 then gives the quarter-character classes as
\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3),
\quad [W_AW_BW_C]=[2].
\]
Thus the legacy Gaussian twists, the pairwise intersections of the three normalizers, and the quarter-character products are three coordinate descriptions of the same matching structure. No E1 or Selmer obstruction follows.
