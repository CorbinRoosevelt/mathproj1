# S4 symmetry of the cuboid surface and the six-atom K4 representation

**Date:** 2026-12-10  
**Claim:** M-84  
**Status:** exact representation-theoretic coordinate crosswalk. This is not an arithmetic symmetry theorem for positive integer cuboids and gives no nonexistence obstruction.

## 1. Four square-vertices and six pair-sum edges

Stoll–Testa's cuboid surface has a geometric \(S_4\)-action on the four square-coordinate labels
\[
x_A=A^2,\quad x_B=B^2,\quad x_C=C^2,\quad x_D=-D^2,
\qquad x_A+x_B+x_C+x_D=0.
\]
The six pair sums are
\[
\begin{array}{lll}
x_A+x_B=E^2,&x_A+x_C=F^2,&x_B+x_C=G^2,\\
x_A+x_D=-G^2,&x_B+x_D=-F^2,&x_C+x_D=-E^2.
\end{array}
\]
Thus the six pair-sum forms are naturally indexed by the six edges of the complete graph \(K_4\) on \(\{A,B,C,D\}\). The opposite-edge pairs \((AB,CD)\), \((AC,BD)\), \((BC,AD)\) carry the same face-diagonal square up to sign.

The repository's six physical gcd atoms have exactly this K4 indexing:
\[
v=(A,B),\quad u=(A,C),\quad e=(B,C),\quad
q_A=(A,D),\quad q_B=(B,D),\quad q_C=(C,D).
\]
Here \((X,Y)\) denotes the gcd atom attached to that pair, not an ordered pair of numbers. Consequently, the geometric \(S_4\) permutation of the four square-vertices induces the natural edge-permutation representation on the six atom labels.

**Boundary:** Stoll–Testa's \(S_4\) is part of the geometric automorphism group over the algebraic closure. Its automorphisms need not preserve the positive-real locus, the integer lattice, or the primitive-cuboid normalization. M-84 uses only the induced permutation of formal square-vertex and pair-sum labels. It does not assert that every permutation sends a positive integer cuboid to another positive integer cuboid.

## 2. Transport the S4 action through M-22

Order the atom parity vector as
\[
x=(u,v,e,q_A,q_B,q_C)^T\in\mathbb F_2^6.
\]
M-22's six observations are
\[
y=(a,b,c,U,V,X)^T=Mx,
\]
where
\[
\begin{aligned}
a&=u+v+q_A,& b&=v+e+q_B,&c&=u+e+q_C,\\
U&=u,&V&=v,&X&=u+q_B.
\end{aligned}
\]
The observation matrix is
\[
M=\begin{pmatrix}
1&1&0&1&0&0\\
0&1&1&0&1&0\\
1&0&1&0&0&1\\
1&0&0&0&0&0\\
0&1&0&0&0&0\\
1&0&0&0&1&0
\end{pmatrix},
\qquad \det M=1\pmod2.
\]
For a vertex permutation \(\sigma\in S_4\), let \(P_\sigma\) be its permutation matrix on the six K4 edge coordinates in the atom order above. Its action in the M-22 observation coordinates is exactly
\[
\boxed{T_\sigma=MP_\sigma M^{-1}\quad\text{over }\mathbb F_2.}
\]
This is not an approximation or a numerical pattern: it is the change-of-basis formula for the edge-permutation representation.

For the adjacent transposition generators \((AB),(BC),(CD)\), the transported matrices are:

\[
T_{AB}=\begin{pmatrix}
0&1&0&0&0&0\\
1&0&0&0&0&0\\
0&0&1&0&0&0\\
0&1&0&1&1&1\\
0&0&0&0&1&0\\
1&1&0&0&0&1
\end{pmatrix},
\quad
T_{BC}=\begin{pmatrix}
1&0&0&0&0&0\\
0&0&1&0&0&0\\
0&1&0&0&0&0\\
0&0&0&0&1&0\\
0&0&0&1&0&0\\
0&1&1&0&0&1
\end{pmatrix},
\]
\[
T_{CD}=\begin{pmatrix}
1&0&0&0&0&0\\
0&1&0&0&0&0\\
1&1&1&0&0&0\\
1&0&0&1&1&0\\
0&0&0&0&1&0\\
1&1&0&0&0&1
\end{pmatrix}.
\]
They satisfy the Coxeter relations
\[
T_{AB}^2=T_{BC}^2=T_{CD}^2=I,\quad
T_{AB}T_{CD}=T_{CD}T_{AB},\quad
T_{AB}T_{BC}T_{AB}=T_{BC}T_{AB}T_{BC}.
\]
The audit script checks the full 24-element action, not only these generators.

## 3. What the block structure says

The first three observation coordinates \((a,b,c)\) are the incidence parities of the A-, B-, and C-stars. The D-star parity is \(a+b+c\). These are the vertex-cut observations of \(K_4\). The transported \(S_4\) action has block form
\[
T_\sigma=
\begin{pmatrix}
A_\sigma&0\\
C_\sigma&D_\sigma
\end{pmatrix}.
\]
Therefore the three star coordinates transform among themselves, independently of the three selector coordinates. The selector coordinates acquire star-dependent correction terms under vertex permutations; the M-22 selector basis is not an \(S_4\)-equivariant complement in this chosen coordinate system.

This gives a useful interpretation of M-22:
- its first three rows are the natural vertex-incidence/cut channel;
- its last three rows complete that channel to a full coordinate system on the six-edge module;
- the nontrivial lower-left block records how the chosen product-only and opposite-edge selectors change when the vertex labels are permuted.

The matrix basis in M-22 is therefore a coordinate chart on the K4 edge representation, not a canonical or symmetry-free list of six observables.

## 4. Relation to M-83 and the K4 cut/cycle code

M-83's weighted star is indexed by the same vertex cuts. Under a formal vertex permutation, its star center and the distinguished sum-edge are carried to the permuted vertex and edge. The unweighted star code is the cut-space part of the K4 edge representation; M-83 decorates the selected cut with the endpoint sum and gap.

The six atom parity coordinates and the six normalized-leg parity coordinates remain distinct spaces. The S4 crosswalk explains why the same K4 graph appears in both, but it does not identify the atom decoder with the normalized-leg star decoder. The exact map between these two coordinate spaces still comes from the matching-normalizer formulas, not from S4 symmetry alone.

## 5. Why this connection is useful

1. **Symmetry reduction of local tables.** Instead of treating six atom supports as unrelated cases, organize them into S4 edge orbits and transport formulas under vertex permutations. The physical cuboid's positivity and parity conditions may break some of this geometric symmetry, so every reduced case must be lifted back to the admissible real/integral chamber.
2. **Canonical matrix design.** M-22's current six observations are minimal but basis-dependent. The representation matrices show exactly how this basis changes under S4. A future invariant formulation can use the cut submodule plus an explicitly chosen quotient coordinate system.
3. **Divisor geometry.** Stoll–Testa's Picard and automorphism calculation gives a geometric setting in which K4 edge divisors and their S4 orbits can be studied. A divisor-class map from the six physical gcd atoms to the Picard lattice would be a substantial next step; no such map is proved here.
4. **M-22/M-83 interoperability.** The same vertex and edge permutations can be applied to the binary atom vector, the star center, and the distinguished sum-edge, while preserving their different mathematical meanings.

## 6. Reproducibility and scope

Run s4_atom_representation_audit.py. It constructs all 24 permutations of four vertices, computes \(P_\sigma\), verifies \(T_\sigma=MP_\sigma M^{-1}\) over \(\mathbb F_2\), checks the representation law and Coxeter relations, and confirms the star-coordinate block structure.

The universal statement is the exact change-of-basis identity. The script is a finite implementation audit. The geometric input is Stoll–Testa's \(S_4\)-action on the four square-coordinate labels of the cuboid surface.

Related:
- MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md — M-22.
- WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md — M-83.
- K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md — atom edge/cut/cycle organization.
- THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md — normalized-leg star code.
- LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md — Stoll–Testa and modular cuboid surface geometry.
- THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md — broader literature synthesis.

No global cuboid obstruction or external novelty claim is made.


## Genus-five star-cover crosslink

The genus-five master-fiber curve is the B-star cover supported on the three K4 edges (v,e,q_B), i.e. the triangles (A,B,E), (B,C,G), and (B,F,D). The four formal star supports are A:{v,u,q_A}, B:{v,e,q_B}, C:{u,e,q_C}, D:{q_A,q_B,q_C}; the D-star is common-hypotenuse rather than positive common-leg. The exact physical-coordinate derivation, Gaussian-normalizer interface, and second-K4 Kummer interpretation are in `GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md`.
