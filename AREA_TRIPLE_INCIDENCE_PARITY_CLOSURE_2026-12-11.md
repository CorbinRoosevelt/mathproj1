# M-155 — parity closure of the area and area–hypotenuse energies

**Date:** 2026-12-11  
**Type:** exact cross-theorem corollary and answer to a main-branch synthesis question.  
**Status:** hand derivation from M-149, M-150, M-151, and M-152. This is not an independent obstruction or a new perfect-cuboid existence/nonexistence result.

## 1. Pattern and question

The main-branch scan exposed two squareclasses attached to the same one-coordinate content \(h_1=h_{1,x}h_{1,y}h_{1,z}\) in the ordered M-146 product-only branch.

M-149 gives
\[
[\mathscr E_{\mathcal A}(h_1)]
=[h_{1,z}\,\gcd(h_1,\Gamma)\,\gcd(h_{1,z},\Omega_A)],
\]
where \(\mathscr E_{\mathcal A}\) is the product of the nine capped area gcds.

M-150 gives
\[
[\mathscr J(h_1)]
=[h_{1,z}\,\gcd(h_{1,z},\Omega_A)\,\gcd(h_{1,z},\Delta_A)],
\]
where \(\mathscr J\) is the 81-term area–hypotenuse triple-incidence energy.

The common factors cancel, suggesting the question:

> Is the remaining product \(\gcd(h_1,\Gamma)\gcd(h_{1,z},\Delta_A)\) forced to be a square, or does its parity reduce to the ordinary-edge content and the D-leading diagonal overlap?

Here \(\Delta_A=\gcd(q_A,T)\), \(T=D/(q_Aq_Bq_C)\), and \(\Gamma=g_ug_vg_e/2\) is the common content of the nine primitive areas.

## 2. Exact answer

The quotient squareclass is
\[
\boxed{
\left[\frac{\mathscr J(h_1)}{\mathscr E_{\mathcal A}(h_1)}\right]
=
[\gcd(h_1,\Gamma)\,\gcd(h_{1,z},\Delta_A)].
}
\tag{1}
\]

Moreover, M-149 identifies the common-area factor exactly:
\[
\gcd(h_1,\Gamma)
=\gcd(h_{1,x},g_v)\gcd(h_{1,y},g_u).
\tag{2}
\]
Consequently
\[
\boxed{
\left[\frac{\mathscr J(h_1)}{\mathscr E_{\mathcal A}(h_1)}\right]
=
[\gcd(h_{1,x},g_v)\,
  \gcd(h_{1,y},g_u)\,
  \gcd(h_{1,z},\Delta_A)].
}
\tag{3}
\]

Thus the quotient parity is exactly the product of:
- the common-area content on the two ordinary-edge coordinates; and
- the D-leading residual overlap on the diagonal coordinate.

It is not an additional independent parity variable.

## 3. Independent cross-check from M-151

M-151 gives, at \(n=h_1\),
\[
\frac{\mathscr J(h_1)}{\mathscr E_{\mathcal A}(h_1)^3}
=
\left(
\frac{\gcd(h_{1,x},x_E)^2}
{h_{1,x}^2\gcd(h_{1,x},g_v)}
\right)^9
\left(
\frac{\gcd(h_{1,y},x_F)^2}
{h_{1,y}^2\gcd(h_{1,y},g_u)}
\right)^9
\gcd(h_{1,z},\Delta_A)^5.
\tag{4}
\]
Modulo rational squares, the squared numerators and denominators disappear; inversion does not change a squareclass, and odd powers preserve it. Since \([\mathscr E_{\mathcal A}^3]=[\mathscr E_{\mathcal A}]\), (4) yields
\[
\left[\frac{\mathscr J(h_1)}{\mathscr E_{\mathcal A}(h_1)}\right]
=
[\gcd(h_{1,x},g_v)\gcd(h_{1,y},g_u)
  \gcd(h_{1,z},\Delta_A)],
\]
which agrees with (3) using (2).

This is a useful three-way consistency closure: M-149's common-area content, M-150's diagonal overlap, and M-151's ordinary-edge hypotenuse-excess correction all encode the same quotient squareclass.

## 4. What M-152 adds under E1

Conditional on E1, M-152 proves
\[
\operatorname{sf}(\mathscr J(h_1))\mid h_{1,z}
=\gcd(h_1,r_-),\qquad
\gcd(\operatorname{sf}(\mathscr J(h_1)),r_+)=1.
\]
Hence the 81-term energy's odd-exponent support lies entirely in the L-root. Combining this with (1), the quotient between the 81-term energy and the area-only energy records precisely the additional ordinary-edge common-content parity and D-leading diagonal overlap needed to pass from the area-only squareclass to the L-root-supported triple-incidence squareclass.

This does **not** imply that \(\gcd(h_1,\Gamma)\gcd(h_{1,z},\Delta_A)\) is a square. Nor does it prove that its parity can vary among actual perfect cuboids. The present theorem chain gives its exact squareclass, but supplies no theorem forcing that class to be trivial and no perfect-cuboid example on which it is nontrivial.

## 5. Literature check

The question searched was whether the perfect-cuboid literature already relates common content of primitive Pythagorean-triangle areas to a content-capped area–hypotenuse triple-gcd product, or proves the residual product in (1) square.

The inspected sources discuss adjacent but different structures:
- Plick, *A New Constraint on Perfect Cuboids* (2017), proves segment-length divisibility constraints, not this area-incidence parity relation: https://math.colgate.edu/~integers/r3/r3.pdf
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops Gaussian-integer parametrization, not the two content-capped incidence energies: https://www.fq.math.ca/Scanned/32-3/colman.pdf
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (2026), studies the master-tuple space-diagonal norm and Gaussian/p-adic blockers, not this area/hypotenuse quotient: https://arxiv.org/abs/2605.00573
- The AMRAL body-diagonal factorization study treats common hypotenuses and prime support, not this nine-area/81-incidence squareclass quotient: https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

No equivalent statement or answer forcing the residual product to be square was found in these inspected sources. This is a targeted negative literature result, not an exhaustive priority search.

## 6. Scope and research consequence

**Answer to the question:** the residual parity is exactly (3). The current main-branch theorems do not force it to be trivial; they also do not prove it can be nontrivial for a genuine perfect cuboid. The correct status is therefore **unresolved parity character with an exact ordinary-edge/diagonal factorization**, not “forced square” and not “independent arbitrary parity.”

The next useful question is whether the signed E1-root allocations of \(h_{1,x}\) and \(h_{1,y}\) impose a parity relation on
\[
\gcd(h_{1,x},g_v)\gcd(h_{1,y},g_u)
\]
that cancels the D-leading overlap \(\gcd(h_{1,z},\Delta_A)\). M-148 gives the root locations of the coordinate supports, but the present M-149–M-152 chain does not yet give that cancellation.

No E1 proof, perfect-cuboid construction, or nonexistence theorem is claimed.

\(\square\)
