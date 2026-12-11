# M-147 — product-only one-coordinate content and E1 root allocation

**Date:** 2026-12-11  
**Claim:** M-147  
**Status:** exact hand-proved crosswalk in the product-only branch; candidate-new synthesis relative to the inspected corpus. A 6,420-profile exact local regression passed. This is a necessary condition, not an E1 proof or a nonexistence theorem.

## 1. Setup and scope

Work in the ordered product-only normal form of M-146 for a hypothetical primitive perfect cuboid:
\[
x=E-B,\qquad y=F-C,\qquad z=D-G,\qquad \bar z=D+G,
\]
\[
x\bar x=y\bar y=z\bar z=A^2,\qquad A=rs.
\]
Use the corrected support split
\[
h=\gcd(xyz,\kappa)=h_1h_0,\qquad h_{1,z}=\gcd(h_1,z),
\]
where \(h_1\) is supported on primes dividing exactly one of \(x,y,z\). In the master tuple put
\[
d_{++}=\gcd(a+b,m+n),\quad d_{--}=\gcd(a-b,m-n),
\]
\[
d_{+-}=\gcd(a+b,m-n),\quad d_{-+}=\gcd(a-b,m+n),
\]
so that the four \(d\)-factors are pairwise coprime and
\[
g=\gcd(U_1,U_2)=d_{++}d_{--}d_{+-}d_{-+}.
\]
The physical atom is
\[
q_A=\gcd(A,G)=\gcd(z,\bar z).
\]
The second equality is the complementary-gcd identity for the right triangle \(A^2+G^2=D^2\).

This theorem is asserted only in the product-only branch and under the corrected product-only/master-tuple crosswalk used by M-146. It is not a statement about arbitrary triples satisfying only the product-only radicand-square equation.

## 2. Theorem (M-147)

Define the \(d_{++}\)-part of \(q_A\) by
\[
q_A^{++}:=\gcd(q_A,d_{++}).
\]
Then
\[
\boxed{\ h_{1,z}=q_A^{++}.\ }\tag{1}
\]

Now impose the perfect-cuboid square condition, equivalently the E1 square case. Let
\[
R=W_1W_2+V_1V_2,\quad L=W_1W_2-V_1V_2,\quad H=q_Bq_C,
\]
and write the coprime roots
\[
R/H=r_+^2,\qquad L/H=r_-^2,\qquad \gcd(r_+,r_-)=1.
\]
Set
\[
q_A^{+-}:=\gcd(q_A,d_{+-}),\qquad q_A^{-+}:=\gcd(q_A,d_{-+}).
\]
Then
\[
\boxed{
q_A=q_A^{++}q_A^{+-}q_A^{-+},\qquad
q_A^{++}\mid r_-,\qquad
q_A^{+-}q_A^{-+}\mid r_+.
}\tag{2}
\]
Since the two E1 roots are coprime, this is the exact root allocation
\[
\boxed{
\gcd(q_A,r_-)=q_A^{++}=h_{1,z},\qquad
\gcd(q_A,r_+)=q_A^{+-}q_A^{-+}.
}
\tag{2a}
\]
In particular, combining (1) and (2),
\[
\boxed{
h_{1,z}\mid r_-,\qquad
z_{++}=h_{1,z}\,r_{++}^{\,2}
=q_A^{++}r_{++}^{\,2},
}\tag{3}
\]
where \(r_{++}\) is the full \(d_{++}\)-supported part of the product-only integer \(r\).

Finally put \(Q=q_Aq_Bq_C\), \(T=D/Q\), and \(\Delta_X=\gcd(q_X,T)\). M-141 gives \(\gcd(q_B,r_+r_-)=\Delta_B\) and \(\gcd(q_C,r_+r_-)=\Delta_C\). Together with \(\gcd(q_A,r_+r_-)=q_A\) from (2a), and pairwise coprimality of the three physical atoms, this yields the complete three-atom overlap identity
\[
\boxed{\gcd(Q,r_+r_-)=q_A\Delta_B\Delta_C.}
\tag{4}
\]
More precisely, put \(d_{X,+}=\gcd(q_X,r_+)\) and \(d_{X,-}=\gcd(q_X,r_-)\) for \(X=B,C\), as in M-141. Then the full physical diagonal-atom content on each root is
\[
\boxed{
\begin{aligned}
\gcd(Q,r_+)&=q_A^{+-}q_A^{-+}d_{B,+}d_{C,+},\\
\gcd(Q,r_-)&=q_A^{++}d_{B,-}d_{C,-}.
\end{aligned}}
\tag{5}
\]
Equation (4) is an aggregate consistency check, not the novelty claim: it also follows directly from \(r_+r_-=gq_AT\), \(q_A\mid g\), and M-141's q_B/q_C gcd identities. The q_A signed-channel root placement itself follows from M-41/M-44. The new assertion in M-147 is the exact identification \(h_{1,z}=q_A^{++}\), which connects the product-only one-coordinate valuation to that already-known L-side E1 component. Equation (5) packages this new identification together with M-141 into the complete root-by-root allocation of all three physical diagonal atoms.

Thus the exact \(q_A\)-content on \(d_{++}\) is simultaneously the one-coordinate \(z\)-content \(h_{1,z}\), the squareclass residue of the \(d_{++}\)-part of \(z\), and a divisor of the \(L\)-side E1 square root \(r_-\). The remaining \(q_A\)-content, on \(d_{+-}d_{-+}\), is carried by the \(R\)-side E1 root \(r_+\).

## 3. Proof of the exact identity \(h_{1,z}=q_A^{++}\)

Fix an odd prime \(p\mid d_{++}\). Put
\[
\alpha=v_p(a+b),\quad \gamma=v_p(m+n),\quad
e=\min(\alpha,\gamma),\quad M=\max(\alpha,\gamma),
\]
\[
\beta=v_p(\kappa),\qquad c=v_p(z).
\]
The corrected local valuation table used in M-146 and the support-split correction has the following exhaustive cases.

### Case I: \(\alpha\ne\gamma\)

The strict-gap rows give either
\[
c=0,\quad v_p(r)=0,\quad v_p(s)=M,\quad v_p(h_{1,z})=0,
\]
or
\[
c=2M,\quad v_p(r)=M,\quad v_p(s)=v_p(h_{1,z})=0.
\]
Since \(A=rs\), in both rows \(v_p(A)=M\). In either row,
\[
v_p(q_A)=v_p(\gcd(z,\bar z))
=\min\{c,\,2v_p(A)-c\}=0
=v_p(h_{1,z}).
\]

### Case II: \(\alpha=\gamma=e\)

There are three equal-gap subcases.

1. If \(\beta<c\), then
   \[
   \beta+c=2e,\quad v_p(r)=e-\beta,\quad
   v_p(s)=\beta,\quad v_p(h_{1,z})=\beta.
   \]
   Hence \(v_p(A)=e\), and
   \[
   v_p(q_A)=\min(c,2e-c)=\beta=v_p(h_{1,z}).
   \]

2. If \(\beta>c\), then
   \[
   c=e,\quad v_p(r)=0,\quad v_p(s)=e,\quad
   v_p(h_{1,z})=e.
   \]
   Thus \(v_p(A)=e\) and
   \[
   v_p(q_A)=\min(e,e)=e=v_p(h_{1,z}).
   \]

3. If \(\beta=c\), then \(c\le e\) and
   \[
   v_p(r)=0,\quad v_p(s)=e,\quad v_p(h_{1,z})=c.
   \]
   Thus \(v_p(A)=e\) and
   \[
   v_p(q_A)=\min(c,2e-c)=c=v_p(h_{1,z}).
   \]

Therefore, for every \(p\mid d_{++}\), \(v_p(q_A)=v_p(h_{1,z})\). M-146 already proves that \(h_{1,z}\) is supported on \(d_{++}\). Taking the product over those primes proves
\[
h_{1,z}=\gcd(q_A,d_{++})=q_A^{++}.
\]
This proves (1).

## 4. Proof of the E1 root allocation

The cross-gcd trident gives
\[
q_A\mid g,\qquad \gcd(q_A,d_{--})=1.
\]
Since the four signed factors are pairwise coprime,
\[
q_A=q_A^{++}q_A^{+-}q_A^{-+}.
\]
The signed Gaussian channel identities (M-41) are
\[
G_-:=\gcd(am-bn,an-bm)=d_{++}d_{--},
\]
\[
G_+:=\gcd(am+bn,an+bm)=d_{+-}d_{-+}.
\]
Consequently
\[
q_A^{++}\mid G_-,\qquad q_A^{+-}q_A^{-+}\mid G_+.
\]
Peschmann's refined square divisibilities, used in M-44, give
\[
G_-^2\mid L,\qquad G_+^2\mid R.
\]
Therefore
\[
(q_A^{++})^2\mid L,\qquad
(q_A^{+-}q_A^{-+})^2\mid R.
\]
The physical atoms are pairwise coprime, so \(\gcd(q_A,H)=1\). Substituting
\[
L=Hr_-^2,\qquad R=Hr_+^2
\]
shows prime by prime that
\[
q_A^{++}\mid r_-,\qquad
q_A^{+-}q_A^{-+}\mid r_+.
\]
Since \(\gcd(r_+,r_-)=1\), the first divisor is coprime to \(r_+\) and the second is coprime to \(r_-\). The displayed divisibilities therefore give the exact gcd identities (2a). M-141 then gives \(d_{X,+}d_{X,-}=\Delta_X\) and the separate root gcds for \(X=B,C\). Since \(q_A,q_B,q_C\) are pairwise coprime, taking gcds with each root is multiplicative across these three atoms; combining the q_A identities (2a) with the M-141 factors proves both root-by-root identities (5) and their product (4). This proves (2) and the complete overlap refinement. Finally M-146 gives \(z_{++}=h_{1,z}r_{++}^2\); inserting (1) proves (3). \(\square\)

## 5. Why this is more than the component results

The product-only support and M-146 identify \(h_{1,z}\), show \(h_{1,z}\mid d_{++}\), and prove \(z_{++}=h_{1,z}r_{++}^2\), but do not identify \(h_{1,z}\) as a physical \(q_A\)-atom component. The cross-gcd trident identifies \(q_A\)'s possible signed supports \(d_{++},d_{+-},d_{-+}\), excludes \(d_{--}\), and distinguishes the one-partial-coordinate cases, but does not identify the exact \(d_{++}\)-part with \(h_{1,z}\). The signed Gaussian/E1 theorem assigns the \(d_{++}\) part to the \(L\)-side root and the \(d_{+-},d_{-+}\) parts to the \(R\)-side root, but does not connect that allocation to the product-only one-coordinate support factor.

M-147 closes this three-way interface at the level of exact prime powers. It identifies the product-only one-coordinate content with the physical diagonal atom and then places that exact integer on one of the two coprime E1 square roots.

## 6. Literature and novelty boundary

The closest primary source is Peschmann, *Odd-exponent blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573. Its §4.5 proves the canonical E1 decomposition and its Remark 4.20 / Proposition 4.21 records the two disjoint Gaussian gcd channels and their square divisibilities. The inspected text does not state the product-only one-coordinate factor \(h_{1,z}\), the identity \(h_{1,z}=\gcd(q_A,d_{++})\), or the allocation of that exact product-only factor to the \(L\)-side E1 root. Primary text: https://arxiv.org/html/2605.00573 (especially §§4.5–4.6).

The product-only normal form and its local one-/two-coordinate valuation cases are present in the Kantharr/PerfectCuboidResearch Lean source cited by M-146. The inspected source treats that normal form and valuation analysis separately from Peschmann's signed Gaussian gcd channels. The repository's M-146 literature audit records that source-level comparison; the external Lean project was not independently built in this repository.

Targeted web searches for the exact identity \(h_{1,z}=\gcd(q_A,d_{++})\), the \(d_{++}\)-supported \(q_A\) component, and the corresponding \(L\)-root allocation did not locate an equivalent statement. The result is therefore **candidate-new relative to the inspected corpus**, not an absolute priority claim. No exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 7. Evidence, limitations, and dependencies

The proof of (1) is a complete primewise comparison of the corrected local valuation cases; it is not a computational inference. The companion script m147_product_only_qA_root_allocation_audit.py checks 6,420 exact local profiles, including the three equal-gap cases, the strict-gap rows, the M-146 square-transfer exponent, and the exact gcd exponent. This is a transcription regression, not an independent proof of the imported valuation table or a proof that every local profile is realizable by a cuboid. The E1 root allocation in (2) is a hand composition of M-41/M-44 with the cross-gcd trident. No Lean formalization or independent CAS proof is claimed. The result is confined to the product-only branch; it does not prove E1, eliminate that branch, or prove perfect-cuboid nonexistence.

Dependencies:
- PRODUCT_ONLY_SIGNED_CHANNEL_SQUARE_TRANSFER_THEOREM_2026-12-11.md (M-146);
- PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md;
- CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md;
- GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md (M-41);
- BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md (M-44).
