# M-194 — mod-17 ratio restriction from the coupled d=2 norm system

**Date:** 2026-12-13

## Theorem

Suppose a rational point on the reduced d=2 covering gives the positive odd coprime integers (a,b), and the coupled integers (m,n) established in the parent reduction:
[
mn=2|5b^2-3a^2|,qquad |n^2-2m^2|=46ab,
]
where (m) is odd, (n) is even, and (gcd(m,n)=1).

Then
[
oxed{17
mid abquadLongrightarrowquad aequiv pm2bpmod{17}.}
]

Equivalently, for a hypothetical point, the projective residue ([a:b]inmathbf P^1(mathbf F_{17})) must be one of
[
[0:1],quad [1:0],quad [2:1],quad[-2:1].
]
The first two cases are precisely the cases in which 17 divides (a) or (b); the theorem's ratio conclusion concerns the other two.

## Proof

Write (n=2k). The two coupled equations become
[
mk=|5b^2-3a^2|,qquad |2k^2-m^2|=23ab.
]
In particular, modulo 17 (where (23equiv6)),
[
mkequivpm(5b^2-3a^2),qquad
2k^2-m^2equivpm23ab.
]

Assume (17
mid ab), and put (r=ab^{-1}inmathbf F_{17}^{	imes}). Define
[
x=m^2b^{-2},qquad y=2k^2b^{-2}.
]
Because (2) is a square modulo 17 ((6^2equiv2)), both (x) and (y) belong to the square set
[
S={0,1,2,4,8,9,13,15,16}.
]
Squaring the first coupled congruence and dividing by (b^4), and dividing the second by (b^2), gives
[
xy=2(5-3r^2)^2,qquad y-x=pm23r
quad	ext{in }mathbf F_{17}.
]

It remains a finite, exhaustive check over (rin{1,ldots,16}) and (x,yin S). The complete survivor list is:

| (r) | Possible ((x,y)) |
|---:|:---|
| 1 | none |
| 2 | (1,13), (4,16), (13,1), (16,4) |
| 3 | none |
| 4 | none |
| 5 | none |
| 6 | none |
| 7 | none |
| 8 | none |
| 9 | none |
| 10 | none |
| 11 | none |
| 12 | none |
| 13 | none |
| 14 | none |
| 15 | (1,13), (4,16), (13,1), (16,4) |
| 16 | none |

Thus (r=2) or (15=-2), proving the assertion.

The companion standard-library script independently enumerates every candidate (x,y) for all sixteen nonzero (r), checks the complete square set, and asserts precisely this survivor list.

## What this adds — and what it does not

- This is a restriction from the **coupled** norm equations, not merely another reduction of the quartic-square congruence. The quartic by itself permits many more nonzero ratios modulo 17.
- It is conditional on (17
mid ab). If (17mid a) or (17mid b), this argument gives no ratio restriction; those are retained as the two exceptional projective classes.
- It is a necessary local condition only. It does not show that either surviving ratio is impossible, does not produce an infinite descent, and does not settle the d=2 covering or the elliptic rank.

## Reproducibility

Run:
`python3 scripts/m194_d2_coupled_norm_mod17_audit.py`

The script uses only the Python standard library and checks all (16cdot9cdot9) normalized ((r,x,y)) cases exactly in (mathbf F_{17}).


## Joint mod-459 consequence with M-193

The M-193 condition gives
`a/b = 4, 13, 14, or 23 (mod 27)`.
Under the additional hypothesis `17 does not divide ab`, M-194 gives
`a/b = 2 or 15 (mod 17)`.
Since 27 and 17 are coprime, the Chinese remainder theorem combines these
independent necessary conditions into the following eight classes:

| a/b modulo 459 | modulo 27 | modulo 17 |
|---:|---:|---:|
| 104 | 23 | 2 |
| 121 | 13 | 2 |
| 185 | 23 | 15 |
| 202 | 13 | 15 |
| 257 | 14 | 2 |
| 274 | 4 | 2 |
| 338 | 14 | 15 |
| 355 | 4 | 15 |

Thus, when 17 does not divide ab, every hypothetical point lies in one of
these eight ratio classes modulo 459. If 17 divides a or b, the M-194 ratio
statement is unavailable and this CRT conclusion is not asserted.

This is a **combined local sieve**, not a new independent theorem about the
original quartic: its two inputs are exactly M-193 and M-194. It is recorded
here as a cross-result to make the joint restriction easy to cite. It does
not prove that any of the eight classes is impossible, and it does not
change the rank bound or settle the covering.


## Exact treatment of the two exceptional 17-adic branches

The ratio conclusion above excludes 17|ab because b^{-1} (or the ratio
a/b) is unavailable. The coupled equations still give exact information
in each exceptional case.

- If 17|a, then 17 does not divide b. Put
  x=m^2/b^2 and y=2k^2/b^2 in F_17. The second equation gives y=x,
  while the first gives xy=2*5^2=16. Hence
  (x,y) is either (4,4) or (13,13).
- If 17|b, then 17 does not divide a. Put
  x=m^2/a^2 and y=2k^2/a^2. Again y=x, and now
  xy=2*(-3)^2=1. Hence (x,y) is either (1,1) or (16,16).

These statements use gcd(a,b)=1, so the two exceptional cases cannot
occur simultaneously. They complete the normalized mod-17 audit of all
projective cases, but they do not eliminate either exceptional branch.
The companion script now asserts these two survivor lists as well as the
nonexceptional ratio theorem.

## 17-adic stability: no higher-power ratio refinement

The normalized system is not merely stable modulo 17 by numerical accident.
Fix a sign sigma in {+1,-1} and write
\[
F_1(x,y,r)=xy-2(5-3r^2)^2=0,\qquad
F_2(x,y,r)=y-x-\sigma23r=0.
\]
At each of the four surviving pairs for either r=2 or r=15, the Jacobian
with respect to (x,y) is
\[
J=\begin{pmatrix}y&x\\-1&1\end{pmatrix},
\qquad \det J=x+y.
\]
The possible determinants are 14 and 3 modulo 17, hence are units.
The multivariable Hensel lemma therefore lifts each surviving solution
uniquely in (x,y) for every 17-adic lift of its ratio r.

Moreover, the lifted x,y are units whose reductions are nonzero
quadratic residues. Every such 17-adic unit is a square in Z_17.
Since 2 is itself a square in Z_17, these lifted variables have
exactly the square forms required by x=(m/b)^2, y=2(k/b)^2 at the
level of 17-adic local solvability.

Consequently, the normalized coupled congruence system is 17-adically
soluble for every ratio in either residue disc
\[
r\in 2+17\mathbf Z_{17}\quad\text{or}\quad
r\in -2+17\mathbf Z_{17}.
\]
Thus no modulus 17^j, for any j>=2, can sharpen the M-194
ratio condition by itself. This is a local-stability result, not a claim
that every such 17-adic local solution comes from global coprime integers
a,b,m,k.

For an independent finite check at the first lift level, the companion
script exhausts all unit ratios modulo 289 and verifies that precisely
the 34 residues reducing to 2 or 15 modulo 17 survive.

## Discriminant identity in the coupled variables

Put epsilon=+1 or -1 so that
\[
2k^2-m^2=\varepsilon23ab,\qquad
mk=\pm(5b^2-3a^2).
\]
The quartic discriminant identity is
\[
s^2=529a^2b^2+8(5b^2-3a^2)^2.
\]
Eliminating m^2k^2 gives the quadratic equation
\[
2(k^2)^2-\varepsilon23ab\,k^2-(5b^2-3a^2)^2=0.
\]
Its discriminant is exactly s^2. Its positive root and the
corresponding value of m^2 give
\[
4k^2=s+\varepsilon23ab,\qquad
2m^2=s-\varepsilon23ab.
\]
This identifies the two factors in the earlier square-factor split
with the actual coupled variables. It is a useful consistency identity,
not an additional obstruction.
## Subsequent global status

M-195 later proves that the reduced d=2 quartic has no integer solutions
by factoring it into two coprime quadratic factors and obtaining a
mod-3 contradiction. Via the parent reduction, the d=2 covering therefore
has no rational points. M-194 remains a correct local theorem about the
normalized coupled equations, and its 17-adic stability analysis remains
valid, but these local restrictions are no longer needed to rule out the
global d=2 covering.

- [M-195 coprime-factor obstruction](M195_D2_COPRIME_FACTOR_SPLIT_QUARTIC_OBSTRUCTION_2026-12-13.md)