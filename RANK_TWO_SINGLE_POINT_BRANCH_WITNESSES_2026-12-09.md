# Explicit witnesses: the one-odd Kummer branches are not impossible

**Date:** 2026-12-09  
**Branch:** \`research/internet-update-2026-12-09\`

The corrected rank-two Kummer reduction has two possible torsion sums, \(O\) and \(T=(N,0)\). It is worth checking whether its one-odd-index conditions are themselves impossible. They are not: both occur for explicit positive rational points on the same congruent-number curve \(E_6\).

These are **single-point witnesses only**. They do not satisfy or claim the three-point cuboid compatibility condition, and therefore are not cuboids.

## 1. The \(O\)-class witness

Take
\[
N=6,\qquad t=\frac1{49},\qquad \eta=\frac{20}{343}.
\]
Then
\[
6\eta^2
=\frac{2400}{117649}
=\frac1{49}\left(1-\frac1{49^2}\right)
=t(1-t^2).
\]
The corresponding point is
\[
X=6\frac{1+t}{1-t}=\frac{25}{4},\qquad
Y=\frac{35}{8}.
\]
Directly,
\[
Y^2=X^3-36X.
\]
Its Kummer coordinates are all squares:
\[
[X]=[25/4]=1,\quad
[X-6]=[1/4]=1,\quad
[X+6]=[49/4]=1.
\]
Thus
\[
\boxed{\kappa(25/4,35/8)=\kappa(O).}
\]
The corresponding one-index conditions hold:
\[
[t]=1,\qquad [1-t]=[48/49]=[3]=[2N].
\]

## 2. The \(T\)-class witness

Take
\[
N=6,\qquad t=\frac{24}{25},\qquad \eta=\frac{14}{125}.
\]
Then
\[
6\eta^2
=\frac{1176}{15625}
=\frac{24}{25}\left(1-\frac{24^2}{25^2}\right)
=t(1-t^2).
\]
The corresponding point is
\[
X=6\frac{1+t}{1-t}=294,\qquad Y=5040,
\]
and again \(Y^2=X^3-36X\). Its Kummer coordinates are
\[
[X]=[294]=[6],\quad
[X-6]=[288]=[2],\quad
[X+6]=[300]=[12].
\]
Therefore
\[
\boxed{\kappa(294,5040)=\kappa(T),\qquad T=(6,0).}
\]
The one-index conditions are
\[
[t]=[24/25]=[6]=[N],\qquad [1-t]=[1/25]=1.
\]

## 3. What the examples establish

Both one-odd Kummer torsion alternatives occur on \(E_6(\mathbb Q)\), with points in the positive region \(X>N,\ Y>0\). Consequently:

- Positivity alone cannot eliminate either one-index alternative.
- The single-index Kummer squareclass conditions, even together with the same-curve equation \(N\eta^2=t(1-t^2)\), do not eliminate either alternative.
- Any rank-two exclusion must use the other two configuration points and the compatibility equation, or use the exact integral relation beyond its parity shadow.

These examples do **not** show that a primitive rank-two relation is realized by a cuboid. The missing simultaneous three-point compatibility remains essential. This is a small negative result about the proposed local obstruction, not progress toward a proof of nonexistence.
