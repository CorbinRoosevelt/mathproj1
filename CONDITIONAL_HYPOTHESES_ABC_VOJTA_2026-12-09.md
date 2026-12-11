# Conditional conjectural assumptions for the perfect-cuboid project

**Status:** user-authorized working hypotheses, adopted 2026-12-09  
**Applies to:** all subsequent research on this project unless the user withdraws or narrows them  
**Logical status:** conditional axioms for exploration; not claims that the conjectures have been proved or independently verified

The user explicitly authorizes the research to proceed on the assumption that **both the abc conjecture and Vojta's conjecture are true**. We are to use them wherever they genuinely help. This instruction is a standing research assumption, not evidence for either conjecture and not permission to suppress hypotheses or exceptional sets in an application.

## 1. abc conjecture

Use the standard abc conjecture over \(\mathbb Q\): for every \(\varepsilon>0\), there is a constant \(C_\varepsilon>0\) such that every triple of pairwise-coprime positive integers \(a,b,c\) with \(a+b=c\) satisfies
\[
c\le C_\varepsilon\,\operatorname{rad}(abc)^{1+\varepsilon},
\qquad
\operatorname{rad}(n)=\prod_{p\mid n}p.
\]
Equivalent standard sign and primitive-triple formulations may be used after checking the coprimality and nonzero conditions.

Do not silently assume a uniform abc statement over all number fields, an effective constant, or a stronger error term unless it follows from the stated hypotheses or is separately authorized.

## 2. Vojta's conjecture

Assume the standard full Vojta conjecture for algebraic points over number fields, in its applicable height-inequality formulations. In particular, for a number field \(k\), a smooth projective geometrically integral variety \(X/k\), a reduced simple-normal-crossings divisor \(D\), a big divisor \(A\), a finite set of places \(S\) containing the archimedean places, and a degree bound \(r\), use the standard prediction that for every \(\varepsilon>0\) there are a proper Zariski-closed exceptional set \(Z\) (containing the support of \(D\)) and a constant \(C\) such that
\[
m_{D,S}(P)+h_{K_X}(P)
\le d_k(P)+\varepsilon h_A(P)+C
\]
for algebraic points \(P\notin Z\) with \([k(P):k]\le r\). Here the proximity function, canonical height, big-divisor height, and normalized logarithmic discriminant are taken in a consistent standard normalization.

Vojta's conjecture has several equivalent and specialized formulations in the literature. For each application, record the exact formulation being invoked, its field, variety, divisor, degree bound, height normalization, and exceptional set. Do not replace the exceptional-set conclusion by a claim about all points. Do not infer an effective height bound unless the chosen version actually supplies one.

## 3. Use policy

1. These two conjectures may be invoked as **assumptions** in derivations, reductions, and conditional theorems. Mark every resulting statement clearly, for example: “Conditional on abc” or “Conditional on Vojta.”
2. If a proof uses both, say so. If Vojta alone suffices, do not claim abc was needed.
3. The standard abc conjecture over \(\mathbb Q\) is not a license to use arbitrary number-field abc estimates. If the Vojta application is over a number field or a bounded-degree extension, state that Vojta is the source of the estimate.
4. Vojta's exceptional Zariski-closed set is a central part of the hypothesis. A proposed application to a curve or surface must show that the relevant cuboid points are not all trapped in the exceptional set; if they may be, analyze those components separately.
5. Check that the chosen divisor is simple normal crossings (or state the precise extension being assumed), that the height is associated to a big divisor, and that the points have the required degree bound.
6. Track constants and quantifiers. A qualitative inequality with an unspecified constant is not an effective numerical bound. Do not claim effectivity, uniformity in the field, or a computable exceptional set without additional hypotheses.
7. The conjectures may be used to attack every branch, including the primary product-only branch. They do not alter the project's global-coverage, proof-audit, or no-overclaiming rules.

## 4. First application targets

When resuming mathematics, prioritize testing whether these assumptions yield a genuine height bound or finiteness statement for the product-only family:
- homogenize the simultaneous square conditions in the normalized variables and identify a projective variety and boundary divisor;
- determine whether the relevant rational points have bounded degree (they should be rational in the present integer normal form, but verify each proposed parametrization);
- test whether the cuboid family is Zariski dense in the ambient variety or lies in a proper exceptional locus;
- if the exceptional locus is proper, analyze its irreducible components and their intersections with the product-only equations;
- compare the resulting height/radical estimate with the exact support and gcd identities in the corrected \(h_1,h_0,s_0\) normalization.

The immediate goal is not to cite Vojta abstractly. It is to build an explicit arithmetic-geometric model in which the conjecture's divisor, heights, and exceptional set can be calculated and shown to constrain every hypothetical product-only cuboid.

## 5. Interpretation

The user's statement that they have good authority for the truth of both conjectures is recorded as the reason for adopting these working assumptions. It is not a mathematical proof, a citation, or a change in the established status of either conjecture. Research outputs that depend on these assumptions are conditional results, not unconditional solutions of the perfect-cuboid problem.
