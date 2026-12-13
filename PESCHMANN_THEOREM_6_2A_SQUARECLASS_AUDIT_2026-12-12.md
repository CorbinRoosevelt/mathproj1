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

Take the allowed first Euclid ratio \(s=a/b=4/1\). The paper's definitions give
\[
c=\frac{s^4-6s^2+1}{(1+s^2)^2}=\frac{161}{289},
\qquad
A=2-4c^2=\frac{63358}{83521}.
\]
Thus
\[
E_A:\quad y^2=(x+A)(x-2)(x+2).
\]

Consider
\[
P=\left(-\frac{142}{169},-\frac{329280}{634933}\right).
\]
Direct exact substitution verifies the curve equation. Moreover,
\[
x+2=\left(\frac{14}{13}\right)^2,
\]
\[
x-2=-30\left(\frac{4}{13}\right)^2,
\]
\[
x+A=-30\left(\frac{196}{3757}\right)^2.
\]
In the natural Kummer squareclass group \(\mathbb Q^*/\mathbb Q^{*2}\), the three classes are
\[
[x+A]=[x-2]=[-30],\qquad [x+2]=[1].
\]
Thus the natural rational-squareclass interpretation gives \((\delta_1,\delta_2,\delta_3)=(-30,-30,1)\).

**Important definitional caveat.** The paper's concrete definition says to write \(x=u/v^2\) in lowest terms and take the squarefree part of the *integer* \(v^2(x-r_i)\). Here the reduced denominator of \(x\) gives \(v=13\), but
\[
 v^2(x+A)=-\frac{1152480}{83521}
\]
is not an integer. So this point does **not** satisfy that literal integer-valued recipe for \(\delta_1\). The paper's preceding description of the descent map as a triple in \(\mathbb Q^*/\mathbb Q^{*2}\) naturally supports the rational-squareclass interpretation, but the displayed integer recipe is not valid for this specialization and point. Consequently, this example is a counterexample to the algebraic inference from the three rational squareclasses, but should not be presented as a fully unconditional counterexample to Theorem 6.2(a) under its literal integer definition until that definitional issue is resolved.

Its function value is
\[
\boxed{f(P)=\frac{91}{289}.}
\]
This is not square-equivalent to 2: its squareclass is 91, whereas 2 has squareclass 2.

Equivalently, with
\[
\alpha=\frac{196}{3757},\quad
\beta=\frac{4}{13},\quad
\gamma=\frac{14}{13},
\]
one has
\[
\frac{2\alpha}{\beta\gamma}=\frac{91}{289},
\]
not a number in \(2\mathbb Q^{*2}\).

## 3. Non-torsion certificate

The point is non-torsion; this is not merely a small-multiple search.

The curve has good reduction at 11, 19, and 37. Exact finite-field counts give
\[
\#E_A(\mathbb F_{11})=16,\qquad
\#E_A(\mathbb F_{19})=16.
\]
For any prime \(\ell\ne11\), the \(\ell\)-primary rational torsion injects under reduction at 11 and hence has order dividing 16. The 11-primary torsion injects at 19 and is also trivial. Thus the full rational torsion subgroup has order dividing 16.

Modulo 37,
\[
A\equiv32,\qquad P\equiv(32,30).
\]
The group-law multiples are
\[
2P=(9,17),\quad 3P=(8,27),\quad
4P=(8,10),\quad 5P=(9,20),\quad
6P=(32,7),\quad 7P=O.
\]
Thus the reduction of \(P\) has exact order 7. Since the rational torsion has order dividing 16 and 37 does not divide 16, reduction at 37 is injective on rational torsion. A rational torsion point cannot therefore reduce to a point of order 7. Hence \(P\) is non-torsion.

## 4. Disposition

This is a counterexample to the **intermediate squareclass assertion**
\[
\delta_3=1\Longrightarrow f(P)\equiv2\pmod{\mathbb Q^{*2}}
\]
as stated in Theorem 6.2(a).

It is **not** a counterexample to the final assertion \(f(P)\notin\mathbb Q^{*2}\): here \(91/289\) is positive and nonsquare. Therefore this audit does not produce a perfect cuboid and does not disprove the desired obstruction. It shows that the printed derivation does not establish the stated squareclass, and the nonsquare conclusion needs a different argument or an omitted hypothesis.

The immediate mathematical task is to determine the correct squareclass of \(f(P)\) on the \(\delta_3=1\) descent stratum and prove it cannot be trivial for non-torsion points. Do not replace the false assertion by another unproved universal squareclass formula.

## 5. Source

Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328v1, Theorem 6.2(a), especially the proof's final line in §6.  
https://arxiv.org/pdf/2604.09328
