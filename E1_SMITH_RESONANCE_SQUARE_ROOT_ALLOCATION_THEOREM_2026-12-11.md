# E1 square-root allocation of the face/body overlap and Smith resonance

**Date:** 2026-12-11  
**Claim:** M-141  
**Status:** exact hand-proved cross-network theorem for every hypothetical primitive perfect cuboid in the standard master-tuple normalization. The theorem is conditional on the perfect-cuboid square condition, which is exactly the E1 square case. It is a strict new necessary-condition interface relative to the inspected sources; it does not prove E1 or cuboid nonexistence.

## 1. Setup

Let
\[
U_1=a^2-b^2,\quad V_1=2ab,\quad W_1=a^2+b^2,
\qquad
U_2=m^2-n^2,\quad V_2=2mn,\quad W_2=m^2+n^2,
\]
and let \(g=\gcd(U_1,U_2)\). For a hypothetical primitive perfect cuboid, use
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E),
\quad Q=q_Aq_Bq_C,\quad T=D/Q,
\]
and put
\[
H=q_Bq_C.
\]
The two Brahmagupta factors are
\[
R=W_1W_2+V_1V_2,\qquad
L=W_1W_2-V_1V_2,
\]
with
\[
RL=f_1=(W_1U_2)^2+(U_1V_2)^2=S^2,\qquad S=gD.
\]
M-44 gives \(\gcd(R,L)=H\). Since \(f_1=S^2\), the two coprime normalized factors are squares:
\[
R/H=r_+^2,\qquad L/H=r_-^2,\qquad
\gcd(r_+,r_-)=1.
\tag{1}
\]
In particular,
\[
\boxed{S/H=r_+r_-.}
\tag{2}
\]

For \(X\in\{A,B,C\}\), write
\[
\Delta_X=\gcd(q_X,T),\qquad \Delta=\gcd(Q,T)=\Delta_A\Delta_B\Delta_C.
\]
Use the M-128 resonance divisor
\[
J=\gcd(H,\delta_{FB},\delta_{MF}),
\]
where \(\delta_{FB}\) and \(\delta_{MF}\) are the two cross-network Smith middle invariants.

## 2. Theorem (M-141): exact square-root allocation

For every hypothetical primitive perfect cuboid,
\[
\boxed{
\gcd(q_B,r_+r_-)=\Delta_B,\qquad
\gcd(q_C,r_+r_-)=\Delta_C.
}
\tag{3}
\]
Consequently,
\[
\boxed{
\gcd(H,r_+r_-)=\Delta_B\Delta_C.
}
\tag{4}
\]
Because \(r_+\) and \(r_-\) are coprime, the overlap splits into two coprime pieces:
\[
\boxed{
\begin{aligned}
\Delta_B&=\gcd(q_B,r_+)\gcd(q_B,r_-),\\
\Delta_C&=\gcd(q_C,r_+)\gcd(q_C,r_-),
\end{aligned}
}
\tag{5}
\]
and the two factors on each right-hand side are coprime. Thus every prime power in the face/body overlap \(\Delta_B\Delta_C\) is assigned wholly to exactly one of the two E1 square roots.

The Smith-resonance refinement is:
\[
\boxed{J\mid\gcd(H,r_+r_-).}
\tag{6}
\]
For every odd prime \(p\mid J\), let \(X\in\{B,C\}\) be the unique index with \(p\mid q_X\), and put
\[
h=v_p(q_X),\qquad d=v_p(D).
\]
Then M-128 gives \(d\ge2h\), and
\[
\boxed{v_p(r_+r_-)=d-h\ge h.}
\tag{7}
\]
Since \(\gcd(r_+,r_-)=1\), exactly one of \(r_+,r_-\) contains \(p^{d-h}\). In particular, the *entire* \(p\)-primary part \(p^h\) of the physical atom \(q_X\) is contained in exactly one E1 square root. If
\[
J_+=\gcd(J,r_+),\qquad J_-=\gcd(J,r_-),
\]
then
\[
\boxed{J=J_+J_-,\qquad \gcd(J_+,J_-)=1.}
\tag{8}
\]
More strongly, the full \(q_Bq_C\)-content supported on primes of \(J\) splits into coprime divisors of \(r_+\) and \(r_-\).

The nine-hypotenuse energy refinement is immediate. Let
\[
\mathcal R=\gcd(h_A,h_B,h_C)
\]
be M-140's matching-network common content, and let \(\mathfrak G_k\) be its \(k\)-fold gcd energies. Since
\[
\Delta=\gcd(Q,T)=\Delta_A\Delta_B\Delta_C
=\Delta_A\,\gcd(H,r_+r_-),
\]
M-140 can be rewritten entirely through the two E1 square roots:
\[
\boxed{
\begin{aligned}
\mathfrak G_2&=(DZ)^3\mathcal R^4\Delta_A\gcd(H,r_+r_-),\\
\mathfrak G_3&=DZ\bigl(\mathcal R^4\Delta_A\gcd(H,r_+r_-)\bigr)^2,\\
\mathfrak G_4&=\mathcal R^5\Delta_A\gcd(H,r_+r_-).
\end{aligned}}
\tag{9}
\]
Thus the q_B/q_C portion of the complete nine-triangle gcd-energy spectrum is exactly the common-content divisor visible in the two coprime E1 square roots.

With the M-54 local orientation convention, on a resonance prime \(p\mid q_X\) the side is determined by the normalized ratio \(\lambda_p\): \(\lambda_p=+1\) places the full \(p^{d-h}\) on \(r_-\) (the \(L\)-side), while \(\lambda_p=-1\) places it on \(r_+\) (the \(R\)-side).

## 3. Proof

Fix an odd prime \(p\mid q_B\). Pairwise coprimality of the six physical gcd atoms gives
\[
p\nmid q_Aq_Cg.
\]
Write \(h=v_p(q_B)\) and \(d=v_p(D)\). Since \(q_B\mid D\), \(d\ge h\). The residual body content is \(T=D/(q_Aq_Bq_C)\), so
\[
v_p(T)=d-h.
\tag{9}
\]
Also \(S=gD\) and \(p\nmid g\), hence
\[
v_p(S/H)=v_p(S)-v_p(H)=d-h.
\tag{10}
\]
By (2), this is \(v_p(r_+r_-)\). Therefore
\[
v_p(\gcd(q_B,r_+r_-))
=\min\{h,d-h\}
=v_p(\gcd(q_B,T)).
\]
This proves the first identity in (3) primewise. The \(q_C\) case is identical. Primes outside \(H\) contribute zero to both sides, so (3) and (4) follow.

Since \(\gcd(r_+,r_-)=1\), for each prime \(p\) at most one of \(r_+,r_-\) has positive \(p\)-valuation. Taking the gcd with \(q_B\) or \(q_C\) therefore splits its prime powers as in (5), with coprime factors.

M-128 gives \(J\mid\Delta_B\Delta_C\), proving (6). If \(p\mid J\) lies on \(q_X\), M-128 gives \(d\ge2h\). Equation (7) follows from (10), and \(d-h\ge h\). Coprimality of \(r_+,r_-\) forces all of \(p^{d-h}\), and hence all of \(p^h\), into exactly one root. This proves (8) and the full-atom assertion. Finally, the M-54 residual selector identifies the side in the equal-valuation case: \(\lambda_p=+1\) is the extra-cancellation \(L\)-side, and \(\lambda_p=-1\) is the extra-cancellation \(R\)-side. Since \(d\ge2h>h\) on \(J\), this is the relevant case for every resonance prime. \(\square\)

## 4. Why this is a new cross-network statement

The theorem is not merely the observation that the E1 factors are squares. It identifies the *exact gcd of their square roots with each physical diagonal atom*:
\[
\gcd(q_X,r_+r_-)=\gcd(q_X,T),\qquad X=B,C.
\]
Thus the common E1 layer \(q_Bq_C\), the residual body content \(T\), and the face/body Smith overlap are tied together at the level of the two individual coprime square roots. M-128 had localized the resonance divisor inside \(\Delta_B\Delta_C\), but did not state where its prime powers sit in the two E1 roots. M-141 shows that each resonance prime, together with the entire corresponding atom prime power, is placed on exactly one square side.

In M-140 notation, this identifies the (q_Bq_C)-part (Delta_BDelta_C) of the diagonal overlap (Delta=gcd(Q,T)), the same factor that enters the complete nine-hypotenuse gcd-energy spectrum. Thus the new identity resolves how that part of the nine-triangle energy is carried by the two E1 roots.

The result gives a concrete target for the unresolved q_B/q_C orientation problem: a proof of E1 must control not only the local selector \(\lambda_p\), but the global distribution of the full \(\Delta_B\Delta_C\)-content between the two coprime roots \(r_+\) and \(r_-\). It does not determine that distribution globally or make either Smith matrix nonsingular.

## 5. Prior art and novelty assessment

The closest primary sources were inspected directly:

- Peschmann, *A torsion-intersection proof of perfect-cuboid nonexistence on 1,072 explicit master-tuple fibers*, arXiv:2604.28072, Theorem 2.2 and Corollary 2.3. The paper proves \(f_1=RL\), with \(R=W_1W_2+V_1V_2\), \(L=W_1W_2-V_1V_2\), and the separate Gaussian-gcd divisibilities \(g_+^2\mid R\), \(g_-^2\mid L\). This is direct prior art for the Brahmagupta factorization and the two Gaussian square-extraction sides. It does not identify the physical \(q_B,q_C\) atoms, the residual body content \(T\), or the Smith-resonance divisor with the gcds of the two *square roots* \(r_+,r_-\). See the inspected primary text, Theorem 2.2/Corollary 2.3, at https://arxiv.org/pdf/2604.28072.
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, Lemma 4.13 and Conjecture 4.14. The paper proves the canonical decomposition \(f_1=g_0^2(\xi^2+\eta^2)\), \(\gcd(\xi,\eta)=1\), and formulates E1 as the assertion that \(\xi^2+\eta^2\) is never a square. It does not state the atomwise identities (3)–(5) or the Smith-resonance root allocation (7)–(8). See https://arxiv.org/abs/2605.00573, lines 257–287 and 329–342 in the inspected HTML rendering.
- Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers for the Perfect Cuboid Problem*, arXiv:2609.14526. The inspected primary text gives the complete primitive master-tuple reduction and the direct genus-five curve for a perfect specialization, but does not state the \(q_B,q_C\)-to-\(T\) gcd identities or their allocation to the two Brahmagupta square roots. This is a bounded-fiber theorem, not an unrestricted nonexistence proof. See https://arxiv.org/pdf/2609.14526, §1 and the direct curve at lines 137–189.
- The repository's M-44 and M-117/M-120/M-128 results supply the exact common content, body valuation, and Smith-resonance localization used here. The new delta is their composition at the level of the *two coprime E1 square roots*, not any component Pythagorean, Gaussian, gcd, or Smith identity.

Targeted searches used the exact forms \(\gcd(q_Bq_C,r_+r_-)\), \(\gcd(q_X,\sqrt{R/H}\sqrt{L/H})\), and the E1/Smith resonance-root allocation. No matching statement was located. This is a candidate-new cuboid-specific synthesis relative to the inspected primary sources, not an absolute priority certificate or an exhaustive MathSciNet/zbMATH/dissertation/multilingual search.

## 6. Scope and remaining gap

M-141 is an exact necessary condition for a hypothetical primitive perfect cuboid. It assumes the E1 square condition because that condition is equivalent to the existence of the perfect space diagonal in the Master-Hit normalization. It does **not** prove E1, eliminate any cuboid stratum, force \(T\) to be a square, or prove perfect-cuboid nonexistence.

The main unresolved issue is now more sharply phrased: determine whether the shared six-Gaussian side equations and the global master-tuple quartic can rule out the required coprime allocation of \(\Delta_B\Delta_C\) between \(r_+\) and \(r_-\), or force an impossible pattern of the local \(\lambda_p\)-selectors. A local prime-by-prime allocation alone is compatible with the theorem and is not a contradiction.
