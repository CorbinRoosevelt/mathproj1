# Cross-theorem scan — eighteen-object product versus three-fold hypotenuse gcd energy

**Date:** 2026-12-11  
**Scope:** main-branch theorem registry M-01–M-175, with focused proof-level checks of the physical-atom/matching-leg layer (M-75–M-83), the nine-hypotenuse and gcd-matrix layer (M-116–M-140), and the area/eighteen-object layer (M-142, M-159–M-175).  
**Status:** exact hand-proved redundancy identity. The pattern is real, but it is not a new independent theorem or obstruction. No new M-number is assigned.

## 1. The question

Let
\[
\Pi_A=\prod_{U\in\mathcal A_9}U,\qquad
\Pi_H=\prod_{H\in\mathcal H_9}H,\qquad
\Pi_{18}=\Pi_A\Pi_H,
\]
where \(\mathcal A_9\) and \(\mathcal H_9\) are the nine primitive triangle areas and nine primitive triangle hypotenuses of a hypothetical primitive perfect cuboid.

Let
\[
\mathfrak G_3=
\prod_{\substack{I\subseteq\{1,\ldots,9\}\\|I|=3}}
\gcd(H_i:i\in I)
\]
be the three-fold gcd energy of the nine hypotenuses (the product of the 84 three-entry gcds). Use the M-139/M-140 notation
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad Z=EFG/(uveQ),\quad
R=\gcd(h_A,h_B,h_C),\quad \Delta=\gcd(Q,T).
\]

The apparent pattern is that M-172's product of all 18 primitive measurements and M-159's product of the area network with the hypotenuse three-fold gcd energy both have squareclass \([2P]\), where \(P=uveQ\).

> **Question.** Is this equality of squareclasses accidental, or is there an exact rational-square quotient relating the two integers?

## 2. Exact answer

M-139 gives
\[
\Pi_H=(DZ)^3.
\]
M-140's \(k=3\) entry in the complete subset-gcd spectrum gives
\[
\mathfrak G_3=DZ\,R^8\Delta^2.
\]
Since \(\Pi_{18}=\Pi_A\Pi_H\), cancellation of the common nonzero factor \(\Pi_A\) gives
\[
\boxed{
\frac{\Pi_{18}}{\Pi_A\mathfrak G_3}
=\frac{\Pi_H}{\mathfrak G_3}
=\frac{(DZ)^3}{DZ R^8\Delta^2}
=\left(\frac{DZ}{R^4\Delta}\right)^2.
}
\tag{1}
\]
This is an exact identity in positive rationals. Equivalently,
\[
\boxed{\Pi_{18}
=\Pi_A\mathfrak G_3
\left(\frac{DZ}{R^4\Delta}\right)^2.}
\tag{2}
\]
Thus the 18-object product and the area-product-times-three-fold-hypotenuse-energy have not merely the same squareclass: their quotient is the explicitly displayed rational square.

## 3. Relation to M-159 and M-172

M-159 states
\[
P\Pi_A\mathfrak G_3
=2(DEFG\,W\,R^4\Delta)^2.
\]
Multiplying this by the square factor in (1), and using \(EFG=PZ\), yields
\[
\begin{aligned}
\Pi_{18}
&=\frac{2(DEFG\,W\,R^4\Delta)^2}{P}
  \left(\frac{DZ}{R^4\Delta}\right)^2\\
&=2P(D^2Z^2W)^2.
\end{aligned}
\tag{3}
\]
This is exactly M-172's aggregate product formula, since M-172 writes
\[
\Pi_{18}=2EFGZ(D^2ZW)^2
\]
and \(EFG=PZ\).

Consequently, **M-172's global product identity is arithmetically equivalent to M-159 after the universal square transfer (1)**. The two theorems emphasize different presentations:
- M-159 packages the area product with the three-fold gcd energy.
- M-172 packages the area product with all nine hypotenuses.
- M-139/M-140 provide the exact square factor converting one package into the other.

This does not make either theorem false or useless. It identifies a dependency/redundancy that was not explicit in their registry dependency lists.

## 4. Primewise interpretation

For every prime \(p\), without restricting to \(N_{\rm odd}\),
\[
v_p(\Pi_{18})-v_p(\Pi_A\mathfrak G_3)
=2v_p(DZ)-8v_p(R)-2v_p(\Delta),
\]
which is even. The parity equality is therefore global and exact, not merely a consequence of the support-specific valuation tables in M-167/M-172.

On the other hand, the *integer valuations* need not agree: their difference is twice the valuation of \(DZ/(R^4\Delta)\). The identity transfers squareclass information, not the full valuation magnitude. M-172's local minimum-endpoint parity and M-159's global squareclass package are thus two views of the same parity character, while M-140 records the exact valuation correction.

## 5. Proof boundary and dependency correction

The proof uses only:
- M-139: \(\Pi_H=(DZ)^3\);
- M-140: \(\mathfrak G_3=DZ R^8\Delta^2\);
- the definitions \(\Pi_{18}=\Pi_A\Pi_H\).

M-159 and M-172 are then two equivalent evaluations of the same side after inserting M-142's area product. No new cuboid hypothesis beyond those already in the cited theorems is introduced. The quotient is rational, so no unsupported claim that \(R^4\Delta\mid DZ\) is made.

**Disposition:** record as a cross-theorem exact redundancy/consistency identity, not as a new M-claim. It supplies a clean dependency edge M-139/M-140 \(\Rightarrow\) the conversion factor between M-159 and M-172. It gives no new local obstruction, no E1 proof, and no perfect-cuboid nonexistence result.

## 6. Literature search

The targeted search asked whether the perfect-cuboid literature contains the exact product of the nine primitive hypotenuses divided by their three-fold subset-gcd energy, or an equivalent formula relating the 18-object product to an area-product/gcd-energy package. Searches returned adjacent material on primitive Pythagorean triangles, Euler bricks, cuboid congruences, and Gaussian parametrizations, but no statement of this cuboid-specific identity.

Relevant adjacent sources located:
- John Leech, *A Remark on Rational Cuboids* (1981), on rational-cuboid constructions and simultaneous quadratic structure: https://doi.org/10.4153/CMB-1981-058-1
- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), on congruence and prime-divisor constraints: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, on divisibility among the seven segment lengths: https://math.colgate.edu/~integers/r3/r3.pdf
- Standard primitive-Pythagorean-triangle references, which cover the individual triangle parametrization/area identities but not this nine-triangle gcd-energy comparison.

The search did **not** supply the answer; the answer is the direct derivation (1) from M-139/M-140. Because (1) is a short formal consequence of repository identities, it is not presented as a standalone literature novelty. The search is targeted, not exhaustive, and cannot certify absolute priority for the surrounding cuboid-specific formulas.

## 7. Main-branch scan notes

The scan was not restricted to the newest theorem numbers. The registry and dependency summaries were read across the original physical-atom and derived-triangle layer (M-75–M-80), the weighted-star/Kummer/Gaussian layer (M-83–M-107), the matching/body/face hypotenuse and gcd-matrix layer (M-116–M-140), and the nine-area/eighteen-object layer (M-142–M-175). Several apparent cross-family patterns already have explicit audits (for example M-165/M-166, M-169/M-170, M-173–M-175, and the eighteen-product/area-ratio audit). The identity above is an additional exact link among M-139, M-140, M-159, and M-172; it is a redundancy/consistency result rather than a new independent arithmetic restriction.

A registry-wide read is not the same as re-proving every historical component theorem. This note verifies the displayed composition from the cited theorem statements and does not upgrade any source's recorded proof/evidence status.
