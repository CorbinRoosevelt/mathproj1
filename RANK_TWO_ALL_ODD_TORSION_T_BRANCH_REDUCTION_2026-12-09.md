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
0<u<\sqrt2-1.
\]

## 2. Eliminate the three-root condition to two rational square tests

The \(t_i\) are the roots of
\[
f(X)=X^3-(C-q)X^2+X-q.
\]
Choose one root \(r\in\mathbb Q\cap(0,1)\). Solving \(f(r)=0\)
for \(q\) gives the exact formula
\[
\boxed{\displaystyle q=\frac{r^3-Cr^2+r}{1-r^2}.}
\]
Thus the remaining two roots have sum and product
\[
S=C-q-r,\qquad P=\frac qr.
\]
They are rational precisely when
\[
\boxed{\displaystyle d^2=S^2-4P
=(C-q-r)^2-\frac{4q}{r}}
\]
for some \(d\in\mathbb Q\). In that case they are
\[
t_2=\frac{S+d}{2},\qquad t_3=\frac{S-d}{2}.
\]

Consequently every point in this branch supplies rational numbers
\(u,r,c,d\) satisfying
\[
\begin{gathered}
0<u<\sqrt2-1,\quad 0<r<1,\quad
q=\frac{r^3-Cr^2+r}{1-r^2}=Nc^2,\quad 0<q<1,\\
d^2=(C-q-r)^2-\frac{4q}{r},
\end{gathered}
\]
with \(C=2(1-6u^2+u^4)/(1+u^2)^2\), together with
\[
0<S<2,\quad 0<P<1,\quad 1-S+P>0.
\]
The last three inequalities ensure that both remaining roots lie in
\((0,1)\): their sum and product are positive, their complementary
product \((1-t_2)(1-t_3)\) is positive, and \(P<1\) rules out both
roots being greater than one.

This is an exact reduction of rational splitting and positivity, not
a sufficient condition for a cuboid: the individual equations
\(N\eta_i^2=t_i(1-t_i^2)\) must still be imposed.

## 3. What this does and does not accomplish

The branch is now expressed using two independent rational-square
conditions: \(q/N\) is a square, and the residual quadratic
discriminant is a square. The root parameter \(r\) removes the
otherwise implicit requirement that a cubic split completely.

No contradiction with \(N\) being squarefree or congruent has been
derived from this system. In particular, the circle parameter
restriction \(0<u<\sqrt2-1\) is only a necessary real/rational
restriction, not a local obstruction. This note records a concrete
residual Diophantine system for subsequent attack; it makes no
novelty or nonexistence claim.

## References

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*,
  arXiv:2610.10643 (2026): https://arxiv.org/abs/2610.10643
- The corrected Kummer identities and product identity are recorded in
  \`RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md\` and
  \`RANK_TWO_ALL_ODD_CONIC_OBSTRUCTION_2026-12-09.md\`.
