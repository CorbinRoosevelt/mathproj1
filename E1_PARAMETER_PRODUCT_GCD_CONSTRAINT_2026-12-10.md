# The E1 parameter-product gcd constraint

**Date:** 2026-12-10  
**Status:** hand-proved strict necessary condition for every hypothetical primitive perfect cuboid in the standard master-tuple normalization. This is a new exact prime-allocation crosswalk in the reviewed repository/literature corpus, not an independent obstruction or a proof of E1.

## 1. Statement

Let
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
for a standard primitive opposite-parity master tuple. Put
\[
f_1=(W_1U_2)^2+(U_1V_2)^2.
\]
Let \(S=\sqrt{f_1}\) when the E1 square condition holds, and let
\[
q_B=\gcd(W_2,V_1)=\gcd(B,D)=\gcd(B,F),\qquad
q_C=\gcd(W_1,V_2)=\gcd(C,D)=\gcd(C,E),
\]
so that the physical E1 common content is \(H=q_Bq_C\).

**Theorem (parameter-product gcd law).** If the tuple is a Master-Hit and \(f_1=S^2\), then
\[
\boxed{\gcd(S,abmn)=q_Bq_C=H.}
\tag{1}
\]
Equivalently, for every prime \(p\),
\[
\boxed{\min\{v_p(S),v_p(abmn)\}=v_p(q_Bq_C).}
\tag{2}
\]
Thus the only prime powers that can occur simultaneously in the E1 square root \(S\) and in the four Euclid parameters are exactly the physical diagonal cross-atoms \(q_B,q_C\). Every prime dividing \(q_Bq_C\) divides both \(S\) and \(abmn\); no other prime can divide both.

A companion form is
\[
\boxed{
\gcd(S,V_1V_2)=\gcd(S,W_1W_2)=q_Bq_C.
}
\tag{3}
\]
Since \(V_1V_2=4abmn\) and \(S\) is odd, (3) is exactly (1) on the parameter-product side.

## 2. Proof

The Euclid identities give
\[
W_i^2=U_i^2+V_i^2.
\]
Expanding and regrouping,
\[
\begin{aligned}
(W_1W_2)^2-(V_1V_2)^2
&=W_1^2(W_2^2-V_2^2)+(W_1^2-V_1^2)V_2^2\\
&=(W_1U_2)^2+(U_1V_2)^2\\
&=f_1.
\end{aligned}
\]
If \(f_1=S^2\), this becomes an integer Pythagorean triple:
\[
\boxed{S^2+(V_1V_2)^2=(W_1W_2)^2.}
\tag{4}
\]

For each primitive Euclid pair,
\[
\gcd(W_1,V_1)=\gcd(W_2,V_2)=1.
\]
Therefore the only cross-pair common factors in \(W_1W_2\) and \(V_1V_2\) are
\[
q_C=\gcd(W_1,V_2),\qquad q_B=\gcd(W_2,V_1),
\]
and these two gcds are coprime. Hence
\[
\boxed{\gcd(W_1W_2,V_1V_2)=q_Bq_C=H.}
\tag{5}
\]

In any integer Pythagorean triple, the gcd of any two entries is the same: if a positive integer divides two entries, the square identity shows that its square divides the square of the third, hence it divides the third. Applying this to (4) and (5) gives
\[
\gcd(S,V_1V_2)=\gcd(W_1W_2,V_1V_2)=H,
\]
and likewise \(\gcd(S,W_1W_2)=H\).

Finally, \(q_B\) is odd and divides \(V_1=2ab\), so \(q_B\mid ab\). Similarly \(q_C\mid mn\). The physical atoms are pairwise coprime, so \(H\mid abmn\). Since \(S\) is odd,
\[
\gcd(S,abmn)=\gcd(S,4abmn)=\gcd(S,V_1V_2)=H.
\]
This proves (1)–(3). \(\square\)

## 3. Prime-allocation interpretation and links across the repository

This result makes the E1 common-content split visible directly on the four Euclid parameters:

- **Common E1 channel:** \(q_Bq_C\) is exactly the full gcd of \(S\) with \(abmn\). These are the two cross-atoms already identified by M-44 as \(\gcd(R,L)\).
- **Exclusive q_A channel:** M-39/M-40 separately give \(\gcd(S,U_1U_2)=gq_A\), where \(g=\gcd(U_1,U_2)\). Thus the odd-leg product \(U_1U_2\) sees the q_A-exclusive layer, while the even-leg product \(V_1V_2=4abmn\) sees exactly the q_B/q_C common-content layer.
- **Gaussian/E1 normalization:** M-39/M-40 identify \(g_0=\gcd(W_1U_2,U_1V_2)=gq_C\), and M-44 gives \(\gcd(R,L)=q_Bq_C\). The new law adds the complementary product-side identity (1); it does not replace or strengthen Peschmann's canonical primitive-pair theorem by itself.
- **Physical K4:** the gcd in (1) is not an abstract common factor. Its two coprime components are exactly the BD and CD physical atoms, and no other physical atom can contribute a prime to \(\gcd(S,abmn)\).

In particular, if a proposed perfect-cuboid master tuple has an odd prime \(p\mid abmn\) with \(p\nmid q_Bq_C\), then \(p\nmid S\). Conversely, every prime power in \(q_Bq_C\) must occur in both \(S\) and \(abmn\) to at least its full exponent in \(H\). This is an exact valuation statement, not merely a squareclass parity rule.


## 3A. Full E1 root gcd fingerprint across both master legs

M-39/M-40 already identify the other Pythagorean triple
\[
S^2=T^2+(U_1U_2)^2
\]
and its exact gcd
\[
\gcd(S,U_1U_2)=\gcd(T,U_1U_2)=gq_A.
\]
The new parameter-product law gives
\[
\gcd(S,V_1V_2)=q_Bq_C.
\]
The physical atom theorem says \(q_Bq_C\) is coprime to \(gq_A\): q_B and q_C are pairwise coprime to q_A and to g. Therefore no prime dividing S can occur in both \(U_1U_2\) and \(V_1V_2\). Taking the gcd with their product yields the exact combined identity
\[
\boxed{
\gcd\!\left(S,U_1U_2V_1V_2\right)
=gq_Aq_Bq_C.
}
\tag{6}
\]
Since \(U_1U_2V_1V_2=4abmn(a^2-b^2)(m^2-n^2)\), this is a complete two-channel prime-power fingerprint of S against the four Euclid parameters and their two odd-leg factors:
- the \(U_1U_2\) channel contributes exactly \(gq_A\);
- the \(V_1V_2\) channel contributes exactly \(q_Bq_C\);
- the channels are coprime, so there is no overlap prime.

This combined identity is a cross-family composition of M-39/M-40 with the new parameter-product law. It is not a new independent theorem family; its value is that the three physical diagonal atoms \(q_A,q_B,q_C\) now appear together in one exact gcd formula.

## 4. Relation to prior art

The closest primary prior art is René Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, especially Lemma 4.13 and Conjecture 4.14. Peschmann defines the same \(f_1\), proves the canonical decomposition
\[
f_1=g_0^2(\xi^2+\eta^2),\qquad \gcd(\xi,\eta)=1,
\]
and identifies E1 with the assertion that this primitive sum of two squares is not a square. His paper also gives the master-tuple Gaussian gcd channels and their disjointness. Those are prior art and are used here, not claimed as new.

Ricky Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526, uses the same master-tuple reduction and the genus-five curve / Kummer-cover framework for the remaining bounded fibers. The paper's master tuple, E1 square condition, and bounded-fiber exclusions are likewise prior art.

I inspected the relevant primary-text portions of both papers, including Peschmann's Lemma 4.13 / Conjecture 4.14 and Cipollini's master-tuple reduction and genus-five curve setup. I did **not** find the exact parameter-product identity \(\gcd(\sqrt{f_1},abmn)=q_Bq_C\), nor its interpretation as the full q_B/q_C physical cross-content. The identity follows by combining the elementary complementary-difference identity (4) with the already-known exact cross-gcd (5). Accordingly the novelty claim is narrow and provisional: the exact prime-power crosswalk appears absent from the reviewed sources, but this is not a worldwide priority certificate.

## 5. What the constraint does and does not accomplish

It is a **strict global necessary condition** for a hypothetical perfect cuboid, expressed entirely in the master parameters and the physical atoms. It is useful for:
1. screening a proposed E1 square root against the four Euclid parameters;
2. separating q_B/q_C common-content primes from the q_A-exclusive signed channel;
3. cross-checking exact factorisations of \(f_1\) without factoring all of \(f_1\) if the square root is already known;
4. constraining any future proof of E1 at the valuation level.

It does **not** contradict E1, imply that \(f_1\) is nonsquare, or improve the bounded-fiber exclusions. It is a derived exact gcd law, not an independent obstruction. The universal E1 conjecture and the unrestricted perfect-cuboid problem remain open.

## 6. Reproducibility

Run:
\[
\texttt{python e1_parameter_product_gcd_audit.py}
\]
The audit checks the complementary-difference identity, the cross-gcd product identity, coprimality of \(q_B,q_C\), divisibility \(q_Bq_C\mid abmn\), and the conditional gcd implication whenever \(f_1\) is a square. It reports separately how many Master-Hits and simultaneous master/E1-square cases occur in the bounded diagnostic range. The hand proof above, not the bounded audit, establishes the universal statement.

## Crosslinks

- `BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md` — M-44, exact \(q_Bq_C\) common content.
- `E1_COPRIME_PARAMETER_DESCENT_ATTEMPT_2026-12-10.md` — M-45, the coprime product-and-sum system.
- `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md` — M-39, nested Gaussian/Pythagorean triangles.
- `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md` — M-40, physical identification of \(g_0,h\).
- `FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md` — full six-atom E1 support.
- `GLOBAL_CONSTRAINTS_LITERATURE_AUDIT_2026-12-10.md` — literature comparison and novelty boundary.
