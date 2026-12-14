# M-207: exact exclusion of the order-four torsion lifts

Date: 2026-12-13

Status: exact rational-point classification of the elliptic quotient and a uniform exclusion of both order-four torsion-lift branches on every nondegenerate rational specialization.

## 1. The genus-three curve and its elliptic quotient

The order-four square condition in M-206 is
\[
s^2=-\frac{2x}{x^2-2x-4},\qquad x=r+r^{-1},
\]
together with
\[
v^2=x^2-4.
\]
A rational order-four lift would give a rational point on this fiber product.

Forget the coordinate \(v\). The resulting genus-one curve is
\[
s^2=-\frac{2x}{x^2-2x-4}.
\]
Set
\[
X=-\frac2x,\qquad D=1+X-X^2,\qquad Y=sD.
\]
Since
\[
x^2-2x-4=\frac{4D}{X^2},\qquad -2x=\frac4X,
\]
we obtain
\[
Y^2=XD=X(1+X-X^2).
\]
With \(u=-X\), this becomes the elliptic curve
\[
E:\quad Y^2=u^3+u^2-u.\tag{1}
\]

For a rational point on the genus-three fiber product, the elliptic coordinate must additionally satisfy
\[
x^2-4\in\mathbb Q^{2}.
\]
In terms of \(X=-2/x\), this is equivalent to \(1-X^2\in\mathbb Q^2\). We will not need to solve this extra square condition: the complete rational-point list on (1) already rules out all nondegenerate lifts.

## 2. Exact rank-zero descent on E

The curve (1) has the form
\[
E:y^2=x^3+ax^2+bx,\qquad a=1,\quad b=-1.
\]
Its standard 2-isogenous curve is
\[
E':y^2=x^3-2x^2+5x.
\]

For the 2-isogeny descent map, the possible squareclasses for \(E\) are represented by the signed squarefree divisors of \(b=-1\), namely \(1,-1\). Both occur: the identity maps to 1 and the rational 2-torsion point \((0,0)\) maps to -1. Hence
\[
|\alpha(E)|=2.
\]

For \(E'\), the possible classes are represented by \(1,-1,5,-5\). The quadratic factor \(x^2-2x+5=(x-1)^2+4\) is strictly positive over \(\mathbb R\), so every real point has \(x\ge0\). Thus only positive squareclasses 1 and 5 can occur. Both occur: the identity gives 1 and \((0,0)\) gives 5. Therefore
\[
|\alpha(E')|=2.
\]
The standard 2-isogeny rank formula now gives
\[
2^{\operatorname{rank}E(\mathbb Q)}
=\frac{|\alpha(E)|\,|\alpha(E')|}{4}
=1,
\]
so
\[
\operatorname{rank}E(\mathbb Q)=0.
\]

## 3. Exact torsion subgroup

The discriminant of (1) is 80, so the reductions at 3 and 7 are good. Direct counting gives
\[
\#E(\mathbb F_3)=6,\qquad \#E(\mathbb F_7)=6.
\]
For clarity, in the model \(y^2=x^3+x^2-x\), the values of the right-hand side modulo 7 for \(x=0,1,2,3,4,5,6\) are
\[
0,1,3,5,6,5,1,
\]
which gives five affine points plus the point at infinity. Modulo 3 the values are \(0,1,1\), giving five affine points plus infinity.

Good-reduction injectivity on prime-to-p torsion, using both primes 3 and 7, shows that the full rational torsion order divides 6. The point
\[
Q=(-1,1)\in E(\mathbb Q)
\]
has order 6: the tangent slope at Q is zero, so \(2Q=(1,-1)\), and the line through \(Q\) and \(2Q\) has slope -1, giving \(3Q=(0,0)\), the nonzero point of order two. Consequently
\[
E(\mathbb Q)\cong\mathbb Z/6\mathbb Z.
\]
The six points are exactly
\[
O,\quad (0,0),\quad (1,1),\ (1,-1),\quad (-1,1),\ (-1,-1).
\tag{2}
\]

## 4. None of these points gives a nondegenerate order-four lift

Recall \(X=-2/x\), so finite nonzero rational \(x\) corresponds to finite nonzero \(X\).

- The point \(O\) would require \(X=\infty\), hence \(x=0\). But then \(v^2=x^2-4=-4\), impossible over \(\mathbb Q\).
- The point \((0,0)\) has \(X=0\), which is the boundary value \(x=\infty\), not a finite value arising from \(r\in\mathbb Q^\times\).
- The two points with \(X=-1\) give \(x=2\). The equation \(r+r^{-1}=2\) forces \(r=1\).
- The two points with \(X=1\) give \(x=-2\). The equation \(r+r^{-1}=-2\) forces \(r=-1\).

Thus the only rational values of \(r\) that can occur in the order-four square-lift condition are the degenerate boundary values \(r=\pm1\). These are excluded from the nondegenerate parameter range.

The second order-four branch is carried to the first by \(r\mapsto-r\), as recorded in M-206. It is therefore excluded by the same argument.

We conclude:

\[
\boxed{\text{For every }r\in\mathbb Q\setminus\{0,\pm1\},
\text{ neither order-four elliptic torsion point has a rational preimage on }D_r.}
\]

This is a uniform specialization theorem, not merely a function-field nonsquare observation.

## 5. Scope

Combining M-205 and M-207, all eight torsion points on the generic elliptic quotient have now been treated uniformly on every nondegenerate rational specialization:

- the identity has no rational preimage by M-205;
- the three nonzero 2-torsion points lift only to the degenerate points \(t=0,1,1/q\);
- the four order-four points have no rational preimage by this note and the symmetry \(r\mapsto-r\).

Consequently, if a nondegenerate rational point exists on a specialized genus-two quotient \(D_r\), its image on \(E_r\) must be a **non-torsion** rational point. This does not exclude such points on rank-jumping fibers. It also does not prove the universal E1 obstruction or solve the perfect-cuboid problem.
