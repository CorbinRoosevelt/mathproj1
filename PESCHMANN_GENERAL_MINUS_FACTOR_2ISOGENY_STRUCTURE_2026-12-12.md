# General rational 2-isogeny structure of the minus Prym factor

Date: 2026-12-12

This note records a uniform calculation for the minus elliptic factor in the Peschmann genus-five square-value cover. It generalizes the shape of the \(s=4\) calculation, but **does not assert that the rank is always zero**.

Let \(s=a/b\), with \(a,b\in\mathbb Q\), \(ab(a^2-b^2)\ne0\), and put
\[
d=a^2+b^2,\qquad e=a^2-b^2,\qquad
c=\frac{a^4-6a^2b^2+b^4}{d^2}.
\]
Then
\[
2(1+c)=\frac{4e^2}{d^2}
       =\left(\frac{2e}{d}\right)^2,
\qquad
2(1-c)=\frac{16a^2b^2}{d^2}
       =\left(\frac{4ab}{d}\right)^2.
\]

The minus quartic factor is
\[
E_-^{(4)}:\quad \beta^2=h^4-2ch^2+1.
\]
The standard quartic-to-cubic map
\[
X=2\frac{\beta+1}{h^2},\qquad
Y=2h\left(\left(\frac{\beta+1}{h^2}\right)^2-1\right)
\]
gives
\[
Y^2=(X^2-4)(X-2c).
\]
After translating \(x=X+2\), this becomes
\[
E:\quad y^2=x(x-4)(x-r),\qquad
r=2(1+c)=\frac{4e^2}{d^2}.
\]
Thus \(E\) has full rational 2-torsion, and its three roots are \(0,4,r\). Moreover, \(r\) and \(4-r\) are both rational squares:
\[
r=\left(\frac{2e}{d}\right)^2,\qquad
4-r=\left(\frac{4ab}{d}\right)^2.
\]

The point above \(h=1\), with \(\beta=4ab/d\), maps to
\[
P=\left(
\frac{4(a+b)^2}{d},
\frac{16ab(a+b)^2}{d^2}
\right).
\]
It is a rational point of order four: direct duplication on \(E\) gives
\[
2P=(4,0).
\]
The other sign \(\beta=-4ab/d\) gives another rational half of \((4,0)\):
\[
P'=\left(
\frac{4(a-b)^2}{d},
-\frac{16ab(a-b)^2}{d^2}
\right),\qquad 2P'=(4,0).
\]

There is a particularly useful integral model. Set
\[
x=\frac{4X}{d^2},\qquad y=\frac{8Y}{d^3}.
\]
Then
\[
\mathcal E_{a,b}:\quad
Y^2=X(X-d^2)(X-e^2).
\]
The order-four point becomes
\[
P_{a,b}=\bigl(d(a+b)^2,\;2abd(a+b)^2\bigr),
\qquad
2P_{a,b}=(d^2,0).
\]
This makes the arithmetic symmetry visible: the three 2-torsion abscissas are \(0,d^2,e^2\), and their pairwise differences are squares:
\[
d^2=(a^2+b^2)^2,\quad
e^2=(a^2-b^2)^2,\quad
d^2-e^2=4a^2b^2.
\]
For \(a=4,b=1\), this is exactly
\(Y^2=X(X-289)(X-225)\), with \(P=(425,3400)\).

For the 2-isogeny with kernel \((0,0)\), write
\[
E:\ y^2=x^3+A x^2+B x,\qquad A=-(4+r),\quad B=4r.
\]
The 2-isogenous curve is
\[
E':\ y^2=x^3-2A x^2+(A^2-4B)x
=x\bigl(x+(2+\sqrt r)^2\bigr)
   \bigl(x+(2-\sqrt r)^2\bigr).
\]
Since \(\sqrt r=2e/d\), this simplifies to
\[
E':\quad
y^2=x\left(x+\frac{16a^4}{d^2}\right)
       \left(x+\frac{16b^4}{d^2}\right).
\]
After the same scaling \(x=4X/d^2,\ y=8Y/d^3\), an integral model is
\[
\mathcal E'_{a,b}:\quad
Y^2=X(X+4a^4)(X+4b^4).
\]
Thus both members of the 2-isogeny pair have full rational 2-torsion and unusually structured square differences. This is a useful uniform input for a complete 2-isogeny descent.

**What this does not prove.** The rational 4-torsion point is not a rank bound. The \(s=4\) rank-zero result used additional local exclusions in the two Kummer images. Those exclusions must be redone as functions of \(a,b\); they cannot be inferred from the square identities above. In particular, no uniform rank-zero statement is claimed here. Exceptional parameter values where the quartic degenerates must also be treated separately.

For \(s=4\), \(a=4,b=1,d=17,e=15\), so the two integral models are
\[
Y^2=X(X-289)(X-225),\qquad
Y^2=X(X+1024)(X+4),
\]
which are the curves used in the previously recorded rank-zero descent.
