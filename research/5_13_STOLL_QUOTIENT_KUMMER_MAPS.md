# Explicit Stoll quotient maps and Kummer images for the 5/13 curve

**Date:** 2026-12-17  
**Status:** the five projection maps and their Kummer functions are now explicit; the complete known sign-orbits have been evaluated exactly. This determines Stoll's known-point subgroup \(H_1\) in the ambient Kummer space. It does **not** compute the quotient Selmer upper bound \(H_0\), its local intersection \(H'_0\), or prove 5/13 impossible.

The reproducible standard-library audit is research/scripts/5_13_stoll_quotient_kummer.py.

## 1. The diagonal curve and its five projections

Work on
\[
C:\quad
H^2=a^2+b^2,\qquad
M^2=3721a^2+121b^2,\qquad
N^2=121a^2+3721b^2
\]
in \(\mathbb P^4_{(a:b:H:M:N)}\). For each coordinate \(u_j\), the projection forgetting \(u_j\) is the degree-two map \(C\to F_j\), where \(F_j\subset\mathbb P^3\) is the intersection of the two remaining independent diagonal quadrics.

The five quotient models are:

| Omitted coordinate | Coordinates retained | Equations of \(F_j\) |
|---|---|---|
| \(H\) | \(M,N,a,b\) | \(M^2=3721a^2+121b^2,\quad N^2=121a^2+3721b^2\) |
| \(M\) | \(H,N,a,b\) | \(H^2=a^2+b^2,\quad N^2=121a^2+3721b^2\) |
| \(N\) | \(H,M,a,b\) | \(H^2=a^2+b^2,\quad M^2=3721a^2+121b^2\) |
| \(a\) | \(H,M,N,b\) | \(M^2=3721H^2-3600b^2,\quad N^2=121H^2+3600b^2\) |
| \(b\) | \(H,M,N,a\) | \(M^2=121H^2+3600a^2,\quad N^2=3721H^2-3600a^2\) |

For an independent smoothness check, the determinant of the pencil of the two diagonal quadrics, with pencil parameters \(u,v\), is respectively
\[
\begin{array}{c|l}
H & uv(121u+3721v)(3721u+121v)\\
M & uv(u+121v)(u+3721v)\\
N & uv(u+121v)(u+3721v)\\
a & -3600uv(u-v)(3721u+121v)\\
b & 3600uv(u-v)(121u+3721v).
\end{array}
\]
Each has four distinct roots. Thus each \(F_j\) is a smooth genus-one curve. The explicit birational models below identify their Jacobians over \(\mathbb Q\), including the necessary twists and scalings.

## 2. Explicit maps to the three quotient elliptic curves

There are three Weierstrass models:
\[
E_0:\ y^2=x(x-435600)(x+13395600),
\]
\[
E_3:\ y^2=x(x+121)(x+3721),
\]
\[
E_2:\ y^2=x(x+3721^2)(x+121^2).
\]
The five maps \(C\to F_j\to E_j\) are as follows. All formulas are on dense affine charts; the inverse formulas below show birationality, and the maps extend to the smooth projective models.

### Omit \(b\): the \(E_0\) quotient

Put
\[
t_b=\frac aH,\qquad q_b=\frac{M-11H}{N-61H},\qquad
w_b=30t_b(1+q_b^2).
\]
Then
\[
w_b^2=q_b(11q_b+61)(61q_b-11).
\]
The Weierstrass coordinates are
\[
x=2415600q_b,\qquad y=144936000w_b,
\]
and satisfy the displayed equation for \(E_0\).

An inverse on the same open chart is
\[
\frac MH=\frac{11-122q_b-11q_b^2}{1+q_b^2},\quad
\frac NH=\frac{61q_b^2-22q_b-61}{1+q_b^2},\quad
\frac aH=\frac{w_b}{30(1+q_b^2)}.
\]
At \(P_0=(0:1:1:11:61)\), the tangent-limit value is \(q_b=-61/11\), so the raw image is the 2-torsion point \(x=-13395600\).

### Omit \(a\): the second \(E_0\) quotient

Put
\[
t_a=\frac bH,\qquad q_a=\frac{N-11H}{M-61H},\qquad
w_a=30t_a(1+q_a^2).
\]
Again
\[
w_a^2=q_a(11q_a+61)(61q_a-11),\qquad
x=2415600q_a,\quad y=144936000w_a.
\]
The inverse formulas are the preceding \(M/H,N/H,a/H\) formulas with \(M,N\) interchanged and \(a/H\) replaced by \(b/H\).

**Important basepoint distinction.** Here \(P_0\) does not map to 2-torsion. It maps to
\[
Q=\left(-2415600,\ 8696160000\right)\in E_0(\mathbb Q).
\]
Thus the Abel-Jacobi-normalized component is \(\pi_a(P)-Q\), not translation by a 2-torsion point. Omitting this translation gives the wrong Kummer map and the wrong \(H_1\).

### Omit \(M\): an \(E_3\) quotient

Put
\[
t_M=\frac ab,\qquad q_M=\frac{H-b}{N-61b},\qquad
w_M=\frac{121q_M^2-1}{2}\,t_M.
\]
Then
\[
w_M^2=-q_M(61q_M-1)(121q_M-61),
\]
and
\[
x=-7381q_M,\qquad y=7381w_M
\]
satisfy the \(E_3\) equation. An inverse is
\[
\frac Hb=-\frac{(q_M-1)(121q_M-1)}{121q_M^2-1},\quad
\frac Nb=\frac{3721q_M^2-242q_M+3721}{61(q_M^2-1)},\quad
\frac ab=\frac{2w_M}{121q_M^2-1}.
\]
At \(P_0\), the tangent limit is \(q_M=61/121\), giving the 2-torsion root \(x=-3721\).

### Omit \(N\): the other \(E_3\) quotient

Put
\[
t_N=\frac ab,\qquad q_N=\frac{61(H-b)}{M-11b},\qquad
w_N=\frac{61(q_N^2-1)}{2}\,t_N.
\]
Then
\[
w_N^2=-q_N(11q_N-61)(61q_N-11),
\]
and
\[
x=-671q_N,\qquad y=671w_N
\]
satisfy the same \(E_3\) equation. An inverse is
\[
\frac Hb=-\frac{61q_N^2-22q_N+61}{61(q_N^2-1)},\quad
\frac Mb=\frac{(q_N-11)(11q_N-1)}{q_N^2-1},\quad
\frac ab=\frac{2w_N}{61(q_N^2-1)}.
\]
At \(P_0\), the tangent limit is \(q_N=11/61\), giving the root \(x=-121\). The two \(E_3\) factors are the same Weierstrass curve, but their basepoint 2-torsion roots are interchanged. Keep this basis permutation explicit in any later assembly of \(H_0\).

### Omit \(H\): the \(E_2\) quotient

Put
\[
t_H=\frac ab,\qquad c=\frac{61}{11},\qquad
q_H=\frac{M-11b}{c(N-61b)},\qquad
w_H=\frac{671(q_H^2-1)}{2}\,t_H.
\]
Then
\[
w_H^2=-q_H(121q_H-3721)(3721q_H-121),
\]
and
\[
x=-450241q_H,\qquad y=450241w_H
\]
satisfy the \(E_2\) equation. An inverse is
\[
\frac Mb=-\frac{121q_H^2-7442q_H+121}{11(q_H^2-1)},\quad
\frac Nb=\frac{3721q_H^2-242q_H+3721}{61(q_H^2-1)},\quad
\frac ab=\frac{2w_H}{671(q_H^2-1)}.
\]
At \(P_0\), the tangent limit is \(q_H=3721/121\), giving the root \(x=-3721^2\).

The exact polynomial identities and Weierstrass scalings in all four cubic models are checked in the companion Python script.

## 3. Kummer functions after normalizing at \(P_0\)

For a monic full-2-torsion model
\[
E:\ y^2=(x-e_1)(x-e_2)(x-e_3),
\]
use the Kummer convention
\[
\delta(P)=([x(P)-e_1],[x(P)-e_2])
\in(\mathbb Q^\times/\mathbb Q^{\times2})^2.
\]
At \(O,T_1,T_2,T_3\), use the standard limiting definitions, not direct substitution into a vanishing factor.

For the omit-\(b\), omit-\(M\), omit-\(N\), and omit-\(H\) maps, the raw image of \(P_0\) is \(T_1=(e_1,0)\). Translation by \(T_1\) sends \(P_0\) to \(O\). For a generic raw point \((x,y)\), the translated point has
\[
X=e_1+\frac{(e_1-e_2)(e_1-e_3)}{x-e_1}.
\]
Consequently the three Kummer squareclass functions can be taken to be
\[
\boxed{\begin{aligned}
X-e_1&=\frac{(e_1-e_2)(e_1-e_3)}{x-e_1},\\
X-e_2&=\frac{(e_1-e_2)(x-e_3)}{x-e_1},\\
X-e_3&=\frac{(e_1-e_3)(x-e_2)}{x-e_1}.
\end{aligned}}
\]
Only the first two are independent; the product of all three is a square.

The ordered root triples \((e_1,e_2,e_3)\) used in the script are:
\[
\begin{array}{c|c}
\text{projection}&(e_1,e_2,e_3)\\ \hline
b&(-13395600,0,435600)\\
M&(-3721,0,-121)\\
N&(-121,0,-3721)\\
H&(-3721^2,0,-121^2).
\end{array}
\]

For the omit-\(a\) map, let \(R=(x,y)\) be its raw \(E_0\)-image and let \(Q=\pi_a(P_0)\) be the rational point above. The normalized point is \(R-Q\). With \(a_2=12960000\), its \(x\)-coordinate is
\[
X=\lambda^2-a_2-x-x_Q,\qquad
\lambda=\frac{y+y_Q}{x-x_Q},
\quad (x_Q,y_Q)=(-2415600,8696160000).
\]
The Kummer functions are \(X+13395600\) and \(X\), modulo rational squares. The tangent/vertical exceptional cases are handled by their exact limits in the script.

## 4. Complete sign-orbit evaluation and \(H_1\)

Represent the full sign-orbit of \(P_0\) by
\[
(a,b,H,M,N)=(0,1,h,11m,61n),\qquad h,m,n\in\{\pm1\}.
\]
Represent the full sign-orbit of \(P_1\) by
\[
(a,b,H,M,N)=(1,0,h,61m,11n),\qquad h,m,n\in\{\pm1\}.
\]
These are all eight points in each orbit: the zero coordinate gives the order-two stabilizer.

The script evaluates all five rational quotient maps on all sixteen points, applies the correct basepoint translation in each factor, and evaluates the two Kummer squareclasses. The only primes occurring in the resulting squareclasses are
\[
-1,\ 2,\ 11,\ 17,\ 61,\ 113.
\]
In the component order (omit \(b\), omit \(a\), omit \(M\), omit \(N\), omit \(H\)), two independent images from the \(P_0\)-orbit are:
\[
\begin{aligned}
(h,m,n)=(1,1,-1):\quad&
((3842,1),(3842,-1),(1,-1),(1,1),(3842,-1)),\\
(h,m,n)=(1,-1,1):\quad&
((3842,-1),(3842,1),(1,1),(-1,-1),(3842,-1)).
\end{aligned}
\]
Here each pair records the two Kummer squareclasses in that elliptic factor.

Exact \(\mathbb F_2\)-linear algebra on the ten squareclass coordinates gives
\[
\boxed{\dim_{\mathbb F_2} H_1=2.}
\]
The eight images of the \(P_1\)-orbit span a group of dimension \(3\), and the joint span of both known orbits also has dimension \(3\). Thus the \(P_1\)-orbit contributes exactly one new dimension modulo the subgroup generated by the \(P_0\)-orbit.

This is an exact calculation of the known-point image subgroup, not a computation of the full Selmer upper bound. In particular, it does not establish that \(H'_0/H_1\) is trivial. The three quotient 2-Selmer groups, the isogeny-compatible \(H_0\), and the local intersection \(H'_0\) remain to be computed.

## 5. Audit boundary and next task

**Proved in this note:** all five projection maps are explicit; their three quotient elliptic models and all scalings are checked; the correct basepoint normalization is included (especially the non-2-torsion basepoint \(Q\) for the omit-\(a\) factor); all sixteen known sign-orbit images are evaluated; the Stoll subgroup \(H_1\) has dimension \(2\).

**Not proved:** the three exact 2-Selmer groups; the compatible global \(H_0\); any local image intersection \(H'_0\); any Prym rank bound or Chabauty conclusion; rational-point completeness on \(C\); or 5/13 impossibility.

**Next concrete task:** compute independently certified 2-Selmer groups (or equally strong Mordell-Weil-mod-2 data) for \(E_0,E_2,E_3\), then assemble the five-factor isogeny-compatible \(H_0\), explicitly transporting the different root orderings and the omit-\(a\) basepoint normalization. Do not rank Prym curves until \(H'_0/H_1\) is known.
