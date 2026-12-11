# Exceptional weighted-sum prime support and the B-star 5-adic channel

**Claim:** M-92  
**Date:** 2026-12-10  
**Status:** exact conditional cross-coordinate corollary of M-75, M-88, and M-90. This is a prime-support refinement, not a new cuboid obstruction.

## 1. The weighted-sum exceptional pair

In the fifth elliptic quotient construction, set
\[
K_{UV}^{+}=VE+UG,\qquad K_{UV}^{-}=VE-UG.
\]
The identities in M-90 give
\[
\boxed{K_{UV}^{+}K_{UV}^{-}=(V^2-U^2)B^2.}\tag{1}
\]
Here \(U,V,W\) are the coprime legs and hypotenuse of the standard primitive Euclid triangle
\[
W^2=U^2+V^2,\qquad \gcd(U,V)=1,\qquad U\not\equiv V\pmod2.
\]
The other two weighted pairs have square products:
\[
(WE+UD)(WE-UD)=V^2B^2,\qquad
(WG+VD)(WG-VD)=U^2B^2.
\]
Thus (1) is the unique nonsquare-support channel in the three weighted sum/difference pairs.

## 2. Prime-support theorem

**Theorem.** Let \(p\) be an odd prime dividing either \(K_{UV}^{+}\) or \(K_{UV}^{-}\). Then
\[
\boxed{p\mid B\quad\text{or}\quad p\equiv1,7\pmod8.}
\]
In particular, if \(p\equiv3,5\pmod8\) divides either weighted sum, then \(p\mid B\). Hence
\[
\boxed{5\mid K_{UV}^{+}K_{UV}^{-}\implies5\mid B.}
\]

**Proof.** If \(p\mid B\), there is nothing to prove. Otherwise (1) implies \(p\mid V^2-U^2\). Since \(\gcd(U,V)=1\), we have \(p\nmid U\). Reducing the Pythagorean identity modulo \(p\), and using \(V\equiv\pm U\pmod p\), gives
\[
W^2=U^2+V^2\equiv2U^2\pmod p.
\]
Thus \(2\) is a nonzero quadratic residue modulo \(p\), so the supplementary law gives
\[
\left(\frac2p\right)=1\iff p\equiv\pm1\pmod8.
\]
Since \(5\equiv5\pmod8\), it cannot divide \(V^2-U^2\); therefore any 5-divisor of either weighted sum must divide \(B\). \(\square\)

The statement is deliberately about prime support of the rational integer weighted forms. It does not assert that every prime of \(B\) occurs in either form, nor that every prime in the two weighted forms has odd valuation.

## 3. Gaussian splitting refinement

The exceptional primes \(p\mid V^2-U^2\) split in the quadratic field \(\mathbb Q(\sqrt2)\), so their odd residue classes are contained in the two classes \(1,7\pmod8\). This separates them in the Gaussian integers:
- \(p\equiv1\pmod8\): split in \(\mathbb Z[i]\);
- \(p\equiv7\pmod8\): inert in \(\mathbb Z[i]\).

Thus the exceptional weighted-sum discrepancy has two distinct Gaussian behaviors. The \(7\pmod8\) part cannot be assigned to a Gaussian prime/conjugate-prime orientation pair; in a Gaussian norm it can occur only with even rational valuation. The \(1\pmod8\) part is compatible with split Gaussian orientation. This is a support classification, not a determination of the orientation bit.

For primes \(p\equiv3,5\pmod8\), the theorem instead forces \(p\mid B\). In particular, the exceptional factor cannot carry the prime 5.

## 4. Crosslink to the physical B-star and Plick's 5-adic theorem

For a hypothetical primitive perfect cuboid, M-75's six pairwise-coprime physical gcd atoms are indexed by the edges of the physical \(K_4\):
\[
v=(A,B),\quad e=(B,C),\quad q_B=(B,D)
\]
are exactly the three atoms incident to vertex \(B\), and all divide the physical edge \(B\).

M-75 records the one-atom 5-support law: exactly one of the six physical atoms contains 5. Consequently, if 5 divides either M-90 weighted form, then
\[
5\mid B\implies5\text{ lies in exactly one of }v,e,q_B.
\]
This is the same B-star \((v,e,q_B)\) that M-88 identifies as the physical support of the genus-five master-fiber curve. Hence the fifth elliptic quotient's exceptional weighted pair has a sharply localized 5-adic interface with the genus-five B-star: a 5-divisor of either weighted form cannot arrive through the exceptional factor \(V^2-U^2\); it must arrive through the common physical edge \(B\), and its physical gcd atom is one of the three B-star atoms.

This is a conditional implication. It does **not** prove that 5 divides either weighted form. Plick's theorem forces 5-adic divisibility among the seven cuboid segments, but it does not by itself force 5 into the fifth-factor weighted sums.

## 5. How this fits the five-factor Kummer map

M-90 constructs the fifth elliptic half from the three weighted sums. M-91 proves that its Kummer vector is an affine function of the four earlier quotient Kummer vectors and that the stacked five-factor matrix still has rank five with the common all-six twist kernel. M-92 therefore adds a prime-support refinement to the fifth-factor input, not a sixth independent Kummer observation.

At a prime 5 in the all-odd rank-two T branch, the new implication can be composed with M-86/M-87 only after the physical atom is known:
- if the atom is \(q_B\), the B-star support is also a common-content/E1 stratum and the local Kummer edge is BD;
- if the atom is \(v\) or \(e\), the B-star support belongs to the ordinary-edge layer, with its own torsion-index and weighted-star cases.

These cases must remain distinct. The result does not identify the fifth-factor weighted Kummer bit with the q_B composition selector, and it does not resolve the E1 residual square conditions.

## 6. New research target

The next meaningful test is not another abstract rank computation. For each of the three possible B-star 5-atoms \(v,e,q_B\), compute the 5-adic valuations of
\[
K_{UV}^{+},\ K_{UV}^{-},\ VE+UG,\ WE+UD,\ WG+VD
\]
under the exact physical/master substitutions, and compare them with:
1. M-86's selected Euclid-factor location;
2. M-87's q_A-only common twist (which must not be applied to q_B);
3. M-91's affine fifth-factor Kummer formula;
4. M-28/M-46's sparse unweighted sum-edge image.

The goal is to see whether the B-star atom determines a valuation of the weighted pair, not just its support. No such valuation formula is claimed here.

## 7. Crosslinks

- GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md — M-90, weighted-sum half and exceptional product.
- FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md — M-91, affine dependence and common kernel.
- GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md — M-88, B-star genus-five support.
- S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md — M-84, physical K4 edge action.
- WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md — M-86, exact local Euclid-factor placement.
- QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md — M-87, q_A-only common twist.
- CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md — physical/Kummer/E1 visibility distinctions.
- E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md — residual Gaussian selector.
- research/claims.json — machine-readable claim M-92.

## 8. Verification boundary

The proof is the two-line product identity plus the Legendre-symbol argument. weighted_sum_exceptional_prime_split_audit.py checks the primitive Euclid-triangle prime-support consequence over a bounded parameter range. The finite audit is corroborative only; it is not the proof. The claim is a necessary local support statement and does not produce a perfect cuboid or exclude one.


## Modular \(X(8)\) twist interpretation (M-102)

M-101 translates the three opposite-edge matchings into modular twists \(d_1,d_2,d_3\). The 5-adic B-star \(\{e,q_B,v\}\) selects exactly one of these twists; M-100's pairwise-product quarter-character map then gives the two-of-three \(W\)-support signature. At 3, only the \(e/d_1\) and \(v/d_3\) overlaps are possible. See [M-102](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md).
