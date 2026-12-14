# M-206: order-four torsion-lift reduction to genus-three curves

Date: 2026-12-13

Status: exact reduction and local necessary condition; **not** a rational-point classification and **not** a uniform exclusion.

## 1. The remaining torsion-lift test

For the two-rotation genus-two quotient, the two order-four elliptic-quotient points have inverse-image coordinates
\[
t_+=-\frac{2r(1+r^2)}{F_+(r)},\qquad
t_- =\frac{2r(1+r^2)}{F_-(r)},
\]
where
\[
F_+(r)=r^4-2r^3-2r^2-2r+1,\qquad
F_-(r)=r^4+2r^3-2r^2+2r+1.
\]
A rational point above either elliptic point requires the corresponding \(t_\pm\) to be a rational square, since \(t=y^2\) on the genus-two quotient.

The quartics \(F_\pm\) have no rational roots: by the rational-root theorem, a rational root would be \(\pm1\), and direct substitution gives nonzero values. Thus the square conditions are equivalent to rational points on
\[
H_+ : Y^2=-2r(1+r^2)F_+(r),\qquad
H_- : Y^2=2r(1+r^2)F_-(r),
\]
via \(Y=sF_\pm(r)\), where \(s^2=t_\pm\). Conversely, any affine rational point on the displayed curves with \(F_\pm(r)\ne0\) gives the square condition.

The two problems are isomorphic under \(r\mapsto-r\): \(F_+(-r)=F_-(r)\), and the right-hand sides transform accordingly. It is enough to study \(H_+\).

## 2. A simpler reciprocal-coordinate form

Put
\[
x=r+r^{-1}.
\]
Then
\[
\frac{F_+(r)}{r^2}=x^2-2x-4,\qquad
\frac{F_-(r)}{r^2}=x^2+2x-4,
\]
and hence
\[
t_+=-\frac{2x}{x^2-2x-4},\qquad
t_- =\frac{2x}{x^2+2x-4}.
\]
The condition that \(x\) arise from a rational nonzero \(r\) is exactly that \(x^2-4\) be a rational square, since
\[
(r-r^{-1})^2=x^2-4
\]
and conversely \(r=(x+v)/2\) for \(v^2=x^2-4\).

Thus the order-four lift question is the rational-point problem on the fiber product
\[
v^2=x^2-4,\qquad
s^2=-\frac{2x}{x^2-2x-4}.
\]
The branch loci of the two double covers of the \(x\)-line are respectively \(\{2,-2\}\) and \(\{0,1+\sqrt5,1-\sqrt5,\infty\}\). They are disjoint, so the fiber product is a smooth genus-three curve. This is the same genus-three obstruction encoded by \(H_+\).

The known points with \(r=\pm1\) give \(t_+=1\), and \(r=0\) is a boundary point of the model. These do not produce nondegenerate specializations.

## 3. A uniform 2-adic necessary condition

Write \(v_2\) for the 2-adic valuation on \(\mathbb Q^\times\).

- If \(v_2(r)>0\), then \(1+r^2\) and \(F_\pm(r)\) are 2-adic units. Therefore
  \[
  v_2(t_\pm)=1+v_2(r).
  \]
  For \(t_\pm\) to be a square, this valuation must be even, so **\(v_2(r)\) must be odd**.
- If \(v_2(r)<0\), the same conclusion follows either by direct valuation of the leading terms or by replacing \(r\) with \(1/r\) in the reciprocal-coordinate expressions.
- If \(v_2(r)=0\), then \(v_2(1+r^2)=1\) and \(v_2(F_\pm(r))=2\), so \(v_2(t_\pm)=0\), which passes the valuation test.

In particular, any rational specialization at which an order-four point lifts must satisfy
\[
\boxed{v_2(r)\notin 2\mathbb Z_{>0}\quad\text{when }v_2(r)>0,}
\]
and in fact the same parity condition applies whenever \(v_2(r)\ne0\): its valuation must be odd.

This is only a local filter. It does not eliminate all rational \(r\), and it does not prove that either genus-three curve has no rational points beyond the degenerate ones.

## 4. Exact status and next step

M-205 uniformly excludes the identity torsion point. The other two nonzero 2-torsion points on the elliptic quotient lift only to the already-known degenerate points \(t=1\) and \(t=1/q\). The two order-four points reduce to the genus-three rational-point problem above.

A genuine closure of this branch requires a proof of the rational points on \(H_+\) (equivalently its reciprocal-coordinate fiber product), for example by a Jacobian 2-descent followed by Chabauty or a Mordell--Weil sieve if the rank permits. No such computation is claimed here. Even a complete solution of this genus-three problem would leave non-torsion points on rank-jumping elliptic specializations to be addressed separately.
