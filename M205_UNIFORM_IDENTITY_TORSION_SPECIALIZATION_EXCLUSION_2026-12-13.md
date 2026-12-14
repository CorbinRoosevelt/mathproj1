# M-205 — uniform exclusion of the identity-torsion lift on the two-rotation quotient

**Date:** 2026-12-13

## Theorem

Let (r\in\mathbb Q\setminus\{0,\pm1\}), and put
[
q=\frac{4r^2}{(1+r^2)^2}.
]
Consider the degree-two quotient map from
[
D_r:\quad w^2=(1-y^2)(1-qy^2)\bigl(q+(1-2q)y^2\bigr)
]
to
[
E_r:\quad Y^2=X(X-1)(X-h^2),\qquad h=\frac{1+r^2}{1-r^2}.
]
The point at infinity (O\in E_r) has inverse-image (y)-coordinate satisfying
[
y^2=\frac{q}{2q-1}
=-\frac{4r^2}{r^4-6r^2+1}.
]
For every such rational (r), this quantity is **not** a rational square. Consequently, the identity point of (E_r) has no rational preimage on (D_r) for any nondegenerate rational specialization (r).

This strengthens the function-field observation in M-204: it is a uniform statement over all rational specializations, not merely a nonsquare statement in \(\mathbb Q(r)\).

## Proof

Since (4r^2) is a nonzero rational square, the displayed quantity is a square if and only if
[
W^2=-r^4+6r^2-1
\tag{1}
]
has a rational solution.

Assume (1). Define
[
z=r+r^{-1},\qquad v=r-r^{-1},\qquad y_0=W/r.
]
Then
[
z^2-v^2=4,\qquad y_0^2+z^2=8,
]
so
[
y_0^2+v^2=4.
\tag{2}
]
If (y_0=-2), then (2) gives (v=0), whence (r=r^{-1}) and (r=\pm1), contrary to the hypothesis. Thus the rational circle (2) has the standard parameter
[
y_0=\frac{2(1-t^2)}{1+t^2},\qquad
v=\frac{4t}{1+t^2}
]
for some (t\in\mathbb Q). From (z^2=4+v^2), it follows that
[
\left(\frac{z(1+t^2)}2\right)^2=t^4+6t^2+1.
\tag{3}
]

We now prove that (3) has no rational solution with (t\ne0).

For (t\ne0), write (S^2=t^4+6t^2+1) and set
[
x=\frac{2(S+1)}{t^2},\qquad
V=\frac{t(x^2-4)}2.
]
Using ((S-1)(S+1)=t^2(t^2+6)), direct simplification gives
[
V^2=(x+6)(x-2)(x+2).
\tag{4}
]
The curve (4) is isomorphic over \(\mathbb Q\), by (X=(x+6)/4) and (Y=V/8), to
[
E:\quad Y^2=X(X-1)(X-2).
\tag{5}
]

### Rank zero of (5)

Write (5) as (Y^2=X^3-3X^2+2X). Its 2-isogenous curve is
[
E':\quad Y^2=X^3+6X^2+X.
]
In the standard 2-isogeny descent, the images \(\alpha(E)\) and \(\alpha(E')\) are represented by squareclasses among the signed divisors of 2 and 1, respectively.

For (E), every real point has (X\ge0), since (X(X-1)(X-2)<0) for (X<0). Hence \(\alpha(E)\subseteq\{1,2\}\). Both classes occur (the identity gives 1 and ((0,0)) gives 2), so (|\alpha(E)|=2).

For (E'), \(\alpha(E')\subseteq\{1,-1\}\). Both occur: the identity gives 1, and ((-1,2)\in E'(\mathbb Q)) gives -1. Thus (|\alpha(E')|=2).

The 2-isogeny descent rank formula therefore yields
[
2^{\operatorname{rank}E(\mathbb Q)}
=\frac{|\alpha(E)|\,|\alpha(E')|}{4}=1,
]
so (E(\mathbb Q)) has rank zero.

To determine its rational points, good reduction and direct counts give
[
\#E(\mathbb F_5)=\#E(\mathbb F_7)=8.
]
Prime-to-5 and prime-to-7 torsion specialization together imply that the rational torsion order divides 8. The curve has exactly four rational points of order dividing 2. None of the three nonzero 2-torsion points is divisible by 2: for the roots (0,1,2), the standard halving criterion fails respectively because the required differences include (-1), (-1), and (2), none of which is a rational square. Thus there is no point of order 4, and the torsion subgroup is exactly
[
E(\mathbb Q)=E(\mathbb Q)_{\rm tors}\cong
(\mathbb Z/2\mathbb Z)^2.
]

The only affine rational points on (4) must therefore have (x\in\{-6,-2,2\}). But the identity
[
t^2(x^2-4)=4(x+6)
]
(from the same substitution) rules out (x=\pm2), and for (x=-6) it forces (t=0). This contradicts (t\ne0), proving that (3) has no nonzero rational (t).

Returning to (2), equation (3) therefore forces (t=0), hence (v=0), so (r=\pm1). This again contradicts the nondegenerate specialization hypothesis. Therefore (1) has no rational solution for (r\in\mathbb Q\setminus\{0,\pm1\}), and the identity point (O\) has no rational preimage on (D_r). \(\square\)

## Scope and significance

M-204 pulls back all eight function-field torsion points of the generic elliptic quotient. Its identity-point preimage is not a square in \(\mathbb Q(r)\), which alone does not rule out square values at individual rational parameters. M-205 closes precisely that specialization gap for the identity point.

It does **not** yet rule out rational preimages of the other torsion points on every specialization, nor does it control non-torsion points on rank-jumping fibers. Thus it is a genuine uniform specialization lemma, but not a proof that every specialized (D_r) or (C_r) has only degenerate rational points.

## Reproducibility

The proof is algebraic and uses a standard 2-isogeny descent on the fixed curve (5). The finite-field group orders are (8) at both 5 and 7; the proof above gives the full descent argument rather than relying on a computational rank label.
