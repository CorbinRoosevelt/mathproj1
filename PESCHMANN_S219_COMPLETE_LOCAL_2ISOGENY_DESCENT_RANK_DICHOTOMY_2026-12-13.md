# The (2,19) minus-factor descent reduces to rank 1 or rank 2

Date: 2026-12-13

## The two isogenous curves

For (a,b)=(2,19),
\[
d=365=5\cdot73,\qquad e=-357=-3\cdot7\cdot17.
\]
The curves are
\[
E:y^2=x(x-365^2)(x-357^2),
\]
and
\[
E':y^2=x(x+64)(x+521284).
\]

## First isogeny descent on E

The general local obstruction removes the factors 3 and 7 from a soluble Kummer representative. The order-four point contributes the class d. Modulo this known class, the only remaining possible prime is 17. The Legendre condition at the only odd prime dividing ab is satisfied:
\[
\left(\frac{17}{19}\right)=1.
\]

The class 17 is everywhere locally soluble; the explicit local proof and quartic are recorded in
\texttt{PESCHMANN\_S219\_EVERYWHERE\_LOCAL\_SELmer\_CANDIDATE\_17\_2026-12-13.md}.
Consequently the first isogeny Selmer group has exactly the four classes
\[
\{1,d,17,17d\}.
\]
It has dimension 2 over \(\mathbb F_2\).

At this stage it is not known whether 17 is in the rational Kummer image.

## Dual isogeny descent on E'

The dual covering quartic is
\[
N^2=\delta U^4+521348U^2V^2+
\frac{33362176}{\delta}V^4,
\]
where the signed squarefree candidates are
\[
\delta\in\{\pm1,\pm2,\pm19,\pm38\}.
\]

The four even classes are excluded over Q_2. For a primitive 2-adic pair, at least one of U,V is odd; scaling by that odd coordinate normalizes either U=1 or V=1. Modulo 256, the complete residue sets of the right side are:

| delta | U=1, V=t | V=1, U=t |
|---|---|---|
| 2 | {2,6,18,38,66,70,102,134,146,166,198,230} | {6,48,70,128,134,176,192,198} |
| -2 | {2,14,34,62,66,98,130,142,162,194,226,254} | {2,112,128,130,192,240} |
| 38 | {10,38,42,54,74,102,106,138,170,182,202,234} | {42,112,128,192,240} |
| -38 | {26,30,62,94,106,126,158,190,218,222,234,254} | {30,48,94,128,158,176,192,222} |

None of these residues is a square modulo 256. The square residues modulo 256 are
\[
\begin{aligned}
\{&0,1,4,9,16,17,25,33,36,41,49,57,64,65,68,73,81,89,97,100,105,113,121,129,132,137,144,145,153,161,164,169,177,185,193,196,201,209,217,225,228,233,241,249\}.
\end{aligned}
\]

The remaining four classes \(1,-1,19,-19\) are all represented by rational points:
- 1 is represented by the identity;
- -1 is represented by the 2-torsion point (-64,0);
- 19 is represented by the non-torsion point
  \[
  Q'=(438976,-430196480),
  \]
  from the preceding note;
- -19 is the product of the classes -1 and 19.

Thus the dual isogeny Kummer image and dual Selmer group both have size 4 (dimension 2).

## Rank dichotomy

The standard 2-isogeny rank formula is
\[
\operatorname{rank}E(\mathbb Q)
=
\dim_{\mathbb F_2}\alpha(E(\mathbb Q))
+
\dim_{\mathbb F_2}\alpha'(E'(\mathbb Q))
-2.
\]
The second dimension is exactly 2. The first image contains the nontrivial order-four class d and is contained in the four-element first Selmer group \(\{1,d,17,17d\}\). Therefore its dimension is either 1 or 2, and
\[
\boxed{\operatorname{rank}E(\mathbb Q)\in\{1,2\}.}
\]

More precisely:
- If 17 is not in the rational Kummer image, then the rank is 1 and the locally soluble class 17 represents a nontrivial element of the relevant Tate-Shafarevich group.
- If 17 is in the rational Kummer image, then the rank is 2.

The explicit non-torsion point on E' proves the lower bound 1. The unresolved global question is now exactly whether the class-17 covering has a rational point.

## Why this is a useful stopping point

For this parameter pair, the local descent is complete on both sides. It does not yet determine the rank, but it reduces the remaining issue to a single genus-one covering. A Cassels-Tate pairing or an explicit global argument for that covering is the natural next target.

## Rank: resolved

The class-17 covering has no rational point by the mod-73 gcd obstruction recorded in
`PESCHMANN_S219_DIRECT_MAGMA_FOUR_DESCENT_EXPERIMENT_2026-12-13.md`.
Therefore the first-isogeny rational Kummer image is exactly ({1,d}), of dimension 1.

The dual isogeny rational Kummer image is exactly ({1,-1,19,-19}), of dimension 2: the even classes are excluded by the mod-256 calculation above, while the four remaining classes are represented by the identity, the rational 2-torsion point, the point (Q'), and its product with the 2-torsion point.

The 2-isogeny rank formula now gives
[
\operatorname{rank}E(\mathbb Q)=1+2-2=1.
]
The non-torsion point (Q'=(438976,-430196480)) on (E') is checked directly on the equation. Its reduction has order 16 modulo 29, whereas (#E'(\mathbb F_{11})=8); both primes are of good reduction, so (Q') cannot be torsion. Thus the rank-one conclusion is consistent with, and includes, the established positive-rank lower bound.

This determines the rank of this particular elliptic factor. It does not settle the perfect-cuboid problem.
