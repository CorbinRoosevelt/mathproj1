# M-191 — Complete rational-point classification of the s=4 genus-five fibre

**Date:** 2026-12-13  
**Status:** proved. This is a single-fibre result; it does not settle other parameter values or the global perfect-cuboid problem.

## Theorem

Let
\[
c=\frac{161}{289},
\]
and let \(C\) be the smooth projective curve with function field
\[
\mathbb Q(h,\alpha,\beta),\qquad
\alpha^2=h^4+2ch^2+1,\quad
\beta^2=h^4-2ch^2+1.
\tag{1}
\]
Then \(C\) has genus five and exactly sixteen rational points. They are the four points above each of
\[
\boxed{h=0,\quad h=1,\quad h=-1,\quad h=\infty.}
\]
More explicitly:
- above \(h=0\): \(\alpha,\beta\in\{1,-1\}\);
- above \(h=1\) or \(h=-1\): \(\alpha\in\{30/17,-30/17\}\) and \(\beta\in\{16/17,-16/17\}\);
- above \(h=\infty\): the leading coefficients \(\alpha/h^2\) and \(\beta/h^2\) independently equal \(1\) or \(-1\).

Under
\[
q=\alpha+\beta,\qquad t=1/h,
\]
the affine model
\[
t^4q^2(q^2-4)-4(q^2-4c^2)=0
\tag{2}
\]
has exactly ten rational points:
\[
\boxed{
(q,t)=(\pm2c,0),\qquad
(q,t)=\left(\pm\frac{14}{17},\pm1\right),\qquad
(q,t)=\left(\pm\frac{46}{17},\pm1\right),
}
\tag{3}
\]
where the signs in each displayed pair are independent. In particular, there is no rational point on the non-degenerate locus \(t\ne0\), \(t^2\ne1\).

## 1. Genus and the two elliptic quotients

The two quartics
\[
F_+(h)=h^4+2ch^2+1,\qquad F_-(h)=h^4-2ch^2+1
\]
are squarefree and have no common root. The degree-four biquadratic cover \(C\to\mathbb P^1_h\) is branched at their eight distinct roots, each with inertia order two. Riemann--Hurwitz gives
\[
2g(C)-2=4(-2)+8\cdot2=8,
\]
so \(g(C)=5\).

The quotient of (1) by simultaneous sign change \((\alpha,\beta)\mapsto(-\alpha,-\beta)\) is
\[
D:\quad y^2=(h^4+2ch^2+1)(h^4-2ch^2+1)
=h^8+(2-4c^2)h^4+1,
\]
the genus-three Peschmann curve at \(s=4\). The two degree-two quotients are the genus-one curves \(Q_+:\alpha^2=F_+(h)\) and \(Q_-:\beta^2=F_-(h)\).

Every rational point of \(C\) maps to \(Q_-(\mathbb Q)\). We classify that set exactly.

## 2. Exact 2-isogeny descent on the minus quotient

The quartic-to-cubic transformation
\[
x_1=\frac{\beta+1}{h^2},\quad
y_1=h(x_1^2-1),\quad X=2x_1,\quad Y=2y_1,
\]
followed by
\[
x=\frac{289X+578}{4},\qquad y=\frac{4913Y}{8},
\]
identifies the smooth projective curve \(Q_-\) with
\[
E:\quad y^2=x(x-225)(x-289)
=x^3-514x^2+65025x.
\tag{4}
\]
The inverse formula away from the exceptional points is
\[
h=\frac{17y}{x(x-289)},\qquad
\beta=\frac{2x-289}{289}h^2-1.
\tag{5}
\]

For \(E:y^2=x^3+Ax^2+Bx\), here \(A=-514\), \(B=65025\), the 2-isogenous curve is
\[
E':\quad y^2=x^3-2Ax^2+(A^2-4B)x
=x(x+4)(x+1024).
\tag{6}
\]
The standard 2-isogeny Kummer maps have quartic coverings
\[
N^2=dU^4+AU^2V^2+(B/d)V^4
\tag{7}
\]
and the analogous expression for \(E'\). The rank formula is
\[
2^{r+2}=|\alpha_E(E(\mathbb Q))|\,|\alpha_{E'}(E'(\mathbb Q))|.
\tag{8}
\]

### E-side image

Since \(B=255^2\) and the real locus of (4) has \(x\ge0\), the only possible squareclasses are
\[
1,3,5,15,17,51,85,255.
\]
For primitive \((U,V)\), the quartic right sides for \(d=3,51\) have residue set \(\{3,11,12\}\pmod {16}\); for \(d=15,255\), the set is \(\{7,12,15\}\pmod {16}\). For \(d=5,85\), modulo 128 the residue set is
\[
\{5,13,21,29,37,45,53,61,69,77,80,85,93,101,109,117,125\}.
\]
None of these sets contains a square residue for its modulus, so all six nontrivial candidates other than 17 are excluded. Class 1 is represented by the identity; class 17 is represented by
\[
(425,3400)\in E(\mathbb Q),\qquad 425=17\cdot5^2.
\]
Thus \(|\alpha_E(E(\mathbb Q))|=2\).

### Dual-side image

For (6), the only possible signed squareclasses are \(1,-1,2,-2\). For either \(d=2\) or \(d=-2\), the quartic right side modulo 5 takes only the residues \(\{2,3\}\) on primitive pairs, neither of which is a square. Classes 1 and -1 are represented by \(O\) and \((-4,0)\), respectively. Hence \(|\alpha_{E'}(E'(\mathbb Q))|=2\).

Equation (8) now gives
\[
2^{r+2}=2\cdot2=4,
\qquad\boxed{r=0.}
\]
This is an unconditional descent calculation; it assumes neither BSD nor GRH. The rank formula and quartic-cover criterion are the standard 2-isogeny descent statements.

## 3. All rational points on the minus elliptic quotient

The discriminant of (4) is
\[
2^{16}3^45^417^4,
\]
so 7 and 11 are good primes. Direct finite-field counts give
\[
\#E(\mathbb F_7)=\#E(\mathbb F_{11})=8.
\]
Reduction at 7 bounds every prime-to-7 rational torsion subgroup by 8; reduction at 11 rules out 7-primary torsion. Since the rank is zero, \(E(\mathbb Q)\) is finite and its order divides 8.

The following eight points lie on (4):
\[
O,\ (0,0),\ (225,0),\ (289,0),\
(425,\pm3400),\ (153,\pm1224).
\]
Moreover
\[
2(425,3400)=(289,0),\qquad
(425,3400)+(225,0)=(153,1224).
\]
They form a subgroup of order eight. Therefore this is the complete group:
\[
E(\mathbb Q)\simeq\mathbb Z/2\mathbb Z\times\mathbb Z/4\mathbb Z.
\tag{9}
\]

Applying (5):
- \(O\) and \((225,0)\) give \((h,\beta)=(0,1),(0,-1)\);
- \((425,\pm3400)\) and \((153,\pm1224)\) give the four points with \(h=\pm1\), \(\beta=\pm16/17\);
- \((0,0)\) and \((289,0)\) are the two points at infinity of the quartic.

Thus
\[
Q_-(\mathbb Q)=
\{(0,\pm1),\ (\pm1,\pm16/17),\ \infty_+,\infty_-\},
\tag{10}
\]
with independent signs in the finite \(h=\pm1\) entries. In particular every finite rational \(h\)-coordinate is in \(\{0,1,-1\}\).

## 4. Lift to the genus-five fibre product

If \((h,\alpha,\beta)\in C(\mathbb Q)\), then \((h,\beta)\in Q_-(\mathbb Q)\). By (10), finite \(h\) is 0 or ±1; the remaining points lie above infinity.

At \(h=0\), both quartic right sides equal 1, giving four rational points. At \(h=\pm1\),
\[
F_+(\pm1)=2+2c=\frac{900}{289}=\left(\frac{30}{17}\right)^2,
\]
\[
F_-(\pm1)=2-2c=\frac{256}{289}=\left(\frac{16}{17}\right)^2,
\]
giving four points above each of the two values. At infinity, use \(s=1/h\), \(A_+=\alpha/h^2\), \(A_-=\beta/h^2\); the equations become
\[
A_+^2=1+2cs^2+s^4,\qquad A_-^2=1-2cs^2+s^4.
\]
At \(s=0\), each leading coefficient is independently ±1, giving four rational points. Hence there are exactly
\[
\boxed{4+4+4+4=16}
\]
rational points on the smooth projective genus-five curve.

## 5. Affine square-value model

The identities
\[
q=\alpha+\beta,\qquad t=1/h
\]
give the birational affine model (2). For finite nonzero \(t\), the classification forces \(h=\pm1\), hence \(t=\pm1\). The values of \(q\) are
\[
q=\pm\frac{30+16}{17}=\pm\frac{46}{17},
\qquad
q=\pm\frac{30-16}{17}=\pm\frac{14}{17}.
\]
At \(t=0\), the two affine points are \(q=\pm2c\). The other six rational points of the smooth projective completion are at the boundary of this affine chart. This proves (3) and excludes all non-degenerate rational points on this fixed \(s=4\) fibre.

## Reproducibility

The standard-library script
\[
\texttt{scripts/m191_s4_rank_zero_quartic_audit.py}
\]
checks every modular residue set, the finite-field point counts, the displayed rational points, and the group-law relations using exact integer/rational arithmetic.

## Scope and novelty boundary

This is a complete rational-point classification for one explicit s=4 genus-five fibre. It is stronger than a bounded search and does not depend on the genus-five Chabauty computation. It does **not** prove nonexistence on other s-fibres and does not settle the global perfect-cuboid problem. The underlying s=4 rank-zero descent and affine classification were present in an earlier unindexed research note; this M-191 record audits, consolidates, and extends that result by giving the complete sixteen-point projective classification and a reproducible exact-arithmetic audit.


The committed CI workflow `.github/workflows/m191-s4-audit.yml` ran this script successfully:
- [GitHub Actions run 49157927367](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49157927367)
- Commit: `9d0f098da9f4cc2372d11407b0e0a05a15047e8b`
- Job: `exact-audit`, conclusion `success`

The log prints the two excluded-class lists, the exact Kummer image sizes, both finite-field counts, the full torsion group, the allowed quartic h-coordinates, and the resulting counts 16 and 10.


## Independent second descent via the Peschmann \(E_A''\) factor (M-203)

There is a second degree-two quotient of this same genus-five curve, distinct from the minus-quartic quotient used above. The involution
\[
\iota(h,\alpha,\beta)=(-1/h,-\alpha/h^2,-\beta/h^2)
\]
has eight fixed points above \(h=\pm i\). Its quotient is
\[
D:\quad y^2=q^4-8q^2+16c^2,\qquad
q=(\alpha+\beta)/h,\quad y=2q(h-1/h).
\]
The Jacobian is \(E_D:y^2=x(x+1024)(x+3600)\), which is the 2-isogenous target of
\[
E_A'':y^2=x(x-49)(x-529)
\]
under the kernel \((0,0)\), followed by the scaling \(x\mapsto4x,\ y\mapsto8y\). Since \(E_A''\) has already been proved rank zero, so does \(E_D\).

The quartic \(D\) has eight explicit rational points:
\[
(q,y)=(\pm14/17,0),\quad(\pm46/17,0),\quad
(0,\pm4c),\quad\infty_+,\infty_-.
\]
The corresponding Weierstrass curve \(E_D\) has good-reduction counts 8 and 16 at 11 and 13, and the order-four point \((1920,176640)\) doubles to \((0,0)\). Thus \(E_D(\mathbb Q)\simeq\mathbb Z/2\times\mathbb Z/4\) and \(D(\mathbb Q)\) has exactly eight points. Each has two rational preimages on \(C\), yielding a second proof of \(\#C(\mathbb Q)=16\). Full details and exact audit are in [M-203](M203_S4_GENUS_FIVE_THREE_ELLIPTIC_QUOTIENTS_AND_SECOND_RANK_ZERO_DESCENT_2026-12-13.md). The exact-arithmetic workflow passed in [run 49183703427](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49183703427).

This is an independent descent route to the same classification; it is not a second set of rational points and does not extend the result to other \(s\)-fibres.
