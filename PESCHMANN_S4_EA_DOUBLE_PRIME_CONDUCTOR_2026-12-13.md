# Exact minimal model and conductor of the remaining elliptic factor

Date: 2026-12-13

Target:
\[
E_A'': y^2=x(x-49)(x-529)=x^3-578x^2+25921x.
\]

## An explicit integral change of variables at 2

The original integral model has
\[
[a_1,a_2,a_3,a_4,a_6]=[0,-578,0,25921,0].
\]
Apply the admissible change
\[
x=4X+1,\qquad y=8Y+4X.
\]
Direct substitution and collection of terms gives
\[
Y^2+XY=X^3-144X^2+1548X+396,
\]
so the new integral Weierstrass coefficients are
\[
[a_1,a_2,a_3,a_4,a_6]=[1,-144,0,1548,396].
\]
The invariants scale as expected:
\[
c_4'=c_4/16=256321,\qquad c_6'=c_6/64=125680031,
\]
and
\[
\Delta'=\Delta/2^{12}=604708416900
=2^2\cdot3^2\cdot5^2\cdot7^4\cdot23^4.
\]
In particular, \(c_4'\) is odd. This is a minimal model at 2: an integral model with odd \(c_4\) cannot admit a further integral scaling by 2, and the discriminant is divisible by 2. Its reduction at 2 is multiplicative, hence the local conductor exponent is 1.

For each odd prime dividing \(\Delta'\), the prime does not divide \(c_4'=256321=13\cdot19717\). The reduction is therefore multiplicative there as well, with local conductor exponent 1. No other prime is bad. Consequently the exact conductor is
\[
\boxed{N(E_A'')=2\cdot3\cdot5\cdot7\cdot23=4830.}
\]

This corrects the earlier tentative conductor 19,320, which came from applying a residue-table shortcut to the original nonminimal-at-2 model. The explicit change of variables removes the factor \(2^{12}\) from the discriminant and makes the local reduction at 2 transparent. The Watkins--Stein table is not needed for the final conductor calculation.

## Reproducibility checks

The invariants of the new model are:
\[
c_4'=256321=13\cdot19717,\qquad
c_6'=125680031=17^2\cdot431\cdot1009,
\]
\[
\Delta'=604708416900=2^2\cdot3^2\cdot5^2\cdot7^4\cdot23^4.
\]
The j-invariant is unchanged:
\[
j=\frac{16840406336564161}{604708416900}.
\]

## Rank status

The conductor is now rigorously established as 4830, placing the curve well inside the range where modular-symbol methods can be practical. This calculation does **not** determine the analytic or Mordell--Weil rank. The root number is -1, but that alone is not a rank proof. The bounded rational-point searches recorded separately remain only bounded searches.

Next target: identify the newform/isogeny class at level 4830 matching this exact j-invariant (or compute its modular-symbol L-value directly), then use a rigorous analytic-rank-one theorem if the central derivative is certified nonzero.


## Subsequent exact rank result

The same minimal model was submitted to PARI/GP 2.17.3. Exact 2-descent returns [0,0,2,[]], proving rank E_A''(Q)=0; the global root number is +1. See [the complete rank certificate](PESCHMANN_S4_EA_DOUBLE_PRIME_EXACT_RANK_2026-12-13.md) and [workflow log](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49157175238).
