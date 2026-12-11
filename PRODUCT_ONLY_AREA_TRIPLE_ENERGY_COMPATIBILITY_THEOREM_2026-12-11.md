# M-151 — exact compatibility law between area and triple-incidence energies

**Date:** 2026-12-11  
**Status:** exact hand-proved theorem obtained by eliminating the common diagonal and ordinary-edge valuation factors between M-149 and M-150. It is a cross-theorem compatibility identity in the ordered M-146 product-only branch. Candidate-new relative to the inspected literature; no E1 or nonexistence conclusion.

## 1. Setup

Use the notation of M-149 and M-150. Thus \(h_1=h_{1,x}h_{1,y}h_{1,z}\) is the pairwise-coprime one-coordinate content, and for \(n\mid h_1\),
\[
n_x=\gcd(n,h_{1,x}),\quad
n_y=\gcd(n,h_{1,y}),\quad
n_z=\gcd(n,h_{1,z}).
\]
Let \(\mathcal A_9\) and \(\mathcal H_9\) be the nine primitive triangle areas and nine primitive triangle hypotenuses, respectively. Define
\[
\mathscr E_{\mathcal A}(n)=\prod_{U\in\mathcal A_9}\gcd(n,U),
\qquad
\mathscr J(n)=\prod_{\substack{U\in\mathcal A_9\\K\in\mathcal H_9}}
\gcd(n,U,K).
\]
Retain
\[
g_v=\gcd\!\left(v,\frac{AB}{v^2}\right),\qquad
g_u=\gcd\!\left(u,\frac{AC}{u^2}\right),
\]
\[
x_E=\frac{E}{vq_C},\qquad x_F=\frac{F}{uq_B},\qquad
\Delta_A=\gcd(q_A,T),\quad T=\frac D{q_Aq_Bq_C}.
\]

## 2. Theorem (M-151)

For every hypothetical primitive positive perfect cuboid in the ordered M-146 product-only branch and every divisor \(n\mid h_1\), the following exact integer identity holds:
\[
\boxed{
\begin{aligned}
&\mathscr J(n)\,
 n_x^{18}n_y^{18}
 \gcd(n_x,g_v)^9\gcd(n_y,g_u)^9\\
&\qquad =
\mathscr E_{\mathcal A}(n)^3\,
 \gcd(n_x,x_E)^{18}
 \gcd(n_y,x_F)^{18}
 \gcd(n_z,\Delta_A)^5.
\end{aligned}}
\tag{1}
\]

Equivalently, in the positive rationals,
\[
\boxed{
\frac{\mathscr J(n)}{\mathscr E_{\mathcal A}(n)^3}
=
\left(
\frac{\gcd(n_x,x_E)^2}
{n_x^2\gcd(n_x,g_v)}
\right)^9
\left(
\frac{\gcd(n_y,x_F)^2}
{n_y^2\gcd(n_y,g_u)}
\right)^9
\gcd(n_z,\Delta_A)^5.
}
\tag{2}
\]
The cleared form (1) is the integral statement; the individual fractions in (2) need not be integers.

This identity separates the correction into:
- an \(AB\)-ordinary-edge factor, governed by the excess normalized face hypotenuse \(x_E\) relative to the content \(n_x\) and area-content factor \(g_v\);
- an \(AC\)-ordinary-edge factor, governed by \(x_F,n_y,g_u\);
- a purely diagonal residual factor \(\gcd(n_z,\Delta_A)^5\).

In particular, the common \(n_z^9\) and \(\Omega_A^9\) terms cancel between M-150 and the cube of M-149. The remaining diagonal correction is exactly the fifth power of the \(D\)-leading residual overlap. The ordinary-edge corrections do not generally disappear.

## 3. Proof

M-149 gives
\[
\mathscr E_{\mathcal A}(n)
=n_x^6n_y^6n_z^3
\gcd(n_x,g_v)^3\gcd(n_y,g_u)^3
\gcd(n_z,\Omega_A)^3\gcd(n_z,\Delta_A)^2.
\tag{3}
\]
M-150 gives
\[
\mathscr J(n)
=\gcd(n_x,x_E)^{18}\gcd(n_y,x_F)^{18}
n_z^9\gcd(n_z,\Omega_A)^9\gcd(n_z,\Delta_A)^{11}.
\tag{4}
\]
Cubing (3),
\[
\begin{aligned}
\mathscr E_{\mathcal A}(n)^3
={}&n_x^{18}n_y^{18}n_z^9
\gcd(n_x,g_v)^9\gcd(n_y,g_u)^9\\
&\cdot\gcd(n_z,\Omega_A)^9\gcd(n_z,\Delta_A)^6.
\end{aligned}
\tag{5}
\]
Multiplying (4) by \(n_x^{18}n_y^{18}\gcd(n_x,g_v)^9\gcd(n_y,g_u)^9\), and comparing with (5), the factors \(n_z^9\) and \(\gcd(n_z,\Omega_A)^9\) cancel; the residual diagonal exponent is \(11-6=5\). The remaining ordinary-edge factors are exactly those displayed in (1). This proves (1), and division by the positive factors gives (2). \(\square\)

## 4. The question tested, and its correction

The pattern suggested by the exponents in M-149 and M-150 was the simpler identity
\[
\mathscr J(n)\stackrel{?}{=}
\mathscr E_{\mathcal A}(n)^3\gcd(n_z,\Delta_A)^5.
\tag{6}
\]
That statement is **not** what the two theorems imply: M-150's ordinary-edge factors are \(\gcd(n_x,x_E)^{18}\) and \(\gcd(n_y,x_F)^{18}\), whereas the cube of M-149 contributes \(n_x^{18}\gcd(n_x,g_v)^9\) and \(n_y^{18}\gcd(n_y,g_u)^9\). There is no established identity making these pairs equal. The exact answer is (1), with both ordinary-edge corrections retained.

The diagonal part of the initial observation was nevertheless correct: after the common area and hypotenuse incidence terms are removed, the diagonal residual is precisely \(\gcd(n_z,\Delta_A)^5\). This isolates the D-leading orientation as the only diagonal obstruction to the naive cube relation.

## 5. Literature boundary

The literature question was: has a perfect-cuboid source already related a content-capped product of nine primitive triangle areas to the 81-fold content-capped area–hypotenuse triple-gcd product by an exact compatibility law such as (1)?

Targeted searches for perfect-cuboid triple gcds, primitive triangle-area/hypotenuse incidence, and exact gcd-energy relations did not locate such a result. The inspected literature provides adjacent ingredients, not this cross-theorem identity:
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks* (2026), develops master-tuple and Gaussian/E1 divisibility structures: https://arxiv.org/abs/2605.00573
- Dragan, *Notes on a Particular Class of Perfect Cuboids* (2014), uses Euclid-generated face triangles, without requiring the generating pairs to be coprime: https://www.wseas.org/multimedia/journals/mathematics/2014/a325706-518.pdf
- Plick, *A New Constraint on Perfect Cuboids* (2017), proves modulo-125 divisibility constraints on the seven segment lengths: https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), gives a Gaussian-integer parametrization: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- The recent AMRAL body-diagonal/common-hypotenuse work studies prime support and bounded searches, rather than the two content-capped incidence energies: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

No exact equivalent of (1) was found in these sources. This is **candidate-new relative to the inspected corpus**, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search has been completed.

## 6. Dependencies and limits

- M-149 supplies the exact nine-area content energy.
- M-150 supplies the exact 81-term content/area/hypotenuse triple-incidence energy.
- M-142 supplies the common nine-area content and M-144 supplies the area/hypotenuse valuation profiles used by those theorems.
- M-146/M-147 supply the ordered product-only support decomposition and the diagonal \(q_A\)-channel identification.

M-151 is an exact compatibility identity, not a new independent obstruction. It does not prove E1, eliminate the product-only branch, force \(T\) to be a square, or prove perfect-cuboid nonexistence. Its useful information is the clean separation between the two ordinary-edge hypotenuse-excess corrections and the fifth-power diagonal residual correction.

\(\square\)
