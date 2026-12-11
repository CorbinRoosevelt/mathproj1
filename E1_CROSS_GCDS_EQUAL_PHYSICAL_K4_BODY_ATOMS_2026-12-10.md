# The E1 cross-gcds are exactly the physical body-diagonal K4 atoms

**Date:** 2026-12-10  
**Claim:** M-105  
**Status:** exact integer-gcd identity. This resolves the two presentations of \(q_A,q_B,q_C\) used in the physical \(K_4\) and E1 trident notes. It is a notation/structural bridge, not a new obstruction.

## 1. The two definitions

The physical \(K_4\) presentation labels the three body-diagonal edges by
\[
q_A^{\mathrm{phys}}=\gcd(A,D),\quad
q_B^{\mathrm{phys}}=\gcd(B,D),\quad
q_C^{\mathrm{phys}}=\gcd(C,D).
\]
The E1 cross-gcd presentation uses
\[
q_A^{E1}=\gcd(A,G),\quad
q_B^{E1}=\gcd(B,F),\quad
q_C^{E1}=\gcd(C,E).
\]
At first sight these appear to be different atoms. They are in fact exactly equal.

## 2. A gcd lemma for a Pythagorean triple

If positive integers \(x,y,z\) satisfy
\[
z^2=x^2+y^2,
\]
then
\[
\boxed{\gcd(x,y)=\gcd(x,z).}
\]
Indeed, if \(d\mid x,y\), then \(d^2\mid x^2+y^2=z^2\), hence \(d\mid z\). Conversely, if \(d\mid x,z\), then \(d^2\mid z^2-x^2=y^2\), hence \(d\mid y\). The two gcds therefore have exactly the same divisors and are equal.

## 3. Apply the lemma to the three face/body Pythagorean triples

The cuboid equations give
\[
D^2=A^2+G^2=B^2+F^2=C^2+E^2.
\]
Applying the lemma three times yields
\[
\boxed{
\gcd(A,D)=\gcd(A,G),\quad
\gcd(B,D)=\gcd(B,F),\quad
\gcd(C,D)=\gcd(C,E).
}
\]
Thus
\[
q_A^{\mathrm{phys}}=q_A^{E1},\quad
q_B^{\mathrm{phys}}=q_B^{E1},\quad
q_C^{\mathrm{phys}}=q_C^{E1}
\]
as exact positive integers, not merely as squareclasses or prime supports.

This means the opposite-edge pairs
\[
(u,q_B),\quad(v,q_C),\quad(e,q_A)
\]
in the physical \(K_4\) are literally the same atom pairs used in the E1 Gaussian twist dictionary:
\[
X=[u q_B],\quad Y=[v q_C],\quad Z=[e q_A].
\]

## 4. Consequences for the cross-program graph

This exact equality validates the shared labels used in M-97/M-101/M-102/M-103:
- the modular twist window \(d_1\sim\{e,q_A\}\) uses the physical matching \((BC,AD)\);
- \(d_2\sim\{u,q_B\}\) uses \((AC,BD)\);
- \(d_3\sim\{v,q_C\}\) uses \((AB,CD)\);
- the E1 normalization factors \(h_A=gq_A,h_B=gq_B,h_C=gq_C\) use those same three physical body-diagonal atoms.

Therefore M-103's conditional E1 support refinement is not mixing two different objects that happen to share a letter. It is genuinely the E1 image of the physical K4 B-star atom support.

It also means the M-75 one-5-atom theorem can be read identically in either language: if the unique 5-atom is \(q_B\), it is simultaneously the common gcd of \(B,F\) and of \(B,D\).

## 5. Scope

The equalities use only the three integer Pythagorean identities for the face/body diagonal pairs. They hold for every integer cuboid, without requiring primitivity or all seven lengths to be integral beyond the displayed equations. They do not identify the full E1 Gaussian factors with the K4 edges; only the gcd atoms coincide.

No valuation, torsion sign, Selmer condition, or nonexistence result is added.

## 6. Crosslinks

- [Physical K4 atom representation](S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md).
- [E1 cross-gcd trident](CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md).
- [Legacy Gaussian twist dictionary](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md).
- [Modular \(X(8)\) parameter/twist identification](LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md).
- [Exceptional-prime modular support](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md).
- [E1 exceptional-prime signatures](LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md).
- [Independence audit](INDEPENDENCE_AUDIT_AND_NEXT_ARITHMETIC_TARGET_2026-12-10.md).
