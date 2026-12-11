# M-162 — congruent-number product and six-leg / nine-hypotenuse squareclass separation

**Date:** 2026-12-11  
**Status:** exact hand-proved cross-theorem identity. The squareclasses are always distinct; the ratio between them is the explicit nonsquare class ([2DZ]). This is a necessary invariant comparison, not a cuboid obstruction.

## 1. Pattern noticed across early and late theorem families

The early congruent-number/Kummer work and the late normalized-triangle product work encode products built from the same hypothetical cuboid, but in very different coordinates:

- M-76 (from the earlier M-13 identity) proves that the three positive half-angle parameters of the derived right triangles satisfy
  [
  [t_1t_2t_3]=[N],qquad N=\operatorname{sf}(ABCD/2).
  ]
- M-161 compares the product \(\mathcal L_6\) of the six normalized matching-triangle legs with the product \(\mathcal H_9\) of the nine primitive face/body/matching hypotenuses:
  [
  [\mathcal L_6/\prod\mathcal H_9]=[2NDZ].
  ]
  Here \(Z=EFG/P\), \(P=uveq_Aq_Bq_C\), and M-139 identifies \(DZ\) as the LCM of the nine primitive hypotenuses.

This suggests the question:

> **Question.** Does the early congruent-number product \(t_1t_2t_3\) have the same squareclass as the late six-leg / nine-hypotenuse quotient, or is there a forced twist between these two coordinate systems?

The answer is exact: they are **never** in the same squareclass. Their quotient is \([2DZ]\), which is nontrivial because \(D\) and \(Z\) are odd.

## 2. Theorem (M-162)

For every hypothetical primitive positive perfect cuboid with integral face and body diagonals, let
[
t_1=\frac{AD}{EF+BC},\quad
t_2=\frac{BD}{EG+AC},\quad
t_3=\frac{CD}{FG+AB},
]
and let \(\mathcal L_6\) and \(\mathcal H_9\) be as in M-161. Then
[
\boxed{
\left[
\frac{\mathcal L_6}
{(\prod_{H\in\mathcal H_9}H)t_1t_2t_3}
\right]=[2DZ].
}
\tag{1}
]
In particular,
[
\boxed{
[\mathcal L_6/\prod\mathcal H_9]\ne[t_1t_2t_3].
}
\tag{2}
]
More precisely, the 2-adic valuation of any positive rational representative of the class on the left of (1) is odd, since
[
v_2(2DZ)=1
]
and both \(D\) and \(Z\) are odd.

### Proof

M-76 gives
[
[t_1t_2t_3]=[N].
]
M-161 gives
[
[\mathcal L_6/\prod\mathcal H_9]=[2NDZ].
]
Dividing these squareclasses (equivalently, multiplying, since every squareclass has order two) gives
[
\left[
\frac{\mathcal L_6}
{(\prod\mathcal H_9)t_1t_2t_3}
\right]=[2NDZ][N]=[2DZ].
]
A primitive perfect cuboid has odd body diagonal \(D\). M-116/M-139 give \(Z=x_Ex_Fx_G\) coprime to \(D\), and each \(x_E,x_F,x_G\) is odd; hence \(Z\) is odd. Therefore \(v_2(2DZ)=1\), so \(2DZ\) is not a rational square. This proves (1) and (2). \(\square\)

## 3. What is fixed, and what is not

The theorem gives a forced **separation**, not a fixed universal twist of \([2]\):

- The ratio is exactly \([2DZ]\), not merely \([2]\).
- Its 2-primary squareclass coordinate is always nontrivial.
- Its odd part is \([DZ]\), the squareclass of the nine-hypotenuse LCM. Every prime dividing \(DZ\) is \(1\pmod4\), but the current theorem network does not determine the parity of all those prime exponents.
- Thus the two compared classes are always different, while the odd part of the difference is not shown to be constant.

This is a genuine cross-coordinate constraint, but it does not determine whether \([\mathcal L_6/\prod\mathcal H_9]\) itself is trivial, prove E1, or exclude a perfect cuboid.

## 4. Literature search and answer

The targeted search asked whether published perfect-cuboid or congruent-number work identifies the product of the three derived-triangle half-angle parameters with a normalized matching-leg / nine-primitive-hypotenuse product quotient, or records the forced squareclass \([2DZ]\) between them.

The inspected literature supplies the two adjacent frameworks, but not this comparison:

- Asiryan's congruent-number/half-angle framework supplies the three parameters \(t_i\) and the squarefree invariant \(N=\operatorname{sf}(ABCD/2)\); the repository's M-76 identity is an explicit squareclass crosswalk within that framework.
- Plick's *A New Constraint on Perfect Cuboids* studies divisibility of the seven physical segment lengths, not the normalized six matching legs or nine primitive hypotenuses: https://math.colgate.edu/~integers/r3/r3.pdf.
- Roberts' *Some constraints on the existence of a perfect cuboid* studies space-diagonal prime restrictions and modular constraints, not this product quotient: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf.
- Colman's Gaussian-integer cuboid parametrization and the standard Euclid parametrization of primitive Pythagorean triangles provide adjacent tools, but the inspected sources do not state (1).

Search results also returned general congruent-number and primitive-Pythagorean-triangle literature, without the cuboid-specific cross-network identity. No equivalent statement was located in the inspected sources. This is a targeted negative search result, not an absolute priority certificate; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

The answer is therefore derived directly from M-76 and M-161. The novelty claim is limited to the explicit cross-family separation (1), not to the half-angle parametrization, the six-leg product, or the nine-hypotenuse cube law individually.

## 5. Dependencies and scope

- M-76 / M-13: \([t_1t_2t_3]=[N]\).
- M-139 / M-116: \(Z=EFG/P\), \(\gcd(D,Z)=1\), and the nine-hypotenuse LCM \(DZ\).
- M-161: \([\mathcal L_6/\prod\mathcal H_9]=[2NDZ]\).

The proof is a hand calculation in \(\mathbb Q_{>0}^*/\mathbb Q_{>0}^{*2}\). It is conditional on a hypothetical primitive perfect cuboid and yields no existence or nonexistence result.
