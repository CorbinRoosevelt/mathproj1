# Exact split-cubic reduction for the all-odd torsion-\(T\) branch

**Date:** 2026-12-09  
**Branch:** \`research/internet-update-2026-12-09\`  
**Status:** exact necessary reduction; not an exclusion theorem.

## 1. Starting point

Assume a positive cuboid configuration
\[
N\eta_i^2=t_i(1-t_i^2),\quad 0<t_i<1,\quad
t_1t_2+t_1t_3+t_2t_3=1,
\]
and an all-odd rank-two relation whose Kummer torsion target is
\(T=(N,0)\). Put
\[
q=t_1t_2t_3,\quad A=\prod_i(1+t_i),\quad B=\prod_i(1-t_i).
\]
The corrected Kummer conditions give \([q]=[N]\), \([B]=1\).
The product of the three curve equations gives \([qAB]=[N]\), hence
\([A]=1\). Since \(A,B>0\) and \(A+B=4\), there are positive
rationals \(a,b,c\) with
\[
A=a^2,\quad B=b^2,\quad q=Nc^2,\quad a^2+b^2=4.
\]

Parameterize the positive rational circle by
\[
a=\frac{2(1-u^2)}{1+u^2},\qquad
b=\frac{4u}{1+u^2},\qquad 0<u<1.
\]
Writing \(s_1=t_1+t_2+t_3\), the identity
\(A=2+s_1+q\) gives
\[
s_1=C-q,\qquad
C:=a^2-2=\frac{2(1-6u^2+u^4)}{(1+u^2)^2}.
\]
Since \(s_1,q>0\), necessarily \(C>0\), so
\[
0<u<\sqrt2-1,\qquad 0<C<2.
\]

## 2. Exact split-cubic reduction

The \(t_i\) are the roots of
\[
f(X)=X^3-(C-q)X^2+X-q.
\]
Choose one root \(r\in\mathbb Q\cap(0,1)\). Solving \(f(r)=0\)
for \(q\) gives
\[
\boxed{\displaystyle q=\frac{r(1-Cr+r^2)}{1-r^2}.}
\]
The other two roots have sum and product
\[
\boxed{\displaystyle S=\frac{C-2r}{1-r^2},\qquad
P=\frac{1-Cr+r^2}{1-r^2}.}
\]
Their discriminant is
\[
S^2-4P=\frac{D}{(1-r^2)^2},\qquad
D:=C^2-4Cr^3+4r^4+4r^2-4.
\]
Since the denominator is a rational square, the remaining roots are
rational precisely when \(D=d^2\) for some \(d\in\mathbb Q\). They are
then
\[
t_2=\frac{S+d/(1-r^2)}{2},\qquad
t_3=\frac{S-d/(1-r^2)}{2}.
\]

Since \(S=t_2+t_3>0\), this immediately sharpens the root range to
\[
\boxed{0<r<C/2.}
\]

The positivity conditions simplify further. From the formulas above,
\[
P-1=\frac{r(2r-C)}{1-r^2}<0,\qquad
1-S+P=\frac{2-C}{1-r}>0,
\]
and \(P>0\) follows from \(C<2\), \(0<r<C/2\). Thus, once
\(0<r<C/2\), the only remaining root-splitting condition is \(D\ge0\)
(and then \(D\) must in fact be a rational square).

There is a useful factorization:
\[
D=(C-2r^3)^2-4(1-r^2)^2(1+r^2).
\]
Because \(C>2r>2r^3\), the condition \(D\ge0\) implies
\[
C\ge 2\left(r^3+(1-r^2)\sqrt{1+r^2}\right).
\]
The function
\[
h(r)=r^3+(1-r^2)\sqrt{1+r^2}
\]
has derivative
\[
h'(r)=-\frac{r(3r^2-3r\sqrt{1+r^2}+1)}{\sqrt{1+r^2}},
\]
and its unique interior minimum on \((0,1)\) occurs at
\(r=1/\sqrt3\). Its minimum is \(5\sqrt3/9\). Therefore
\[
\boxed{C\ge\frac{10\sqrt3}{9}\approx1.9245008973.}
\]
Since
\[
C(u)=\frac{2(1-6u^2+u^4)}{(1+u^2)^2}
\]
is strictly decreasing for \(0<u<\sqrt2-1\), this forces
\[
u<0.06902\ldots,\qquad\text{in particular}\qquad
\boxed{u<\frac7{100}.}
\]
The last rational bound follows by evaluating
\(C(7/100)=194124802/100982401<10\sqrt3/9\).

This is a sharper real restriction on the all-odd \(T\)-branch:
the circle parameter is not merely below \(\sqrt2-1\), but below
\(0.07\). It is still only necessary; it does not rule out rational
\(u,r\) satisfying the square conditions.
The necessary arithmetic system for this branch is therefore
\[
\begin{gathered}
0<u<\sqrt2-1,\quad C=\frac{2(1-6u^2+u^4)}{(1+u^2)^2},\quad
0<r<C/2,\\
q=\frac{r(1-Cr+r^2)}{1-r^2}=Nc^2,\quad 0<q<1,\\
d^2=C^2-4Cr^3+4r^4+4r^2-4,\quad c,d\in\mathbb Q.
\end{gathered}
\]
The positivity of the two remaining roots can be checked by
\[
S>0,\quad P>0,\quad 1-S+P>0,\quad P<1.
\]
These conditions mean their sum and product are positive, their
complementary product is positive, and they cannot both exceed one.

This is an exact reduction of rational splitting and positivity, not
a sufficient condition for a cuboid: the individual equations
\(N\eta_i^2=t_i(1-t_i^2)\) must still be imposed.

## 3. What this does and does not accomplish

The remaining split condition is now a single explicit quartic
square condition in \(r\), with \(C\) rationally parametrized by
\(u\); simultaneously \(q/N\) must be a rational square. This is
more explicit than the original requirement that a cubic split into
three rational roots. It also gives the strict bound \(r<C/2\).

No contradiction with \(N\) being squarefree or congruent has been
derived from this system. The system is a concrete residual
Diophantine target, not an exclusion theorem, and no novelty claim
is made.

## References

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*,
  arXiv:2610.10643 (2026): https://arxiv.org/abs/2610.10643
- The corrected Kummer identities and product identity are recorded in
  \`RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md\` and
  \`RANK_TWO_ALL_ODD_CONIC_OBSTRUCTION_2026-12-09.md\`.
