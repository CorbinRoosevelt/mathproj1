# M-77/M-78 sparse transfer: physical atoms to genus-five Kummer edges

**Date:** 2026-12-11  
**Type:** exact cross-theorem coordinate transfer and kernel classification.  
**Status:** hand proof from M-22 and M-28–M-30/M-46. The transfer is exact in the all-odd rank-two Kummer-`T` branch at odd primes (p\mid N). It is not an identification of the two underlying (K_4) graphs, not a global Selmer obstruction, and not an E1 or nonexistence result.

## 1. Question

M-77 (component M-22) reconstructs the six physical gcd-atom parity coordinates
\[
x=(u,v,e,q_A,q_B,q_C)^T\in\mathbb F_2^6.
\]
M-78 (components M-28–M-30 and M-46) reconstructs a sparse six-edge Kummer valuation-parity vector on the second (K_4), with edge order
\[
(BE,BG,BD,EG,ED,GD).
\]
Both are six-coordinate systems, but their vertices, edges, and arithmetic meanings differ.

**Question.** Is there an exact transfer from the physical atom decoder to the genus-five Kummer decoder, or is the apparent shared (K_4) structure only a visual analogy?

## 2. Exact transfer formula

For an odd prime (p\mid N) in the all-odd rank-two Kummer-`T` branch, define
\[
x_p=(v_p(u),v_p(v),v_p(e),v_p(q_A),v_p(q_B),v_p(q_C))^T\bmod2.
\]
Let
\[
\eta_B(p)=v_p(E+G)\bmod2
\]
on singleton-(B) support, and set \(\eta_B(p)=0\) on all other support strata. The M-28 Kummer vector is
\[
k_p=(v_p(B+E),v_p(B+G),v_p(B+D),v_p(E+G),v_p(E+D),v_p(G+D))^T\bmod2.
\]
Then the complete atom-to-Kummer table is exactly
\[
\boxed{
k_p=
\begin{pmatrix}
0&1&0&0&0&0&0\\
0&0&1&0&0&0&0\\
0&0&0&0&1&0&0\\
0&0&0&0&0&0&1\\
0&0&0&0&0&1&0\\
0&0&0&1&0&0&0
\end{pmatrix}
\begin{pmatrix}
u\\v\\e\\q_A\\q_B\\q_C\\\eta_B
\end{pmatrix}
=
\begin{pmatrix}
v\\e\\q_B\\\eta_B\\q_C\\q_A
\end{pmatrix}
\pmod2.}
\tag{1}
\]
Here each atom symbol in the vector denotes its (p)-adic valuation modulo two.

In words:
- physical atom (v=(A,B)) transfers to Kummer edge (BE);
- (e=(B,C)) transfers to (BG);
- (q_B=(B,D)) transfers to (BD);
- (q_C=(C,D)) transfers to (ED);
- (q_A=(A,D)) transfers to (GD);
- the (u=(A,C)) atom is invisible in this Kummer parity map;
- singleton-(B) support contributes the exceptional (EG) coordinate \(\eta_B\), which is not a physical gcd atom.

The five atom-to-edge entries follow because the M-28 values are
\[
\epsilon_v=\min(v_p(A),v_p(B))=v_p(v),\quad
\epsilon_e=v_p(e),\quad
\epsilon_{q_X}=v_p(q_X).
\]
The (u)-row is zero by M-28. The exceptional singleton-(B) bit is exactly M-28's \(\eta_B\).

## 3. Rank, kernel, and what the six observations do not encode

The (6\times7) matrix in (1) has rank six and kernel
\[
\ker P=\langle(1,0,0,0,0,0,0)\rangle,
\]
the physical (u)-coordinate. If the singleton-(B) coordinate is omitted, the (6\times6) atom-only transfer has rank five and kernel
\[
\langle(1,0,0,0,0,0)\rangle,
\]
and its image is the five-coordinate subspace \(k_{EG}=0\).

This gives a precise interpretation of M-46's sparse-image recovery:
- on the five atom strata (v,e,q_A,q_B,q_C), a nonzero physical atom parity becomes the corresponding one-edge Kummer state;
- on (u)-support, the Kummer state is zero;
- on singleton-(B) support, the Kummer state is either zero or the exceptional (EG) one-edge state, controlled by \(\eta_B\);
- singleton-(A) and singleton-(C) supports also give zero Kummer vector.

Thus the admissible Kummer image has Hamming weight at most one, but it is **not** a bijective encoding of all physical support states. In particular, the Kummer vector forgets the distinction between (u)-support and singleton-(A/C) support when all produce zero, and it forgets the valuation magnitude and (for some atoms) the master-(g) membership distinction relevant to E1.

The atom decoder and Kummer decoder are therefore connected by an exact sparse transfer, not by an isomorphism of their six-dimensional ambient spaces.

## 4. Why the apparent graph identification is a false positive

The first (K_4) has vertices \(A,B,C,D\) and physical gcd-atom edges \(AC,AB,BC,AD,BD,CD\). The second (K_4) has vertices \(B,E,G,D\) and Kummer sum edges \(BE,BG,BD,EG,ED,GD\). Equation (1) gives a partial arithmetic correspondence, but it does not arise from a vertex permutation or graph isomorphism:
- one physical atom, (AC), is killed;
- one Kummer edge, (EG), is supplied by a singleton-vertex support bit rather than a physical atom;
- the correspondence is branch- and prime-local;
- the exceptional (EG) bit is not fixed by the support label alone.

The two (K_4) pictures share incidence language but are not the same graph acting on the same arithmetic module. This is consistent with M-84's warning that the physical atom representation and normalized-leg/Kummer representations remain distinct even when indexed by (K_4).

## 5. Proof

M-28 gives, in edge order \((BE,BG,BD,EG,ED,GD)\), the local parity vectors:
\[
\boxedegin{array}{c|c}
\text{physical support}&k_p\\\hline
u&000000\\
v&(\epsilon_v,0,0,0,0,0)\\
e&(0,\epsilon_e,0,0,0,0)\\
q_A&(0,0,0,0,0,\epsilon_{q_A})\\
q_B&(0,0,\epsilon_{q_B},0,0,0)\\
q_C&(0,0,0,0,\epsilon_{q_C},0)\\
\text{singleton }A&000000\\
\text{singleton }B&(0,0,0,\eta_B,0,0)\\
\text{singleton }C&000000.
\end{array}
\]
For each physical atom (X\!Y), its atom is the gcd of the corresponding endpoints, so its valuation is \(\min(v_p(X),v_p(Y))\). M-28 identifies the corresponding nonzero Kummer coordinate with this same minimum modulo two. The (u)-case and singleton cases are explicitly given by M-28. Since M-25 classifies the allowed support strata as mutually exclusive at such a prime, these rows combine into the single formula (1). The rank and kernel follow by inspection: the six nonzero columns are six distinct standard basis vectors, while the (u)-column is zero. \(\square\)

## 6. Literature check

The external literature located supplies the two component frameworks, not this exact arithmetic transfer:
- Peschmann's genus-five/Kummer work gives the master-fiber curve, elliptic quotients, and Kummer parity reductions, but the inspected account does not state the M-22-to-M-28 transfer matrix.
- Standard graph theory identifies the \(\mathbb F_2\) incidence, cut, and cycle spaces of a graph; this explains why K4-indexed parity modules and common kernels arise, but does not identify these two different cuboid (K_4)'s or their arithmetic labels.

Sources inspected:
- Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328: https://arxiv.org/abs/2604.09328.
- Peschmann, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv/pith record: https://pith.science/paper/2609.14526.
- R. Diestel, *Graph Theory*, §1.9 on incidence matrices, cut spaces, and cycle spaces: https://www.kurims.kyoto-u.ac.jp/EMIS/monographs/Diestel/en/GraphTheoryIII.pdf.

No inspected source gives this exact cuboid-specific transfer. The matrix itself is an elementary recombination of M-28's already-proved support table with the physical atom coordinates; novelty is therefore limited to the explicit cross-theorem packaging and kernel diagnosis. No absolute priority claim is made.

## 7. Consequences and limits

1. **Proved:** the Kummer vector is the coordinate permutation \((v,e,q_B,\eta_B,q_C,q_A)\) with (u) deleted.
2. **Proved:** adjoining \(\eta_B\) makes the transfer surjective onto the six Kummer coordinates; omitting it leaves precisely the (EG) coordinate missing.
3. **False positive rejected:** the two six-coordinate decoders are not two isomorphic copies of one six-dimensional arithmetic object.
4. **Not proved:** any global relation forcing \(\eta_B\), lifting the transfer beyond the stated Kummer-`T` branch, determining the torsion signs, or resolving E1.
5. **Next arithmetic question:** can the exceptional singleton-(B) coordinate \(\eta_B\) be globally constrained by the product identity
   [
   (E+G)(E-G)=A^2-C^2=(A-C)(A+C)
   ]
   together with the physical atom decoder and the master-fiber equation, rather than by local support data alone?

## Dependencies

- M-22: `MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md` and `S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md).
- M-25/M-28: `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`.
- M-29/M-30/M-46: `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md` and `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`.
- M-77/M-78: `M_THEOREM_CONSOLIDATION_2026-12-10.md`.
- M-84: `S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md`.
