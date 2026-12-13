# Complete s=4 descent on the minus elliptic factor; rational points on the genus-five cover

**Date:** 2026-12-12  
**Status:** exact 2-isogeny descent proves rank zero for one elliptic factor, classifies its rational points, and thereby classifies the rational points on the non-degenerate locus of the specialized genus-five cover.

## 1. The elliptic factor to descend

From the hyperelliptic/Prym decomposition, the minus factor is
\[
\beta^2=h^4-2ch^2+1,\qquad c=\frac{161}{289}.
\]
The standard quartic-to-cubic transformation, followed by rational scalings and a translation, gives
\[
E:\quad y^2=x(x-225)(x-289)
=x^3-514x^2+65025x.
\tag{1}
\]
For completeness, from the quartic use
\[
x_1=\frac{\beta+1}{h^2},\quad y_1=h(x_1^2-1),\quad
X=2x_1,\quad Y=2y_1,
\]
then \(U=289X,\ V=4913Y,\ x=(U+578)/4,\ y=V/8\). These transformations identify the smooth projective curves.

The curve (1) has full rational 2-torsion, at \(x=0,225,289\).

## 2. Its 2-isogenous curve

For \(y^2=x^3+Ax^2+Bx\), with \(A=-514\), \(B=65025\), the 2-isogenous curve is
\[
E':\quad y^2=x^3-2Ax^2+(A^2-4B)x
=x(x+4)(x+1024).
\tag{2}
\]
The dual isogeny kernel is \((0,0)\in E'(\mathbb Q)\). It lies in the image of \(E(\mathbb Q)\): the point \(T=(225,0)\in E(\mathbb Q)\) maps to \((0,0)\), since the isogeny has
\[
x'=x-514+\frac{65025}{x},
\]
and \(x'(T)=225-514+289=0\).

## 3. The two Kummer images

For the standard 2-isogeny Kummer maps, the images are represented by squareclasses \(d\) for which the corresponding homogeneous quartic has a rational solution:
\[
N^2=dU^4+A U^2V^2+\frac Bd V^4.
\tag{3}
\]
For \(E'\), use the same formula with \(A'=1028\), \(B'=4096\).

### Image for \(E\)

Since
\[
B=65025=(3\cdot5\cdot17)^2
\]
and every real point of \(E\) has \(x\ge0\), the only possible squarefree representatives are
\[
d\in\{1,3,5,15,17,51,85,255\}.
\]
For primitive \(U,V\), the right side of (3) has the following residue sets:
- for \(d=3,51\), modulo 16 the set is \(\{3,11,12\}\);
- for \(d=15,255\), modulo 16 the set is \(\{7,12,15\}\);
- for \(d=5,85\), modulo 128 the set is
\[
\{5,13,21,29,37,45,53,61,69,77,80,85,93,101,109,117,125\}.
\]
None of these sets contains a square residue modulo the indicated modulus. These six classes are therefore impossible.

The remaining classes occur: \(d=1\) is represented by the identity, and \(d=17\) is represented by
\[
(425,3400)\in E(\mathbb Q),
\qquad 425=17\cdot5^2.
\]
Thus
\[
\boxed{|\alpha_E(E(\mathbb Q))|=2,\quad
\alpha_E(E(\mathbb Q))=\{1,17\}.}
\]

### Image for \(E'\)

Here \(B'=4096=2^{12}\), so the only possible squarefree classes are \(d\in\{\pm1,\pm2\}\). For \(d=2\) or \(d=-2\), the right side of the corresponding quartic (3), modulo 5 and for primitive \(U,V\), takes only the values \(\{2,3\}\), neither of which is a square modulo 5.

The classes \(1\) and \(-1\) occur: the identity represents 1, and \((-4,0)\in E'(\mathbb Q)\) represents \(-4\equiv-1\). Hence
\[
\boxed{|\alpha_{E'}(E'(\mathbb Q))|=2,\quad
\alpha_{E'}(E'(\mathbb Q))=\{1,-1\}.}
\]

## 4. Rank zero

Because \(E\) has four rational 2-torsion points and the kernel of the dual isogeny lies in the image of the forward isogeny, the standard 2-isogeny index formula gives
\[
2^{\operatorname{rank}E(\mathbb Q)}
=\frac{|\alpha_E(E(\mathbb Q))|\,
|\alpha_{E'}(E'(\mathbb Q))|}{4}
=\frac{2\cdot2}{4}=1.
\]
Therefore
\[
\boxed{\operatorname{rank}E(\mathbb Q)=0.}
\]

This is an unconditional descent calculation; it does not rely on a bounded point search.

## 5. All rational points on \(E\)

The discriminant has prime support contained in \(\{2,3,5,17\}\), so 7 and 11 are primes of good reduction. Direct counts give
\[
\#E(\mathbb F_7)=8,\qquad \#E(\mathbb F_{11})=8.
\]
Reduction at 7 bounds all prime-to-7 rational torsion by 8; reduction at 11 shows there is no 7-primary torsion. Thus the rational torsion order divides 8.

The following eight points are present:
\[
O,\ (0,0),\ (225,0),\ (289,0),\
(425,\pm3400),\ (153,\pm1224).
\]
They satisfy (1); for example,
\[
425(425-225)(425-289)=3400^2,
\]
\[
153(153-225)(153-289)=1224^2.
\]
The point \((425,3400)\) has double \((289,0)\), and together with the full 2-torsion these points give a subgroup of order 8. Consequently this is the complete list:
\[
\boxed{E(\mathbb Q)=
\{O,(0,0),(225,0),(289,0),(425,\pm3400),(153,\pm1224)\}.}
\]

## 6. The minus quartic has only \(h=0,\pm1,\infty\)

The inverse of the quartic-to-cubic map, away from the exceptional points, is
\[
h=\frac{17y}{x(x-289)},\qquad
x_1=\frac{2x-289}{289},\qquad
\beta=x_1h^2-1.
\]
Applying this to the eight points above gives:
- \(O\) and \((225,0)\) correspond to \(h=0\), with \(\beta=1\) and \(\beta=-1\);
- \((425,\pm3400)\) and \((153,\pm1224)\) correspond to \(h=\pm1\), with \(\beta=\pm16/17\);
- \((0,0)\) and \((289,0)\) are the two points at \(h=\infty\).

Therefore the complete set of finite \(h\)-coordinates on
\[
\beta^2=h^4-2ch^2+1
\]
is
\[
\boxed{h\in\{0,1,-1\}.}
\]

## 7. Consequence for the genus-five cover

A rational point on the genus-five cover gives rational \(\alpha,\beta,h\) with
\[
\alpha^2=h^4+2ch^2+1,\qquad
\beta^2=h^4-2ch^2+1.
\]
For an affine point with finite nonzero \(t\), \(h=1/t\) is finite and nonzero. The classification above forces \(h=\pm1\), hence \(t=\pm1\).

At \(h=\pm1\),
\[
\alpha^2=2+2c=\frac{900}{289}
=\left(\frac{30}{17}\right)^2,\qquad
\beta^2=2-2c=\frac{256}{289}
=\left(\frac{16}{17}\right)^2.
\]
Thus
\[
q=\alpha+\beta\in
\left\{\pm\frac{14}{17},\ \pm\frac{46}{17}\right\}.
\]
These give exactly the eight affine rational points with \(t\ne0\):
\[
\boxed{
(q,t)=
\left(\pm\frac{14}{17},\pm1\right),\qquad
\left(\pm\frac{46}{17},\pm1\right),
}
\]
with independent signs. The two points at \(h=\infty\) are the affine points \((q,t)=(\pm2c,0)\). Thus the cleared affine model has ten rational points in total: two points with \(t=0\), corresponding to 2-torsion, and eight points with \(t^2=1\), corresponding to the degenerate square value. In particular, there is **no non-degenerate rational point with \(t^2\ne1\)** on the \(s=4\) genus-five cover.

This settles the \(s=4\) specialization of the \(\delta_3=1\) square-value cover: its rational points are all degenerate (the two 2-torsion points with \(f(P)=0\), and the eight torsion points with \(f(P)=1\)). It does not settle other values of the Euclid parameter \(s\), nor the full perfect-cuboid problem.


## 8. M-191 consolidation and projective completion (2026-12-13)

The descent and affine classification above have been audited and consolidated as [M-191](M191_S4_RANK_ZERO_QUARTIC_QUOTIENT_COMPLETE_RATIONAL_POINT_CLASSIFICATION_2026-12-13.md). The projective fibre product has exactly sixteen rational points: four above each of h=0, h=1, h=-1, and h=infinity. The affine (q,t)-chart has the ten points already listed in Section 7. The exact arithmetic checks are in scripts/m191_s4_rank_zero_quartic_audit.py.

M-191 is explicitly a single s=4 fibre result; it does not imply nonexistence on other parameter fibres or solve the global perfect-cuboid problem.
