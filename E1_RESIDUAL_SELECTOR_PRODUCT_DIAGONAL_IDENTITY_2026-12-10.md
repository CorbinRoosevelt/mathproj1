# The residual E1 selector as a product-diagonal Pythagorean ratio

**Date:** 2026-12-10  
**Claim:** M-54  
**Status:** exact hand identity on the equal-valuation q_B and q_C strata of a hypothetical primitive perfect cuboid. It unifies the M-51 formulas and adds a local square-class constraint. It does not determine the residual sign or prove nonexistence.

## 1. The two M-51 formulas collapse to one physical ratio

Use the six cuboid lengths
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+G^2.
\]
On the equal-valuation q_B stratum, let h=v_p(B)=v_p(F). The M-51 identities are
\[
\lambda_p=\rho_2\theta_B(K/T),\quad
\rho_2=(E/A)(G/C),\quad \theta_B=F/B,\quad K/T=A/G,
\]
where every ratio is interpreted after removing its common p-adic valuation when necessary. Multiplication cancels A and G:
\[
\boxed{\lambda_p=\overline{(EF/p^h)/(BC/p^h)}.}
\]
Equivalently, \(\lambda_p\) is the residue of the p-adic unit ratio \(EF/BC\).

On the equal-valuation q_C stratum, h=v_p(E)=v_p(C), and
\[
\lambda_p=\rho_3\theta_C(K/T),\quad
\rho_3=(F/A)(G/B),\quad \theta_C=E/C,\quad K/T=A/G.
\]
The same cancellation gives exactly the same answer:
\[
\boxed{\lambda_p=\overline{(EF/p^h)/(BC/p^h)}.}
\]
Thus the two apparently different torsion/body/master factorizations are one symmetric physical quantity. In particular, the residual selector is not an independent orientation attached to q_B versus q_C: both are readings of the same product ratio.

The valuation hypotheses are essential. On q_B, p divides B,F and is a unit on A,C,E,G; on q_C, p divides C,E and is a unit on A,B,F,G. The quotients above are therefore well-defined units after division by p^h.

## 2. An exact Pythagorean identity for the product ratio

The six cuboid equations imply
\[
\begin{aligned}
(EF)^2-(BC)^2
&=(A^2+B^2)(A^2+C^2)-B^2C^2\\
&=A^2(A^2+B^2+C^2)\\
&=A^2D^2.
\end{aligned}
\]
Consequently
\[
\boxed{(EF)^2=(BC)^2+(AD)^2.}
\tag{1}
\]
This is an exact integer identity: \((BC,AD,EF)\) is another Pythagorean triple attached to the cuboid.

For p in either q_B or q_C, the trident divisibility gives p^h|D, and the relevant leg pair gives p^h|BC and p^h|EF. Divide (1) by p^{2h} and reduce modulo p. Define
\[
\delta_p=\overline{(AD/p^h)/(BC/p^h)}.
\]
Then M-54 yields the local compatibility law
\[
\boxed{\lambda_p^2-1=\delta_p^2\quad\text{in }\mathbb F_p.}
\tag{2}
\]
In particular, \(\lambda_p^2-1\) must be a quadratic residue (possibly zero) at every equal-valuation q_B/q_C prime. This is a genuine restriction on the M-51 residual ratio, though it is not a fixed value such as +1 or -1.

## 3. The M-52 13-adic control survives

The q_B M-52 model has \(\lambda_{13}=6\). Formula (2) requires
\[
6^2-1=35\equiv9\pmod{13},
\]
which is a square; one may take \(\delta_{13}=\pm3\). Thus the new law preserves the countermodel and does not accidentally reinstate the false claim \(\lambda=\rho_2\) or \(\lambda=\pm1\).

## 4. Interpretation and proof boundary

The M-53 composition products are exactly
\[
Z_B=g(F+iB),\qquad Z_C=g(E+iC).
\]
After the M-51 cancellations, their coordinate slopes combine with the face-triangle torsion orientations to give the product-diagonal ratio EF/BC. Identity (1) then supplies the additional right triangle (BC,AD,EF), which is the compatibility datum not visible if the six Gaussian squares are considered independently.

What is proved:
- the q_B and q_C M-51 formulas both reduce to the same normalized ratio EF/BC;
- the product triple (BC,AD,EF) is Pythagorean;
- hence every such residual residue satisfies (2).

What is not proved:
- that (2) is impossible for any allowed p;
- that it determines \(\lambda_p\), \(\rho_2\), or \(\rho_3\);
- that the product triple supplies an independent global obstruction beyond the cuboid equations;
- anything about primes where the equal-valuation hypothesis fails.

The next useful step is to combine (2) with the already established split-prime and six-atom support data, and test whether the product triple's primitive normalization imposes a stronger prime-exponent or Gaussian-orientation condition. Do not promote the quadratic-residue condition alone to a global obstruction.

## 5. Crosslinks

- M-51 residual torsion/body/master factorization: `QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md`.
- M-52 13-adic countermodel: `QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md`.
- M-53 conjugate/direct Gaussian composition: `E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md`.
- M-50 six-Gaussian network: `SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md`.

No absolute novelty claim is made for (1), which is a direct consequence of the cuboid equations. The repository-level synthesis is its exact identification with the M-51 residual selector and the resulting local law (2).


## Exact primitive-normalizer crosslink

The common gcd of the product-diagonal triple (BC,AD,EF) is not merely divisible by H=q_Bq_C: it is exactly uvH. The ordinary-edge atoms u,v contribute the additional common normalization, while q_B,q_C are precisely the E1 common-content component. Hence the lambda_p ratio on q_B/q_C is the slope EF/BC in the primitive normalized product triangle. See PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md for the prime-by-prime proof and scope.


## M-82: the square-residue law forces automatic residual parity

Combining the product-diagonal identity with the exact common-content valuation gives a stronger statement than (2): for p|q_Bq_C, the residual valuation pair is exactly {0,2(v_p(D)-h)} on equal-valuation strata and {0,0} on unequal-valuation strata. Thus the q_B/q_C local E1 square-parity test is automatic; only the side and residual magnitude's allocation remain orientation-dependent. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.
