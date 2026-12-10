# The fourth genus-five half-Kummer quotient completes the sum-\(K_4\)

**Date:** 2026-12-10  
**Claim:** M-29  
**Status:** exact algebraic factorization from Cipollini's imported explicit half \(Q_\Sigma\), plus an exact \(\mathbb F_2\) row-space calculation. The fourth quotient supplies the missing triangular face of the six-sum \(K_4\), but adds no new rank to the Kummer observation map. This is not a cuboid obstruction.

## 1. The fourth half and its Kummer coordinates

On the genus-five chart, write
\[
y_U^2=\tau^2+U^2,\qquad
y_V^2=\tau^2+V^2,\qquad
y_W^2=\tau^2+W^2.
\]
Cipollini's fourth elliptic quotient and explicit half are
\[
E_\Sigma:\ Y^2=(X+U^2)(X+V^2)(X+W^2),
\]
\[
Q_\Sigma=(x_\Sigma,z_\Sigma),\quad
x_\Sigma=\tau^2+y_Uy_V+y_Uy_W+y_Vy_W,
\]
\[
z_\Sigma=(y_U+y_V)(y_U+y_W)(y_V+y_W),\qquad 2Q_\Sigma=P_\Sigma.
\]
The doubling formula is imported from the cited genus-five source and the repository's M-26 crosswalk; the calculation below is the direct Kummer substitution.

Because \(y_U^2=\tau^2+U^2\),
\[
\begin{aligned}
x_\Sigma+U^2
&=y_U^2+y_Uy_V+y_Uy_W+y_Vy_W\\
&=(y_U+y_V)(y_U+y_W),\\
x_\Sigma+V^2&=(y_U+y_V)(y_V+y_W),\\
x_\Sigma+W^2&=(y_U+y_W)(y_V+y_W).
\end{aligned}
\]
Therefore
\[
\boxed{
\delta(Q_\Sigma)=
\big(
[(y_U+y_V)(y_U+y_W)],
[(y_U+y_V)(y_V+y_W)],
[(y_U+y_W)(y_V+y_W)]
\big).}
\]

Under the physical-coordinate map
\[
(\tau,y_U,y_V,y_W)=\frac{U}{A}(B,E,G,D),
\]
the common factor \(U/A\) occurs squared in every Kummer coordinate and disappears. Hence
\[
\boxed{
\delta(Q_\Sigma)=
\big(
[(E+G)(E+D)],
[(E+G)(G+D)],
[(E+D)(G+D)]
\big).}
\]
Thus \(E_\Sigma\) sees exactly the triangle on the three remaining edges \(EG,ED,GD\) of the sum-\(K_4\) on vertices \(\{B,E,G,D\}\).

## 2. All four faces of the sum-\(K_4\)

The first three quotients see:
- \(E_{UV}\): triangle \(BE,BG,EG\);
- \(E_{UW}\): triangle \(BE,BD,ED\);
- \(E_{VW}\): triangle \(BG,BD,GD\).

The fourth quotient \(E_\Sigma\) sees the remaining face:
- \(E_\Sigma\): triangle \(EG,ED,GD\).

So the four genus-five elliptic quotients correspond exactly to the four triangular faces of the complete graph on \(\{B,E,G,D\}\). This is the complete geometric organization of the six linear sum factors in M-27.

## 3. The fourth quotient adds no new F2 rank

Order the six sum classes as
\[
s=(BE,BG,BD,EG,ED,GD)\in\mathbb F_2^6.
\]
The first three quotient Kummer maps give the nine rows
\[
\begin{array}{lll}
BE+BG,&BE+EG,&BG+EG,\\
BE+BD,&BE+ED,&BD+ED,\\
BG+BD,&BG+GD,&BD+GD.
\end{array}
\]
The fourth quotient adds
\[
EG+ED,\qquad EG+GD,\qquad ED+GD.
\]

Each of these three new rows is already in the span of the first nine:
\[
\begin{aligned}
EG+ED&=(BG+EG)+(BD+ED)+(BG+GD)+(BD+GD),\\
EG+GD&=(BG+EG)+(BG+GD),\\
ED+GD&=(BD+ED)+(BD+GD).
\end{aligned}
\]
Consequently the full \(12\times6\) matrix still has rank \(5\), and its kernel remains
\[
\boxed{\ker M=\langle(1,1,1,1,1,1)\rangle.}
\]
The common square-class twist is not removed by adding the fourth quotient. In fact, the first three quotients already span every even-weight linear functional on the six sum classes; the fourth face is a consistency check, not a new independent linear observation.

This is the same *form* of common-twist loss as M-20, but the arithmetic coordinates differ. Do not identify the two quotient maps.

## 4. Composition with M-28

M-28 gives the local valuation-parity vector of the six sum classes from each physical atom stratum for odd \(p\mid N\) in the all-odd rank-two T branch. M-29 shows that this vector determines the Kummer image on all four elliptic halves, with the fourth vector forced by the first three at the level of square-class linear algebra.

The resulting pipeline is now:
\[
\text{physical atom and endpoint valuations}
\longrightarrow
\text{six sum-parity bits (M-28)}
\longrightarrow
\text{four elliptic-half Kummer vectors (M-27/M-29)}.
\]
The first arrow is branch-specific and records only valuations modulo two. The second is exact square-class algebra. Neither arrow gives a Selmer contradiction by itself.

## 5. Scope and next question

- The explicit half \(Q_\Sigma\) and \(2Q_\Sigma=P_\Sigma\) are imported from Cipollini; the Kummer factorization is derived here.
- The \(12\times6\) matrix has rank \(5\), kernel the common all-one twist, and the fourth quotient adds no rank.
- The local atom-to-sum parity table remains exactly the M-28 statement; M-29 does not extend it beyond odd \(p\mid N\) in the all-odd rank-two T branch.
- No full valuation data, height bound, simultaneous local Selmer obstruction, or global perfect-cuboid nonexistence theorem is established.

The next useful calculation is not another rank count. It is to compute the local Kummer images of all four elliptic curves at each \(p\mid N\), including the actual valuation signs and the common twist, and compare that constrained tuple with the genus-five rational-point image.


## M-30 local support corollary

For each of the six one-edge basis states, the full four-quotient map has exactly two nonzero quotient Kummer vectors, one on each face incident to that edge; each such vector has Hamming weight two. M-28's physical prime table selects the edge, and M-30 records the resulting two-face support. See `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`.


## M-46 sparse-image corollary
M-28's local image has Hamming weight at most one. Therefore the common-twist kernel in the full four-quotient Kummer map does not identify two admissible local states; see LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md.

## Literature comparison: genus-five Kummer two-coverings

Hast's explicit two-cover descent for genus-two curves constructs genus-five curves as hyperplane sections of twisted Kummer surfaces and proves their Jacobians are isogenous to restrictions of scalars of elliptic curves. This supplies an independent, explicit example of genus-five/Kummer/elliptic decomposition technology. It is a distinct construction from the present fourth quotient and Cipollini's master-fibre curve; no birational or isogeny identification is claimed. See GENUS_FIVE_TWO_COVER_DESCENT_LITERATURE_CROSSLINK_2026-12-10.md.


## Triple-character quotient crosslink (M-89)

The four explicit elliptic quotients account for three weight-two characters and one elliptic factor of the triple-character genus-two quotient. The second elliptic factor of that genus-two quotient is the fifth factor in the full Jacobian decomposition. The 8-by-8 infinity character table makes this 3+2 split explicit; see GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md.


## Fifth elliptic factor completion (M-90)

The genus-two triple-product quotient has a complementary elliptic factor E_B. Its induced point has trivial Kummer image and an explicit half Q_B, with a new weighted-sum Kummer input triple. This completes the correlated five-point/five-half package without identifying it with the paper's full-five descent. See GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md.
