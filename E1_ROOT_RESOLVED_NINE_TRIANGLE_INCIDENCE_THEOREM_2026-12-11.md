# M-145 — E1-root resolution of the nine-triangle area–hypotenuse incidence margins

**Date:** 2026-12-11  
**Claim:** M-145  
**Status:** exact E1-root/area-incidence synthesis using the universally corrected M-144 row/column formulas. The original uncorrected row comparison is repaired below by separate balanced-prime normalizers. Candidate-new relative to the inspected literature; not an absolute priority claim. It does not prove E1 or cuboid nonexistence.

**Correction history:** M-153 identified a missing balanced ordinary-edge contribution in M-144; M-171 supplied the exact local row/column corrections. The formulas below incorporate those corrections. No proof-audit dependency remains on the former M-153 gap.

## 1. Setup

Use the nine primitive face/body/matching triangle areas and hypotenuses, and the row and column energies
\[
\mathscr R(U)=\prod_{K\in\mathcal H_9}\gcd(U,K),\qquad
\mathscr C(K)=\prod_{U\in\mathcal A_9}\gcd(U,K)
\]
from M-144. Retain
\[
Q=q_Aq_Bq_C,\quad T=D/Q,\quad
H=q_Bq_C,\quad
\Delta_X=\gcd(q_X,T),\quad
\Omega_X=\gcd(q_X,X/q_X).
\]

For the master tuple, write the two Brahmagupta factors as
\[
R_E=W_1W_2+V_1V_2,\qquad
L_E=W_1W_2-V_1V_2.
\]
The hypothetical perfect-cuboid square condition (the square case ruled out by Conjecture E1) and M-44/M-141 give
\[
R_E=H r_+^2,\qquad L_E=H r_-^2,qquad
\gcd(r_+,r_-)=1.
\tag{1}
\]
For \(X\in\{B,C\}\), define the four root-labelled atom overlaps
\[
d_{X,+}=\gcd(q_X,r_+),\qquad
d_{X,-}=\gcd(q_X,r_-).
\tag{2}
\]

## 2. Theorem (M-145)

For every hypothetical primitive positive perfect cuboid satisfying the E1 square condition, the following statements hold.

**(a) Four-way coprime allocation.** The four integers
\[
d_{B,+},\ d_{B,-},\ d_{C,+},\ d_{C,-}
\]
are pairwise coprime, and
\[
\boxed{
d_{B,+}d_{B,-}=\Delta_B,\qquad
d_{C,+}d_{C,-}=\Delta_C.
}
\tag{3}
\]
In particular,
\[
\boxed{
\mathcal K_E=d_{B,+}d_{B,-}d_{C,+}d_{C,-}
=\Delta_B\Delta_C=\gcd(H,r_+r_-).
}
\tag{4}
\]

**(b) Two corrected row measurements of the E1-root overlap.** Define the balanced-prime row normalizers
\[
\mathcal B_{BC}
=\prod_{\substack{p\mid v,\ p\mid x_E\\\text{or }p\mid u,\ p\mid x_F}}
p^{3m_p},
\qquad
\mathcal B_{M_A}
=\prod_{\substack{p\mid e,\ p\mid x_G}}p^{3n_p},
\]
where in each case \(m_p=\min(c_p,\alpha_p)\), \(n_p=\min(2c_p,\alpha_p)\), and \(c_p,\alpha_p\) are the corresponding atom and normalized-face-hypotenuse valuations as in M-171. Then
\[
\boxed{
\frac{\mathscr R(\mathcal F_{BC})}
{(q_Bq_C)^3\mathcal B_{BC}}
=
\frac{\mathscr R(\mathcal M_A)}
{(q_AT)^3\Omega_B^3\Omega_C^3\mathcal B_{M_A}}
=\mathcal K_E.
}
\tag{5}
\]
Equivalently,
\[
\boxed{
\begin{aligned}
\mathscr R(\mathcal F_{BC})
&=(q_Bq_C)^3\mathcal B_{BC}
d_{B,+}d_{B,-}d_{C,+}d_{C,-},\\
\mathscr R(\mathcal M_A)
&=(q_AT\Omega_B\Omega_C)^3\mathcal B_{M_A}
d_{B,+}d_{B,-}d_{C,+}d_{C,-}.
\end{aligned}}
\tag{6}
\]
Thus after removing the two explicitly different balanced-prime contributions, a face-area row and a matching-area row recover exactly the same product of the four E1-root-labelled atom overlaps.

**(c) Separate recovery from body-hypotenuse columns.**
\[
\boxed{
\begin{aligned}
\frac{\mathscr C(H_B)}
{(D/q_B)^3\Omega_A^3\Omega_C^3}
&=\Delta_B^2=(d_{B,+}d_{B,-})^2,\\
\frac{\mathscr C(H_C)}
{(D/q_C)^3\Omega_A^3\Omega_B^3}
&=\Delta_C^2=(d_{C,+}d_{C,-})^2.
\end{aligned}}
\tag{7}
\]
Consequently the two body-hypotenuse columns recover the two atom-overlap magnitudes separately:
\[
\Delta_B=
\sqrt{\frac{\mathscr C(H_B)}
{(D/q_B)^3\Omega_A^3\Omega_C^3}},\qquad
\Delta_C=
\sqrt{\frac{\mathscr C(H_C)}
{(D/q_C)^3\Omega_A^3\Omega_B^3}}.
\]
Their product is independently recovered by either corrected normalized row in (5).

**(d) Smith-resonance primes are root-labelled without splitting their prime powers.** Let
\[
J=\gcd(H,\delta_{FB},\delta_{MF})
\]
be the M-128 E1–dual-Smith resonance divisor, and put
\[
J_+=\gcd(J,r_+),\qquad J_-=\gcd(J,r_-).
\]
Then
\[
\boxed{J=J_+J_-,\qquad \gcd(J_+,J_-)=1.}
\tag{8}
\]
For each odd \(p\mid J\), the unique atom \(q_X\), \(X\in\{B,C\}\), containing \(p\) has
\[
v_p(D)\ge 2v_p(q_X),
\]
and its entire \(p\)-primary power in \(q_X\) lies in exactly one of \(d_{X,+},d_{X,-}\). Hence each resonance prime is assigned to one of the two E1 roots, and the corresponding full atom prime power is visible in the root-labelled incidence factorization (6)–(7).

## 3. Proof

By M-141,
\[
\gcd(q_X,r_+r_-)=\Delta_X\qquad(X=B,C).
\]
Since \(\gcd(r_+,r_-)=1\), the two gcds \(d_{X,+},d_{X,-}\) are coprime and their product is \(\Delta_X\). Since \(\gcd(q_B,q_C)=1\), factors supported on the B-atom are coprime to factors supported on the C-atom. This proves (3) and (4).

M-144's baseline row formulas, together with its §2A balanced corrections from M-171, give
\[
\mathscr R(\mathcal F_{BC})=(q_Bq_C)^3\mathcal B_{BC}\Delta_B\Delta_C
\]
and
\[
\mathscr R(\mathcal M_A)
=(q_AT)^3\Omega_B^3\Omega_C^3\mathcal B_{M_A}\Delta_B\Delta_C.
\]
Substitution of (4) proves (5) and (6).

The M-144 body-hypotenuse column formulas are unchanged by balanced overlaps (balanced primes divide neither D nor any H_X), and are
\[
\mathscr C(H_B)=(D/q_B)^3\Delta_B^2\Omega_A^3\Omega_C^3,
\quad
\mathscr C(H_C)=(D/q_C)^3\Delta_C^2\Omega_A^3\Omega_B^3.
\]
Substituting (3) proves (7). All square roots in the recovery formulas are the positive integer roots because the displayed quotients are exactly \(\Delta_X^2\).

Finally, M-128/M-141 show that for \(p\mid J\) on \(q_X\), if \(h=v_p(q_X)\) and \(d=v_p(D)\), then \(d\ge2h\) and
\[
v_p(r_+r_-)=d-h\ge h.
\]
The roots are coprime, so all of the \(p\)-power in \(r_+r_-\), and in particular the full \(p^h\) from \(q_X\), lies on exactly one root. Also \(v_p(J)\le h\), so the full p-part of J lies on that same root. This proves (8) and the final assertion. \(\square\)

## 4. Why this is a cross-network theorem

M-141 identifies the square roots forced by a hypothetical perfect cuboid with the q_B/q_C overlap \(\Delta_B\Delta_C\) in the body-diagonal network, and M-144 separately gives all 18 area–hypotenuse incidence margins. Neither statement alone says that two distinct area rows measure the same root-labelled overlap while two body-hypotenuse columns recover its B- and C-atom components as exact squares. M-145 supplies that interface.

The result is a **necessary-condition detector**, not a contradiction. The four root-labelled divisors may be nontrivial or trivial; the theorem does not force \(J>1\), choose the global signs of the E1 roots, prove E1, or eliminate any cuboid stratum. Its potential value is that any future E1 obstruction must be compatible simultaneously with (5), (7), and the primewise Smith allocation in (d).

## 5. Literature boundary

The component results are prior inputs, not claimed as new:
- Peschmann's master-tuple/Brahmagupta factorization and E1 formulation are prior art; M-141's primary-source audit inspected Theorem 2.2/Corollary 2.3 of arXiv:2604.28072 and Lemma 4.13/Conjecture 4.14 of arXiv:2605.00573.
- The nine-triangle area/hypotenuse incidence network and its 81-entry and 18-margin gcd identities are the subject of M-143/M-144; the M-144 targeted comparison inspected Dragan (2014), Plick (2017), and AMRAL's FTR–AREA R01 and PC–GSC-35.
- A further targeted search for the combined E1-root-labelled row/column identities (5)–(7), including the exact q_B/q_C root-gcd allocation, did not locate this statement in the inspected sources. The candidate novelty is the **root-resolved incidence-margin interface**, not the Gaussian factorization, primitive-triangle normalizations, or gcd-matrix method.

This is provisional candidate novelty relative to the inspected corpus only. No exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search has been completed.

Relevant primary-source starting points:
- Peschmann, https://arxiv.org/abs/2604.28072 and https://arxiv.org/abs/2605.00573
- Dragan (2014), https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- Plick (2017), https://math.colgate.edu/~integers/r3/r3.pdf
- AMRAL FTR–AREA R01, https://amral.evemisslab.com/en/research-packages/ftr-area/FTR_AREA_R01_20261123/
- AMRAL PC–GSC-35, https://amral.evemisslab.com/en/research-packages/pc-gsc/PC_GSC_35_Unequal_Euclid_Projective_Tangent_20261124/

## 6. Dependencies and scope

- M-44: exact E1 common content and coprime Brahmagupta square roots.
- M-128: resonance divisor and D-leading q_B/q_C localization.
- M-141: exact gcd of each q_B/q_C atom with the product and individual E1 roots.
- M-144: all nine area-row and nine hypotenuse-column gcd-energy factorizations.

The theorem is hand-proved from these exact inputs. It is conditional only on the hypothetical perfect cuboid; it assumes no truth of Conjecture E1. Rather, the associated Master-Hit lies in the square case that E1 asserts never occurs. It is not a proof of E1 or of perfect-cuboid nonexistence.

\(\square\)
