# The omitted triple character pairs opposite edges of the genus-five Kummer K4

**Claim:** M-93  
**Date:** 2026-12-10  
**Status:** exact finite-group/character-theoretic crosslink among M-84, M-88, M-89, and M-91. It explains an existing opposite-edge collapse; it does not identify the arithmetic inputs of the different maps or create a new cuboid obstruction.

## 1. The six half-functions as six characters

On the genus-five cover
\[
y_U^2=\tau^2+U^2,\quad y_V^2=\tau^2+V^2,\quad y_W^2=\tau^2+W^2,
\]
the deck group is \(G=(\mathbb Z/2)^3\). Write its character group as \(\widehat G=\mathbb F_2^3\), with basis characters \(\chi_U,\chi_V,\chi_W\). M-89 computes the six divisor characters:
\[
\begin{array}{c|c}
\text{half-function}&\text{character vector}\\ \hline
L_U=\tau+y_U&100\\
L_V=\tau+y_V&010\\
L_W=\tau+y_W&001\\
S_{UV}=y_U+y_V&110\\
S_{UW}=y_U+y_W&101\\
S_{VW}=y_V+y_W&011
\end{array}
\]
The only nonzero character not represented by these six functions is
\[
\chi_*=\chi_U+\chi_V+\chi_W=111.
\]
M-89 identifies this omitted character with the triple-product genus-two quotient.

## 2. The omitted character defines three opposite pairs

Addition by \(\chi_*\) pairs the six represented characters:
\[
\boxed{
\{\chi_U,\chi_{VW}\},\quad
\{\chi_V,\chi_{UW}\},\quad
\{\chi_W,\chi_{UV}\}.
}
\]
Indeed,
\[
100+111=011,\quad
010+111=101,\quad
001+111=110.
\]

M-88 identifies the six half-functions, up to the common scale \(U/A\), with the six edges of the second physical-coordinate K4 on \(\{B,E,G,D\}\):
\[
\begin{array}{c|c}
\text{character}&\text{K4 edge / linear form}\\ \hline
\chi_U&BE\quad(B+E)\\
\chi_V&BG\quad(B+G)\\
\chi_W&BD\quad(B+D)\\
\chi_{UV}&EG\quad(E+G)\\
\chi_{UW}&ED\quad(E+D)\\
\chi_{VW}&GD\quad(G+D)
\end{array}
\]
Consequently the three character pairs above are exactly the three opposite-edge pairs:
\[
\boxed{BE\leftrightarrow GD,\qquad BG\leftrightarrow ED,\qquad BD\leftrightarrow EG.}
\]
This is an exact label-level identity, not a visual analogy.

## 3. The stabilizer of the omitted character is S4

Let
\[
H=\operatorname{Stab}_{GL(3,2)}(\chi_*).
\]
Since \(GL(3,2)\) acts transitively on the seven nonzero vectors of \(\mathbb F_2^3\),
\[
|H|=\frac{|GL(3,2)|}{7}=\frac{168}{7}=24.
\]
After choosing a basis with \(\chi_*\) as the distinguished fixed vector, \(H\) has the affine form
\[
(d,c)\longmapsto(Ad,c+\lambda(d)),
\]
where \(A\in GL(2,2)\) and \(\lambda\in(\mathbb F_2^2)^*\). Thus
\[
H\cong \mathbb F_2^2\rtimes GL(2,2)
\cong AGL(2,2)\cong S_4.
\]

The six nonzero characters other than \(\chi_*\) form one \(H\)-orbit. Under the explicit edge labeling in §2, the induced six-point permutation group is exactly the natural action of \(S_4\) on the six unordered pairs of four points, i.e. the edge action on K4. The three pairs obtained by adding \(\chi_*\) are the three opposite-edge pairs of that K4.

This is the group-theoretic bridge to M-84: the physical square-vertex K4 also carries the natural S4 edge-permutation representation. The two six-edge permutation modules are abstractly isomorphic. No equivariant map between the physical K4's vertex labels and the genus-five deck group has yet been constructed.

## 4. Why M-91 collapses precisely these opposite pairs

M-91 computes the linear part of the fifth elliptic quotient's Kummer vector on the six unweighted sum-edge bits, in order
\[
(BE,BG,BD,EG,ED,GD),
\]
as
\[
\phi(s)=
\begin{pmatrix}
BG+BD+EG+ED\\
BE+BD+EG+GD\\
BE+BG+ED+GD
\end{pmatrix}.
\]
On one-hot edge states this gives
\[
\begin{array}{c|c}
\text{edge}&\phi(\text{edge})\\ \hline
BE&011\\
BG&101\\
BD&110\\
EG&110\\
ED&101\\
GD&011
\end{array}
\]
so the fifth-factor map identifies exactly
\[
BE\sim GD,\quad BG\sim ED,\quad BD\sim EG.
\]

M-93 explains this pattern: these are precisely the pairs of characters differing by the omitted triple character \(\chi_*\). Equivalently, the fifth-factor linear map on the sparse one-hot states factors through the three two-element cosets of
\[
\widehat G\setminus\{0,\chi_*\}
\quad\text{under addition by }\chi_*.
\]
The affine offset \(c_p\) in M-91 translates all three outputs but does not change this pairing.

This also clarifies the rank statement. M-91's fifth block does not add a new independent Kummer observation; on the seven admissible local states it is a coarsening by opposite-edge classes. M-46's four-quotient map remains injective on those seven states, so the full four-quotient data still distinguish them.

## 5. Relation to the physical atom K4 and the weighted star

There are now three distinct but structurally aligned K4 objects:
1. **Physical atom K4 on \(\{A,B,C,D\}\)** — M-75/M-84: its six edges index \(u,v,e,q_A,q_B,q_C\), and S4 acts by permuting the four square-coordinate vertices.
2. **B-star genus-five K4 on \(\{B,E,G,D\}\)** — M-88: its six edges are \(BE,BG,BD,EG,ED,GD\), represented by the six half-functions.
3. **Character K4** — M-89/M-93: the six nontrivial characters other than \(\chi_*\) carry the same abstract S4 edge action; addition by \(\chi_*\) is the opposite-edge pairing.

M-83's weighted star is a cut-space vector in the first K4; M-93's character pairing is the opposite-edge quotient in the second K4. They are not the same six-bit vector. M-88 supplies the exact second-K4 form map, while M-84 supplies the physical K4 representation. The still-missing bridge is an arithmetic, equivariant map between these two K4 edge systems that also respects the atom normalizers and prime valuations.

## 6. New target

Use the explicit character-to-edge bijection to organize the local descent data by:
- the three opposite-edge cosets (the quotient seen by the fifth factor);
- the two representatives in each coset (the distinction retained by the four-quotient system);
- the omitted character \(\chi_*\) (the triple-product genus-two quotient).

Then ask whether the missing arithmetic input to the full-five descent is precisely a gluing condition that couples the two representatives in each opposite pair. The current notes do not establish that interpretation; it is a sharply formulated target, not a theorem.

In particular, do not identify:
- the abstract S4 stabilizer action with an actual automorphism action on the genus-five curve;
- the character bits with Gaussian orientation bits;
- the opposite-edge collapse with a physical atom equality;
- the fifth elliptic quotient with a complete Jacobian 2-Selmer computation.

## 7. Crosslinks

- GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md — M-89, six characters and omitted triple character.
- GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md — M-88, second K4 and physical B-star.
- FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md — M-91, opposite-edge collapse and affine dependence.
- GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md — M-27, four-quotient Kummer map.
- GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md — M-29, full four-quotient map.
- GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md — M-28, seven sparse local states.
- GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md — M-46, injectivity on the sparse image.
- S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md — M-84, physical K4 S4 representation.
- THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md — K4 cut-space star code.
- WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md — M-83, weighted physical star.
- research/claims.json — machine-readable claim M-93.
