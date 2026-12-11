# A shared triangle-incidence operator behind the physical and genus-five K4 quotients

**Claim:** M-94  
**Date:** 2026-12-10  
**Status:** exact matrix identity over \(\mathbb F_2\), obtained by composing the physical opposite-edge compression (M-20/M-22) with the genus-five opposite-edge collapse (M-91/M-93). This is a new repository-level cross-coordinate synthesis; it is not an arithmetic identification of the two prime-data systems and gives no cuboid obstruction.

## 1. The repeated operator

The physical six-atom K4 has opposite-edge pair coordinates
\[
X=[u q_B],\qquad Y=[v q_C],\qquad Z=[e q_A].
\]
For atom-parity vector
\[
x=(u,v,e,q_A,q_B,q_C)^T\in\mathbb F_2^6,
\]
the compression matrix is
\[
O=\begin{pmatrix}
1&0&0&0&1&0\\
0&1&0&0&0&1\\
0&0&1&1&0&0
\end{pmatrix},\qquad
Ox=(X,Y,Z)^T.
\]
The three derived-triangle gcd characters are
\[
([K_A],[K_B],[K_C])=(XY,YZ,XZ).
\]
In additive notation this is
\[
k=H\,Ox,\qquad
H=\begin{pmatrix}
1&1&0\\
0&1&1\\
1&0&1
\end{pmatrix}.
\tag{1}
\]
This is the opposite-edge factorization \(T=HO\) from M-20/M-22.

Now order the six genus-five sum-K4 edges as
\[
(BE,BG,BD,EG,ED,GD).
\]
The opposite pairs identified by the omitted triple character \(\chi_*\) (M-93) are
\[
(BG,ED),\qquad (BD,EG),\qquad (BE,GD).
\]
For a six-bit sum-edge vector \(s\), define the opposite-pair compression
\[
\Pi s=
\begin{pmatrix}
s_{BG}+s_{ED}\\
s_{BD}+s_{EG}\\
s_{BE}+s_{GD}
\end{pmatrix}
=(\eta_1,\eta_2,\eta_3)^T,
\]
so
\[
\Pi=
\begin{pmatrix}
0&1&0&0&1&0\\
0&0&1&1&0&0\\
1&0&0&0&0&1
\end{pmatrix}.
\]
M-91's fifth-elliptic-factor linear map is
\[
\phi(s)=
\begin{pmatrix}
BG+BD+EG+ED\\
BE+BD+EG+GD\\
BE+BG+ED+GD
\end{pmatrix}.
\]
Direct multiplication gives the exact factorization
\[
\boxed{\phi=H\Pi.}
\tag{2}
\]
Thus the fifth-factor map is not an unrelated six-variable formula: it first takes parity across each opposite-edge pair, then applies exactly the same three-coordinate operator \(H\) as the physical derived-triangle squareclass map.

## 2. \(H\) is the incidence matrix of a triangle

The matrix \(H\) is the unoriented vertex-edge incidence matrix of \(K_3\), with the three input coordinates attached to vertices \(X,Y,Z\) and the output coordinates attached to edges \(XY,YZ,XZ\):
\[
(X,Y,Z)\longmapsto(X+Y,\;Y+Z,\;X+Z).
\]
Consequently
\[
\operatorname{rank}H=2,\qquad \ker H=\langle(1,1,1)\rangle,
\]
and its image is the even-weight plane in \(\mathbb F_2^3\).

The same one-dimensional gauge ambiguity appears in both settings:
- physical side: the three derived-triangle classes determine \(X,Y,Z\) only up to a common squareclass twist; the total atom class \(XYZ=[uveq_Aq_Bq_C]\) fixes that twist;
- genus-five side: the fifth-factor linear output determines \(\eta_1,\eta_2,\eta_3\) only up to their common bit flip. The full four-quotient sparse Kummer system can distinguish opposite-edge representatives on its admissible one-hot states, but the fifth factor alone cannot.

The two common twists are structurally parallel kernels of the same \(K_3\) incidence map. They are not asserted to be the same arithmetic squareclass or prime-parity datum.

## 3. Exact matching alignment

The three physical perfect matchings are
\[
\{AC,BD\}\leftrightarrow X,\quad
\{AB,CD\}\leftrightarrow Y,\quad
\{BC,AD\}\leftrightarrow Z.
\]
The genus-five opposite pairs are
\[
\{BG,ED\}\leftrightarrow\eta_1,\quad
\{BD,EG\}\leftrightarrow\eta_2,\quad
\{BE,GD\}\leftrightarrow\eta_3.
\]
Choose the matching-set bijection
\[
X\leftrightarrow\eta_1,\qquad
Y\leftrightarrow\eta_2,\qquad
Z\leftrightarrow\eta_3.
\tag{3}
\]
Then the physical output coordinates \(K_A,K_B,K_C\) and the genus-five fifth-factor outputs are aligned in the same order:
\[
K_A=XY\leftrightarrow\eta_1+\eta_2=\phi_1,
\]
\[
K_B=YZ\leftrightarrow\eta_2+\eta_3=\phi_2,
\]
\[
K_C=XZ\leftrightarrow\eta_1+\eta_3=\phi_3.
\]
This is an exact combinatorial/matrix alignment after the explicit choice (3). Because both K4 edge actions induce the natural S4 action on their three perfect matchings, the chosen matching bijection can be lifted to an abstract vertex relabeling. It is not a canonical arithmetic map between \((A,B,C,D)\) and \((B,E,G,D)\).

## 4. Kernel and rank consequences

The factorization gives:
\[
\operatorname{rank}\Pi=3,\quad \operatorname{rank}\phi=2,\quad
\dim\ker\phi=4.
\]
More explicitly,
\[
s\in\ker\phi
\iff
s_{BG}+s_{ED}
=s_{BD}+s_{EG}
=s_{BE}+s_{GD}.
\]
This kernel consists of the three-dimensional subspace of pairwise-equal opposite-edge bits, together with one additional common-twist direction in the pair-parity coordinates. In particular the all-six-ones vector lies in \(\ker\Pi\subset\ker\phi\), as required by the full Kummer common-twist symmetry.

On one-hot edge states, \(\phi\) takes the three nonzero even-weight values:
\[
BE,GD\mapsto011,\quad BG,ED\mapsto101,\quad BD,EG\mapsto110.
\]
Thus the fifth factor identifies exactly the two representatives of each matching class. The four-quotient map (M-46) remains injective on the seven admissible sparse states (zero plus six one-hot edges), so this compression does not erase information from the full admissible local fingerprint.

## 5. What the alignment does not prove

The physical compression \(O\) acts on atom parities \((u,v,e,q_A,q_B,q_C)\). The genus-five compression \(\Pi\) acts on valuations/parities of the six sum forms \((B+E,B+G,B+D,E+G,E+D,G+D)\). No theorem currently identifies \(Ox\) with \(\Pi s\), even after the matching relabeling (3). In particular:
- physical atom squareclasses are not identified with genus-five half-function divisor characters;
- M-93's abstract S4 action is not an automorphism action on the genus-five curve;
- Kummer bits are not Gaussian orientation bits;
- the fifth elliptic factor is not a complete Jacobian 2-Selmer computation;
- no E1 contradiction or perfect-cuboid nonexistence follows.

The next arithmetic problem is now sharply stated: derive a prime-local, valuation-sensitive map from the six physical atom coordinates to the three genus-five opposite-pair parities \(\Pi s\), using the exact six sum/difference identities and the weighted K4 star. A proof would have to account for cancellation and for the exceptional singleton-B state; support counting alone is insufficient.

## 6. Crosslinks

- OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md — physical \(O\) and the common-twist kernel.
- JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md — full-rank joint atom decoder \(M,P,O\).
- K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md — physical K4 cut/cycle spaces.
- THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md — perfect matchings and derived-triangle normalizers.
- GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md — \(\Pi\)'s opposite pairs and S4 action (M-93).
- GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md — six character columns and omitted triple character (M-89).
- GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md — physical B-star and second K4 (M-88).
- FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md — fifth-factor map and affine offset (M-91).
- GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md — injectivity of the four-quotient map on sparse states (M-46).
- research/claims.json — machine-readable claim M-94.


## Follow-on crosslink M-99

M-99 identifies the legacy Gaussian twist triple as a third coordinate chart on this note's common \(K_3\) matching-character interface:
\[
(X,Y,Z)=(c_3,c_2,2^\epsilon c_1).
\]
This does not identify the precompressions \(O,\Pi\) or their arithmetic inputs.


## 2026-12-10 crosslink to M-20 and M-99

The matrix \(H\) in this note is exactly the additive \(\mathbb F_2\) matrix of M-20's pairwise-product quotient \((X,Y,Z)\mapsto(XY,YZ,XZ)\), not just an isomorphic incidence pattern. M-97 identifies the legacy twist chart \((X,Y,Z)=(c_3,c_2,2^\epsilon c_1)\); M-99 records the resulting three-way interface. The common diagonal kernel is the same in all three descriptions.
