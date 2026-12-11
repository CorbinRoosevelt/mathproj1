# The fifth elliptic factor has an explicit doubled point and half

**Date:** 2026-12-10  
**Claim:** M-90  
**Status:** exact construction on the complementary elliptic quotient of the triple-product genus-two curve. It extends the four explicit elliptic halves in Cipollini's presentation, but does not identify the paper's undefined full-five descent.

## 1. The genus-two product quotient and its second elliptic quotient

Start with the genus-five curve
\[
C:\quad y_U^2=\tau^2+U^2,\quad
y_V^2=\tau^2+V^2,\quad
y_W^2=\tau^2+W^2.
\]
Its triple-product character quotient is the genus-two curve
\[
D:\quad z^2=(\tau^2+U^2)(\tau^2+V^2)(\tau^2+W^2),
\qquad z=y_Uy_Vy_W.
\]
The involution \((\tau,z)\mapsto(-\tau,-z)\) has elliptic quotient
\[
\mathcal E_B:\quad
Y^2=(1+U^2X)(1+V^2X)(1+W^2X),
\]
via
\[
X=\tau^{-2},\qquad Y=z/\tau^3.
\]
This is the second elliptic factor of \(\operatorname{Jac}(D)\), complementary to
\[
\mathcal E_\Sigma:\quad Y^2=(X+U^2)(X+V^2)(X+W^2).
\]
The latter is Cipollini's fourth simple elliptic quotient. The former is the fifth elliptic factor in the five-factor Jacobian decomposition.

The genus-five point induces
\[
P_B=\left(\tau^{-2},\frac{y_Uy_Vy_W}{\tau^3}\right)\in\mathcal E_B(\mathbb Q).
\]
Its three split-cubic Kummer factors are
\[
1+U^2X=\frac{y_U^2}{\tau^2},\quad
1+V^2X=\frac{y_V^2}{\tau^2},\quad
1+W^2X=\frac{y_W^2}{\tau^2}.
\]
They are all rational squares. Hence \(P_B\) has trivial 2-Kummer image.

## 2. An explicit half-point formula

Use the monic model
\[
\widetilde{\mathcal E}_B:\quad
\eta^2=(X+U^{-2})(X+V^{-2})(X+W^{-2}),
\qquad Y=UVW\,\eta.
\]
The point \(P_B\) becomes
\[
\widetilde P_B=
\left(\tau^{-2},\frac{y_Uy_Vy_W}{UVW\,\tau^3}\right).
\]
Set
\[
r_U=\frac{y_U}{U\tau},\qquad
r_V=\frac{y_V}{V\tau},\qquad
r_W=\frac{y_W}{W\tau}.
\]
Then
\[
r_U^2=\tau^{-2}+U^{-2},\quad
r_V^2=\tau^{-2}+V^{-2},\quad
r_W^2=\tau^{-2}+W^{-2},
\]
and \(r_Ur_Vr_W\) is the y-coordinate of \(\widetilde P_B\).

For a split cubic
\[
E:\quad y^2=(x-e_1)(x-e_2)(x-e_3),
\]
if \(P=(x_0,y_0)\) and \(r_i^2=x_0-e_i\), \(r_1r_2r_3=y_0\), the tangent formula gives
\[
Q=\left(
x_0+r_1r_2+r_1r_3+r_2r_3,\,
(r_1+r_2)(r_1+r_3)(r_2+r_3)
\right),
\qquad 2Q=P.
\]
Indeed, the tangent slope at Q is \(r_1+r_2+r_3\); substitution into the duplication formula gives \(x(2Q)=x_0\) and \(y(2Q)=r_1r_2r_3\).

Applying this identity gives the explicit fifth half
\[
\boxed{
Q_B=\left(
\tau^{-2}+r_Ur_V+r_Ur_W+r_Vr_W,\,
(r_U+r_V)(r_U+r_W)(r_V+r_W)
\right)
}
\]
on \(\widetilde{\mathcal E}_B\), with \(2Q_B=\widetilde P_B\). On the original model \(\mathcal E_B\), multiply the y-coordinate by \(UVW\).

Thus a point on the genus-five curve induces five rational elliptic points with explicit halves:
\[
Q_{UV},\quad Q_{UW},\quad Q_{VW},\quad Q_\Sigma,\quad Q_B.
\]
The first four are the halves recorded in Cipollini's construction; the fifth is obtained from the complementary elliptic quotient of the genus-two product curve.

## 3. The fifth half has the same pairwise-product Kummer matrix

The roots of \(\widetilde{\mathcal E}_B\) are \(-U^{-2},-V^{-2},-W^{-2}\). At \(Q_B\),
\[
\begin{aligned}
X(Q_B)+U^{-2}&=(r_U+r_V)(r_U+r_W),\\
X(Q_B)+V^{-2}&=(r_U+r_V)(r_V+r_W),\\
X(Q_B)+W^{-2}&=(r_U+r_W)(r_V+r_W).
\end{aligned}
\]
Therefore
\[
\boxed{
\delta(Q_B)=
\big(
[(r_U+r_V)(r_U+r_W)],\
[(r_U+r_V)(r_V+r_W)],\
[(r_U+r_W)(r_V+r_W)]
\big).
}
\]
In the output order (xy,xz,yz), this is the same \(3\times3\) pairwise-product matrix
\[
H_K=
\begin{pmatrix}
1&1&0\\1&0&1\\0&1&1
\end{pmatrix}
\]
that appears in the other elliptic halves. The O2 torsion-orientation matrix is a row permutation of this Kummer matrix.

The input triple is new:
\[
r_U+r_V,\qquad r_U+r_W,\qquad r_V+r_W.
\]
In physical coordinates,
\[
r_U=\frac{E}{UB},\qquad
r_V=\frac{G}{VB},\qquad
r_W=\frac{D}{WB},
\]
so the new Kummer factors are built from the weighted sums
\[
VE+UG,\qquad WE+UD,\qquad WG+VD.
\]
These are not the six unweighted sums \(B+E,B+G,B+D,E+G,E+D,G+D\) from M-27/M-29. They form an additional, weighted three-factor Kummer layer.

For comparison, the fourth simple quotient has
\[
\delta(Q_\Sigma)=
\big(
[(y_U+y_V)(y_U+y_W)],\
[(y_U+y_V)(y_V+y_W)],\
[(y_U+y_W)(y_V+y_W)]
\big).
\]
Thus the two elliptic factors of the genus-two quotient carry correlated pairwise-product Kummer images, with input triples \((y_U+y_V,y_U+y_W,y_V+y_W)\) and \((r_U+r_V,r_U+r_W,r_V+r_W)\).

## 4. The weighted-sum difference identities

Put
\[
K_{UV}=VE+UG,\quad K_{UW}=WE+UD,\quad K_{VW}=WG+VD,
\]
and define the corresponding difference forms by changing the middle plus signs to minus signs. Using
\[
C/A=V/U,\quad W^2=U^2+V^2,\quad
E^2=A^2+B^2,\quad G^2=B^2+C^2,\quad D^2=B^2+F^2,
\]
one obtains the exact identities
\[
\boxed{
\begin{aligned}
(VE+UG)(VE-UG)&=(V^2-U^2)B^2,\\
(WE+UD)(WE-UD)&=V^2B^2,\\
(WG+VD)(WG-VD)&=U^2B^2.
\end{aligned}
}
\]
The last two products are squares. The first is the exceptional pair and is controlled by \(V^2-U^2=(V-U)(V+U)\). This mirrors the one-exception pattern in the six unweighted sum/difference identities of M-28, but now the exceptional pair is the pair of legs \(U,V\) of the second Euclid triangle.

The three weighted Kummer inputs can also be written
\[
r_U+r_V=\frac{VE+UG}{UVB},\quad
r_U+r_W=\frac{WE+UD}{UWB},\quad
r_V+r_W=\frac{WG+VD}{VWB}.
\]
Consequently the three Kummer coordinates of \(Q_B\), modulo squares, are
\[
\left[
\frac{K_{UV}K_{UW}}{VW}
\right],\quad
\left[
\frac{K_{UV}K_{VW}}{UW}
\right],\quad
\left[
\frac{K_{UW}K_{VW}}{UV}
\right].
\]
This is the exact bridge from the fifth elliptic factor to the Euclid-leg arithmetic. It is a new local-data channel, not yet a new restriction.

## 5. What this adds to the five-factor geometry

The five elliptic factors now all have a distinguished rational point that is explicitly twice a rational point:
- three pair-character factors \(E_{UV},E_{UW},E_{VW}\);
- the first elliptic quotient \(E_\Sigma\) of the triple-product genus-two quotient;
- the complementary elliptic quotient \(E_B\), with the half \(Q_B\) above.

This is stronger than merely knowing the Jacobian is isogenous to five elliptic curves: it gives a correlated five-point/five-half package induced by one genus-five rational point. The fifth half contributes three weighted-sum Kummer factors not present in the four-quotient \(9\times6\) or \(12\times6\) matrices.

It may be useful in reconstructing the common descent used in the 968-fiber proof, but it is **not** that descent. A product of five elliptic Kummer maps does not automatically equal the Jacobian's full 2-Selmer map: the isogeny kernel, 2-primary gluing, and local conditions must be included. The source's phrase full-five remains undefined until its companion package supplies those data.

## 6. Prior-art and scope boundary

- The genus-two quotient, its two elliptic quotients, and the five-factor Jacobian isogeny are already reconstructed in the 968-fiber branch's docs/61.
- Cipollini explicitly gives halves on the three pairwise elliptic quotients and on \(\mathcal E_\Sigma\).
- The fifth point \(P_B\), its trivial Kummer image, and the explicit half \(Q_B\) are derived here from the complementary quotient and the standard split-cubic duplication formula.
- No claim is made that this is the intended meaning of full-five, or that it proves the 968-fiber theorem independently.
- No global cuboid obstruction follows; the point is induced by an already hypothetical genus-five rational point.

## 7. Crosslinks and next target

- GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md — physical point on the genus-five curve (M-26).
- GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md — first three explicit halves and six-sum K4 (M-27).
- GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md — fourth explicit half (M-29).
- GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md — character-table and triple quotient (M-89).
- GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md — physical B-star interpretation (M-88).
- 968-fibers-(Cipollini)/docs/61_common_full_five_descent_global_gate.md — full-five audit gate.

Next target: derive the fifth half's weighted-sum valuation vector from M-23–M-25 and compare it with the six unweighted sum-edge vector of M-28. If the three weighted sums are controlled by the same B-star atom support, build the combined Kummer observation matrix and test whether it kills the common all-six twist without using any unproved global assumption.


## 8. Prime-splitting restriction on the exceptional weighted-sum factor

For every odd prime \(p\), the first difference identity gives
\[
v_p(K_{UV})+v_p(K_{UV}^-)
\equiv v_p(V^2-U^2)\pmod2,
\qquad K_{UV}^-=VE-UG.
\]
The two other weighted sum/difference pairs have equal valuation parity because their products are squares. Thus the only possible odd parity discrepancy in the fifth-half input triple is carried by \(V^2-U^2\).

If \(p\mid V^2-U^2\), then \(p\nmid UV\), since \(\gcd(U,V)=1\). Modulo \(p\), \(V^2\equiv U^2\), and the Euclid identity \(W^2=U^2+V^2\) gives
\[
W^2\equiv 2U^2\pmod p.
\]
Hence \(2\) is a quadratic residue modulo \(p\), so
\[
\boxed{p\equiv 1\text{ or }7\pmod8.}
\]
The two residue classes separate the quadratic fields:
- \(p\equiv1\pmod8\): \(p\) splits in both \(\mathbb Q(i)\) and \(\mathbb Q(\sqrt2)\);
- \(p\equiv7\pmod8\): \(p\) splits in \(\mathbb Q(\sqrt2)\) but is inert in \(\mathbb Q(i)\).

This gives a precise boundary for coupling the exceptional fifth-half parity to the six-Gaussian split-prime generator: only the \(1\bmod8\) part is in its split-Gaussian domain. The \(7\bmod8\) part is a genuine inert-Gaussian channel and cannot be assigned a \(\pi/\bar\pi\) orientation bit. No claim is made that such a prime divides \(N\), or that it is globally realized by a cuboid. The statement is only about primes dividing the exceptional parameter \(V^2-U^2\).


## 9. Crosslinks to the local-prime and Gaussian layers

- M-28's six unweighted sum/difference identities provide the comparison channel; the new weighted triple has two square-product pairs and the exceptional \(V^2-U^2\) pair.
- M-85/M-86 locate the exact Euclid factors \(m_i,n_i,m_i\pm n_i\) on the three matching triangles. The new exceptional factor \(V^2-U^2=(V-U)(V+U)\) is a different parameter layer and must not be conflated with those half-angle factors.
- The six-Gaussian generator and M-87 torsion-orientation note apply only to split primes in \(\mathbb Q(i)\). The \(7\bmod8\) part of the exceptional channel is inert in \(\mathbb Q(i)\), so it requires a separate local treatment.
- M-89's Hadamard table isolates the triple-character genus-two quotient from the six weight-one/weight-two Kummer sums; M-90 supplies the missing complementary elliptic half and its weighted Kummer input.

- FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md — exact affine dependence of the fifth-factor Kummer vector on the other four (M-91).


## M-111 crosslink: orientation-sensitive inert-prime parity

The exceptional weighted pair (K_{UV}^{\pm}=VE\pm UG) has exact inert-prime parity
[
\sum_{p\equiv7\ (8)}(v_p(K_{UV}^+)+v_p(K_{UV}^-))\equiv1_{\{C>A\}}\pmod2.
]
This follows because (U=A/u) is odd, (V=C/u) is even, (V^2-U^2\equiv7\pmod8), and each odd prime divisor of a primitive Pythagorean leg-square difference is (1) or (7\pmod8). The other two weighted sum/difference products are squares. Full proof and audit: `EXCEPTIONAL_WEIGHTED_SUM_INERT_PRIME_CONSTRAINT_2026-12-10.md`.
