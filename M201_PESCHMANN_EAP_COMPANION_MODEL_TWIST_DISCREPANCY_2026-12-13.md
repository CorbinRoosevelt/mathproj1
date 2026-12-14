# M-201 — a twist mismatch in the companion Weierstrass model for Peschmann's \(E_A'\)

**Date:** 2026-12-13  
**Status:** exact birational calculation, exact \(c_6\)-twist comparison, and PARI/GP rank certificates. Here (s) denotes the reciprocal representative (s'=b/ain(0,1)) used in the companion scan. This identifies a model mismatch at one specialization; it is not a claim that Peschmann's main nonexistence theorem is false.

## Finding

Peschmann's Paper 1 defines the quotient
\[
E_A':\quad u^2=\eta^4-4\eta^2+(A+2).
\]
At \(s=1/4\), \(c=161/289\), \(A=2-4c^2\), and
\[
A+2=\frac{230400}{83521}.
\]
The actual Jacobian of this quartic is
\[
F_1:\quad y^2=x\left(x+\frac{196}{289}\right)
                 \left(x+\frac{2116}{289}\right).
\tag{1}
\]
It has exact Mordell–Weil rank one, with PARI returning the rank-one point
\[
P=(-4,1920/289).
\]

However, the companion script paper1/pari_check_rank0.gp uses, at the same reciprocal parameter \(s=1/4\), the Weierstrass model
\[
F_{\rm code}:\quad y^2=x^3+\frac{289}{240}x^2-x-\frac{289}{240}.
\tag{2}
\]
The two curves have the same \(j\)-invariant, but they are **not \(\mathbb Q\)-isomorphic**: the code model is the quadratic twist by squareclass \(-15\) of the actual quotient Jacobian (1).

The PARI outputs are:
\[
\begin{aligned}
\operatorname{ellrank}(F_1)&=[1,1,0,[[-4,1920/289]]],\\
\operatorname{ellrank}(F_{\rm code})&=[0,0,0,[]].
\end{aligned}
\]
Thus the rank-zero result for the companion-code model does not certify rank zero for the quartic quotient. At this specialization the actual quotient has rank exactly one.

## 1. Deriving the quotient Jacobian directly

Write \(C=A+2=230400/83521\). Starting from
\[
u^2=\eta^4-4\eta^2+C,
\]
put
\[
z=u+\eta^2,\qquad x=2z-4,\qquad y=2\eta x.
\]
Then
\[
z^2-C=(2z-4)\eta^2
\]
and hence
\[
y^2=x\bigl((x+4)^2-4C\bigr).
\]
Since \(2\sqrt C=960/289\),
\[
(x+4)^2-4C
=\left(x+\frac{196}{289}\right)
 \left(x+\frac{2116}{289}\right).
\]
This gives (1) by a birational transformation over \(\mathbb Q\).

This model also agrees independently with the Weierstrass-root description in Peschmann's own §6.4: the quotient has roots \(0,-(\alpha-\beta)^2,-(\alpha+\beta)^2\), where
\[
\alpha=\frac{2(s^2-1)}{1+s^2},\qquad
\beta=\frac{4s}{1+s^2}.
\]
At \(s=1/4\), these are \(0,-2116/289,-196/289\), exactly the roots of (1). Thus the birational model above matches the paper's own stated quotient model, not just a convenient curve with the same \(j\).

The point \(P=(-4,1920/289)\) lies on (1), since
\[
(-4)\left(-4+\frac{196}{289}\right)
\left(-4+\frac{2116}{289}\right)
=\left(\frac{1920}{289}\right)^2.
\]
PARI's exact descent bounds are \([1,1]\), so this is a rank-one curve, not merely a curve with an unverified candidate point.

## 2. The code model is a different quadratic twist

The code model (2) has
\[
c_6(F_{\rm code})=\frac{125680031}{216000}.
\]
For the actual quotient Jacobian (1),
\[
c_6(F_1)=-\frac{1781264384}{83521}.
\]
Their ratio is
\[
\frac{c_6(F_{\rm code})}{c_6(F_1)}
=-\frac{24137569}{884736000}
=-\frac{17^6}{2^{18}3^3 5^3}.
\]
Modulo rational squares, this is \(-15\). Since the common \(j\)-invariant is neither \(0\) nor \(1728\), the two curves are quadratic twists by \(-15\), and cannot be \(\mathbb Q\)-isomorphic.

The companion code's chosen 2-isogenous target is likewise a \(-15\)-twist of the actual target. Its rank is also zero, whereas the actual target has rank one:
\[
F_2:\quad y^2=x^3-\frac{3448}{289}x^2
                    +\frac{4477456}{83521}x,
\]
\[
\operatorname{ellrank}(F_2)=[1,1,0,[[4,2704/289]]],
\]
while the companion-code target has output \([0,0,0,[]]\).

## 3. The mismatch is systematic in the parameter

This is not an accidental factor at \(s=1/4\). Put
\[
V=\frac{8s(1-s^2)}{(1+s^2)^2}.
\]
The actual quotient Jacobian obtained above, for general rational \(s\), is
\[
F_{\rm actual}(s):\quad y^2=x^3+8x^2+(16-4V^2)x.
\]
The companion script uses
\[
F_{\rm code}(s):\quad y^2=x^3+\frac2Vx^2-x-\frac2V.
\]
A direct invariant calculation gives
\[
j(F_{\rm actual})=j(F_{\rm code})
=\frac{64(3V^2+4)^3}{V^2(V^2-4)^2},
\]
[
c_6(F_{\rm actual})=1024(4-9V^2),qquad
c_6(F_{\rm code})=128(9V^2-4)/V^3,
]
and hence
\[
\frac{c_6(F_{\rm code})}{c_6(F_{\rm actual})}
=-\frac{1}{8V^3}.
\]
Modulo rational squares,
\[
-\frac{1}{8V^3}\sim -2V
\sim -s(1-s^2).
\]
Therefore the companion model is the quadratic twist by
\[
d(s)=-s(1-s^2)
\]
of the actual quotient Jacobian. For every rational \(s\) in the scan range \(0<s<1\), \(d(s)<0\), so this is a nontrivial twist. The same twist relation carries to the corresponding 2-isogenous targets. For rational \(0<s<1\), the displayed \(j\)-invariant is neither \(0\) nor \(1728\): \(j=0\) is impossible for real \(V\), while \(j=1728\) would force \(V=2/3\) and hence
\[
s^4+12s^3+2s^2-12s+1=0,
\]
which has no rational root (the only possible rational roots are \(\pm1\), neither of which is a root). Thus the \(c_6\)-ratio determines the quadratic-twist class throughout the rational scan range.

The full audit of all 119 coprime pairs \(1\le a<b\le19\) confirms the discrepancy quantitatively:
\[
\#\{\text{actual quotient rank }0\}=0,\quad
\#\{\text{actual quotient rank }>0\}=119,
\]
\[
\#\{\text{code-model rank }0\}=54,\quad
\#\{\text{code rank }0\text{ but actual rank }>0\}=54.
\]
All actual ranks were determined exactly by PARI's lower/upper bounds. See M-202 for the universal non-torsion section proving generic rank at least one.

The single specialization \(s=1/4\) already shows the practical consequence: the actual quotient has rank one, while the companion model has rank zero. The first three full-scan attempts (runs 49181687102, 49182232276, and 49182477762) emitted PARI parser/type diagnostics and are discarded. The fourth version uses 119 explicit top-level exact calls, captures stderr, and passes CI. Its completed log (run 49182956598) gives 119 actual quotient ranks certified positive, 0 rank-zero, 0 uncertain; the companion-code model has 54 rank-zero cases, and all 54 are mismatches with positive actual quotient rank. The detailed theorem and generic section are recorded in M-202.

## 4. What this does and does not invalidate

The rank of an elliptic curve is not invariant under quadratic twisting. Therefore, unless the code intended to scan the \(-15\)-twist rather than the quartic quotient, the companion script's rank-zero result at \(s=1/4\) does not support a rank-zero claim for the quotient \(E_A'\) defined in the paper.

The discrepancy is isolated to the \(E_A'\) model. The same companion script's \(E_A\) model \(y^2=x^3+A x^2-4x-4A\) agrees with the paper's quotient model \(y^2=(x+A)(x-2)(x+2)\); M-201 does not challenge the reported 42 rank-zero \(E_A\) specializations.

This is a concrete model-identification discrepancy, not a refutation of the paper's main theorem. Peschmann explicitly labels the rank scans as computational evidence and notes that they do not prove generic rank zero: the possible exceptional set of non-injective specializations could contain all tested values. The correction here is narrower and concrete: the particular rank-zero count for (E_A') is computed on a different twist than the quartic quotient. The paper's unconditional obstructions are separate. The discrepancy should nevertheless be corrected before the 54 rank-zero scan is cited as evidence about the actual \(E_A'\) quotient.

The M-200 computation uses the actual quartic Jacobian \(F_1\), not the companion-code twist. It shows that the common \(-1\)-twist of \(F_1,F_2\) is the M-199 pair \(E,J\), with the nontrivial Sha[2] profiles recorded there.

## 5. Reproducibility

The updated PARI/GP script computes the actual quartic Jacobian, the companion-code model, both 2-isogenous targets, their exact rank bounds, and the \(c_6\)-ratio. Successful single-specialization model/twist audit:
https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49181578578

Successful all-119-pair audit:
https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598

References:
- Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, especially §4.1, §6.4, and Remark 4.3: https://arxiv.org/abs/2604.09328
- Peschmann companion code, paper1/pari_check_rank0.gp: https://github.com/renpe/euler-brick-obstructions
- PARI/GP ellrank: https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank
- M-200: [actual quotient and its negative twist](M200_PESCHMANN_S4_QUADRATIC_TWIST_SHA_ACTIVATION_2026-12-13.md)
