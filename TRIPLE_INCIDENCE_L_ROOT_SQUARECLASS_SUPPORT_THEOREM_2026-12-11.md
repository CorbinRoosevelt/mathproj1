# M-152 — the triple-incidence squareclass is confined to the L-root channel

**Date:** 2026-12-11  
**Status:** exact hand-proved synthesis of M-147, M-148, and M-150 in the ordered M-146 product-only branch. Candidate-new relative to the inspected literature; not an E1 or nonexistence proof.

## 1. Setup

Use the notation of M-147, M-148, and M-150. In particular,
\[
h_1=h_{1,x}h_{1,y}h_{1,z}
\]
is the pairwise-coprime one-coordinate content, \(q_A=\gcd(A,G)\), and
\[
d_{++}=\gcd(a+b,m+n).
\]
Under the E1 square condition, write
\[
R/H=r_+^2,\qquad L/H=r_-^2,\qquad \gcd(r_+,r_-)=1,
\]
with \(R=W_1W_2+V_1V_2\), \(L=W_1W_2-V_1V_2\), and \(H=q_Bq_C\). Let \(\mathscr J(h_1)\) be the M-150 product of the 81 capped gcds between the nine primitive triangle areas and nine primitive triangle hypotenuses.

## 2. Theorem (M-152)

For every hypothetical primitive positive perfect cuboid in the ordered M-146 product-only branch satisfying the E1 square condition,
\[
\boxed{
\operatorname{sf}(\mathscr J(h_1))
\mid h_{1,z}
=\gcd(q_A,d_{++})
=\gcd(h_1,r_-).
}
\tag{1}
\]
Moreover,
\[
\boxed{
\gcd\!\left(\operatorname{sf}(\mathscr J(h_1)),r_+\right)=1.
}
\tag{2}
\]
Equivalently, every prime occurring to odd exponent in the 81-term area–hypotenuse triple-incidence energy lies in the \(d_{++}\) signed Gaussian channel, is carried by the \(L\)-side E1 root \(r_-\), and is absent from the \(R\)-side root \(r_+\).

More precisely, M-150 gives the exact squareclass
\[
[\mathscr J(h_1)]
=
[h_{1,z}\gcd(h_{1,z},\Omega_A)\gcd(h_{1,z},\Delta_A)].
\tag{3}
\]
Since both gcd factors on the right divide \(h_{1,z}\), (1) follows. M-147 identifies \(h_{1,z}=\gcd(q_A,d_{++})\); M-148 gives
\[
\gcd(h_{1,z},r_-)=h_{1,z},\qquad
\gcd(h_{1,z},r_+)=1,
\]
which proves (2).

## 3. Proof

For each prime \(p\), equation (3) says
\[
v_p(\mathscr J(h_1))
\equiv v_p(h_{1,z})
+v_p(\gcd(h_{1,z},\Omega_A))
+v_p(\gcd(h_{1,z},\Delta_A))
\pmod 2.
\]
If \(p\nmid h_{1,z}\), all three terms vanish, so \(v_p(\mathscr J(h_1))\) is even. Thus every prime in \(\operatorname{sf}(\mathscr J(h_1))\) divides \(h_{1,z}\), proving the divisibility in (1).

M-147 gives \(h_{1,z}=\gcd(q_A,d_{++})\), so every such prime lies in the \(d_{++}\) signed channel. M-148 gives \(h_{1,z}\mid r_-\) and \(\gcd(h_{1,z},r_+)=1\). Therefore the squarefree kernel divides \(r_-\) and is coprime to \(r_+\). This proves (1)–(2). \(\square\)

## 4. What this pattern says

M-150's 81 incidences include all three ordinary/diagonal one-coordinate support classes. Nevertheless, the ordinary-edge coordinates \(h_{1,x}\) and \(h_{1,y}\) enter \(\mathscr J(h_1)\) only through eighteenth powers, so they disappear from its squareclass. The diagonal coordinate \(h_{1,z}\) is the only possible source of odd valuation. M-147 and M-148 then identify that coordinate with one specific signed Gaussian channel and one specific E1 root.

Thus the triple-incidence energy is a parity detector for the \(d_{++}\)/\(L\)-root channel: it cannot detect an odd prime contribution from either ordinary-edge signed channel or from the \(R\)-root allocation. This is stronger than merely saying that the squareclass formula contains \(h_{1,z}\); it identifies the unique Gaussian orientation carrying every odd prime of the invariant.

This statement does not say that \(\mathscr J(h_1)\) is a square, that \(h_{1,z}\) is nontrivial, or that the \(L\)-root channel is impossible.

## 5. Literature check and novelty boundary

The question searched was: has the perfect-cuboid literature identified the odd-prime support of a content-capped area–hypotenuse triple-gcd energy with one signed Gaussian channel and one of the two coprime E1 roots?

Targeted searches for perfect-cuboid area–hypotenuse triple gcds, squareclass energies, and signed Gaussian/E1 root allocations did not locate this statement. The closest inspected sources contain adjacent but distinct ingredients:

- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), develops the master-hit and Gaussian/E1 square decomposition, but the inspected source does not define the 81-term primitive-area/primitive-hypotenuse incidence energy or locate its odd squareclass in the \(d_{++}\) channel: https://arxiv.org/abs/2605.00573
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives a Gaussian-integer parametrization, but not this content-capped incidence invariant: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- The AMRAL common-hypotenuse/body-diagonal programme studies prime support and Gaussian representations of the body diagonal, not the M-150 triple-incidence energy: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

No equivalent statement was found in these inspected sources. This is **candidate-new relative to the inspected corpus**, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 6. Dependencies and limits

- M-147: \(h_{1,z}=\gcd(q_A,d_{++})\).
- M-148: exact allocation of \(h_{1,z}\) to \(r_-\), with no \(r_+\) overlap.
- M-150: exact squareclass of the 81-term triple-incidence energy.

M-152 is an exact corollary of those three results, not an independent obstruction. It does not prove E1, eliminate a support stratum, force \(T\) to be a square, or prove perfect-cuboid nonexistence.
