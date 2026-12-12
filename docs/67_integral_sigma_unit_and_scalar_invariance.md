# 67. Integral sigma/division-polynomial cancellation and scalar invariance

Date: 2026-12-12

## Purpose

This note isolates two deductions that sharpen the remaining (38,29) height-tail work:

1. the finite-disk sigma/division-polynomial quotient can be proved to be an **integral unit**, not merely an analytic unit, using the prime-to-p torsion scheme and the standard primitive division-polynomial normalization;
2. the scalar
   \[
   \alpha_p(P)=\frac{h_p(P)}{\log_p(P)^2}
   \]
   is independent of the chosen non-torsion rational point on a rank-one elliptic curve. Thus the exact named generator is not mathematically essential; any exactly specified rational non-torsion point suffices once rank one is established.

This does not supply the missing p-adic scalar values. It reduces the input required to compute them.

## 1. Finite-disk unit lemma

Let \(R=\mathbb Z_p\), with \(p\) odd, and let \(E/R\) be a smooth elliptic scheme. Let \(\bar Q\in E(\mathbb F_p)\) have exact order \(m\), where \(p\nmid m\). Let \(D_{\bar Q}\) be its residue disk.

Because \(E[m]\) is finite étale over \(R\), Hensel's lemma gives a unique lift \(Q_0\in D_{\bar Q}\) with \([m]Q_0=O\). Choose an integral local parameter \(r\) at \(Q_0\), and an integral formal parameter \(t\) at \(O\).

Multiplication by \(m\) is étale and its tangent map is multiplication by the unit \(m\). Therefore
\[
t([m]Q(r))=u r+O(r^2),\qquad u\in R^\times.
\]
For the integral good-ordinary sigma function
\[
\sigma_p(t)=t+O(t^2)\in R[[t]],
\]
the numerator
\[
N(r)=\sigma_p(t([m]Q(r)))
\]
has a simple zero at \(r=0\) with unit linear coefficient.

Let \(f_m\) be the standard integral division function (the division polynomial, with its usual normalization). Its zero divisor away from \(O\) is the nonzero part of \(E[m]\). Since \(E[m]\) is finite étale, that divisor is reduced. For the only indices needed in the (38,29) finite-disk calculation, \(m\in\{2,4\}\), the standard division-polynomial recurrence gives primitive integral equations: the leading scalar factors are powers of 2, hence units at the odd primes 11 and 13. There is no vertical factor in the reduction. Consequently
\[
D(r)=f_m(Q(r))=v r+O(r^2),\qquad v\in R^\times.
\]
It follows that
\[
\frac{N(r)}{D(r)}\in R[[r]]^\times.
\]
After dividing by its constant unit (or its Teichmüller part), the quotient lies in \(1+rR[[r]]\), so its p-adic logarithm has integral logarithmic-series coefficients and
\[
v_p([r^N]\log(N/D))\ge -\lfloor\log_p N\rfloor
\quad(N\ge1).
\]

The unit conclusion is stronger than equality of zero divisors over \(\mathbb Q_p\): the unit tangent maps and primitive integral division function are what rule out a hidden factor of \(p\).

### Pullback to the genus-five fiber

For the finite affine chart of
\[
C_{U,V,W}: y_i^2=T^2+d_i^2,
\]
the quotient map is
\[
P_{ij}=(T^2,T y_i y_j).
\]
It is integral on the smooth affine model. Pulling back a unit in the elliptic residue-disk ring gives a unit in the completed local ring of the curve, even if the map is ramified. Thus no separate division by a ramification parameter is needed for the sigma quotient. The already recorded disk enumeration gives only \(m=2\) at \(p=11\), and \(m=2,4\) at \(p=13\), so every multiplication index is a unit.

This closes the *geometric integrality* part of the finite/branch disk argument, conditional only on matching the package's exact minimal model, invariant differential, and sigma normalization to this standard integral model. It does not close the scalar budget or infinity normalization.

## 2. What Bianchi's formula actually supplies

Bianchi's equation (11) is
\[
2D_2(Q)+\gamma\operatorname{Log}(Q)^2
=-\frac{2}{m^2}\log_p\!\left(
\frac{\sigma_p^{(\gamma)}(mQ)}{f_m(Q)}
\right).
\]
This is the full local-height splitting (the local height, not \(D_2\) by itself). The formula applies on a residue disk after choosing \(m\) prime to \(p\) that kills its reduced point; the paper explicitly notes that one may take the order of the reduced point. Thus the sigma quotient packages the entire local-height summand in equation (9). The separate rank-one correction terms \(\alpha_B L_B^2\) and \(\alpha_C L_C^2\) in that equation remain separate and still require scalar control.

Reference: F. Bianchi, *Quadratic Chabauty for (bi)elliptic curves and Kim's conjecture*, Algebra & Number Theory 14 (2020), §4.1, equation (11), and footnote 7; arXiv:1904.04622v2. The equation and footnote are also visible in the publisher PDF and arXiv text.

## 3. Rank-one scalar is independent of the selected non-torsion point

Assume \(E(\mathbb Q)\) has algebraic rank one, and let \(P,G\in E(\mathbb Q)\) be non-torsion. Then
\[
P=nG+T
\]
for some nonzero integer \(n\) and torsion point \(T\).

The p-adic elliptic logarithm is a group homomorphism and vanishes on torsion, so
\[
\log_p(P)=n\log_p(G).
\]
The global p-adic height is quadratic, its associated pairing is bilinear, and torsion pairs trivially with every point. Hence
\[
h_p(P)=n^2h_p(G).
\]
Therefore
\[
\boxed{\frac{h_p(P)}{\log_p(P)^2}
=\frac{h_p(G)}{\log_p(G)^2}.}
\]

This remains true if the supplied point generates only a finite-index subgroup; no saturation assumption is needed for the scalar identity. It follows that the scalar audit need not recover a specially normalized Mordell--Weil generator. It needs:
- a proved rank-one upper bound;
- any exact rational non-torsion point on the curve;
- the same p-adic height/logarithm conventions in numerator and denominator.

This is a genuine reduction in the data requirement. It does not make the scalar a rank-only invariant: one still has to evaluate the ratio at an actual point, with the package's normalization.

## 4. Consequence for the (38,29) scalar audit

For
\[
E_{UV}: y^2=x(x+603^2)(x+2204^2),\
E_{UW}: y^2=x(x+603^2)(x+2285^2),
\]
at \(p=11,13\), the four required valuations remain
\[
v_p(\alpha_{UV,p}),\qquad v_p(\alpha_{UW,p}).
\]
But the input point may be replaced by any explicit rational non-torsion point on the corresponding curve. This may allow a much simpler point to be used than the companion's chosen generator, if one is available in its data.

For certified values, if
\[
v_p(h_p(P))=a,\qquad v_p(\log_p(P))=b
\]
are both certified by nonzero leading residues, then
\[
v_p(\alpha_p)=a-2b.
\]
The valuation is independent of which non-torsion rational point is chosen, but depends on the prime and the fixed height/logarithm normalization.

## 5. Remaining exact obligations

1. Obtain an explicit non-torsion rational point on each of \(E_{UV},E_{UW}\), or use the companion's exact point.
2. Reconcile the exact invariant differential, p-adic logarithm, and global height normalization with the local sigma normalization.
3. Compute certified valuations of \(h_p(P)\) and \(\log_p(P)\) at \(p=11,13\), then form \(a-2b\).
4. If the resulting scalar budget is \(c>4\), use the adaptive cutoff criterion in [doc 66](66_scalar_valuation_adaptive_tail_cutoff.md), and separately certify any additional retained coefficients.
5. Check the eight infinity charts with their exact sign choices and differential scalings.

No scalar valuation is asserted in this note. No all-fiber conclusion is drawn.


## General prime-to-p index

The same argument is not restricted to \(m=2,4\). For any \(m\) with \(p\nmid m\), the finite group scheme \(E[m]\) is finite étale, so its nonzero torsion divisor is reduced. The standard division-polynomial recurrence gives an integral primitive division function: for odd m its leading coefficient is m, and for even m the leading scalar factor is a divisor of a power of 2 times m. Hence it is a unit modulo p whenever \(p\nmid 2m\). Since all primes in the eight rank-one sieve rows are odd and the reduction-point order divides \(\#E(\mathbb F_p)\), the same integral-unit cancellation applies to every finite residue disk in all 38 curve/prime instances, not just the (38,29) orders 2 and 4.

This is the finite-disk input used in [doc 70](70_infinity_chart_and_improved_rank1_tail.md).
