# M-165 — the repeated common-twist operator: a true linear-algebra pattern and a false arithmetic identification

**Date:** 2026-12-11  
**Classification:** exact crosswalk / false-positive audit. The matrix identities below are proved. The proposed identification of the arithmetic squareclasses is not established and is rejected as an inference. No E1 or perfect-cuboid obstruction follows.

## 1. The question found by scanning the early and later theorem families

The early quarter-character work and the later genus-five work repeatedly produce the same pairwise-product operator:

- M-20/M-100: three quarter-character squareclasses are pairwise products of three Gaussian twist classes; their map is the (3\times3) matrix (H_3) below, with a one-dimensional common-twist kernel. The total product of the three input classes fixes that ambiguity.
- M-78/M-29: the six linear forms on the second (K_4), ((B+E,B+G,B+D,E+G,E+D,G+D)), are observed by four facewise Kummer maps. The full six-coordinate map has rank five and common all-six twist kernel.
- M-77: the physical six-atom parity vector has a separate six-observation decoder of rank six, hence no kernel.
- M-160: the total physical atom product (P=uveq_Aq_Bq_C) has a nontrivial odd squareclass, but this is a statement about physical gcd atoms, not automatically about the six Kummer linear forms.

This suggests the question:

> **Question.** Is M-100's three-coordinate quarter-character common-twist ambiguity literally the same arithmetic ambiguity as M-78's six-coordinate genus-five Kummer kernel, with M-77's six-atom decoder supplying the missing bit?

The answer is **only at the level of the abstract linear operator; the arithmetic identification is a false positive**.

## 2. The exact common operator

For three input bits (x=(x_1,x_2,x_3)^T), pairwise products become pairwise sums modulo two:
[
H_3x=
\begin{pmatrix}
0&1&1\\
1&0&1\\
1&1&0
\end{pmatrix}
x.
]
The matrix has rank two and
[
\ker(H_3)=\langle(1,1,1)\rangle.
]
Thus multiplying all three input squareclasses by the same class leaves all three pairwise-product output classes unchanged. M-100 is exactly this operator after its stated normalization of the middle quarter-character coordinate by (2).

For the second (K_4), label the six edge-form classes by
[
s=(s_{BE},s_{BG},s_{BD},s_{EG},s_{ED},s_{GD}).
]
Each of the four triangular faces applies the same (H_3) to its three incident edge coordinates. Stacking the four face maps gives the M-78 full Kummer operator (K_4^{\rm face}). Its exact rank/kernel statement is
[
\operatorname{rank}(K_4^{\rm face})=5,\qquad
\ker(K_4^{\rm face})=\langle(1,1,1,1,1,1)\rangle.
]
The restriction of the all-six flip to any triangular face is the all-three flip in (H_3). Therefore the repeated one-dimensional kernel is a genuine (K_3\subset K_4) operator pattern: the three-coordinate ambiguity is the face restriction of the six-coordinate ambiguity **as linear algebra**.

## 3. Why the arithmetic identification fails

The domains are not identified by the repository's coordinate maps:

1. M-100's three inputs are the legacy Gaussian twist classes (c_1,c_2,c_3) attached to the three derived-triangle/quarter-character system.
2. M-78's six inputs are the squareclasses of the six *sum forms* on the second (K_4), namely (B+E,B+G,B+D,E+G,E+D,G+D), in the genus-five coordinate construction.
3. M-77's six inputs are instead the physical atom parities ((v,u,e,q_A,q_B,q_C)). Its six-observation matrix has rank six. It is injective, so no nonzero physical-atom parity twist is invisible to that decoder.

Consequently, equal kernel dimensions do not identify the underlying arithmetic classes. The M-77 decoder does not act on the six M-78 sum-form coordinates and cannot be used to recover the missing Kummer common twist. Likewise, M-160's nontriviality of ([P]) does not prove that the Kummer all-six twist is ([P]), nor that it is the M-100 class ([c_1c_2c_3]).

The distinction can be stated sharply:

- **True:** all these constructions reuse the pairwise-sum operator (H_3); the Kummer (K_4) map has a global diagonal kernel whose restriction to a face is the (H_3) diagonal kernel.
- **False inference:** the three arithmetic input triples are the same squareclasses under a canonical map, or the physical six-atom decoder fixes the Kummer kernel.
- **What would be needed:** an explicit squareclass homomorphism from the physical atom/legacy twist coordinates to the six second-(K_4) sum-form coordinates, together with a proof that it carries the relevant diagonal class to the diagonal class. No such map is supplied by M-20, M-77, M-78, or M-100.

This is a structural clarification, not a counterexample to any cuboid theorem.

## 4. Literature check

The targeted search covered the perfect-cuboid Gaussian/Kummer literature and the cited genus-five/derived-triangle frameworks. It located adjacent ingredients, but no published identification of these particular three-coordinate and six-coordinate common-twist kernels:

- Colman's *A Perfect Cuboid in Gaussian Integers* gives a Gaussian-integer parametrization of cuboid equations, not this Kummer/quarter-character kernel comparison. [Fibonacci Quarterly PDF](https://www.fq.math.ca/Scanned/32-3/colman.pdf).
- Leech's *A Remark on Rational Cuboids* reduces two classical cuboid constructions to simultaneous quadratic conditions, but does not state the (K_3/K_4) common-kernel crosswalk. [Canadian Mathematical Bulletin PDF](https://doi.org/10.4153/CMB-1981-058-1).
- Peschmann's recent genus-3 reduction develops elliptic Kummer characters and a 2-descent obstruction for the master-tuple quartic pair; the inspected source does not identify its characters with the repository's six second-(K_4) sum forms or M-100 quarter-character inputs. [Search-indexed paper summary](https://paperity.org/p/374182481/quartic-reductions-and-elliptic-obstructions-for-perfect-euler-bricks).
- The rank/kernel calculations themselves are elementary linear algebra over \(\mathbb F_2\), not a new Kummer theorem.

**Literature conclusion:** no external source found that answers the arithmetic-identification question affirmatively. The answer above is internal and exact: the operator repetition is real; the proposed identification of arithmetic coordinates is unsupported and must be treated as a false positive unless an explicit comparison map is proved. This is a targeted search, not an exhaustive priority search.

## 5. Scope and next precise question

Nothing here proves E1, realizes a global common twist by a perfect cuboid, or excludes a perfect cuboid. The useful next question is narrower:

> Can one construct an explicit homomorphism from the six physical atom/legacy Gaussian squareclass coordinates to the six second-(K_4) sum-form squareclasses, and compute its image on the diagonal class?

A positive answer could turn the repeated operator into a genuine arithmetic synchronization. A negative answer (for example, a rank or support obstruction to such a map under the existing hypotheses) would formally close this tempting route.

## 6. Crosslinks

- M-20/M-100: legacy pairwise-product and quarter-character common twist.
- M-29/M-78: full genus-five six-sum Kummer map and its all-six kernel.
- M-22/M-77: physical six-atom F2 decoder.
- M-160: nontrivial physical six-atom squareclass.
- GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md: exact warning that the second K4, physical K4, and Gaussian orientation coordinates are related but not interchangeable.
