# The atom-visibility matrix: the residual square-class direction

**Date:** 2026-12-09  
**Status:** exact finite-dimensional linear-algebra synthesis over \(\mathbb F_2\). This combines the physical six-atom incidence, product-only partial-coordinate support, and master-tuple E1 gcd selectors. It is not a cuboid obstruction and makes no absolute novelty claim.

## 1. Setup and the three matrices

Order the six pairwise-coprime physical gcd atoms as
\[
(u,v,e,q_A,q_B,q_C),
\]
where
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
The physical length-incidence matrix, with rows \(A,B,C,D\), is
\[
M=
\begin{pmatrix}
1&1&0&1&0&0\\
0&1&1&0&1&0\\
1&0&1&0&0&1\\
0&0&0&1&1&1
\end{pmatrix}.
\]
The derived-triangle character matrix is
\[
T=
\begin{pmatrix}
1&1&0&0&1&1\\
0&1&1&1&0&1\\
1&0&1&1&1&0
\end{pmatrix}.
\]
Its rows satisfy
\[
T_A=M_A+M_D,\quad T_B=M_B+M_D,\quad T_C=M_C+M_D.
\]
Thus \(T\) adds no row-space dimension to \(M\).

The product-only normal form has \(x=E-B,\ y=F-C,\ z=D-G\), and the one-partial-coordinate theorem gives
\[
\gcd(x,A^2/x)=v,\quad
\gcd(y,A^2/y)=u,\quad
\gcd(z,A^2/z)=q_A.
\]
Encode only the possible partial-coordinate selector—not the actual valuation—by
\[
P=
\begin{pmatrix}
0&1&0&0&0&0\\
1&0&0&0&0&0\\
0&0&0&1&0&0
\end{pmatrix}.
\]

## 2. Exact rank and kernel

All calculations are over \(\mathbb F_2\). Direct elimination gives
\[
\operatorname{rank}(M)=3,\quad
\operatorname{rank}(T)=2,\quad
\operatorname{rank}\binom MT=3,
\]
and
\[
\boxed{\operatorname{rank}\begin{pmatrix}M\\P\end{pmatrix}=5.}
\]
A basis of \(\ker(M)\) is
\[
k_1=(1,0,0,1,0,1),\quad
k_2=(0,1,0,1,1,0),\quad
k_3=(0,0,1,0,1,1).
\]
The selector acts by
\[
Pk_1=(0,1,1),\quad Pk_2=(1,0,1),\quad Pk_3=(0,0,0).
\]
Therefore
\[
\boxed{
\ker\begin{pmatrix}M\\P\end{pmatrix}
=\langle(0,0,1,0,1,1)\rangle
=\langle[e q_Bq_C]\rangle.
}
\]
The residual direction has a meaningful physical interpretation: it is the common factor of the two even edges multiplied by the two E1 cross-gcds attached to the even edges.

The derived-triangle character rows do not remove this direction, because they already lie in the row space of \(M\). Their non-\(2^k\)-square and quarter-character properties are additional arithmetic input, not extra incidence rows.

## 3. E1 completion: one even-edge orientation is enough

For the master tuple, the three E1 normalization gcds satisfy
\[
h_A=gq_A,\qquad h_B=gq_B,\qquad h_C=gq_C,
\]
with \(q_A\mid g\) and \(\gcd(g,q_B)=\gcd(g,q_C)=1\). Thus the normalized ratios \(h_i/g\) record the corresponding \(q_i\).

Let
\[
Q_A=(0,0,0,1,0,0),\quad
Q_B=(0,0,0,0,1,0),\quad
Q_C=(0,0,0,0,0,1).
\]
Because the residual kernel vector has nonzero \(q_B\) and \(q_C\) coordinates but zero \(q_A\) coordinate,
\[
\boxed{
\operatorname{rank}\begin{pmatrix}M\\P\\Q_B\end{pmatrix}
=\operatorname{rank}\begin{pmatrix}M\\P\\Q_C\end{pmatrix}=6,
}
\]
whereas
\[
\operatorname{rank}\begin{pmatrix}M\\P\\Q_A\end{pmatrix}=5.
\]
Hence either even-edge E1 orientation completes the six-atom formal support reconstruction; the odd-edge E1 orientation alone does not.

This is a precise linear-algebra interpretation of the asymmetry in the master-tuple gcd split. It does **not** show that the numerical E1 square condition is impossible, that the recovered class has a forbidden value, or that the E1 conjecture holds.

## 4. Prime-local fingerprints

### Prime 3

Every prime divisor of any \(q\)-atom is \(1\bmod4\). Therefore
\[
3\nmid q_Aq_Bq_C,\qquad
3\mid e q_Bq_C\iff3\mid e.
\]
So the residual class detects the \(e\)-orientation at 3. It does not yet determine which half-angle parameter receives 3.

### Prime 5

Exactly one of the six atoms contains 5. The residual class has odd 5-adic valuation exactly when that atom is \(e,q_B,\) or \(q_C\). The E1 signature theorem gives the following refinement:
| Unique 5-atom | E1 signature \((v_5(h_A),v_5(h_B),v_5(h_C))\) | Residual valuation parity |
|---|---|---:|
| \(u\) or \(v\) | \((r,r,r)\) | 0 |
| \(e\) | \((r,r,r)\) | 1 |
| \(q_A\) | \((r+a,r,r)\), \(a\ge1\) | 0 |
| \(q_B\) | \((0,b,0)\), \(b\ge1\) | 1 |
| \(q_C\) | \((0,0,c)\), \(c\ge1\) | 1 |

Here \(r\ge0\). The residual class separates \(e\) from \(u,v\), which can have the same E1 valuation signature.

## 5. Cross-program interpretation and next theorem target

The six atoms have three distinct roles:
1. \(M\) records physical support in \(A,B,C,D\).
2. \(P\) records which product-only coordinate can have an intermediate valuation.
3. \(Q_B\) or \(Q_C\) records one even-edge E1 cross-gcd and completes the support data.

The remaining unresolved map is
\[
\text{atom}(p)\longrightarrow
(v_p(L_r),v_p(L_s))\longrightarrow
i(p)\longrightarrow
\operatorname{sgn}v_p(t_{i(p)})\longrightarrow
\Delta_{i(p)}^\pm.
\]
M-18 determines whether an odd prime enters \(N=\operatorname{sf}(ABCD/2)\) from physical valuation gaps. The Kummer-T local theorem says exactly one half-angle parameter has nonzero valuation for each odd \(p\mid N\), and its sign chooses a signed pair factor. M-19 identifies the residual physical atom direction but does not yet join these two allocations.

The first tests should be \(p=3,5\):
- at 3, distinguish \(e\) from \(u,v\) and from no-atom support;
- at 5, combine the unique-atom theorem with the four allowed E1 signatures;
- then compare the result with \(d_{++},d_{--},d_{+-},d_{-+}\) and the signed \(\Delta_i^\pm\).

This is a theorem target, not a finite-sample conjecture promoted to proof.

## 6. Scope and dependencies

- Physical six-atom identities and valuation support: M-16, M-18.
- Derived-triangle gcd characters: DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md.
- Product-only partial-coordinate support: CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md.
- Master-tuple E1 gcd split: MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md.
- Unique 5-atom and E1 valuation signatures: E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md.
- Kummer-T allocation and signed factors: TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md and TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md.
- Repository-wide graph: SECOND_GENERATION_CROSSLINK_MATRIX_2026-12-09.md.

The matrix ranks and kernels are exact finite-dimensional calculations. The product-only selector records possible partial-coordinate support, not actual valuations. External Beauville formalizations were inspected but not rebuilt locally. No perfect cuboid is constructed or excluded.


## Graph-theoretic crosslink

See [K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md](K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md): the six gcd atoms are the edges of (K_4). This note's incidence/character/selector data can be read as cycle-space, cut-space, star-at-(A), or residual-triangle data as specified there. The graph interpretation is support-level and does not upgrade this note's result into a global cuboid obstruction.


## 7. Minimal reconstruction basis (M-22)

The residual B-C-D triangle is killed by a single opposite-edge parity O_1=u+q_B once u and v are already visible. Together with the three physical A,B,C incidence rows, the six observations form an invertible 6x6 matrix. The explicit inverse and audit are in MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md. This sharpens the full-stack rank statement without changing the valuation-level open problem.


## New downstream support filter (M-23)

Once six-atom support is reconstructed, the rationalized torsion identities give an index filter: a prime in u=(A,C) cannot make t2 nonunit; in v=(A,B) it cannot make t3 nonunit; in e=(B,C) it cannot make t1 nonunit. A q-atom is incident to D, which occurs in all three rationalized numerators, so this coarse filter leaves all three indices possible. This is more information than the previous statement that the atom-to-index map was wholly open, but it does not determine the index. Weighted sum/difference valuations remain necessary. See TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md.


## Weighted torsion-index crosslink (M-24)

The F2 visibility/reconstruction matrices recover atom *parities*, not valuation magnitudes. M-24 adds a separate weighted layer on the ordinary-edge atoms: for p|N in u,v,e, the sign of the difference of the two endpoint valuations selects the torsion index (the endpoint with larger valuation selects t1,t2,t3 according to A,B,C). Thus the matrix decoder can identify the atom, while the integer valuation comparison resolves the index. This does not lift the F2 inverse to a full valuation decoder; q-atoms and D-only primes remain unresolved. See ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## A second K4 incidence layer from genus-five halves (M-27)

The original six-atom K4 is now paired with a second K4 on ({B,E,G,D}): its six edge labels are the positive sums (B+E,B+G,B+D,E+G,E+D,G+D). The three pairwise elliptic half-point Kummer vectors are the three triangle pair-products in this second graph. No incidence map between the two K4 edge sets is known yet. See GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md.


## Half-Kummer local visibility (M-28)

The six genus-five sum classes form a second K4 coordinate system. M-28 shows their local parity vector is constrained by the physical atom stratum; the stacked three-quotient Kummer map has a one-dimensional common-twist kernel. This adds a downstream observation layer to M-22/M-25, but it does not lift the original atom parity decoder to valuation magnitudes.


## M-29 fourth-quotient visibility

The fourth elliptic half supplies the remaining sum-K4 face `(EG,ED,GD)`, but its Kummer rows are already in the span of the first three quotient maps. The full four-quotient map remains rank 5 with common-twist kernel; it does not increase the original atom-visibility rank.


## M-34 downstream visibility

M-22 reconstructs physical atom parity; M-23–M-25 and M-32 attach the unique torsion index and exact valuation magnitude; M-28–M-31 send the same prime support to a possible single edge and its two quotient faces in the genus-five sum K4. M-34 collects these as a unified local fingerprint. The map is not lossless: the half-Kummer edge bit may vanish, and the sign of the torsion valuation remains hidden. See `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md`.


## Three derived-triangle normalizers in the observation row space

The three derived-triangle gcd parities are \(k_A=b+c\), \(k_B=a+c\), \(k_C=a+b\), where \(a,b,c\) are the physical A/B/C incidence rows. Their 3-by-6 atom matrix has rank two and lies entirely in the physical row space. Thus the K4 perfect-matching normalizer system is a redundant observation layer, consistent with M-77's minimal six-observation decoder. Exact K4 organization and pairwise normalizer gcds: THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.


## Three-triangle cut-space crosslink

The new `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` lifts the physical atom-to-index table into a second six-bit K4 incidence vector: the p-divisible normalized legs of the three matching-derived triangles. The vector is one of the four vertex stars, hence lies in the K4 cut space. The original atom vector and this leg vector use the same six physical edge labels but represent different things; the star map is a valuation-dependent transform and should not be treated as a coordinate identity.
