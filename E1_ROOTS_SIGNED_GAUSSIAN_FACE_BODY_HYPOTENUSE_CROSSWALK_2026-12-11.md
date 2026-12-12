# E1 roots, signed Gaussian extraction, and face/body hypotenuse valuations

**Date:** 2026-12-11  
**Status:** exact primewise synthesis of M-41, M-44, M-122, M-141, and M-147. It identifies the physical hypotenuse content carried by each E1 root after the signed Gaussian contribution is removed. It is not an E1 obstruction or a perfect-cuboid nonexistence proof.

## 1. Setup

Assume a hypothetical primitive perfect cuboid in the standard master-tuple normalization, and the E1 square condition. Write
\[
R=W_1W_2+V_1V_2,\qquad L=W_1W_2-V_1V_2,\qquad H=q_Bq_C,
\]
\[
R/H=r_+^2,\qquad L/H=r_-^2,\qquad \gcd(r_+,r_-)=1,
\]
and
\[
S=\sqrt{f_1}=gD,\qquad
g=d_{++}d_{--}d_{+-}d_{-+}.
\]
The four signed gcd channels are pairwise coprime, and
\[
\mathcal G_-:=\gcd(am-bn,an-bm)=d_{++}d_{--},
\]
\[
\mathcal G_+:=\gcd(am+bn,an+bm)=d_{+-}d_{-+}.
\]
The refined Gaussian divisibilities are
\[
\mathcal G_-^2\mid L,\qquad \mathcal G_+^2\mid R.
\tag{1}
\]

For each \(X\in\{A,B,C\}\), let
\[
F_A=G/e,\quad F_B=F/u,\quad F_C=E/v
\]
be the primitive face hypotenuses, and
\[
H_A=D/q_A,\quad H_B=D/q_B,\quad H_C=D/q_C
\]
the primitive body hypotenuses. M-122 gives, at an odd prime \(p\mid q_X\), with \(d=v_p(D)\) and \(x=v_p(q_X)\),
\[
v_p(F_X)=x,\qquad v_p(H_X)=d-x.
\tag{2}
\]
Here \(p\) lies on exactly one diagonal atom, so \(x=v_p(q_X)\) and the other two atoms are p-units.

## 2. Theorem: exact root valuation after signed Gaussian extraction

For every odd prime \(p\) dividing one of \(q_A,q_B,q_C\), let \(r_{\epsilon(p)}\) be the unique one of \(r_+,r_-\) divisible by p.

### A-atom: remove the selected signed Gaussian gcd

If \(p\mid q_A\), the trident and perfect-cuboid support theorem imply that p lies in exactly one of \(d_{++},d_{+-},d_{-+}\), and p does not divide \(d_{--}\). Thus exactly one of \(\mathcal G_-\) or \(\mathcal G_+\) contains p:
- \(d_{++}\) selects \(\mathcal G_-\) and \(r_-\);
- \(d_{+-}\) or \(d_{-+}\) selects \(\mathcal G_+\) and \(r_+\).

Put \(\mathcal G_{\epsilon(p)}=\mathcal G_-\) or \(\mathcal G_+\), according to that selection. Since the signed channels are pairwise coprime and multiply to g,
\[
v_p(\mathcal G_{\epsilon(p)})=v_p(g).
\]
M-147 and the exact product
\[
r_+r_-=gq_AT
\]
then give
\[
v_p(r_{\epsilon(p)})=v_p(g)+v_p(q_A)+v_p(T)
=v_p(g)+v_p(D).
\]
Consequently
\[
\boxed{
v_p\!\left(r_{\epsilon(p)}/\mathcal G_{\epsilon(p)}\right)
=v_p(D)
=v_p(F_A)+v_p(H_A).
}
\tag{3A}
\]
The quotient need only be interpreted p-adically; the displayed valuation is nonnegative by the Gaussian square divisibility (1).

### B- and C-atoms: the root is the primitive body hypotenuse locally

If \(p\mid q_X\), \(X=B\) or \(C\), then \(p\nmid g\). M-141 gives
\[
v_p(r_{\epsilon(p)})=v_p(T)=v_p(D)-v_p(q_X).
\]
By (2),
\[
\boxed{
v_p(r_{\epsilon(p)})=v_p(H_X),\qquad
v_p(q_X)=v_p(F_X).
}
\tag{3BC}
\]
Thus the selected E1 root carries exactly the own primitive body-hypotenuse valuation, while the corresponding primitive face hypotenuse carries the physical atom valuation.

Equations (3A) and (3BC) are the promised three-atom face/body crosswalk.

## 3. Proof

For p|q_A, pairwise coprimality of the physical atoms gives p∤H. The signed-channel trident gives p|g and places p in exactly one of the three allowed channels; the product-only perfect-cuboid gcd exclusion rules out d--. The Gaussian gcd bundle containing p is therefore unique and has the full p-valuation of g. M-147 puts the q_A prime power on the corresponding E1 root. Since the E1 roots are coprime and their product is \(gq_AT\),
\[
v_p(r_{\epsilon})=v_p(g)+v_p(q_A)+v_p(T).
\]
But \(q_A T=D/(q_Bq_C)\), and p divides neither q_B nor q_C, so \(v_p(q_AT)=v_p(D)\). Subtracting \(v_p(\mathcal G_\epsilon)=v_p(g)\) proves the first equality in (3A). M-122 gives \(v_p(F_A)=v_p(q_A)\) and \(v_p(H_A)=v_p(D/q_A)\), proving the second.

For p|q_B or q_C, the master gcd support theorem gives p∤g, and p divides exactly one of q_B,q_C. From \(r_+r_-=gq_AT\), the full p-valuation of the root product is \(v_p(T)=v_p(D/q_X)\). Since the roots are coprime, exactly one root carries that full valuation. This is \(v_p(H_X)\). M-122 gives \(v_p(F_X)=v_p(q_X)\). This proves (3BC). \(\square\)

## 4. Geometric reading

The three physical diagonal atoms are now seen in the E1 roots in different but compatible ways:

- **A-star:** the selected Gaussian bundle first removes the master-gcd valuation \(v_p(g)\). The remaining root valuation is \(v_p(D)\), which splits as face content \(v_p(F_A)=v_p(q_A)\) plus body content \(v_p(H_A)=v_p(D/q_A)\).
- **B-star:** the selected root carries \(v_p(H_B)\), while \(F_B\) carries the complementary face valuation \(v_p(q_B)\).
- **C-star:** symmetrically, the selected root carries \(v_p(H_C)\), while \(F_C\) carries \(v_p(q_C)\).

This explains why q_A is exceptional in the raw E1 root formula: its root includes the signed Gaussian master-gcd factor \(g\), while q_B and q_C are coprime to g. Once that factor is stripped, the remaining q_A valuation is exactly the same full D valuation that M-122 decomposes into the A-face and A-body hypotenuse pieces.


## 4A. Global coprime factorization after removing both Gaussian bundles

The primewise statement has an exact global form. Define
\[
\widehat r_+=r_+/\mathcal G_+,\qquad
\widehat r_-=r_-/\mathcal G_-.
\]
These are positive integers: by (1), \(\mathcal G_+^2\mid R=Hr_+^2\) and \(\mathcal G_-^2\mid L=Hr_-^2\); moreover \(\gcd(H,\mathcal G_+\mathcal G_-)=1\), so \(\mathcal G_+\mid r_+\) and \(\mathcal G_-\mid r_-\).

M-41 gives \(\mathcal G_+\mathcal G_-=g\), while the E1 root product is \(r_+r_-=gq_AT\). Therefore
\[
\boxed{
\widehat r_+\widehat r_-=q_AT=\frac{D}{q_Bq_C},
\qquad
\gcd(\widehat r_+,\widehat r_-)=1.
}
\tag{5}
\]
This is an exact coprime factorization of the space diagonal after removing the two B/C physical atoms. The two factors are not asserted to be squares.

Primewise, (5) recovers the full allocation:
- for \(p\mid q_A\), the selected \(\widehat r_\epsilon\) has valuation \(v_p(D)\);
- for \(p\mid q_B\) or \(q_C\), the selected \(\widehat r_\epsilon\) has valuation \(v_p(D/q_X)\);
- no prime can occur in both normalized factors.

Thus the signed Gaussian bundles do more than select the qA root: removing both bundles globally leaves two coprime factors whose product is \(D/(q_Bq_C)\), and whose diagonal-atom valuations are exactly the face/body allocations in (3A)–(3BC). This is a sharper global packaging of the primewise theorem, but it still does not force either factor to be a square or otherwise contradict the cuboid equations.

## 5. What this does not prove

The identities do not force a forbidden parity or a contradiction. The \(q_A\) result is a local valuation statement about the quotient by the selected Gaussian gcd; the \(q_B,q_C\) results are local valuation statements about the body hypotenuse. None says that the corresponding integers are squares, nor does it constrain primes outside the diagonal-atom support. The simultaneous master quartic and six-Gaussian shared-side equations remain the global coupling problem.

## 6. Prior-art boundary

The underlying ingredients are established in the inspected literature and repository:
- Peschmann's master-tuple factorization gives the two disjoint Gaussian gcd bundles and their square divisibilities.
- The E1 Brahmagupta split gives the two coprime square roots.
- The physical face/body gcd identities identify the primitive face and body hypotenuse contents.

A targeted search for the exact composition “signed Gaussian gcd removed from the \(q_A\) E1 root leaves \(v_p(D)\), while the \(q_B,q_C\) roots carry the corresponding primitive body-hypotenuse valuations” did not locate an equivalent published statement. This is a candidate-new synthesis relative to the inspected sources, not an absolute priority certificate or an exhaustive literature review.

Primary references:
- Peschmann, arXiv:2604.28072, Theorem 2.1 and Corollary 2.3.
- Peschmann, arXiv:2605.00573, Lemma 4.13 and Conjecture 4.14.
- Repository dependencies: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md (M-41), BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md (M-44), NINE_TRIANGLE_E1_FACE_BODY_VALUATION_BRIDGE_2026-12-11.md (M-122), E1_SMITH_RESONANCE_SQUARE_ROOT_ALLOCATION_THEOREM_2026-12-11.md (M-141), and PRODUCT_ONLY_QA_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md (M-147).
