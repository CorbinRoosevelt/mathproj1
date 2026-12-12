# 68. A p-integrality bound for the rank-one height scalar at 11 and 13

Date: 2026-12-12

## Main result (with normalization stated)

For the two (38,29) quotient curves
\[
E_{UV}: y^2=x(x+603^2)(x+2204^2),\qquad
E_{UW}: y^2=x(x+603^2)(x+2285^2),
\]
the local and global height decomposition gives a much stronger *lower bound* on the scalar valuation than the previously used threshold \(-4\).

Under the standard global p-adic height normalization (and hence also under the package convention if it is the documented \(\pm2p\) multiple of the standard normalization),
\[
h_p(P)\in p\mathbb Z_p,\qquad
\log_p(P)\in p\mathbb Z_p
\]
for every rational point \(P\) on either curve and \(p=11,13\). Consequently, for every non-torsion rational point,
\[
\boxed{v_p\!\left(\frac{h_p(P)}{\log_p(P)^2}\right)\ge -1.}
\]
Even if a competing convention introduced one factor \(p^{-1}\), the weaker conclusion would be \(v_p(\alpha_p)\ge-2\), still strictly stronger than the required \(-4\).

This is a valuation lower bound, not an exact valuation. It is enough for the all-order coefficient budget if the height normalization is matched as specified below.

## 1. The elliptic logarithm is p-integral with one factor p

For these four good reductions, the point counts already recorded in the exact finite-field script are
\[
\begin{array}{c|cc}
 & p=11 & p=13\\ \hline
E_{UV} & 8 & 16\\
E_{UW} & 16 & 16.
\end{array}
\]
Thus \(p\nmid\#E(\mathbb F_p)\). For any \(P\in E(\mathbb Q_p)\), let \(m\) be the order of its reduction (or take \(m=\#E(\mathbb F_p)\)). Then \(m\) is a p-adic unit and \([m]P\) is in the formal group.

The formal logarithm has the form
\[
\log_{\widehat E}(t)=\sum_{n\ge1}a_n\frac{t^n}{n},
\qquad a_n\in\mathbb Z_p.
\]
Since \(t([m]P)\in p\mathbb Z_p\), every term has valuation at least
\[
n-v_p(n)\ge1.
\]
Dividing by the unit \(m\) gives
\[
\log_p(P)=m^{-1}\log_{\widehat E}([m]P)\in p\mathbb Z_p.
\]
This also holds when the reduction of \(P\) is \(O\), by taking \(m=1\).

## 2. The local contribution at p is in p Z_p

The good ordinary local height is expressed by the sigma/division-polynomial identity on every nonzero residue disk:
\[
\lambda_p(P)= -\frac{2}{m^2}
\log_p\!\left(\frac{\sigma_p^{(\gamma)}(mP)}{f_m(P)}\right),
\qquad m\bar P=O,\quad p\nmid m.
\]
The cancelled quotient is a p-adic unit. Its logarithm lies in \(p\mathbb Z_p\), and \(2/m^2\) is a p-adic unit. On the disk reducing to \(O\), the formal sigma expression has the form \(\sigma(t)=tS(t)\), with \(S(t)\in1+t\mathbb Z_p[[t]]\); the p-adic logarithm of any nonzero \(t\in\mathbb Q_p\) lies in \(p\mathbb Z_p\) under the standard branch \(\log_p(p)=0\), and \(\log_p S(t)\in p\mathbb Z_p\). Hence the local p-height contribution is in \(p\mathbb Z_p\) on every disk.

The point-count data ensure every reduction order is prime to 11 or 13. No genus-five restriction on the residue point is needed here: this argument applies to every point of the elliptic curve.

## 3. Bad-prime local terms have p-integral denominators

The discriminant of
\[
y^2=x(x+A^2)(x+B^2)
\]
is
\[
\Delta=16A^4B^4(A^2-B^2)^2.
\]

The exact factorizations for the two models are:
\[
\begin{aligned}
603&=3^2\cdot67,\\
2204&=2^2\cdot19\cdot29,\\
2285&=5\cdot457,\\
2204-603&=1601,\
2204+603&=7\cdot401,\\
2285-603&=2\cdot29^2,\\
2285+603&=2^3\cdot19^2.
\end{aligned}
\]
The integer 1601 is prime. At every odd bad prime the reduced cubic has a double root and a distinct third root, hence multiplicative reduction. The multiplicative indices (and therefore the component-group orders, or divisors thereof in the nonsplit case) are:

| Curve | bad odd prime | multiplicative index |
|---|---:|---:|
| E_UV | 3 | 8 |
| E_UV | 67, 19, 29 | 4 |
| E_UV | 1601, 7, 401 | 2 |
| E_UW | 3 | 8 |
| E_UW | 67, 5, 457, 29, 19 | 4 |

At 2, direct invariant calculations give
\[
v_2(c_4)=4,\qquad v_2(\Delta)=12,
\]
so \(v_2(j)=0\): the reduction is additive potentially good, not multiplicative. Its geometric component group has order at most 4. In particular, no component-group exponent at any bad prime is divisible by 11 or 13.

The bad-prime local-height correction in the paper is a rational component correction; its denominators come from the component-group exponent (squared in the displayed division-polynomial normalization) and the fixed Bernoulli/Weierstrass factors such as 12. All these denominators are 11-adic and 13-adic units for the two curves. Thus each bad-prime local-height value is in \(\mathbb Z_p\).

For every bad rational prime \(q\ne p\), the p-adic logarithm of \(q\) satisfies
\[
\log_p(q)\in p\mathbb Z_p,
\]
because \(q\in\mathbb Z_p^\times\) and the p-adic logarithm kills its Teichmüller part. Hence every bad-prime summand
\[
\lambda_q(P)\log_p(q)
\]
lies in \(p\mathbb Z_p\).

## 4. Global scalar bound

The global p-adic height is the sum of the local p-height term and the bad-prime terms just discussed. Therefore
\[
h_p(P)\in p\mathbb Z_p.
\]
Together with \(\log_p(P)\in p\mathbb Z_p\), this yields
\[
v_p(h_p(P))\ge1,\qquad v_p(\log_p(P))\ge1,
\]
and so
\[
v_p(\alpha_p(P))\ge1-2=-1.
\]

The package's height normalization must be checked against the standard global decomposition. The convention comparison recorded in [docs/35](35_exact_alpha_scalar_audit.md) identifies Bianchi/Harvey's normalization as a factor \(\pm2p\) relative to the cited MST06 normalization; such a factor only increases the valuation. If instead the actual package value were scaled by \(p^{-1}\), the bound would weaken to \(-2\), which still clears \(-4\). A scaling by \(p^{-2}\) or worse would require separate treatment; no such scaling is indicated by the published convention comparison.

## 5. What this closes, and what it does not

**Closed conditionally on the standard height decomposition and its documented normalization:** the scalar budget \(v_p(\alpha_{UV,p}),v_p(\alpha_{UW,p})\ge-4\) is automatic; in fact the standard normalization gives the stronger lower bound \(-1\). The exact Mordell--Weil generator coordinates and exact leading p-adic digits of the scalar are no longer needed for this *inequality*.

**Still required:**
1. match the exact package height normalization to the global decomposition, including any fixed power of p;
2. verify the component-correction denominator convention used by the package is the one described above;
3. finish the eight infinity-chart sign/differential comparison;
4. certify the retained finite polynomial coefficients and precision propagation.

The argument does not give the exact value of \(v_p(\alpha)\), does not replace the finite-precision certificate, and does not by itself prove the complete height-tail proposition. The adaptive cutoff in [doc 66](66_scalar_valuation_adaptive_tail_cutoff.md) remains available if the final normalization audit changes the scalar budget.


The arithmetic factorizations, the exact \(2\)-adic invariant valuations, and the four finite-field point counts are checked by [scripts/check_38_29_p_integrality_data.py](../scripts/check_38_29_p_integrality_data.py). That script intentionally does not claim to run Tate's algorithm or evaluate a p-adic height; the reduction-type and denominator argument is the mathematical step recorded above.
