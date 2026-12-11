# 81-entry cross-gcd energy versus the eighteen-triangle aggregate

**Date:** 2026-12-11  
**Type:** crosswalk discovered by scanning the full main-branch theorem chain, from the physical-atom and matching-leg results through the nine-triangle and corrected cross-gcd results.  
**Status:** exact rational squareclass identity, hand-derived from M-171 and M-172. This is a new repository crosswalk, not a new independent obstruction or a claim of absolute bibliographic priority.

## 1. The pattern and question

The main branch has two different ways to aggregate the same nine-area / nine-hypotenuse geometry:

- M-172 multiplies all nine primitive triangle areas by all nine primitive triangle hypotenuses. Its eighteen-object product has the exact form
$$
  \\Pi_{18}=2EFGZ\\,(D^2ZW)^2.
$$
- M-125/M-140 aggregate pairwise gcd overlaps inside the nine-hypotenuse family, while M-143/M-171 aggregate the 81 gcds between the nine areas and nine hypotenuses. M-171 is important because it repairs the earlier formula by retaining balanced ordinary-edge primes in the correction factor \(\mathcal B\).

The early physical-support and matching-leg results (M-75–M-83 and M-107/M-112) distinguish primes visible in the squarefree physical support from balanced primes that are invisible to that support. The later nine-network results (M-139–M-172) aggregate the primitive areas and hypotenuses. This suggests a question that is not answered by either product law separately:

> **Question.** What is the exact squareclass of the 81-entry area–hypotenuse cross-gcd energy divided by the eighteen-object area/hypotenuse product? In particular, does the balanced-prime correction from M-171 survive this comparison, or does the eighteen-object aggregate cancel it?

**Answer:** it survives, with an explicit geometric normalization:
$$
\boxed{
\left[\frac{\mathscr C}{\Pi_{18}}\right]
=
\left[\frac{D\,\Omega\,\mathcal B}{2EFG}\right]
\quad\text{in }\mathbb Q_{>0}^{*}/\mathbb Q_{>0}^{*2}.
}
\tag{1}
$$
Thus the balanced correction is not erased by passing to the eighteen-object product. The quotient records it together with the diagonal-atom overlap factor \(\Omega\), the body diagonal, and the fixed face-diagonal denominator.

## 2. Definitions and inputs

Let \(\mathcal A_9\) be the nine primitive triangle areas and \(\mathcal H_9\) the nine primitive triangle hypotenuses. Put
$$
\Pi_{18}=\left(\prod_{U\in\mathcal A_9}U\right)
          \left(\prod_{K\in\mathcal H_9}K\right),
\qquad
\mathscr C=\prod_{U\in\mathcal A_9}\prod_{K\in\mathcal H_9}\gcd(U,K).
$$
Use the M-171 notation
$$
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
\Omega=\prod_{X=A,B,C}\gcd(q_X,X/q_X),\quad
\Delta=\gcd(Q,T),
$$
$$
R=\gcd(h_A,h_B,h_C),\qquad
Z=x_Ex_Fx_G.
$$
For a balanced ordinary-edge prime, M-171 defines \(c_p\) as its valuation in the relevant atom \(v,u,e\), and \(\alpha_p\) as its valuation in the corresponding normalized face hypotenuse \(x_E,x_F,x_G\). Its correction factor is
$$
\mathcal B=
\prod_{p\in\mathcal P_{\rm bal}}
p^{12\min(c_p,\alpha_p)+3\min(2c_p,\alpha_p)}.
\]

The two established product identities are:

- M-171:
$$
  \mathscr C=D^9\Omega^9\Delta^4Z^3R^4\mathcal B.
  \tag{2}
$$
- M-172:
$$
  \Pi_{18}=2EFGZ\,(D^2ZW)^2.
  \tag{3}
$$

No E1, Kummer-rank, or Smith-rank assumption is used in either input.

## 3. Proof of the crosswalk

Divide (2) by (3):
$$
\frac{\mathscr C}{\Pi_{18}}
=
\frac{D^9\Omega^9\Delta^4Z^3R^4\mathcal B}
{2EFGZ\,(D^2ZW)^2}.
$$
The factors \(\Delta^4\), \(R^4\), and \((D^2ZW)^2\) are rational squares. The remaining factor is
$$
\frac{D^9\Omega^9Z^3\mathcal B}{2EFGZ\,D^4Z^2}
=
\frac{D^5\Omega^9\mathcal B}{2EFG}.
$$
Since \(D^5\Omega^9\) has squareclass \(D\Omega\), this proves (1):
$$
\boxed{
\left[\frac{\mathscr C}{\Pi_{18}}\right]
=\left[\frac{D\Omega\mathcal B}{2EFG}\right].
}
$$
Equivalently, the positive rational number
$$
\frac{2EFG\,\mathscr C}{D\Omega\mathcal B}
$$
is a rational square. This is an exact identity of squareclasses; no divisibility between \(\mathscr C\) and \(\Pi_{18}\) is asserted. \(\square\)

## 4. What happens at a balanced ordinary-edge prime

This local check explains why \(\mathcal B\) is genuinely retained.

Take \(p\mid v\) and \(p\mid x_E\), with
$$
c=v_p(v)>0,\qquad \alpha=v_p(x_E)>0.
$$
The other two balanced cases \((u,x_F)\) and \((e,x_G)\) are cyclic. M-171 gives the nine-area valuation profile
$$
(0,c,c,c,c,c+\alpha,0,0,2c)
$$
and the nine-hypotenuse profile has exactly three nonzero entries, each equal to \(\alpha\). Therefore
$$
v_p(\Pi_{18})=7c+4\alpha.
\tag{4}
$$
The 81-entry cross-gcd energy has
$$
v_p(\mathscr C)
=12\min(c,\alpha)+3\alpha+3\min(2c,\alpha).
\tag{5}
$$
Subtracting (4) from (5) and reducing modulo two gives
$$
oxed{
v_p(\mathscr C/\Pi_{18})
\equiv c+\alpha+\min(2c,\alpha)\pmod2.
}
\tag{6}
$$
This agrees with the right side of (1): at such a prime, \(p\nmid D\Omega\), while \(v_p(E)=c+\alpha\), and \(v_p(\mathcal B)=12\min(c,\alpha)+3\min(2c,\alpha)\).

The parity in (6) has a useful two-case form:
$$
v_p(\mathscr C/\Pi_{18})\equiv
\begin{cases}
c\pmod2,&\alpha\le2c,\\
c+\alpha\pmod2,&\alpha>2c.
\end{cases}
$$
So the cross-network quotient detects a thresholded interaction between the ordinary-atom exponent and the normalized face-hypotenuse exponent. This is precisely the information that would be lost by incorrectly setting \(\mathcal B=1\).

For comparison, the eighteen-object product alone has parity \(c\) at this balanced prime, while the M-171 cross-gcd energy has parity \(\alpha+\min(2c,\alpha)\). Their quotient combines both contributions as in (6).

## 5. Interpretation across the theorem chain

This identity links three different kinds of prime information:

1. **Physical support and matching legs (early branch).** M-75–M-83 and M-107/M-112 classify the physical atom support and its valuation-leader information. Balanced ordinary-edge primes can be invisible to \(N_{\rm odd}\), so they cannot be reconstructed from that squarefree support alone.
2. **Primitive area/hypotenuse product (middle and later branch).** M-139/M-142 and M-172 give the nine-hypotenuse, nine-area, and eighteen-object product laws.
3. **Cross-network gcd incidence (later correction).** M-171 records the balanced overlap contribution to all 81 area–hypotenuse gcds through \(\mathcal B\).

The new crosswalk says that the global 81-versus-18 comparison retains exactly the correction in the squareclass, rather than collapsing to the uncorrected \(D\Omega/(2EFG)\) expression. It therefore provides a consistency check for any future attempt to simplify the 81-entry energy or infer it from the eighteen-object product.

It does **not** show that \(\mathcal B\) is nontrivial for an actual perfect cuboid: the balanced-prime profile is known to occur in an Euler brick, but no perfect cuboid is known. Nor does the identity prove E1, force a square, or prove nonexistence.

## 6. Literature check and boundary

A targeted search was made for a perfect-cuboid identity combining (i) the product of the nine primitive areas and nine primitive hypotenuses, (ii) the 81 cross-gcd energy between those two families, and (iii) a balanced ordinary-edge / normalized-face-hypotenuse correction. No equivalent statement was found in the inspected sources.

The literature does contain adjacent ingredients:
- Wongpradit and Sangwisut, *The group of primitive Pythagorean triples over Gaussian integers* (Heliyon 9 (2023), e16747), study Gaussian-integer primitive triples and enumeration at a fixed hypotenuse, but not the cuboid's nine-area/nine-hypotenuse cross-gcd energy. https://doi.org/10.1016/j.heliyon.2023.e16747
- Korec, *Lower bounds for perfect rational cuboids* (1992), gives prime restrictions on the body diagonal and related cuboid constraints, not this two-network aggregate quotient.
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops Gaussian-integer cuboid parametrizations, not the 81-entry area–hypotenuse gcd array.
- The recent AMRAL common-hypotenuse search programme reports a bounded exclusion through body diagonal \(10^{12}\), explicitly a bounded search rather than a global product identity: https://amral.evemisslab.com/en/perfect-cuboid/papers/search-to-1e12/

The search did not provide an answer; equation (1) is obtained directly by composing M-171 and M-172. The novelty claim is limited to this exact cross-theorem squareclass comparison relative to the inspected corpus. This is not an exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority review.

## 7. Dependencies and scope

- M-171: corrected 81-entry area–hypotenuse cross-gcd energy and balanced correction \(\mathcal B\).
- M-172: eighteen-triangle aggregate product and its exact square factor.
- M-75–M-83, M-107/M-112: early physical support and matching-leg context.
- M-139/M-142: nine-hypotenuse and nine-area product inputs.

The theorem is conditional only on a hypothetical primitive positive perfect cuboid with integral face and body diagonals, exactly as its M-171/M-172 inputs are. It adds no existence or nonexistence conclusion.
