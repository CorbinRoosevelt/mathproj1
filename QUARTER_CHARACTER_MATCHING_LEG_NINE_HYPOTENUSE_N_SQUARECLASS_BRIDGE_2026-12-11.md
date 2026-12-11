# M-162 — quarter-character / matching-leg / nine-hypotenuse squareclass bridge

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-theorem identity obtained by eliminating the six-atom squareclass between M-160 and M-161. Candidate-new relative to the inspected literature; not an independent obstruction, E1 proof, or nonexistence result.

## 1. The question from the full main-branch scan

The early theorem families M-75–M-100 identify the six physical gcd atoms and encode their squareclass through the three quarter-character factors. The later M-112 and M-139–M-161 families control the six normalized matching legs, the nine primitive triangle hypotenuses, their higher gcd energies, and the nine primitive triangle areas.

M-160 already synchronizes the early quarter-character product with the later area/three-fold-hypotenuse-energy product, but its quotient is the six-atom class. M-161 independently compares the six matching legs with the nine hypotenuses and again contains the same six-atom class. This suggests the cross-branch question:

> **Question.** If the two identities are combined so that the common six-atom squareclass is eliminated, what physical invariant remains? Does the quotient recover the squarefree class of the original seven-length product (ABCD/2)?

The answer is yes, exactly.

## 2. Notation and inputs

Let
[
P=uveq_Aq_Bq_C
]
be the product of the six pairwise-coprime physical gcd atoms, and put
[
N=\operatorname{sf}(ABCD/2).
]
Let
[
\mathcal W=W_AW_BW_C
]
be the product of the three quarter-character factors from M-100. Let
[
\Pi_{\mathcal A}=\prod_{U\in\mathcal A_9}U
]
be the product of the nine primitive face-, body-, and matching-triangle areas,
[
\mathfrak G_3(\mathcal H_9)
=\prod_{|I|=3}\gcd(K_i:i\in I)
]
the three-fold gcd energy of the nine indexed primitive hypotenuses, and
[
\mathcal L_6
]
the product of the six normalized matching-triangle legs. Finally write
[
\mathcal H_9^{\Pi}=\prod_{K\in\mathcal H_9}K
]
for the product of the nine primitive hypotenuses (the superscript distinguishes this product from the indexed family).

The already-recorded inputs are:

- M-100:
  [
  [\mathcal W]=[2].
  \]
- M-142:
  [
  \Pi_{\mathcal A}=2DEFG\,W_0^2
  \]
  for its explicitly defined rational/integer square factor (W_0).
- M-159/M-160:
  [
  [\Pi_{\mathcal A}\mathfrak G_3(\mathcal H_9)]=[2P],
  \qquad
  \left[\frac{\Pi_{\mathcal A}\mathfrak G_3(\mathcal H_9)}{\mathcal W}\right]=[P].
  \]
- M-139/M-161:
  [
  \mathcal H_9^{\Pi}=(DZ)^3=\left(\frac{DEFG}{P}\right)^3,
  \qquad
  \left[\frac{\mathcal L_6}{\mathcal H_9^{\Pi}}\right]
  =[ABC\,P\,EFG].
  \]

All squareclasses below are in (\mathbb Q_{>0}^*/\mathbb Q_{>0}^{*2}).

## 3. Theorem (M-162)

For every hypothetical primitive positive perfect cuboid,
[
\boxed{
\left[
\frac{\mathcal W\,\mathcal L_6}
{\mathfrak G_3(\mathcal H_9)\,\mathcal H_9^{\Pi}}
\right]=[N].
}
\tag{1}
]
Equivalently, there is a positive rational number (s) such that
[
\boxed{
\frac{\mathcal W\,\mathcal L_6}
{\mathfrak G_3(\mathcal H_9)\,\mathcal H_9^{\Pi}}
=N s^2.
}
\tag{2}
]

Thus the six-atom class (P), which appears in both the early and late squareclass identities, cancels completely. The residual class is the squarefree part of (ABCD/2), not an unspecified Gaussian or matching-network twist.

### Proof

First, M-142 and M-161 give
[
\begin{aligned}
[\Pi_{\mathcal A}\mathcal L_6/\mathcal H_9^{\Pi}]
&=[2DEFG]\,[ABC\,P\,EFG]\\
&=[2ABCD\,P],
\end{aligned}
]
because ((EFG)^2) is a square. By the definition of (N),
[
[ABCD]=[2N],
]
so
[
\boxed{
[\Pi_{\mathcal A}\mathcal L_6/\mathcal H_9^{\Pi}]=[NP].
}
\tag{3}
]

Next, M-160 gives
[
[\Pi_{\mathcal A}\mathfrak G_3(\mathcal H_9)/\mathcal W]=[P],
]
or, equivalently,
[
[\Pi_{\mathcal A}]=[P\mathcal W/\mathfrak G_3(\mathcal H_9)].
\tag{4}
]
Substitute (4) into (3):
[
[P\mathcal W\mathcal L_6/
(\mathfrak G_3(\mathcal H_9)\mathcal H_9^{\Pi})]=[NP].
]
Cancel the common class ([P]). This is (1), and (2) is the definition of equality of positive rational squareclasses. \(\square\)

## 4. What the identity means—and does not mean

This is a precise bridge between three levels of the main branch:

1. **K4 / quarter-character layer:** (\mathcal W) is the early twist-coordinate product.
2. **Matching-leg / hypotenuse layer:** (\mathcal L_6/\mathcal H_9^{\Pi}) is the late normalized-leg to hypotenuse product quotient.
3. **Nine-network incidence layer:** (\mathfrak G_3(\mathcal H_9)) is the three-fold gcd energy, which corrects the raw product comparison.

The result says that after the higher hypotenuse gcd energy is included, the quotient carries exactly the physical squarefree invariant (N). This is stronger as a crosswalk than merely observing that M-100 and M-159 both contain a factor (2): it removes the six-atom class and identifies the remaining global class.

It does **not** say that (N) is a square, that the quotient is a nonsquare for every hypothetical cuboid, or that any of the factors is separately a square. It gives a necessary identity, not a contradiction. It uses no E1, Kummer-rank, or Smith-rank hypothesis.

## 5. Literature search and priority boundary

A targeted search was made for an equivalent perfect-cuboid identity combining (i) the product of normalized matching-triangle legs, (ii) the nine primitive face/body/matching hypotenuses, (iii) a higher gcd-incidence energy, and (iv) the K4/quarter-character squareclass. No equivalent statement was located in the inspected results.

The literature contains adjacent frameworks:
- Top and Yui, *Congruent number problems and their variants*, surveys the congruent-number/elliptic-curve approach and rational cuboids, but does not state this multi-network gcd-energy quotient: https://doi.org/10.1017/9781139049801.020
- Paulsen and West, *On perfect cuboids and CN-elliptic curves*, relates a hypothetical cuboid to congruent-number elliptic curves and three associated triangles, but does not state the nine-network area/hypotenuse energy or the quotient (1): https://math.uh.edu/~hjm/Vol48-2.html
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives Gaussian-integer cuboid parametrizations, but the inspected paper does not contain this normalized-leg / nine-hypotenuse gcd-energy identity: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- The standard congruent-number literature explains why right-triangle area squareclasses correspond to elliptic curves; that is background for the triangle framework, not prior art for the cross-network identity.

The literature search did not supply the answer; the identity is proved here by exact composition of M-100, M-139, M-142, M-159/M-160, and M-161. The novelty claim is limited to this exact cross-theorem squareclass synchronization relative to the inspected corpus. No exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search has been completed.

## 6. Dependencies and status

- M-100: quarter-character product squareclass ([\mathcal W]=[2]) (context for the early layer; the displayed proof can also proceed through M-160).
- M-139/M-161: nine-hypotenuse product and six-leg quotient squareclass.
- M-142: nine-area product squareclass.
- M-159/M-160: area/three-fold-hypotenuse-energy squareclass and its quarter-character synchronization.

**Proof status:** hand proof by exact squareclass composition. No new computation, Lean formalization, or independent obstruction is claimed. M-162 is a derived cross-theorem identity; it does not prove E1 or perfect-cuboid nonexistence.
