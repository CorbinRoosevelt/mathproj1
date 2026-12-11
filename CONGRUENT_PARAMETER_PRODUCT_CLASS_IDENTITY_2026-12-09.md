# The product square class of the three congruent-number parameters

**Date:** 2026-12-09  
**Status:** elementary hand theorem in the hypothetical-perfect-cuboid setting; literature comparison completed against the sources listed below. This is a new explicit crosswalk in the inspected corpus, not a claim that its ingredients are new or that it advances global nonexistence.

## 1. Statement

Let a hypothetical primitive perfect cuboid have odd edge \(A\), even edges \(B,C\), face diagonals
\[
E^2=A^2+B^2,\qquad F^2=A^2+C^2,\qquad G^2=B^2+C^2,
\]
and space diagonal \(D\). Put
\[
N=\operatorname{sf}(ABCD/2).
\]
Asiryan's positive half-angle parameters (with the above edge/diagonal labels) are
\[
t_1=\frac{AD}{EF+BC},\qquad
t_2=\frac{BD}{EG+AC},\qquad
t_3=\frac{CD}{FG+AB}.
\]
Then
\[
\boxed{[t_1t_2t_3]=[ABCD/2]=[N]\quad
\text{in }\mathbb Q^\*/\mathbb Q^{\*2}.}
\]

In particular, the product square class is not a free parameter of the positive cuboid configuration: it is fixed by the cuboid's congruent-number invariant.

## 2. Proof from the three derived Pythagorean triangles

The three derived right triangles are
\[
(AD,BC,EF),\qquad (BD,AC,EG),\qquad (CD,AB,FG),
\]
since
\[
(AD)^2+(BC)^2=(EF)^2,\quad
(BD)^2+(AC)^2=(EG)^2,\quad
(CD)^2+(AB)^2=(FG)^2.
\]
Let their leg gcds be
\[
K_A=\gcd(AD,BC),\quad K_B=\gcd(BD,AC),\quad
K_C=\gcd(CD,AB).
\]
The six-gcd crosswalk already established in CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md and DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md gives
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B.
\]
Consequently
\[
\boxed{K_AK_BK_C=(uveq_Aq_Bq_C)^2.}\tag{2.1}
\]

For a primitive Pythagorean triple \((r,s,h)\), the Euclid parametrization gives:
- if \(r\) is odd and \(s\) is even, then \(h+s\) is a square;
- if \(r\) is even and \(s\) is odd, then \(h+s\) is twice a square.

After dividing each derived triangle by its leg gcd, the three parameters become
\[
t_1=\frac{AD/K_A}{EF/K_A+BC/K_A},
\]
\[
t_2=\frac{BD/K_B}{EG/K_B+AC/K_B},
\qquad
t_3=\frac{CD/K_C}{FG/K_C+AB/K_C}.
\]
This is exactly Asiryan's formula \(t_i=U_i/(H_i+V_i)\) for a rational right triangle of area \(ABCD/2\).

Write \(\beta=v_2(B)\), \(\gamma=v_2(C)\). The master parity lemma (also independently recorded in AMRAL R26) gives
\[
\beta,\gamma\ge2,\qquad |\beta-\gamma|\ge2.
\]
The six gcd atoms show that \(K_A\) is odd and
\[
v_2(K_B)=v_2(K_C)=\min(\beta,\gamma).
\]
Thus \(AD/K_A\) is odd, while exactly one of \(BD/K_B\) and \(CD/K_C\) is even.

If \(r\) is the numerator leg in \(r/(h+s)\), the primitive-triple facts above say
\[
\left[\frac r{h+s}\right]=
\begin{cases}
[r],&r\text{ odd},\\
[r/2],&r\text{ even}.
\end{cases}
\]
Therefore exactly one factor of \(2\) is removed from the product of the three numerator legs. More explicitly, if \(\beta<\gamma\), then
\[
[t_1]=[AD/K_A],\quad [t_2]=[BD/K_B],\quad
[t_3]=[CD/(2K_C)];
\]
if \(\beta>\gamma\), the factor \(2\) occurs in \(t_2\) instead.

Multiplying in either case,
\[
[t_1t_2t_3]
=\left[\frac{A B C D^3}{2K_AK_BK_C}\right]
=\left[\frac{ABCD}{2}\right],
\]
because \(D^2\) is a square and (2.1) says \(K_AK_BK_C\) is a square. This proves the claim. \(\square\)

## 3. Consequences for the rank-two Kummer table

The corrected rank-two Kummer reduction in RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md gives, for the all-three-odd index set \(I=\{1,2,3\}\):
\[
T_0=O:\quad [t_1t_2t_3]=1,\quad
[\prod_i(1-t_i)]=[2N],
\]
\[
T_0=T:\quad [t_1t_2t_3]=[N],\quad
\prod_i(1-t_i)\text{ is a square}.
\]

The new identity has two precise effects.

1. **All-three-odd, \(O\)-target:** the first Kummer condition forces \([N]=1\). Since \(N\) is positive squarefree, \(N=1\). But \(E_1:y^2=x^3-x\) has rank zero (equivalently, 1 is not a congruent number), contradicting the rank-at-least-two theorem for a positive cuboid configuration. This is an independent, shorter geometric explanation of the already-recorded all-odd \(O\)-branch exclusion; it does not extend that exclusion to other parity patterns.
2. **All-three-odd, \(T\)-target:** the first Kummer condition is automatic for every hypothetical cuboid. The only nontrivial Kummer square-class condition in this branch is that \(\prod_i(1-t_i)\) be a square. This prevents us from treating the product-\(t_i\) condition as an additional independent descent obstruction.

There is a direct physical-length reformulation of this remaining condition. For any right triangle \(U^2+V^2=H^2\),
\[
1-\frac{U}{H+V}=\frac{2V}{H+U+V}.
\]
Indeed, \((H+V-U)(H+V+U)=2V(H+V)\) follows by expanding and using \(H^2=U^2+V^2\). Applying this to the three derived triangles gives
\[
\prod_{i=1}^3(1-t_i)
=\frac{8A^2B^2C^2}{(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)}.
\]
Hence the all-three-odd T-target condition is equivalent to
\[
\boxed{(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)=2s^2}
\]
for some integer \(s\): each factor \(H_i+U_i+V_i\) is even for an integer Pythagorean triple, so the product divided by 2 is an integer; an integer that is a rational square is an integer square.

Equivalently, choose primitive Euclid parameters \((m_i,n_i)\) for each derived triangle after dividing by \(K_i\), ordering the legs so the odd leg is \(m_i^2-n_i^2\) and the even leg is \(2m_in_i\). In either orientation,
\[
H_i+U_i+V_i=2m_i(m_i+n_i)K_i.
\]
Thus the denominator product above is \(8K_AK_BK_C\prod_i m_i(m_i+n_i)\). Since \(K_AK_BK_C\) is a square, the remaining Kummer condition is equivalently
\[
\boxed{\prod_{i=1}^3m_i(m_i+n_i)\text{ is a square}.}
\]
This is a sharper target for the next gcd-support analysis: determine the cross-triangle gcds among the six Euclid factors \(m_i,m_i+n_i\). No pairwise-coprimality claim across different triangles is made here.

More generally, because the total product has class \([N]\), any Kummer condition on a selected subset \(I\) can be rewritten as a condition on its complementary subset:
\[
\left[\prod_{i\in I}t_i\right]=1
\iff
\left[\prod_{j\notin I}t_j\right]=[N],
\]
and
\[
\left[\prod_{i\in I}t_i\right]=[N]
\iff
\left[\prod_{j\notin I}t_j\right]=1.
\]
This is an exact normalization aid for the one-odd and two-odd rank-two cases. It does not settle their remaining \((1-t_i)\)-conditions.

## 4. Literature comparison and novelty boundary

The ingredients are prior art:
- Paulsen–West (2022) introduced the congruent-number curve connection and the positive cuboid configuration.
- Asiryan, Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids, arXiv:2609.38650, §2, equations (10)–(14), gives the parameters \(t_i\), the invariant \(N=\operatorname{sf}(ABCD/2)\), and the three-point compatibility surface.
- yachi's QuarterCharacters.lean proves the Gaussian quarter-character identity for each derived triangle; BeauvilleCharacters.lean and CongruentCharacters.lean give the three gcd square classes and their congruent-number interpretations. These sources were inspected, not rebuilt locally.
- The repository's M-06/M-09/M-12 results give the pairwise-coprime six-atom decomposition and the exact \(K_A,K_B,K_C\) factorizations.

I searched the full Asiryan paper text for the product \(t_1t_2t_3\), inspected the cited parameter formulas and the relevant yachi Lean files, and checked the Peschmann master-tuple papers and the Stoll–Testa/Beauville crosswalk already recorded in the repository. I did not find the displayed square-class identity or its complementary-subset reformulation stated in those sources. The sources give all constituent facts, so the contribution is the explicit synthesis and its Kummer bookkeeping, not a new parametrization, a new elliptic-curve theorem, or a proof of nonexistence. Novelty is therefore **supported relative to the inspected corpus**, not asserted as absolute priority over all unpublished work.

## 5. What remains open

- The all-three-odd \(T\)-target branch now has one genuine Kummer condition left: \(\prod_i(1-t_i)\) square. No contradiction is known.
- The one-odd and two-odd branches retain their complementary-product and \((1-t_i)\) constraints; the identity only rewrites one family of square classes.
- Rank-three configurations remain outside the primitive rank-two relation method.
- This theorem applies only to a hypothetical perfect cuboid, not to arbitrary body cuboids lacking the third face diagonal or the space diagonal.

No perfect-cuboid nonexistence claim follows.


### Denominator refinement from the all-odd T hyperbola

The separate all-odd T-branch reduction uses
\[
v_i=\frac{1+t_i}{1-t_i},\quad W^2=\prod_i v_i,\quad Z^2=1+W^2,
\]
and proves \(\prod_i(1-t_i)=4/Z^2\). Comparing with the physical formula above gives
\[
(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)=2(ABCZ)^2.
\]
The left side divided by 2 is an integer, so \(ABCZ\) must itself be an integer. Thus the reduced denominator of \(Z\) divides \(ABC\).

With \(K_0=uveq_Aq_Bq_C\) and primitive Euclid parameters for the three derived triangles, the exact relation is
\[
\prod_i m_i(m_i+n_i)=\left(\frac{ABCZ}{2K_0}\right)^2,
\qquad 2K_0\mid ABCZ.
\]
This is not an additional independent Kummer condition: it is the physical/integral form of the same \(\prod_i(1-t_i)\)-square condition. The complete derivation is in THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md.


## Cross-program links (second-generation)

Cross-program links: TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md gives the all-N prime allocation; ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md gives the one-nonzero valuation pattern and symmetric-square consequences; E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md and ATOM_VISIBILITY_MATRIX_2026-12-09.md give physical atom fingerprints. The product class is an identity, not a new independent descent condition.


## 5. Asiryan's corrected rank theorem and fixed-squareclass finiteness

Asiryan's *On the Rank Condition for Perfect Cuboids* (arXiv:2610.10643) identifies the three positive points on \(D_N:N\eta^2=t-t^3\) with first coordinates exactly \(t_1,t_2,t_3\) from §1 above. It proves that they generate a subgroup of rank at least two, repairing a parity gap in the original Paulsen–West sequence-swap proof: translation by 2-torsion swaps the two sequences only at odd indices, not even indices. The missing case is completed using division polynomials, Ingram's primitive-divisor theorem and a positivity lemma.

Asiryan's *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids* (arXiv:2609.38650) proves finiteness of the number \(M(N)\) of positive rational cuboid similarity classes for each fixed squarefree \(N\), with a rank-dependent bound, and a weighted zero-density theorem as \(N\) varies. This is not total finiteness and does not prove \(M(N)=0\). The exact relation between the three \(t_i\) and M-25's \(N_i\) is developed in LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md.


## M-82 product-triangle valuation crosslink

The q_B/q_C residual selector M-54 is the normalized hypotenuse-to-leg ratio in the first derived triangle (AD,BC,EF). M-82 proves that at p|q_Bq_C the E1 residual valuation pair is {0,2v_p(AD/K_A)} on equal-valuation strata, and both vanish on unequal strata, where K_A=uvq_Bq_C is the exact gcd of this derived triangle. In the all-odd rank-two T branch, p|N∩q_Bq_C forces v_p(D)=v_p(q_i), so p divides the primitive BC leg (not AD) and both E1 residual valuations are zero. This connects the congruent-number triangle, the q_B/q_C torsion-index theorem, and the E1 common-content layer. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.


## M-82 full support map onto the first derived triangle

M-82 combines the primitive normalization K_A=uvq_Bq_C with the M-23–M-25 torsion-index table. In the all-odd rank-two T branch, every odd p|N divides exactly one of AD/K_A and BC/K_A: the former exactly for t_1, the latter for t_2 or t_3. The q_B/q_C rows require the new M-82 consequence v_p(D)=v_p(q_i). Thus the first derived triangle carries the congruent-number prime support on one of its two legs, and the selected torsion index identifies the leg. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.


## Quarter-character / legacy-twist crosslink (M-100)

The three derived-triangle normalizers \(K_A,K_B,K_C\) already have square product, and their quarter-character products \(W_A,W_B,W_C\) have the fixed legacy-twist normal form
\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3),
\qquad [W_AW_BW_C]=[2].
\]
This is a parallel squareclass interface to the half-angle identity \([t_1t_2t_3]=[N]\). No direct formula identifying an individual \(W_i\) with a \(t_j\) is known; do not conflate these two triples. See [M-100](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).
