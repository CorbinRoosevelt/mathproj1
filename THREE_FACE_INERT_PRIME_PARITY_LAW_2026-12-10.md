# Three-face inert-prime parity law

**Date:** 2026-12-10  
**Claim:** M-97  
**Status:** exact global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. This composes the three facewise M-96 identities into one orientation formula. It is a global constraint, not a nonexistence theorem or a priority claim.

## 1. Setup

Let \(A\) be the odd edge, \(B,C\) the even edges, and \(D\) the integral space diagonal. Put
\[
u=\gcd(A,C),\qquad v=\gcd(A,B),\qquad e=\gcd(B,C).
\]
Write the three normalized primitive face triangles as
\[
(A/u,C/u,F/u),\qquad (A/v,B/v,E/v),\qquad (B/e,C/e,G/e).
\]
Let \(O_{BC}\) and \(T_{BC}\) be respectively the odd and even members of \(B/e,C/e\). Define the three signed leg-differences
\[
\Delta_{AC}=(A/u)^2-(C/u)^2,
\]
\[
\Delta_{AB}=(A/v)^2-(B/v)^2,
\]
\[
\Delta_{BC}=O_{BC}^2-T_{BC}^2.
\]
All three are nonzero integers for a perfect cuboid: \(A\) has opposite parity from \(B,C\), and \(B=C\) would make \(G/B=\sqrt2\).

Let
\[
\Omega_7=\sum_{p\equiv7\pmod8}v_p\!\left(
|\Delta_{AC}\Delta_{AB}\Delta_{BC}|
\right)\pmod2.
\]
Finally define the 2-adic orientation sign
\[
\eta_{BC}=
\begin{cases}
+1,&v_2(B)<v_2(C)\quad(B/e\text{ is odd}),\\
-1,&v_2(C)<v_2(B)\quad(C/e\text{ is odd}).
\end{cases}
\]
The two cases are exhaustive because the normalized \(B,C\) face triangle is primitive and its legs have opposite parity.

## 2. Global three-face constraint

**Theorem (M-97).** Every hypothetical primitive perfect cuboid satisfies
\[
\boxed{
(-1)^{\Omega_7}
=
\eta_{BC}\,
\operatorname{sgn}\!\big((A-B)(A-C)(B-C)\big).
}
\tag{1}
\]
Equivalently, the total exponent of all primes \(7\bmod8\) across the three normalized face-leg-square differences is odd exactly when the Vandermonde orientation of \((A,B,C)\), twisted by the 2-adic ordering of the two even edges, is negative.

This is a single global parity law. It links:
- the ordinary size-ordering of all three physical edges, through the Vandermonde sign;
- the 2-adic ordering of the two even edges, through \(\eta_{BC}\);
- the aggregate inert-prime squareclass in the three face differences, through \(\Omega_7\).

## 3. Proof

M-96 proves for each normalized primitive face triangle that every odd prime divisor of its signed difference \(\Delta=O^2-T^2\) is \(1\) or \(7\bmod8\), and
\[
(-1)^{\sum_{p\equiv7(8)}v_p(|\Delta|)}
=\operatorname{sgn}(\Delta).
\tag{2}
\]
Indeed, the signed difference is \(1\bmod8\); its absolute value is \(1\bmod8\) when positive and \(7\bmod8\) when negative, while its prime factors are all \(1\) or \(7\bmod8\).

Apply (2) to the three faces and multiply. The first two signed differences have signs
\[
\operatorname{sgn}(\Delta_{AC})=\operatorname{sgn}(A-C),\qquad
\operatorname{sgn}(\Delta_{AB})=\operatorname{sgn}(A-B),
\]
because their denominators \(u^2,v^2\) are positive. For the third face, \(B/e\) is odd exactly when \(v_2(B)<v_2(C)\). Therefore
\[
\operatorname{sgn}(\Delta_{BC})
=\eta_{BC}\operatorname{sgn}(B-C).
\]
Multiplying these three signs gives
\[
\operatorname{sgn}(\Delta_{AC}\Delta_{AB}\Delta_{BC})
=\eta_{BC}\operatorname{sgn}((A-B)(A-C)(B-C)).
\]
The left side of the product of (2) is exactly \((-1)^{\Omega_7}\), proving (1). \(\square\)

## 4. Explicit ordering table

For clarity, the right side of (1) is determined by the six possible strict size orderings and the two possible 2-adic orderings of \(B,C\).

| Size ordering | \(\operatorname{sgn}((A-B)(A-C)(B-C))\) |
|---|---:|
| \(A<B<C\) | \(-1\) |
| \(A<C<B\) | \(+1\) |
| \(B<A<C\) | \(+1\) |
| \(B<C<A\) | \(-1\) |
| \(C<A<B\) | \(-1\) |
| \(C<B<A\) | \(+1\) |

Thus \(\Omega_7\) is odd precisely when the table sign is opposite to \(\eta_{BC}\). This is not determined by size ordering alone: swapping the 2-adic order of \(B,C\) flips the required inert-prime parity while leaving the size ordering unchanged.

## 5. Crosslinks and why this is useful

- **M-96 / exceptional fifth half.** The A-C face is the exceptional weighted pair \(K_{UV},K_{UV}^{-}\); its \(7\bmod8\) parity is exactly \(1_{\{C>A\}}\). M-97 adds the other two face differences and gives their combined parity in terms of the full edge-ordering and the 2-adic orientation.
- **M-90 / fifth elliptic quotient.** The identity \((VE+UG)(VE-UG)=(V^2-U^2)B^2\) transports the A-C contribution into the exceptional fifth-half Kummer pair. The remaining two face contributions are ordinary face-difference channels; no identification with the fifth-half pair is asserted.
- **M-83 / matching-triangle star.** M-83 controls odd primes of \(N=\operatorname{sf}(ABCD/2)\) on the three body-diagonal matching triangles. M-97 concerns primes dividing the three face-leg differences. These are different prime sets and must not be conflated.
- **Gaussian arithmetic.** Primes \(7\bmod8\) split in \(\mathbb Q(\sqrt2)\) and are inert in \(\mathbb Q(i)\). Hence (1) is an aggregate inert-\(\mathbb Q(i)\) parity law across the three face differences. It may be a useful extra parity row when coupling the exceptional fifth-half Kummer factor to the Gaussian gluing system.

## 6. Scope and limitations

- Applies to every hypothetical primitive perfect cuboid; no rank-two Kummer hypothesis is needed.
- Uses M-96's elementary primitive-Pythagorean splitting theorem on all three normalized faces.
- It does not say the primes counted by \(\Omega_7\) divide \(N\), any physical gcd atom, or the body diagonal.
- It does not identify common prime divisors across the three face differences, nor imply that any individual face difference has a nontrivial \(7\bmod8\) factor.
- It does not contradict E1, the Gaussian shared-side equations, or the genus-five Kummer conditions.
- The result is a multiplicative cross-face synthesis of M-96; external priority has not been separately surveyed.

## 7. Reproducibility

Run \`three_face_inert_parity_audit.py\`. It checks all six strict size orderings and both possible 2-adic orientations of \(B,C\), verifies the Vandermonde sign formula, and tests the equivalent parity statement on representative integer triples. The proof is the universal multiplication of the three M-96 face identities; the script is a finite regression audit only.
