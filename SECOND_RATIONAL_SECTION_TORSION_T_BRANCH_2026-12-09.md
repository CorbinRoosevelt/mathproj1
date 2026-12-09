# A second explicit rational section: exact verification and independence status

Date: 2026-12-09

This note records a new low-degree polynomial section on the elliptic surface in the torsion-\(T\) branch. It is a genuine non-torsion section over \(\mathbb Q(k)\), but the calculations below do **not** yet prove that it is independent of the previously known section in the free Mordell–Weil group.

## 1. The elliptic curve and known sections

We use
\[
E_k:\quad W^2=X^3+(4+12k)X^2+(32k^2+96k)X
+16k^2(k^2-8k+36).
\]
The previously known nontorsion section and the rational 3-torsion section are
\[
Q=(32-12k,\,-4(k-12)(k-4)),
\qquad
R=(-4k,\,4k(k-4)).
\]
The torsion section \(R\) has exact order \(3\).

## 2. New polynomial section

A polynomial ansatz
\[
X=k^2+bk+c,\qquad W=k^3+ek^2+fk+g
\]
was substituted into the Weierstrass equation. Equating coefficients gives a Gröbner basis whose reduced equations are
\[
g^3=0,\quad
128b+9g^2+32g+1024=0,\quad
32c-7g^2-16g=0,
\]
\[
256e+27g^2+96g+1536=0,\quad
16f-9g^2-24g-128=0.
\]
Thus the only solution in this monic degree pattern is
\[
b=-8,\quad c=0,\quad e=-6,\quad f=-8,\quad g=0.
\]
It gives
\[
\boxed{S=(k^2-8k,\;k^3-6k^2-8k).}
\]
Direct substitution verifies the identity
\[
W(S)^2-X(S)^3-(4+12k)X(S)^2
-(32k^2+96k)X(S)-16k^2(k^2-8k+36)=0.
\]
So \(S\in E(\mathbb Q(k))\).

By the Oguiso–Shioda classification for the geometric fiber configuration \(I_3,I_3,IV\), the entire geometric torsion subgroup is \(\mathbb Z/3\mathbb Z\). Since \(S\) is not the identity and its \(W\)-coordinate is not identically zero, it is not 2-torsion; the classification therefore implies that \(S\) is nontorsion.

## 3. A finite-field check that S is not Q plus 3-torsion

Specialize at \(k=1\):
\[
E_1:\quad W^2=X^3+16X^2+128X+464,
\]
\[
Q_1=(20,-132),\quad R_1=(-4,-12),\quad S_1=(-7,-13).
\]
The discriminant is
\[
-8\,073\,216=-2^{12}\cdot3^3\cdot73,
\]
so \(p=11\) is a prime of good reduction.

Modulo \(11\), direct group arithmetic gives
\[
\operatorname{ord}(Q_1)=2,\qquad
\operatorname{ord}(R_1)=3,
\]
and
\[
\langle Q_1,R_1\rangle
=\{O,Q_1,R_1,-R_1,Q_1+R_1,Q_1-R_1\}.
\]
The reduction of \(S_1\) is not in this six-element subgroup. Consequently,
\[
S\notin \langle Q,R\rangle
\]
over \(\mathbb Q(k)\): any identity \(S=nQ+jR\), with \(n\in\mathbb Z\) and \(j\in\{0,1,2\}\), would specialize to such an identity modulo 11.

This does **not** yet rule out a rational dependence \(mS+nQ\in\langle R\rangle\) with \(|m|>1\). In other words, it proves that \(S\) is not an integral combination of \(Q\) and torsion, but not that \(S,Q\) are linearly independent in the free Mordell–Weil group.

## 4. Current conclusion and next exact task

We now have two explicit nontorsion rational sections \(Q\) and \(S\), plus the exact rational 3-torsion section \(R\). The geometric rank is \(2\), so the arithmetic rank over \(\mathbb Q(k)\) is either \(1\) or \(2\).

The remaining step is to determine whether \(S\) is a rational multiple of \(Q\) modulo torsion, or is genuinely independent. This should be settled by a correct Shioda height computation (including the precise component met by each section at every reducible fiber), or by a saturation/specialization argument. No claim of arithmetic rank \(2\) is made here.

A relevant recent general reference on arithmetic field of definition for rational elliptic surfaces is Butler–Elsenhans (2026), “Arithmetic information of rational elliptic surfaces, and Shioda’s rank 68 surface”:
https://link.springer.com/article/10.1007/s40993-026-00803-5
It supplies a framework for the field-of-definition question but does not provide the missing section for this particular family.
