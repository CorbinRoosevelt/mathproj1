# The square-product law for the three primitive matching hypotenuses

**Date:** 2026-12-10  
**Claim:** M-116  
**Status:** hand-proved exact theorem for every hypothetical primitive perfect cuboid. The theorem is a new cross-matching consequence of the six-atom gcd decomposition and the three derived Pythagorean triangles. It is not a nonexistence result.

## 1. Statement

Let a hypothetical primitive perfect cuboid have edges \(A,B,C\), face diagonals \(E,F,G\), and space diagonal \(D\), with
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,\quad
D^2=A^2+B^2+C^2.
\]
Use the six pairwise-coprime physical gcd atoms
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G)=\gcd(A,D),\quad
q_B=\gcd(B,F)=\gcd(B,D),\quad
q_C=\gcd(C,E)=\gcd(C,D).
\]
The three matching-derived right triangles are
\[
(AD,BC,EF),\quad (BD,AC,EG),\quad (CD,AB,FG),
\]
with exact leg gcd normalizers
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B.
\]
Define their primitive hypotenuses
\[
h_A=\frac{EF}{K_A},\qquad
h_B=\frac{EG}{K_B},\qquad
h_C=\frac{FG}{K_C}.
\]

Then
\[
\boxed{
h_Ah_Bh_C=
\left(\frac{EFG}{uveq_Aq_Bq_C}\right)^2.
}
\tag{1}
\]
In particular, the product of the three primitive matching hypotenuses is an **integer square**.

Equivalently, for every prime \(p\),
\[
\boxed{v_p(h_A)+v_p(h_B)+v_p(h_C)\equiv0\pmod2.}
\tag{2}
\]
Thus the three primitive hypotenuses cannot have a prime occurring to odd valuation in exactly one of them.

## 2. Proof

Put \(P=uveq_Aq_Bq_C\). The six atoms are pairwise coprime. Their defining Pythagorean equations imply
\[
u q_B\mid F,\qquad v q_C\mid E,\qquad e q_A\mid G.
\]
For example, \(u\mid A,C\) implies \(u^2\mid A^2+C^2=F^2\), hence \(u\mid F\); and \(q_B\mid F\) by definition. Pairwise coprimality gives \(u q_B\mid F\). The other two divisibilities are identical.

Consequently \(P\mid EFG\), so \(EFG/P\) is an integer. On the other hand,
\[
\begin{aligned}
K_AK_BK_C
&=(uvq_Bq_C)(veq_Aq_C)(ueq_Aq_B)\\
&=(uveq_Aq_Bq_C)^2=P^2.
\end{aligned}
\]
Therefore
\[
\begin{aligned}
h_Ah_Bh_C
&=\frac{EF}{K_A}\frac{EG}{K_B}\frac{FG}{K_C}\\
&=\frac{(EFG)^2}{K_AK_BK_C}\\
&=\left(\frac{EFG}{P}\right)^2.
\end{aligned}
\]
This proves (1), including the integrality of the square root. Taking \(p\)-adic valuations gives (2). \(\square\)

## 3. Exact cyclic form and the E1 bridge

The square root has a factor-by-factor interpretation:
\[
\frac{EFG}{P}
=\frac{E}{vq_C}\frac{F}{uq_B}\frac{G}{eq_A},
\]
where all three factors are positive integers. Thus
\[
\boxed{
h_Ah_Bh_C=
\left(
\frac{E}{vq_C}\,
\frac{F}{uq_B}\,
\frac{G}{eq_A}
\right)^2.
}
\tag{3}
\]
The first primitive hypotenuse has
\[
h_A=\frac{EF}{uvq_Bq_C},
\]
so its normalizer contains exactly the E1 common-content factor
\(H=q_Bq_C=\gcd(R,L)\) from M-44, together with the ordinary-edge atoms \(u,v\). The other two matching hypotenuses complete the cyclic \(q_A,q_B,q_C\) allocation. In master coordinates, using \(E=v_0W_1\), \(F=u_0W_2\), \(G=T/g\), \(u=u_0\), \(v=v_0\), this becomes
\[
\boxed{
\sqrt{h_Ah_Bh_C}
=\frac{W_1W_2T}{g\,e\,q_Aq_Bq_C}
=\frac{W_1W_2G}{e\,q_AH}.
}
\tag{4}
\]
The equality is an integer identity under the cuboid hypotheses, not an extra E1 assumption.

## 4. Coprimality with the congruent-number invariant

There is a further cross-program consequence when the branch-independent valuation-leader theorem M-83 is included. Put
\[
N=\operatorname{sf}(ABCD/2),\qquad Z=x_Ex_Fx_G=\sqrt{h_Ah_Bh_C}.
\]
Then
\[
\boxed{\gcd(N,Z)=1.}\tag{5}
\]
Indeed, each \(h_i\) is the hypotenuse of a primitive Pythagorean triangle, hence is odd and coprime to both of its legs. For every odd prime \(p\mid N\), M-83 says that \(p\) divides exactly one normalized leg in each of the three matching triangles. It follows that \(p\nmid h_Ah_Bh_C\). Since
\[
h_A=x_Ex_F,\quad h_B=x_Ex_G,\quad h_C=x_Fx_G,
\]
the prime \(p\) divides none of \(x_E,x_F,x_G\). The same pairwise-product identities and oddness of the \(h_i\) show that all three \(x\)-factors are odd, so \(2\nmid Z\) as well. Thus no prime divisor of \(N\) divides \(Z\).

This is a genuine interface between the six-atom matching factorization (M-116), the weighted K4 valuation-star theorem (M-83), and Asiryan's congruent-number squarefree invariant. It gives a canonical integer square \(Z^2\) built from the three primitive matching hypotenuses that is coprime to the congruent-number parameter \(N\).

## 5. What the theorem does and does not say

- It is stronger than merely noting \(K_AK_BK_C\) is a square: it gives a pairwise-product factorization of each primitive hypotenuse and identifies the *actual integer square root* of their product.
- It gives a primewise parity law coupling all three matching triangles. The law is not visible from any one triangle in isolation.
- It does not imply that each \(h_i\) is a square, that two \(h_i\)'s are equal, or that the three hypotenuses are pairwise coprime.
- It does not improve the known lower bound on the number of prime divisors of the space diagonal, and it does not prove E1 or perfect-cuboid nonexistence.
- Its hypotheses include the integral space diagonal \(D\); it is not a theorem for arbitrary Euler bricks.

## 5. Literature and novelty boundary

The literature comparison searched for the exact normalized hypotenuses \(EF/K_A,EG/K_B,FG/K_C\), their product, and an explicit square root involving the six physical gcd atoms. The inspected sources include the derived-triangle/congruent-number construction of Asiryan, the common-hypotenuse framework of Korec and the recent AMRAL programme, and classical analyses of the Pythagorean triangles in a cuboid. They establish the constituent triangle identities, common-hypotenuse structures, and prime restrictions, but the exact square-product identity (1)–(4) was not located in the searched material. The repository search likewise found the square product of the three normalizers and the individual derived triangles, but not this hypotenuse-product theorem.

This is therefore a **candidate novel synthesis relative to the inspected corpus**, not an absolute priority claim. The underlying algebra is elementary once the six-atom normalizers are known; the contribution is the exact integer square-root law coupling the three primitive matching hypotenuses. A broader MathSciNet/zbMATH and multilingual priority search remains outstanding.

## 6. Dependencies and crosslinks

- PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md: first matching-derived triangle and its exact normalizer.
- THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md: all three \(K_A,K_B,K_C\) normalizers.
- SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md: six physical gcd atoms and the Gaussian-triangle network.
- CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md: three matching-derived triangles and their congruent-number parameters.
- BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md: \(H=q_Bq_C\) as the E1 common content.
