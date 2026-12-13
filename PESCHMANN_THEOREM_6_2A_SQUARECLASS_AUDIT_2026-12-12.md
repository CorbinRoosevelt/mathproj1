# Audit — a counterexample to the intermediate squareclass in Peschmann Theorem 6.2(a)

**Date:** 2026-12-12  
**Status:** exact counterexample to a displayed intermediate claim; not a counterexample to the perfect-cuboid conjecture or to the theorem's final nonsquare conclusion.

## 1. Claim being audited

In René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328v1, §6, Theorem 6.2(a), the paper states that for a non-torsion point (P=(x,y)\in E_A(\mathbb Q)) with \(\delta_3=1\),
\[
f(P)\equiv 2\pmod{\mathbb Q^{*2}},
\qquad
f(P)=\frac{2y}{(x-2)(x+2)},
\]
and concludes that \(f(P)\) is not a rational square.

The proof writes
\[
x+A=d\alpha^2,\qquad x-2=d\beta^2,\qquad x+2=\gamma^2,
\]
then obtains \(f(P)=2\alpha/(\beta\gamma)\) (up to the sign convention for \(y\)) and asserts that this is square-equivalent to 2. The displayed identities alone do not imply that \(\alpha/(\beta\gamma)\) is a square.

## 2. Explicit specialization and point

Take the allowed first Euclid ratio `s=a/b=4/1`. The paper's definitions give
\[
c=\frac{s^4-6s^2+1}{(1+s^2)^2}=\frac{161}{289},
\qquad
A=2-4c^2=\frac{63358}{83521}.
\]
Thus
\[
E_A:\quad y^2=(x+A)(x-2)(x+2).
\]

First take
\[
P=\left(-\frac{142}{169},-\frac{329280}{634933}\right).
\]
Exact substitution verifies that \(P\in E_A(\mathbb Q)\). Its double, computed using the group law on the Weierstrass model, is
\[
Q=2P=\left(\frac{7044332402}{691637401},
-\frac{600924875760000}{18189372008899}\right).
\]
The denominator of \(x(Q)\) is \(26299^2\), with \(26299=7\cdot13\cdot17^2\). Thus the paper's literal recipe \(x=u/v^2\), \(v>0\), \(\gcd(u,v)=1\), applies with \(v=26299\). Direct exact calculation gives
\[
v^2(x(Q)+A)=7569000000=87000^2,
\]
\[
v^2(x(Q)-2)=5661057600=75240^2,
\]
\[
v^2(x(Q)+2)=8427607204=91802^2.
\]
All three are integers and squares. Hence the descent representatives under the paper's literal integer definition are
\[
(\delta_1,\delta_2,\delta_3)=(1,1,1).
\]
In particular, this point unambiguously satisfies \(\delta_3=1\), without relying on a rational-squareclass reinterpretation of a nonintegral expression.

Its function value is
\[
\boxed{f(Q)=-\frac{19066775}{28779927}.}
\]
The value is negative, so it is not a rational square. More importantly, its squareclass is negative, and therefore is not the positive squareclass \([2]\) asserted by Theorem 6.2(a). The factorisations are
\[
19066775=5^2\cdot7\cdot13\cdot17^2\cdot29,
\qquad
28779927=3\cdot11\cdot19\cdot197\cdot233.
\]

## 3. Non-torsion certificate

The point \(Q\) is non-torsion; this is certified by reduction, not by a finite search for small multiples.

The curve has good reduction at 11, 19, and 37. Exact finite-field counts give
\[
\#E_A(\mathbb F_{11})=16,\qquad
\#E_A(\mathbb F_{19})=16.
\]
For any prime \(\ell\ne11\), the \(\ell\)-primary rational torsion injects under reduction at 11 and hence has order dividing 16. The 11-primary torsion injects at 19 and is also trivial. Thus the full rational torsion subgroup has order dividing 16.

Modulo 37,
\[
A\equiv32,\qquad P\equiv(32,30),\qquad Q=2P\equiv(14,10).
\]
The reduced point \((14,10)\) has exact order 3: its double is \((14,27)\), and its triple is the identity. Since rational torsion has order dividing 16, reduction at 37 is injective on it. A rational torsion point cannot reduce to a point of order 3. Therefore \(Q\) is non-torsion.

## 4. Disposition

This is a counterexample, satisfying the paper's literal integer-valued descent definition, to the **intermediate squareclass assertion**
\[
\delta_3=1\Longrightarrow f(P)\equiv2\pmod{\mathbb Q^{*2}}
\]
as stated in Theorem 6.2(a).

It is **not** a counterexample to the final assertion \(f(P)\notin\mathbb Q^{*2}\): here \(91/289\) is positive and nonsquare. Therefore this audit does not produce a perfect cuboid and does not disprove the desired obstruction. It shows that the printed derivation does not establish the stated squareclass, and the nonsquare conclusion needs a different argument or an omitted hypothesis.

The immediate mathematical task is to determine the correct squareclass of \(f(P)\) on the \(\delta_3=1\) descent stratum and prove it cannot be trivial for non-torsion points. Do not replace the false assertion by another unproved universal squareclass formula.

## 5. Source

Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328v1, Theorem 6.2(a), especially the proof's final line in §6.  
https://arxiv.org/pdf/2604.09328
