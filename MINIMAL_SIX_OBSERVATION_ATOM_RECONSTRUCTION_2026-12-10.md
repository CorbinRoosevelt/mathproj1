# Minimal six-observation reconstruction of the physical gcd atoms

**Date:** 2026-12-10  
**Status:** exact linear-algebra theorem over \(\mathbb F_2\), derived from M-18 through M-21. This is a sharpened repository synthesis, not a new cuboid obstruction or an absolute novelty claim.

## 1. The question

M-21 proves that the full observation stack \((M,P,O)\) reconstructs all six atom parities. But the stack contains ten rows, many redundant. The useful next question is: **what is the smallest transparent subset of observations that still reconstructs all six atom coordinates, and can we write the inverse explicitly?**

Order the six pairwise-coprime gcd atoms as
\[
\omega=(u,v,e,q_A,q_B,q_C)^T\in\mathbb F_2^6.
\]
All coordinates in this note mean prime-by-prime valuation parity, or equivalently a fixed square-class coordinate.

## 2. Six observations suffice, with an explicit inverse

Use only:
- the parity of the three physical lengths \(A,B,C\);
- the product-only selectors \(u\) and \(v\) (the partial-coordinate selectors \(y\leftarrow u\) and \(x\leftarrow v\));
- the opposite-edge product parity \(u+q_B\), i.e. the class \([u q_B]\).

The six observations are
\[
\begin{aligned}
a&=u+v+q_A,\\
b&=v+e+q_B,\\
c&=u+e+q_C,\\
U&=u,\qquad V=v,\qquad X=u+q_B.
\end{aligned}
\]
Here \(a,b,c\) are the first three rows of the physical incidence matrix \(M\), while \(U,V\) are two rows of \(P\), and \(X\) is the first row of the opposite-edge matrix \(O\).

Solving gives the explicit inverse:
\[
\boxed{
\begin{aligned}
u&=U,\qquad v=V,\\
q_B&=X+U,\\
q_A&=a+U+V,\\
e&=b+V+X+U,\\
q_C&=c+b+V+X.
\end{aligned}}
\]
Thus every atom parity is a linear form in the six observations.

Equivalently, if \(y=(a,b,c,U,V,X)^T\), then
\[
\omega=
\begin{pmatrix}
U\\
V\\
b+V+X+U\\
a+U+V\\
X+U\\
c+b+V+X
\end{pmatrix}.
\]

## 3. Why this is a minimal observation set

There are six unknown binary coordinates. Any linear observation map that is injective on all \(2^6\) possible atom-parity vectors must have rank six and therefore at least six scalar observations. The displayed six observations have an explicit inverse, so they attain this lower bound.

This is stronger and more informative than merely saying \(\operatorname{rank}[M;P;O]=6\): it identifies one minimal basis and tells us exactly how to recover each hidden atom.

The result is basis-dependent, not a canonical uniqueness statement. Other six-row bases may exist. It is also a reconstruction theorem for formal atom-parity coordinates, not evidence that arbitrary vectors in \(\mathbb F_2^6\) are realized by cuboids.

## 4. Mathematical interpretation

The selected rows expose a particularly economical sequence:
1. Product-only coordinates reveal the two odd-root star edges \(u=AC\) and \(v=AB\).
2. The physical length \(A\) then reveals \(q_A=AD\).
3. The opposite-edge class \(u q_B=AC\cdot BD\), together with \(u\), reveals \(q_B=BD\).
4. Physical length \(B\) reveals \(e=BC\).
5. Physical length \(C\) reveals \(q_C=CD\).

Thus one opposite-edge pairing breaks the residual \(BCD\)-triangle ambiguity left by the odd-root star, while the three physical length rows propagate the reconstruction around the remaining triangle.

The minimal set does **not** need:
- the space-diagonal row \(D\), since the four physical incidence rows sum to zero over \(\mathbb F_2\);
- the third product-only selector \(q_A\), since it is recovered from \(A,u,v\);
- the other two opposite-edge pairings, since one pairing is enough once \(u,v\) are known;
- the derived-triangle character rows \(T\), since \(T=HO\) and \(T\subseteq\operatorname{row}(M)\).

## 5. The next arithmetic lift

For each odd prime \(p\), this gives an exact way to reconstruct
\[
(v_p(u),v_p(v),v_p(e),v_p(q_A),v_p(q_B),v_p(q_C))\pmod2
\]
from six scalar parity observations. M-18 separately says that the squarefree invariant \(N\) records valuation-gap parity on the unique K4 edge carrying \(p\), or the lone vertex valuation if \(p\) is on no atom edge.

The missing theorem remains the weighted lift:
\[
(\text{edge identity},\text{full endpoint valuations},\text{gap parity})
\longrightarrow
(i(p),\operatorname{sgn}v_p(t_i),\Delta_i^\pm).
\]
M-21 and this note solve the **support reconstruction** problem, not the Kummer allocation problem. To proceed, substitute the exact rational formulas for \(t_i\) and expand numerator/denominator valuations by the six atom strata. Cancellation in \(EF+BC\), \(EG+AC\), and \(FG+AB\) must be treated explicitly.

## 6. Verification and scope

The companion script minimal_atom_reconstruction_audit.py checks the inverse identities over \(\mathbb F_2\), verifies rank six, and exhaustively tests all 64 input vectors. The check is finite linear algebra and is fully decisive for this matrix statement; it is not a search over cuboids.

Related:
- ATOM_VISIBILITY_MATRIX_2026-12-09.md — M-19 residual visibility direction.
- K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md — star/cycle/cut interpretation.
- OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md — common-twist quotient.
- JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md — M-21 full reconstruction.
- TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md — unresolved prime-to-half-angle map.

No global perfect-cuboid restriction beyond the previously established identities is claimed.


## 7. Exceptional-prime crosslinks: p=3 and p=5

The minimal decoder is particularly useful when combined with the already-proved local prime results, without confusing those results with a universal Kummer allocation theorem.

- **At p=5:** the E1 signature proves that exactly one of the six physical atoms contains 5 for every primitive Euler brick. Thus the atom-parity vector is one-hot at 5. Feeding the six observations (a,b,c,U,V,X) into the M-22 decoder identifies which atom is the unique 5-atom. The E1 normalization gcd signature then gives a second description of the same local prime through (h_A,h_B,h_C). The map from this physical atom label to the Kummer-T index i(5) is still unproved.
- **At p=3:** the local torsion-T theorem gives a unique nonunit t_i when 3 divides N and a strict asymmetry between the two unit coordinates. The atom-visibility crosslink records that 3 cannot occur in q_A,q_B,q_C; if 3 occurs in a physical gcd atom, it must therefore occur among u,v,e. The case where 3 divides N through a lone vertex valuation (rather than an atom) must remain separate. The missing theorem is still the physical-edge/vertex-to-t_i signed allocation.

These two primes provide complementary probes: 5 has a unique physical atom in every primitive Euler brick, while 3 has a uniquely allocated half-angle coordinate in the specified torsion-T branch. Identifying a deterministic map between these two kinds of uniqueness would be a real advance; no such map is claimed here.


## M-23 downstream use: support-to-index filter

M-22 recovers atom support; M-23 then narrows T-index possibilities. For an atom u, v, or e, respectively, one of t2, t3, or t1 is forced to be a p-adic unit. This follows from t1=(EF−BC)/(AD) and cyclic analogues. At q-atoms no index is excluded by endpoint support alone. This is not a valuation-weighted lift of the decoder; it is the first rigorous downstream filter. See TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md.


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## Diagonal-atom/index completion (M-25, 2026-12-10)

For odd \(p\mid N\) in the all-odd rank-two Kummer-\(T\) branch, a prime in \(q_A=(A,D)\), \(q_B=(B,D)\), or \(q_C=(C,D)\) forces respectively \(t_1,t_2,t_3\) to be nonunit: the relevant product-difference identity has valuation \(2(v_p(L)+v_p(D))\), and oddness of \(p\) makes one sum/difference factor a unit and the other have that full valuation. A prime supported only on \(D\) would force all three \(t_i\) nonunit and is therefore impossible by K-02. Combined with M-23 and M-24, this completes the unique T-index classification for all six atom types and singleton \(A,B,C\) supports. The sign of the selected valuation still depends on which sum/difference factor carries \(p\). See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md (M-25).


## Edge-supported prime partition (M-25)

Let \(N_i\) be the product of odd primes \(p\mid N\) for which \(t_i\) is the unique nonunit. The completed support-to-index theorem gives
\[
N_{\rm odd}=N_1N_2N_3,\qquad \gcd(N_i,N_j)=1,\qquad
N_1\mid A,\quad N_2\mid B,\quad N_3\mid C.
\]
The F2 decoder identifies the six-atom support; M-24 uses the valuation leader on \(u,v,e\), and M-25 fixes the diagonal atoms \(q_A,q_B,q_C\) and excludes D-only support. The parity matrix itself does not encode the valuation leader. See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.


## S3-equivariant M-22 audit (2026-12-10)

The companion `s3_equivariant_atom_decoder_audit.py` transports the six M-22 rows under all six permutations of (A,B,C) (fixing (D)). All six matrices have rank six; the script exhaustively checks all 64 atom vectors for each permutation (384 cases). The minimal decoder therefore has a full (S_3)-orbit of valid bases, as suggested by Sharipov's multisymmetric treatment. This does not make the chosen coordinates canonical and does not add arithmetic constraints on realizable cuboids.


## M-43 arithmetic filter on reconstructed atoms

The six-observation decoder reconstructs the atom coordinates, while M-43 supplies an arithmetic admissibility filter on two of them: every odd prime in q_A or q_C must be 1 mod 4. This filter is independent of the F2 decoder and should be applied after atom support reconstruction; it does not impose the same restriction on e. See CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md.

## Valuation-level complement (M-83)

M-22 is a minimal F2 decoder for the six atom-parity coordinates. It does not recover valuation magnitudes or distinguish the endpoint valuations inside a supported atom. M-83 supplies a complementary p-adic decoder: the weighted star across the three matching triangles identifies the atom via its unique sum-leg and recovers both endpoint valuations from the sum and repeated gap. The two decoders operate on different observation spaces. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.

## S4 action in the six-observation basis (M-84)

The six-observation decoder is a basis of the K4 edge-parity module. Stoll–Testa's geometric S4 action on the four square-coordinate labels induces a permutation of the six physical atom edges; in M-22 coordinates its matrices are (T_\sigma=MP_\sigma M^{-1}). The first three star observations form an invariant block, while the chosen selector coordinates pick up star-dependent terms. Thus the M-22 decoder is minimal but not a canonical S4-equivariant coordinate choice. See S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md.
