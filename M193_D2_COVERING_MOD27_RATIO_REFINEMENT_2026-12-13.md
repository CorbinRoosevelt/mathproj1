# M-193 — mod-27 refinement of the reduced d=2 covering

**Date:** 2026-12-13

## Theorem

Suppose the d=2 covering reduction holds, so that positive odd coprime integers a,b and an integer s satisfy
\[
s^2=72a^4+289a^2b^2+200b^4,
\qquad 3\nmid ab.
\]
Then
\[
\boxed{a b^{-1}\equiv 4,13,14,23\pmod{27}.}
\]
Equivalently,
\[
\boxed{a\equiv \pm4b\text{ or }\pm13b\pmod{27}.}
\]
In particular this sharpens the previously recorded mod-9 condition
\(a^2\equiv7b^2\pmod9\): among its six lifts to unit residues modulo 27, only four remain.

## Proof

Since 3 does not divide b, it has an inverse modulo 27. Put
\[
r\equiv ab^{-1}\pmod{27},\qquad z\equiv sb^{-2}\pmod{27}.
\]
Dividing the quartic equation by \(b^4\) gives
\[
z^2\equiv f(r):=72r^4+289r^2+200\pmod{27}.
\]
The complete list for the 18 unit residues r modulo 27 is:

| r | f(r) mod 27 | square modulo 27? |
|---:|---:|:---:|
| 1 | 21 | no |
| 2 | 24 | no |
| 4 | 9 | yes |
| 5 | 18 | no |
| 7 | 15 | no |
| 8 | 3 | no |
| 10 | 12 | no |
| 11 | 6 | no |
| 13 | 0 | yes |
| 14 | 0 | yes |
| 16 | 6 | no |
| 17 | 12 | no |
| 19 | 3 | no |
| 20 | 15 | no |
| 22 | 18 | no |
| 23 | 9 | yes |
| 25 | 24 | no |
| 26 | 21 | no |

The square residues modulo 27 are
\[
0,1,4,7,9,10,13,16,19,22,25.
\]
Thus precisely r=4,13,14,23 survive, as claimed. \(\square\)

## Relation to the previous mod-9 condition

Reducing the four surviving classes modulo 9 gives r=4 or 5, i.e.
\(r^2\equiv7\pmod9\). The mod-27 calculation is a genuine lift refinement: it removes two of the six unit lifts of those mod-9 classes.

Equivalently, since \(a,b\) are units modulo 27, the four classes can be written as
\[
a\equiv4b,\ 13b,\ 14b,\ 23b\pmod{27}.
\]
No claim is made that the four classes are globally impossible.

## Scope and status

This is a necessary congruence for the reduced quartic arising from the d=2 covering. It is a local refinement, not an insolubility proof, not an infinite descent, and not a new Mordell–Weil rank determination. The 50,000-bound search recorded in the parent reduction note remains finite evidence only.

A standard-library audit script exhaustively checks the 18 residue classes and the square-residue set modulo 27.


## Cross-reference: joint mod-459 sieve

Combining this theorem with the coupled-system restriction in
[M-194](M194_D2_COUPLED_NORM_MOD17_RATIO_RESTRICTION_2026-12-13.md)
gives eight possible values of a/b modulo 459 whenever 17 does not divide
ab:
`104, 121, 185, 202, 257, 274, 338, 355`.
The CRT table and its precise exceptional-case qualification are recorded
in the M-194 note. This is a combination of M-193 and M-194, not a separate
M-number or a global obstruction.
