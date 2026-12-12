# 68. p-Integrality of the height numerator and elliptic logarithm (not a scalar bound)

Date: 2026-12-12

## Scope and correction

For the (38,29) quotient curves
\[
E_{UV}: y^2=x(x+603^2)(x+2204^2),\qquad
E_{UW}: y^2=x(x+603^2)(x+2285^2),
\]
at \(p=11,13\), the local/global height decomposition and the component-group arithmetic give useful p-integrality statements:
\[
h_p(P)\in p\mathbb Z_p,\qquad \log_p(P)\in p\mathbb Z_p
\]
under the standard normalization and the stated local denominator conditions.

**Important correction:** these two inclusions do *not* imply
\[
v_p\bigl(h_p(P)/\log_p(P)^2\bigr)\ge-1.
\]
That inference is invalid because \(v_p(\log_p(P))\) has only been bounded below, not above. The logarithm may be unusually p-divisible. Rank one and the fact that \(\log_p(P)\in p\mathbb Z_p\) do not provide an upper bound for its valuation. The scalar valuation remains unresolved until an actual non-torsion point's logarithm is evaluated or a separate upper bound is proved.

This note preserves the valid numerator-integrality arithmetic and explicitly retracts the scalar-bound conclusion previously recorded here.

## 1. The elliptic logarithm lies in p Z_p, but may lie deeper

For the two quotient curves, the point counts are
\[
\begin{array}{c|cc}
 & p=11 & p=13\\ \hline
E_{UV} & 8 & 16\\
E_{UW} & 16 & 16.
\end{array}
\]
Thus \(p\nmid\#E(\mathbb F_p)\). For any \(P\in E(\mathbb Q_p)\), let \(m\) be the order of its reduction. Then \(m\) is a p-adic unit and \([m]P\) lies in the formal group. The formal logarithm has the form
\[
\log_{\widehat E}(t)=\sum_{n\ge1}a_n\frac{t^n}{n},
\qquad a_n\in\mathbb Z_p.
\]
Since \(t([m]P)\in p\mathbb Z_p\), every term has valuation at least \(n-v_p(n)\ge1\), and therefore
\[
\log_p(P)=m^{-1}\log_{\widehat E}([m]P)\in p\mathbb Z_p.
\]
This proves only \(v_p(\log_p(P))\ge1\). It does not bound that valuation above.

## 2. The local contribution at p is in p Z_p

On a nonzero residue disk, the good-ordinary local height is expressed by
\[
\lambda_p(P)= -\frac{2}{m^2}
\log_p\!\left(\frac{\sigma_p^{(\gamma)}(mP)}{f_m(P)}\right),
\qquad m\bar P=O,\quad p\nmid m.
\]
After cancellation, the quotient is a p-adic unit. Its p-adic logarithm lies in \(p\mathbb Z_p\), and \(2/m^2\) is a p-adic unit. On the disk reducing to \(O\), use \(\sigma(t)=tS(t)\) with \(S(t)\in1+t\mathbb Z_p[[t]]\) and the branch \(\log_p(p)=0\); the logarithm of a nonzero \(t\in\mathbb Q_p\) also lies in \(p\mathbb Z_p\). Thus the local p-height contribution is p-integral with one factor of p.

The exact residue-disk unit argument is in [doc 67](67_integral_sigma_unit_and_scalar_invariance.md).

## 3. Bad-prime local terms have p-integral denominators

The discriminant of
\[
y^2=x(x+A^2)(x+B^2)
\]
is
\[
\Delta=16A^4B^4(A^2-B^2)^2.
\]
For (38,29), the exact factorizations are
\[
\begin{aligned}
603&=3^2\cdot67, &
2204&=2^2\cdot19\cdot29, &
2285&=5\cdot457,\\
2204-603&=1601, &
2204+603&=7\cdot401,\\
2285-603&=2\cdot29^2, &
2285+603&=2^3\cdot19^2.
\end{aligned}
\]
The odd-prime multiplicative indices are:
- \(E_{UV}\): 8 at 3; 4 at 67, 19, 29; 2 at 1601, 7, 401.
- \(E_{UW}\): 8 at 3; 4 at 67, 5, 457, 29, 19.

At 2, direct invariant calculations give \(v_2(c_4)=4\) and \(v_2(\Delta)=12\), hence \(v_2(j)=0\). The reduction is potentially good (or good after minimalization), with geometric component group order at most 4. No component-correction denominator is divisible by 11 or 13.

The bad-prime local correction is rational with denominator supported on the component-group exponent and fixed factors such as 2 and 12. Those are 11-adic and 13-adic units here. Thus each bad-prime local-height value is in \(\mathbb Z_p\). For \(q\ne p\),
\[
\log_p(q)\in p\mathbb Z_p,
\]
so each bad-prime summand \(\lambda_q(P)\log_p(q)\) lies in \(p\mathbb Z_p\).

## 4. Valid conclusion and invalid inference

The valid conclusion under the standard global height decomposition is
\[
v_p(h_p(P))\ge1,\qquad v_p(\log_p(P))\ge1.
\]
But
\[
v_p(\alpha_p(P))
=v_p(h_p(P))-2v_p(\log_p(P))
\]
requires the actual valuation of the logarithm. From \(v_p(h_p(P))\ge1\) and \(v_p(\log_p(P))\ge1\) alone, no finite lower bound for \(v_p(\alpha_p(P))\) follows.

For example, the inequalities are compatible with \(v_p(h_p(P))=1\) and \(v_p(\log_p(P))=b\) for arbitrarily large \(b\), giving \(v_p(\alpha_p(P))=1-2b\). This is not a claim that such points occur on these curves; it demonstrates the logical gap in the attempted inference.

The exact scalar valuation therefore remains unresolved. The point-independence lemma in [doc 67](67_integral_sigma_unit_and_scalar_invariance.md) means any rational non-torsion point can be used once one is found, but it does not remove the need to bound or compute its logarithm valuation.

## 5. Reproducibility

- [scripts/check_38_29_p_integrality_data.py](../scripts/check_38_29_p_integrality_data.py) checks the exact parameter factorizations, 2-adic invariant valuations, and point counts.
- [docs/69](69_general_rank_one_height_scalar_integrality_criterion.md) records the broader arithmetic checks across all eight rank-one rows. Its earlier scalar conclusion is corrected there as well.
- No exact scalar valuation is asserted.
