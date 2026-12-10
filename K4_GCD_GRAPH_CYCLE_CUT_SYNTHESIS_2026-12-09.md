# The six gcd atoms as the edge set of K4: cycle space, cut space, and visibility

**Date:** 2026-12-09  
**Status:** exact reformulation of existing arithmetic identities as graph linear algebra. This is a new organizational/synthesis viewpoint, not a new cuboid obstruction and not an absolute priority claim.

## 1. The graph hidden in the six atoms

Let the four physical lengths be (A,B,C,D), where (D) is the space diagonal. The six atoms are exactly their six pairwise gcds:
[
u=gcd(A,C),quad v=gcd(A,B),quad e=gcd(B,C),
]
[
q_A=gcd(A,D),quad q_B=gcd(B,D),quad q_C=gcd(C,D).
]
Thus they are naturally the six edges of the complete graph (K_4) on vertices (A,B,C,D):
[
ACleftrightarrow u, ABleftrightarrow v, BCleftrightarrow e, 
ADleftrightarrow q_A, BDleftrightarrow q_B, CDleftrightarrow q_C.
]
The six atoms are pairwise coprime by the existing cross-gcd trident theorem.

Order the edge coordinates as ((u,v,e,q_A,q_B,q_C)). The binary vertex-edge incidence matrix is
[
M=egin{pmatrix}
1&1&0&1&0&0\
0&1&1&0&1&0\
1&0&1&0&0&1\
0&0&0&1&1&1
end{pmatrix}.
]
This is exactly the physical incidence matrix already used in the repository; the graph interpretation identifies what its rank and kernel mean.

## 2. Rank three is the connected-graph theorem

For a connected graph with (n) vertices, the unoriented incidence matrix over (mathbb F_2) has rank (n-1). Since (K_4) is connected,
[
operatorname{rank}_{mathbb F_2}M=4-1=3.
]
The kernel is the graph's cycle space, of dimension
[
|E|-|V|+1=6-4+1=3.
]
A natural cycle basis is the three triangles through (D):
[
k_A=(1,0,0,1,0,1),quad
k_B=(0,1,0,1,1,0),quad
k_C=(0,0,1,0,1,1).
]
In atom notation these are
[
[uq_Aq_C],quad[vq_Aq_B],quad[eq_Bq_C].
]
The fourth triangle (ABC), with vector ((1,1,1,0,0,0)), is their sum. Hence the three old invisible directions are not arbitrary algebraic combinations: they are the cycle classes of (K_4).

The row space of (M) is the cut space. Over (mathbb F_2), the cut and cycle spaces are orthogonal complements. This gives a clean conceptual separation:
- vertex incidence records which physical lengths contain an atom;
- cycles are the square-class parity combinations invisible to all vertex-incidence rows;
- cuts are the derived combinations visible as sums of vertex rows.

## 3. The derived-triangle characters are cuts of K4

The three derived-triangle gcd characters are
[
K_A=uvq_Bq_C,quad K_B=veq_Aq_C,quad K_C=ueq_Aq_B.
]
Their exponent vectors are
[
T_A=M_A+M_D,quad T_B=M_B+M_D,quad T_C=M_C+M_D.
]
Graphically these are the cuts separating the two-vertex sets ({A,D}), ({B,D}), and ({C,D}) from their complements. In (K_4), each such cut has four edges and is also a 4-cycle.

Their relation
[
[K_A]+[K_B]+[K_C]=0
]
is the cut-space relation among these three cuts. Thus the Beauville/derived-triangle character plane is the cut-space side of the same (K_4) graph, while the three kernel generators above are a cycle-space basis. These are orthogonal complementary spaces, not two independent sources of incidence rank.

This graph language also explains why adding the derived-triangle matrix (T) to (M) does not increase rank: its rows are cuts already in the row space of (M).

## 4. Product-only information is the star at the odd vertex

The product-only partial-coordinate selector is
[
P=egin{pmatrix}
0&1&0&0&0&0\
1&0&0&0&0&0\
0&0&0&1&0&0
end{pmatrix}.
]
It records (xleftarrow v), (yleftarrow u), (zleftarrow q_A). In graph terms, these are precisely the three edges in the star of vertex (A):
[
operatorname{Star}(A)={AB,AC,AD}.
]
The existing exact calculation
[
operatorname{rank}inom MP=5,qquad
kerinom MP=langle(0,0,1,0,1,1)angle
]
now has a direct graph explanation. Observing the full star at (A) detects the two independent cycles that meet that star; the only cycle left unobserved is the opposite triangle (BCD), with atom product (eq_Bq_C).

This is more than a mnemonic: it tells us which physical subconfiguration is invisible to the product-only projection.

## 5. E1 completion is the observation of one opposite-triangle edge

The E1 normalization has (h_i=gq_i), with (q_Amid g) and (q_B,q_C) coprime to (g). The two even-edge ratios reveal (q_B=BD) and (q_C=CD). Either one is an edge of the residual triangle (BCD), so either selector detects its cycle parity:
[
operatorname{rank}egin{pmatrix}M\P\Q_Bend{pmatrix}
=
operatorname{rank}egin{pmatrix}M\P\Q_Cend{pmatrix}=6.
]
The (q_A=AD) selector is already part of (operatorname{Star}(A)), so it leaves rank 5.

Thus the previously established rank-six E1 completion is exactly the graph statement: after observing the star at (A), one additional edge of the opposite triangle completes the edge-support reconstruction.

**Scope:** this reconstructs formal atom support over (mathbb F_2). It does not show that the E1 primitive pair has nonsquare sum, determine valuation magnitudes, or prove a cuboid obstruction.

## 6. Prime-by-prime weighted graph interpretation

For a prime (p), assign vertex weights
[
alpha=v_p(A),quadeta=v_p(B),quadgamma=v_p(C),quaddelta=v_p(D).
]
Primitivity ensures at most two of these four are positive. If (p) lies in the atom on edge (L_rL_s), then its atom exponent is (min(v_p(L_r),v_p(L_s))), while
[
v_p(ABCD)=v_p(L_r)+v_p(L_s)
=2v_p(gcd(L_r,L_s))+
|v_p(L_r)-v_p(L_s)|.
]
For odd (p), this gives
[
pmid N=operatorname{sf}(ABCD/2)
iff |v_p(L_r)-v_p(L_s)|equiv1pmod2.
]
So the physical atom is an edge label, and the squarefree invariant (N) records the parity of the *weight difference* across that edge. If (p) lies on no edge, it marks at most one vertex and its single vertex weight decides membership in (N).

This weighted-graph view separates two pieces of prime data that must not be conflated:
1. the edge/atom identity, determined by which two lengths contain (p);
2. the valuation-gap parity, which determines whether (p) occurs in (N).

## 7. New research questions generated by the graph model

1. **Edge-to-half-angle map.** In the all-odd and two-odd Kummer-T branches, each odd (pmid N) selects exactly one nonunit (t_i), and the sign of (v_p(t_i)) selects (Delta_i^-) or (Delta_i^+). Can the weighted (K_4) edge (or exceptional vertex) and its signed valuation gap determine (i) and the sign? This is the central open incidence map, now phrased as a prime-colouring problem on the six edges.
2. **A signed edge-colouring.** Can the six physical edges be assigned labels (iin{1,2,3}) and signs in a way compatible with the three (K_i) cuts, the quarter-character 2-adic orientation, and the local (p=3,5) constraints? Any proposed rule must be derived from the formulas for (t_i), not inferred from the matching count of six objects.
3. **Product-only as a rooted graph projection.** The odd edge (A) is the root vertex; (x,y,z) see its three incident gcd edges. Is there a second product-only coordinate system rooted at (B,C,) or (D), and if so does combining rooted stars recover more valuation data without assuming an E1 square condition?
4. **Local exceptional-prime colouring.** The unique 5-atom theorem marks exactly one edge of (K_4). The 3-adic torsion-T theorem marks a unique nonunit half-angle coordinate when (3mid N), while (3) cannot lie on a (q)-edge because (q)-primes are (1mod4). Can these two local colourings be compared through the graph's edge and cut structure?
5. **Beyond parity.** Replace the binary incidence matrix by a valuation-labelled integer matrix or a filtration by (p)-adic thresholds. The cycle-space calculation only sees parity; the potential obstruction likely needs the actual valuation gaps and the cancellation orders in (EFpm BC), (EGpm AC), (FGpm AB).

## 8. Novelty and verification boundary

The graph-theoretic facts (rank of a connected incidence matrix, cycle space, cut space, orthogonality) are standard. The arithmetic matrix and its rank/kernel were already in this repository. The contribution here is the explicit identification of:
- the six physical gcd atoms with the six edges of (K_4);
- the three Beauville/derived-triangle rows with three 4-edge cuts;
- the three invisible atom classes with a triangle-cycle basis;
- the product-only selector with the star at the odd vertex;
- E1 completion with observing either edge of the residual opposite triangle.

This is an exact explanatory synthesis of existing identities. It is not claimed as a new theorem in the literature, and no absolute novelty claim is made. The next mathematical advance would be a proved weighted-edge-to-half-angle rule or a counterexample to a plausible rule.


## Opposite-edge compression

The six edges also form three opposite-edge pairs: (u,q_B), (v,q_C), (e,q_A). Their product square classes X,Y,Z satisfy K_A=XY, K_B=YZ, K_C=XZ. The derived-character map is the rank-two matrix H with kernel <(1,1,1)>, so it loses the common twist. This quotient kernel is not the K4 cycle-space kernel described above. See OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md for the exact factorization T=HO and the remaining p-adic question.


## Joint-view refinement

The residual M-19 cycle is the triangle B-C-D. The opposite-edge matrix O observes pairings (u,q_B), (v,q_C), (e,q_A). Appending O to M+P kills the residual cycle and in fact makes the six-column map injective. This gives a direct graph explanation of M-21: the odd-root star and two opposite-edge pairing parities distinguish all six edge labels. See JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md. This remains a parity-level statement, not a weighted prime-to-Kummer theorem.


## Minimal rooted-star decoder (M-22)

The product-only data reveal two edges of the A-star, u=AC and v=AB. The A-incidence parity then reveals AD=q_A. One opposite-edge parity u+q_B reveals BD. The B-incidence parity then reveals BC=e, and C-incidence reveals CD=q_C. Thus the minimal decoder is a rooted propagation around K4: two known star edges plus A,B,C vertex incidences and one opposite-edge pair suffice. Exact inverse: see MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md. This is an F2 support decoder only.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## Weighted K4 orientation induced by the all-odd T branch (M-25)

For each odd \(p\mid N\), the unique torsion index selects a vertex of the ordinary triangle \(A,B,C\). On an ordinary atom edge \(AB,AC,BC\), M-24 orients the edge toward the endpoint with larger \(p\)-adic valuation. On a diagonal atom edge \(AD,BD,CD\), M-25 orients it toward \(A,B,C\), respectively. A prime supported only at \(D\) is impossible. Thus the all-odd T branch gives a prime-dependent orientation of the K4 support graph, and the selected vertex is precisely the index of the unique nonunit \(t_i\). The six-observation F2 decoder recovers the edge support, while valuation magnitudes orient the ordinary triangle; parity data alone do not orient it. This yields the pairwise-coprime factorization \(N_{\rm odd}=N_1N_2N_3\) with \(N_1\mid A,N_2\mid B,N_3\mid C\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.


## Genus-five Kummer crosslink (M-26)

The master-tuple coordinates map exactly to Cipollini's genus-five curve by \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\). The three pairwise split elliptic quotients and the fourth three-factor quotient carry four explicit points that are all doubles; their Kummer images are trivial and their halves are correlated. M-25's \(N_i\)-partition becomes \(N_1\mid U_1U/g,\ N_2\mid V_1U/g,\ N_3\mid U_1V/g\). The atom-divisor pullback to the four elliptic halves remains open. See GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md.


## A second K4 from genus-five half-points (M-27/M-28)

The original K4 has vertices `(A,B,C,D)` and gcd-atom edges. The genus-five half-point K4 has vertices `(B,E,G,D)` and sum edges `(B+E,B+G,B+D,E+G,E+D,G+D)`. Five sum/difference products are squares and the `EG` product is `A^2-C^2`. M-28 computes local sum-parity fingerprints from the original atom strata and the rank-5 half-Kummer incidence map. This is a two-layer graph comparison, not an isomorphism or an atom-divisor equality.


## M-29 fourth-face completion

The genus-five sum K4 is now fully accounted for: the first three elliptic quotients see the three faces containing `B`, while `E_Sigma` sees the remaining face `(EG,ED,GD)`. M-29 proves that this fourth face adds no F2 rank to the existing rank-5 map. This is a second K4 layer, not the original physical gcd graph.


## M-30: incidence between the two K4 layers

M-30 links the physical gcd K4 to the genus-five sum K4 at each odd prime in the all-odd rank-two T branch. A physical atom can select one sum edge; if its parity bit is nonzero, precisely the two triangular faces containing that sum edge carry nontrivial half-Kummer vectors. In particular the three diagonal atoms map to `q_A→GD`, `q_B→BD`, `q_C→ED`. This is a local incidence map, not an isomorphism of the two graphs.


## M-31 dual quotient K4

M-31 identifies a dual K4 whose vertices are the four genus-five elliptic quotient halves. A physical prime support in `v,e,q_A,q_B,q_C` or singleton `B` selects exactly one dual edge when its M-28 sum-parity bit is nonzero. The remaining support strata give the zero state. This dual K4 is distinct from the physical gcd K4 and the sum K4.


## Prime-local torsion star code as the K4 cut space

`THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` identifies the six normalized-leg divisibility positions across the three matching triangles with the six edges of the physical K4. For every odd p|N in the all-odd rank-two T branch, the selected positions are exactly one vertex-star, i.e. one of the four weight-three rows of the K4 vertex-edge incidence matrix. These rows span the rank-three cut space and are orthogonal to the rank-three cycle space discussed above. Do not identify this new normalized-leg bit vector with the original atom-support vector: they share the K4 edge labels but encode different arithmetic data.

## Weighted cut-code refinement (M-83)

The valuation-leader star selects one of the four vertex cuts, but its three positive edge coordinates have exact weights: for an atom-supported edge XY they are (r_X+r_Y, |r_X-r_Y|, |r_X-r_Y|), with the sum on XY; for singleton support they are (r,r,r). This is a weighted lift of the cut-code word and a valuation-level complement to the F2 atom decoder. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.

## S4 representation crosslink (M-84)

Stoll–Testa's geometric S4 action permutes the four square-coordinate labels (A^2,B^2,C^2,-D^2), whose six pair sums are indexed by the six edges of K4. Those edge labels are exactly the six physical gcd atoms. Transporting this S4 edge-permutation action through M-22 gives the explicit matrices in S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md. This is a geometric representation crosswalk only; it does not assert preservation of positive integral cuboids.
