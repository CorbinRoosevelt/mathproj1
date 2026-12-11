# Six physical gcd atoms as six primitive Gaussian-square triangles

**Date:** 2026-12-10  
**Claim:** M-50  
**Status:** exact structural synthesis for a hypothetical primitive perfect cuboid in the standard master-tuple orientation. It completes the three body-diagonal triangle picture by adding the q_B triangle omitted from the earlier M-40 display, and it identifies all six physical gcd atoms as the exact normalizers of six primitive Pythagorean/Gaussian integers. This is a reformulation of the cuboid equations, not an additional obstruction.

## 1. The six right triangles of a cuboid

Let
\[
E^2=A^2+B^2,\quad F^2=A^2+C^2,\quad G^2=B^2+C^2,
\]
\[
D^2=A^2+G^2=B^2+F^2=C^2+E^2.
\]
The three face triangles are
\[
(A,B,E),\qquad (A,C,F),\qquad (B,C,G),
\]
and the three body-diagonal triangles are
\[
(G,A,D),\qquad (F,B,D),\qquad (E,C,D).
\]
Their six pairwise leg gcds are exactly the repository's six physical atoms:
\[
v=\gcd(A,B),\quad u=\gcd(A,C),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
By the cross-gcd trident theorem these six atoms are pairwise coprime.

For any integer right triangle \((x,y,z)\), the gcd of its legs equals the gcd of either leg with its hypotenuse. Dividing the legs and hypotenuse by that gcd gives a primitive Pythagorean triple. Therefore the following six Gaussian integers are primitive and have square norms:
\[
\boxed{
\begin{aligned}
\alpha_v&=\frac{A+iB}{v},&
N(\alpha_v)&=(E/v)^2,\\
\alpha_u&=\frac{A+iC}{u},&
N(\alpha_u)&=(F/u)^2,\\
\alpha_e&=\frac{B+iC}{e},&
N(\alpha_e)&=(G/e)^2,\\
\alpha_{q_A}&=\frac{G+iA}{q_A},&
N(\alpha_{q_A})&=(D/q_A)^2,\\
\alpha_{q_B}&=\frac{F+iB}{q_B},&
N(\alpha_{q_B})&=(D/q_B)^2,\\
\alpha_{q_C}&=\frac{E+iC}{q_C},&
N(\alpha_{q_C})&=(D/q_C)^2.
\end{aligned}}
\]
The legs in each normalized pair are coprime and of opposite parity. Hence each \(\alpha\) is a Gaussian square up to a unit. This is simply the primitive Pythagorean parametrization applied six times, but the six normalizers are precisely the six atoms decoded by M-22.

## 2. Exact master-coordinate expressions

Use
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\]
\[
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\quad g=\gcd(U_1,U_2),
\]
and \(u_0=U_1/g,\ v_0=U_2/g\). The physical dictionary is
\[
A=gu_0v_0,\quad B=v_0V_1,\quad C=u_0V_2,
\]
\[
E=v_0W_1,\quad F=u_0W_2,\quad G=T/g,\quad
T^2=(V_1U_2)^2+(U_1V_2)^2.
\]
The gcd atoms satisfy
\[
v=v_0,\quad u=u_0,\quad e=\gcd(V_1,V_2),
\]
\[
q_B=\gcd(W_2,V_1),\quad q_C=\gcd(W_1,V_2),\quad
q_A=\gcd(g,G).
\]
Substitution gives all six normalized Gaussian integers:
\[
\boxed{
\begin{aligned}
\alpha_v&=U_1+iV_1=(a+ib)^2,\\
\alpha_u&=U_2+iV_2=(m+in)^2,\\
\alpha_e&=\frac{v_0V_1+i u_0V_2}{e},\\
\alpha_{q_A}&=\frac{T+iU_1U_2}{gq_A},\\
\alpha_{q_B}&=\frac{U_1W_2+iU_2V_1}{gq_B},\\
\alpha_{q_C}&=\frac{W_1U_2+iU_1V_2}{gq_C}.
\end{aligned}}
\]
Thus two of the six Gaussian squares are exactly the two Euclid parameter squares, one is the master square (the face triangle \(B,C,G\)), and the remaining three are the body-diagonal Gaussian squares. The q_B representation
\[
\frac{U_1W_2+iU_2V_1}{gq_B}
\]
is the third body-diagonal triangle; it is the one not displayed in the earlier M-40 three-triangle list.

## 3. The three body-diagonal representations are the same E1 norm

Define
\[
f=(W_1U_2)^2+(U_1V_2)^2.
\]
The Pythagorean identities \(W_i^2=U_i^2+V_i^2\) give the exact equalities
\[
\boxed{
\begin{aligned}
f
&=(W_1U_2)^2+(U_1V_2)^2\\
&=(W_2U_1)^2+(U_2V_1)^2\\
&=(V_1U_2)^2+(U_1V_2)^2+(U_1U_2)^2.
\end{aligned}}
\]
The first is the norm of the q_C body-triangle Gaussian integer before normalization; the second is the q_B representation; the third is \(T^2+(U_1U_2)^2\), the q_A representation. For a perfect cuboid, \(f=g^2D^2\).

The exact coordinate gcds are
\[
\boxed{
\begin{aligned}
\gcd(W_1U_2,U_1V_2)&=gq_C,\\
\gcd(W_2U_1,U_2V_1)&=gq_B,\\
\gcd(T,U_1U_2)&=gq_A.
\end{aligned}}
\]
These are the three arms of the cross-gcd trident. After dividing by the respective gcd, all three Gaussian integers are primitive and have square norm:
\[
N(\alpha_{q_A})=(D/q_A)^2,\quad
N(\alpha_{q_B})=(D/q_B)^2,\quad
N(\alpha_{q_C})=(D/q_C)^2.
\]
They are not three independent E1 equations or three different norms. They are three Gaussian representations of the same integer \(g^2D^2\), with three different physical normalizers.

This distinction corrects a tempting but misleading next step: one should not search for three unrelated Brahmagupta factorizations. The two integer factors
\[
R=W_1W_2+V_1V_2,\qquad
L=W_1W_2-V_1V_2
\]
satisfy \(f=RL\) for all three representations. The q_A/q_B/q_C differences lie in the coordinate gcds and in the Gaussian prime orientations, not in three different integer norm products.

## 4. How this organizes M-48 and M-49

M-44 gives
\[
\gcd(R,L)=q_Bq_C.
\]
M-49 gives the prime-support split relative to \(g\):
- primes in g (including q_A and the g-internal parts of u,v) occupy exactly one of \(G_+,G_-\), and the t_1 sign selects R or L;
- q_B/q_C primes are in the common content \(\gcd(R,L)\) and in neither \(G_+\) nor \(G_-\);
- e and the g-external parts of u,v are absent from R,L.

M-50 explains why these different roles coexist without contradiction. The same body-diagonal square norm has three primitive Gaussian representations, and each representation removes a different physical gcd atom. A prime can be common content in the R/L factorization while being a coordinate gcd in one Gaussian representation; or it can be absent from R,L while appearing in the face-triangle or master-square representation.

The six Gaussian squares are linked by shared physical sides:
- \(\alpha_v\) and \(\alpha_u\) share the odd edge A;
- \(\alpha_v\) and \(\alpha_e\) share B;
- \(\alpha_u\) and \(\alpha_e\) share C;
- the three body-diagonal Gaussian squares share the space diagonal D, with pairwise-coprime normalizers \(q_A,q_B,q_C\).

Moreover \(q_Aq_Bq_C\mid D\), as already proved in the cross-gcd trident note. Thus the three body-triangle hypotenuse quotients \(D/q_i\) are coupled by the same D and pairwise-coprime q_i.

## 5. What this adds—and what it does not

The consolidation is a complete diagram of six physical atoms, six primitive Gaussian integers, and six primitive Pythagorean triangles. It clarifies:
1. why the atom decoder M-22 has six coordinates: they are exactly the six triangle normalizers;
2. why the master tuple immediately supplies two Gaussian squares: they are the two face triangles based on the odd edge;
3. why the master square is a third Gaussian square: it is the \(B,C,G\) face triangle;
4. why E1 supplies three more Gaussian squares, not just the q_A and q_C pair previously emphasized;
5. why q_B/q_C are common content in R,L while q_A and the g-internal u/v primes are exclusive signed-channel primes.

It does **not** add a new equation beyond the six Pythagorean equations. The six Gaussian-square statements are equivalent to the six primitive right-triangle parametrizations. The unresolved arithmetic problem is to exploit their simultaneous shared-side and shared-hypotenuse gluing, together with the signed local characters and the congruent-curve/Kummer constraints, to obtain a contradiction or a construction.

No absolute novelty claim is made; the contribution is the repository-wide crosslink and the explicit missing q_B body-triangle representation.

## 6. Crosslinks

- M-22: MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md.
- M-39/M-40: NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md and THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md.
- M-44: BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.
- M-48/M-49: SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md and FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md.
- Physical/master gcd trident: CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md.


## M-51 local orientation crosslink

The q_B/q_C residual E1 selector decomposes into the corresponding torsion sign, the q_B/q_C body-diagonal Gaussian coordinate ratio, and the common master factor K/T. The face triangle supplies one of the two local signs in each torsion character, but not the remaining body/master compatibility. See `QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md`.


## M-52 local orientation test

The six shared-D Pythagorean equations do not force the q_B residual factor theta_B(K/T) to equal 1 at first local order: an exact 13-adic model gives 6 mod 13 while rho_2=1. This is local only, not a global cuboid obstruction. See `QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md`.


## Product-diagonal seventh-triangle crosslink

The six additive Gaussian triangles have a multiplicative companion: (BC,AD,EF) is Pythagorean because (EF)^2=(BC)^2+(AD)^2. Its exact common gcd is uvq_Bq_C=uvH, with H the E1 common content. Thus the seven-triangle picture is six atom-normalized additive triangles plus one product-normalized triangle. Full proof and the primitive normalization are in PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md.


## Coupled prime-generator completion (2026-12-10)

The split-prime exponent pairs of all six normalized Gaussian integers are now assembled into the 12-coordinate generator matrix, with the physical shared-side equations written separately. On each diagonal-atom support, the corresponding M-35 torsion sign is the negative product of the two always-active other body-triangle slope orientations: rho_1=-sigma_B sigma_C, rho_2=-sigma_A sigma_C, rho_3=-sigma_A sigma_B. The stacked 3x3 F2 character matrix has rank two and formal common-flip kernel; its rows belong to mutually exclusive q_A/q_B/q_C prime strata, not to one simultaneous local prime. See COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md. The exponent matrix alone does not linearize shared-side cancellation, and the M-53 composition selector remains separate.
