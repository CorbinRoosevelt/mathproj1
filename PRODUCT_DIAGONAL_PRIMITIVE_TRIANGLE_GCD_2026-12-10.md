# The product-diagonal Pythagorean triangle and its exact physical gcd

**Date:** 2026-12-10  
**Status:** hand-proved cross-family corollary in the hypothetical primitive perfect-cuboid domain. It joins the M-50 six-Gaussian triangle network, M-51–M-54 residual selector, and M-75 physical atom theorem. It is not an independent obstruction and does not assert existence or nonexistence.

## 1. A seventh Pythagorean triangle

For a perfect cuboid write
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad
G^2=B^2+C^2,\quad D^2=A^2+B^2+C^2.
\]
Multiplying the first two face-diagonal equations gives
\[
\begin{aligned}
(EF)^2
&=(A^2+B^2)(A^2+C^2)\\
&=(BC)^2+A^2(A^2+B^2+C^2)\\
&=(BC)^2+(AD)^2.
\end{aligned}
\]
Thus
\[
\boxed{(BC,AD,EF)\text{ is an integer right triangle}.}
\tag{1}
\]

## 2. Exact common gcd

Let the six pairwise-coprime physical atoms be
\[
u=(A,C),\quad v=(A,B),\quad e=(B,C),\quad
q_A=(A,D),\quad q_B=(B,F)=(B,D),\quad q_C=(C,E)=(C,D),
\]
where parentheses denote the corresponding gcds. Then
\[
\boxed{\gcd(BC,AD,EF)=u\,v\,q_B\,q_C.}
\tag{2}
\]
Consequently
\[
\boxed{
\left(\frac{BC}{uvq_Bq_C},\;
      \frac{AD}{uvq_Bq_C},\;
      \frac{EF}{uvq_Bq_C}\right)
}
\tag{3}
\]
is a primitive integer Pythagorean triple.

### Proof

If p divides all three of BC, AD, EF, then p divides one of A,D and one of B,C. The cross-gcd trident and pairwise coprimality of the six atoms leave exactly four possible supports: u, v, q_B, q_C. The alternatives e and q_A cannot occur because they make respectively AD or BC a p-adic unit; singleton support cannot divide all three products.

The exponent in the common gcd is the corresponding atom exponent:

- If p|u, put a=v_p(A), c=v_p(C). Since p∤B, p∤D and p∤E. Also v_p(F)≥min(a,c), by F²=A²+C². Hence the minimum of the valuations of BC, AD, EF is min(c,a,v_p(F))=min(a,c)=v_p(u).
- If p|v, the symmetric argument gives min(v_p(A),v_p(B))=v_p(v), using E²=A²+B² and the fact that C,D,F are p-units.
- If p|q_B, then p|B,F,D and A,C,E are p-units. From D²=B²+F², v_p(D)≥min(v_p(B),v_p(F)); consequently the common minimum is min(v_p(B),v_p(F))=v_p(q_B).
- The q_C case is symmetric, using p|C,E,D and p-units A,B,F.

Thus every prime exponent in the common gcd agrees with its exponent in exactly one of u,v,q_B,q_C, proving (2). For a right triangle, the gcd of any two entries divides the third by (1); hence the common gcd is the gcd of the two legs. Dividing by it gives a primitive triple. QED.

## 3. The new E1 / residual-selector dictionary

M-44 and M-48 identify the Brahmagupta common content as H=gcd(R,L)=q_Bq_C. Equation (2) therefore gives
\[
\boxed{\gcd(BC,AD,EF)=uv\,H.}
\tag{4}
\]
This separates the roles:
- u and v are ordinary-edge atoms; they normalize the product-diagonal triangle but are invisible to the particular E1 common-content gcd H.
- q_B and q_C are diagonal atoms; they occur both in the primitive normalization and in E1 common content.
- e and q_A do not divide all three product-diagonal entries.

For p|q_B or p|q_C, pairwise coprimality gives p∤uv and v_p(uvH)=v_p(H). Thus the M-54 residual selector is exactly the residue of the hypotenuse-to-leg ratio in the primitive product-diagonal triangle:
\[
\lambda_p=\overline{(EF/p^h)/(BC/p^h)},\qquad h=v_p(H).
\]
With delta_p=overline((AD/p^h)/(BC/p^h)), identity (1) gives
\[
\boxed{\lambda_p^2-1=\delta_p^2\quad\text{in }\mathbb F_p.}
\tag{5}
\]
The q_B and q_C formulas are therefore the same local slope of one globally defined primitive Pythagorean triple. The M-52 13-adic example (lambda=6, delta=±3 mod 13) is consistent with (5).

## 4. How this fits the six-Gaussian network

M-50 gives six primitive Gaussian-square triangles, each normalized by one physical atom. The product-diagonal triangle is a seventh, multiplicative triangle. Its normalizer is not a seventh atom but uvq_Bq_C. Its entries BC, AD, EF couple the three pairs of physical sides that the six individual Gaussian triangles treat separately.

- The six additive triangles are normalized one-at-a-time by u,v,e,q_A,q_B,q_C.
- The product triangle is normalized jointly by uvq_Bq_C.
- Its q_B/q_C local slope is the M-54 residual selector.
- Its E1 common content is precisely the diagonal part q_Bq_C of its full normalizer.

This is an exact arithmetic bridge, not yet a new obstruction. No uniqueness of the product-triangle Euclid parameters or extra global restriction is claimed.

## 5. Scope and open questions

- The result assumes a hypothetical integer perfect cuboid, including integral D. It is not a theorem for a general Euler brick.
- The six-atom support theorem is used in its primitive Euler-brick scope; H=q_Bq_C is in the standard primitive opposite-parity master-tuple scope. The composition is applied only where both hypotheses hold.
- No restriction on the residual unit beyond (5) is proved. The 13-adic countermodel remains valid.
- No prime-factor congruence for q_B is inferred here; any such strengthening needs its own proof.
- The perfect-cuboid problem remains open.

**Next tests:** compare the Euclid parameters of this primitive product triangle with the three body-diagonal Gaussian parameters; determine whether its primitive hypotenuse and leg factors impose a relation on q_B/q_C Gaussian selectors; combine the normalization uvH with the 5-adic one-atom theorem and crossed Kummer edge bits.

## 6. Crosslinks

- SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md (M-50): six additive Gaussian triangles and shared hypotenuse D.
- QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md (M-51): torsion/body/master decomposition.
- QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md (M-52): local freedom and counterexample to a false first-order identity.
- E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md (M-53): conjugate/direct Gaussian composition.
- E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md (M-54): common ratio EF/BC and local quadratic-residue law.
- KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md: q_B/q_C common-content parity.
- CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md: physical/Kummer/E1 support dictionary.
- CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md: six-atom pairwise-coprime support theorem.


## M-82 valuation refinement

For p|q_Bq_C, the p-exponent of the product-triangle normalizer K_A=uvq_Bq_C is h=v_p(q_i). The q_B/q_C residual E1 exponents are {0,2v_p(AD/K_A)}={0,2(v_p(D)-h)} on equal-valuation strata, and both vanish on unequal strata. Thus the primitive product-triangle leg AD/K_A controls the *magnitude* of the only possible common-content residual, while its parity is automatically even. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.


## Three-triangle star-code crosslink

The product-diagonal triangle is the first row of the three-matching star code. The other two normalized matching triangles separate t2 from t3: t2 gives the B-star (BC,BD,AB), while t3 gives the C-star (BC,AC,CD). For t1, the q_A valuation leader distinguishes the A-star from the D-star. See `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md`.
