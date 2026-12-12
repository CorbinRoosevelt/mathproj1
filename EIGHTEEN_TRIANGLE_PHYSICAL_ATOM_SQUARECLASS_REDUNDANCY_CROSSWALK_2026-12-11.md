# Eighteen-triangle aggregate and the early six-atom character: redundancy crosswalk

**Date:** 2026-12-11  
**Type:** cross-era theorem scan and exact squareclass audit.  
**Status:** exact hand proof. This records a real pattern but classifies the apparent new information as **redundant**: the eighteen-object aggregate and the earlier area/three-fold-hypotenuse-energy aggregate have the same squareclass. No new M-claim, E1 result, or perfect-cuboid obstruction is asserted.

## 1. Pattern and question

A scan across the early physical/K4 and quarter-character results and the later nine-triangle results reveals two apparently different global measurements:

- The early physical layer has the six pairwise-coprime gcd atoms
  \[
  P=uveq_Aq_Bq_C.
  \]
  M-77 reconstructs their six parity coordinates from six observations, while M-100 gives the fixed quarter-character product
  \[
  [W_AW_BW_C]=[2].
  \]
- The later nine-area / nine-hypotenuse layer has the eighteen-object product \(\Pi_{18}=\Pi_A\Pi_H\) of M-172.
- M-159 independently couples the nine-area product to the three-fold gcd energy \(\mathfrak G_3\) of the nine hypotenuses.

This suggests the cross-era question:

> **Question.** Does the eighteen-object product carry a new squareclass character, or is it exactly the same physical six-atom parity character already measured by M-159's area/three-fold-energy product? If the two are the same, is the agreement merely modulo squares, or is there an exact square quotient?

**Answer:** it is exactly the same squareclass, and the quotient is an explicit rational square. The apparent extra aggregate is not an independent parity observation.

## 2. Definitions and established inputs

Write
\[
P=uveq_Aq_Bq_C,\qquad Z=\frac{EFG}{P},\qquad
\Pi_{18}=\Pi_A\Pi_H,
\]
where \(\Pi_A\) and \(\Pi_H\) are respectively the products of the nine primitive triangle areas and nine primitive triangle hypotenuses. Let
\[
\mathfrak G_3=\prod_{|I|=3}\gcd(H_i:i\in I)
\]
be the indexed three-fold gcd energy of the nine hypotenuses. Also use M-140's
\[
R=\gcd(h_A,h_B,h_C),\qquad \Delta=\gcd(Q,D/Q),\qquad Q=q_Aq_Bq_C.
\]

The relevant exact inputs are:

- M-139: \(\Pi_H=(DZ)^3\) and \(PZ=EFG\).
- M-140: \(\mathfrak G_3=DZ\,R^8\Delta^2\).
- M-142: \(\Pi_A=2DEFG\,W^2\) for an integer \(W\).
- M-159:
  \[
  P\Pi_A\mathfrak G_3=2(DEFG\,W\,R^4\Delta)^2.
  \]
- M-172:
  \[
  \Pi_{18}=2EFGZ(D^2ZW)^2.
  \]

## 3. Exact synchronization theorem

First, M-172 and \(EFG=PZ\) give
\[
\Pi_{18}=2PZ^2(D^2ZW)^2.
\]
Therefore
\[
\boxed{[\Pi_{18}]=[2P].}\tag{1}
\]

Independently, M-159 gives
\[
\boxed{[\Pi_A\mathfrak G_3]=[2P].}\tag{2}
\]
Thus the two aggregates have the same squareclass:
\[
\boxed{[\Pi_{18}]=[\Pi_A\mathfrak G_3]=[2P].}\tag{3}
\]

There is a stronger exact identity. By M-139 and M-140,
\[
\frac{\Pi_{18}}{\Pi_A\mathfrak G_3}
=\frac{\Pi_H}{\mathfrak G_3}
=\frac{(DZ)^3}{DZ\,R^8\Delta^2}
=\boxed{\left(\frac{DZ}{R^4\Delta}\right)^2.}\tag{4}
\]
The quotient is a rational square, not merely a number with trivial squareclass. This exact ratio also shows that the equality in (3) is already forced by the hypotenuse product and its three-fold gcd energy; M-159 supplies an independent route to the common physical class \([2P]\).

For comparison with the early quarter-character layer, M-100 gives \([W_AW_BW_C]=[2]\), and M-160 gives
\[
\left[\frac{\Pi_A\mathfrak G_3}{W_AW_BW_C}\right]=[P].
\]
Combining with (3),
\[
\boxed{\left[\frac{\Pi_{18}}{W_AW_BW_C}\right]=[P].}\tag{5}
\]
So the eighteen-object aggregate, after removal of the fixed quarter-character product, reads exactly the total six-atom character.

## 4. Interpretation in the early F2 language

Because \(u,v,e,q_A,q_B,q_C\) are pairwise coprime, for each odd prime \(p\) the parity of \(v_p(P)\) is the sum in \(\mathbb F_2\) of the six atom-parity coordinates:
\[
v_p(P)\equiv
v_p(u)+v_p(v)+v_p(e)+v_p(q_A)+v_p(q_B)+v_p(q_C)
\pmod2.
\]
Equation (1) says that the odd-prime parity of \(\Pi_{18}\) is this one scalar functional of the physical six-atom vector. It is therefore a late geometric realization of the *total atom parity character*, not a seventh independent atom observation. M-77's six-observation decoder still contains strictly more information: it reconstructs all six coordinates, whereas the product \(\Pi_{18}\) records only their sum.

There is an important boundary. M-165 proves that the abstract all-six common-twist kernel in the genus-five Kummer operator is not thereby identified with the physical atom product \(P\). The identity above supplies no homomorphism from the six physical atoms to the six genus-five sum-form squareclasses. The equality of two all-six-looking parity characters must not be promoted to an arithmetic identification of those coordinate systems.

## 5. Literature check

A targeted search for a perfect-cuboid identity equating the squareclass of the product of all nine primitive triangle areas and nine primitive hypotenuses with the squareclass of the nine-area product times the three-fold hypotenuse gcd energy did not locate an equivalent statement. The inspected cuboid sources give adjacent Pythagorean, divisibility, and Gaussian parametrization results, but not these normalized nine-object families and their higher gcd energy:

- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), including the restriction that prime factors of the space diagonal are \(1\bmod4\): https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Valeriu Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014), which studies Euclid-generated face triangles in a restricted parity class and explicitly does not assume all generating pairs coprime: https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), for Gaussian-integer cuboid parametrization: https://www.fq.math.ca/Scanned/32-3/colman.pdf

The search did not provide an external answer to the exact cross-network question; equations (1)–(5) answer it directly from M-139/M-140/M-159/M-160/M-172. The novelty boundary is deliberately modest: this is a repository crosswalk and redundancy classification, not a claim that the underlying product manipulations are deep or that the result is an independent obstruction. The literature check is targeted, not exhaustive.

## 6. What is real, and what is a false positive

**Real pattern:** three separately developed layers—the physical atom product, the nine-area/three-fold-hypotenuse energy, and the eighteen-object aggregate—carry the same squareclass \([2P]\). The exact quotient in (4) explains why.

**False positive:** treating \(\Pi_{18}\) as a new independent squareclass constraint after M-159. It is not. The two quantities differ by the explicit square \((DZ/(R^4\Delta))^2\).

**No further conclusion:** \(P\) is not shown to be a square; M-160's nontriviality statements and M-77's information-reconstruction theorem do not turn (1) into a contradiction. No E1 condition, Kummer-rank hypothesis, Smith-rank hypothesis, existence result, or nonexistence result is used or obtained.

## 7. Dependencies and crosslinks

- M-77: six-observation reconstruction of the physical atom parities.
- M-100: \([W_AW_BW_C]=[2]\).
- M-139/M-140: nine-hypotenuse product and three-fold gcd energy.
- M-142: nine-area product.
- M-159: \(P\Pi_A\mathfrak G_3\) is twice a square.
- M-160: area/three-fold-energy quotient by the quarter-character product has class \([P]\).
- M-172: eighteen-object product and its exact square factor.
- M-165: warning against identifying the physical atom character with the genus-five all-six Kummer kernel.
