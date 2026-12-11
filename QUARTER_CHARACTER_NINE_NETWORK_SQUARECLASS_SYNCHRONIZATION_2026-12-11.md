# M-160 — quarter-character / nine-network squareclass synchronization

**Date:** 2026-12-11  
**Status:** exact hand-proved squareclass synthesis of M-100 and M-159, with an external Lean-proved nontriviality input from yachi/lean-playground. Candidate-new relative to inspected sources; not a cuboid obstruction by itself.

## 1. The question

A scan of both the early and late theorem families reveals the same fixed squareclass \(2\) in two apparently different places:

- M-100: the product of the three quarter-character factors \(W_A,W_B,W_C\) has squareclass \(2\);
- M-159: the six-atom product times the nine-area product times the three-fold nine-hypotenuse gcd energy is twice a square.

This suggests the question:

> **Question.** Is the factor \(2\) in the early quarter-character product the same squareclass as the factor \(2\) in the late area/hypotenuse network product? If so, what is the exact squareclass of the ratio of those two products, and is it nontrivial?

The answer is that their quotient has exactly the squareclass of the product \(P\) of the six physical gcd atoms. An external formalized theorem proves that this is not merely a power of \(2\) times a square: its odd squarefree part is nontrivial.

## 2. Notation

Let
\[
P=uveq_Aq_Bq_C
\]
be the product of the six pairwise-coprime physical gcd atoms. Let
\[
\Pi_{\mathcal A}=\prod_{U\in\mathcal A_9}U
\]
be the product of the nine primitive face-, body-, and matching-triangle areas, and let
\[
\mathfrak G_3(\mathcal H_9)
=\prod_{|I|=3}\gcd(K_i:i\in I)
\]
be the three-fold gcd energy of the nine indexed primitive hypotenuses.

Finally, let
\[
\mathcal W=W_AW_BW_C
\]
be the product of the three quarter-character factors from M-100:
\[
\begin{aligned}
W_A&=(A+F)(D+F)(A+E)(D+E),\\
W_B&=(B+G)(D+G)(B+E)(D+E),\\
W_C&=(C+G)(D+G)(C+F)(D+F).
\end{aligned}
\]

## 3. Theorem (M-160)

For every hypothetical primitive positive perfect cuboid,
\[
\boxed{
\left[
\frac{\Pi_{\mathcal A}\,\mathfrak G_3(\mathcal H_9)}
{W_AW_BW_C}
\right]=[P]
\quad\text{in }\mathbb Q_{>0}^{*}/\mathbb Q_{>0}^{*2}.
}
\tag{1}
\]
Equivalently, there is a positive rational number \(s\) such that
\[
\boxed{
\Pi_{\mathcal A}\,\mathfrak G_3(\mathcal H_9)
=P\,W_AW_BW_C\,s^2.
}
\tag{2}
\]

### Proof

M-100 proves
\[
[W_AW_BW_C]=[2].
\tag{3}
\]
M-159 proves
\[
[P\,\Pi_{\mathcal A}\,\mathfrak G_3(\mathcal H_9)]=[2].
\tag{4}
\]
Since every squareclass has order two, dividing (4) by (3) gives
\[
\left[\frac{\Pi_{\mathcal A}\mathfrak G_3}{W_AW_BW_C}\right]
=[P].
\]
This is (1), and (2) is the definition of equality in the positive rational squareclass group. \(\square\)

## 4. The literature answer: the quotient class is genuinely nontrivial

The squareclass identity alone does not say whether \([P]\) is trivial or a pure power of \(2\). Here the inspected external Lean source supplies a further answer.

In yachi/lean-playground, LeanPlayground/PerfectCuboid/BeauvilleLambda.lean proves
\[
P=(A,B)(A,C)(B,C)(A,G)(B,F)(C,E)
\ne 2^k m^2
\]
for all natural \(k,m\) in its perfect-cuboid hypotheses. Under the identification
\[
(A,B)=v,\quad(A,C)=u,\quad(B,C)=e,\quad
(A,G)=q_A,\quad(B,F)=q_B,\quad(C,E)=q_C,
\]
this is exactly the present \(P=uveq_Aq_Bq_C\). The theorem is named
\[
\texttt{IsPerfectCuboid.gcd\_prod\_ne\_two\_pow\_mul\_sq}
\]
and is documented in BeauvilleCharacters.lean as the nontriviality of the Beauville invariant \(\lambda\), the odd squarefree part of \(P\).

Consequently the odd squarefree part of the ratio in (1) is exactly the odd squarefree part of \(P\), and is greater than \(1\):
\[
\boxed{
\operatorname{sf}_{\rm odd}\!\left(
\frac{\Pi_{\mathcal A}\mathfrak G_3}{W_AW_BW_C}
\right)
=\operatorname{sf}_{\rm odd}(P)>1.
}
\tag{5}
\]
Thus the two products share the same fixed factor \(2\), but their ratio carries a genuinely nontrivial odd squareclass.

**Evidence boundary.** The yachi result is an external Lean theorem source-inspected here, not rebuilt in this repository during this task. The new step (1) is a direct squareclass composition of M-100 and M-159; (5) imports the external non-\(2^k\)-square theorem. The external theorem does not state the ratio (1), and M-100/M-159 do not individually prove the nontriviality of \(P\).

## 5. Why this is a cross-branch pattern

This connects three layers from different points in the main branch:

1. **Early Gaussian / quarter-character layer (M-97–M-100):** the three \(W_X\) factors are the pairwise-product image of the legacy Gaussian twist coordinates, with a fixed middle-coordinate factor \(2\).
2. **Physical K4 atom layer (M-75, M-83):** the six pairwise-coprime gcd atoms are the physical support coordinates, and their product is \(P\).
3. **Nine-network layer (M-139–M-142):** the hypotenuse product and higher gcd energy combine with the nine-area product to give M-159.

The synchronization says that the difference between the early quarter-character squareclass and the late nine-network squareclass is not an uncontrolled residual: it is exactly the Beauville six-atom class.

The external nontriviality theorem is useful because it prevents this ratio from collapsing to a pure power-of-two squareclass. It does not force either factor separately to be a square and does not contradict the existence of a cuboid.

## 6. Literature assessment and limitations

The exact ratio (1) was not located in the targeted searches or in the inspected primary sources. The relevant prior-art boundary is:

- M-100's quarter-character product law is already recorded in this repository and uses the external quarter-character square/twice-square input.
- M-159 is the exact area / three-fold hypotenuse energy identity recorded in this repository.
- yachi/lean-playground proves the non-\(2^k\)-square property of \(P\), but its inspected BeauvilleCharacters.lean file does not state the M-100/M-159 ratio.
- Colman's Gaussian-integer cuboid parametrization and the classical Euclid-generated triangle literature provide adjacent methods, not the ratio (1).

M-160 is therefore a candidate-new cross-branch squareclass identity relative to the inspected corpus, while its nontriviality corollary explicitly uses prior external work. This is not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

The result does not prove E1, exclude a cuboid, or establish nonexistence. It identifies a nontrivial arithmetic character that any hypothetical cuboid must carry consistently through both coordinate systems.

## 7. Dependencies

- M-75 / M-83: physical six-atom support and valuation-leader K4 star.
- M-97 / M-100: legacy Gaussian twist dictionary and quarter-character product squareclass.
- M-139 / M-140 / M-142 / M-159: nine-hypotenuse normalization, three-fold gcd energy, nine-area product, and six-atom area/hypotenuse square law.
- External yachi/lean-playground, BeauvilleCharacters.lean: \(P\ne2^k m^2\).

Full identity (1) is the exact cross-branch synchronization; (5) is its nontriviality refinement.
