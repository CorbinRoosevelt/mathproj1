# Six-leg / eighteen-network squareclass closure: redundancy audit

**Date:** 2026-12-11  
**Type:** repository-wide cross-theorem scan, exact squareclass derivation, and novelty-control note.  
**Status:** hand-proved identity for every hypothetical primitive positive perfect cuboid with integral face and body diagonals. The pattern is real, but it is **not a new independent theorem**: it is already an immediate consequence of M-161, and the M-172/M-173 route is a useful independent cross-check. No E1, Kummer-rank, or nonexistence conclusion.

## 1. Scan question

A scan across the early physical-atom/matching-triangle sequence and the later area/hypotenuse network gives:

- M-161: an exact formula for the six normalized matching-leg product and its quotient by the nine-hypotenuse product.
- M-172: the eighteen-object product (nine primitive areas times nine primitive hypotenuses) has squareclass ([2EFGZ]).
- M-173: the quotient of the six-leg product by that eighteen-object product has squareclass ([NP]), where (N=\operatorname{sf}(ABCD/2)) and (P=uveq_Aq_Bq_C).

This suggests the question:

> **Question.** Do M-172 and M-173 together force a simple, atom-free squareclass for the six normalized matching-leg product? If so, is that a genuinely new global constraint, or is it already encoded in the earlier exact product formula M-161?

**Answer.** They force
\[
\boxed{[\mathcal L_6]=[2N].}
\]
The identity is exact, but it is not new: M-161 already implies it directly. The cross-network derivation is a real consistency relation, not a new obstruction.

## 2. Exact derivation from M-172 and M-173

Use
\[
P=uveq_Aq_Bq_C,\qquad Z=\frac{EFG}{P},\qquad
\Pi_{18}=\Pi_{\mathcal A}\Pi_{\mathcal H}.
\]
M-172 gives
\[
\Pi_{18}=2EFGZ\,(D^2ZW)^2,
\]
so
\[
[\Pi_{18}]=[2EFGZ]=[2P],
\]
because (EFG=PZ). M-173 gives
\[
\left[\frac{\mathcal L_6}{\Pi_{18}}\right]=[NP].
\]
Multiplying squareclasses,
\[
\boxed{
[\mathcal L_6]=[2P][NP]=[2N].
}
\tag{1}
\]
Equivalently, there is a positive rational (s) such that
\[
\mathcal L_6=2N s^2.
\]

This is an all-prime squareclass identity, not merely the odd-prime parity statement of M-107.

## 3. Independent direct derivation from M-161

M-161 already proves
\[
\mathcal L_6=\frac{(ABCD)^3}{P^4}.
\]
Since (P^4) is a square and every squareclass has exponent two,
\[
[\mathcal L_6]=[ABCD].
\]
By (N=\operatorname{sf}(ABCD/2)), one has ([ABCD]=[2N]). This recovers (1) without using M-172 or M-173.

Thus the two routes agree:
\[
\underbrace{\text{M-161 direct product formula}}_{\mathcal L_6=(ABCD)^3/P^4}
\quad\Longrightarrow\quad [\mathcal L_6]=[2N],
\]
and
\[
\underbrace{\text{M-172 eighteen-network class}}_{[\Pi_{18}]=[2P]}
\quad+\quad
\underbrace{\text{M-173 quotient class}}_{[\mathcal L_6/\Pi_{18}]=[NP]}
\quad\Longrightarrow\quad [\mathcal L_6]=[2N].
\]

The latter route explains *how* the six-leg squareclass is split across the two nine-object networks: the eighteen-object product carries ([2P]), while the quotient carries ([NP]); the atom class (P) cancels.

## 4. Primewise meaning, including the 2-adic bit

For every odd prime (p\mid N_{\rm odd}), M-173 identifies
\[
v_p(\mathcal L_6)-v_p(\Pi_{18})
\equiv \lambda_p\pmod2,
\]
where (\lambda_p) is the unique largest endpoint valuation in the physical support. M-172 gives the eighteen-network parity as the smaller endpoint valuation on a two-coordinate atom and zero on singleton support. These complementary endpoint parities are consistent with the M-83 valuation-leader star and M-107 odd six-leg parity.

At (p=2), all six physical atoms except (e=\gcd(B,C)) are odd, and (v_2(P)=\min(v_2(B),v_2(C))). But the cleanest full conclusion follows from (1):
\[
\boxed{v_2(\mathcal L_6)\equiv v_2(2N)
\equiv v_2(B)+v_2(C)\equiv v_2(B)+v_2(C)\pmod2.}
\]
Since exactly one edge is odd and the other two are even, this is the parity of the sum of the two even-edge valuations. Equivalently, if (b=v_2(B)), (c=v_2(C)), then
\[
v_2(\mathcal L_6)\equiv b+c\pmod2.
\]
This is the 2-adic component of the all-prime squareclass ([2N]). It is not an extra theorem beyond M-161; it makes explicit the part not covered by M-107's odd-prime statement.

## 5. False-positive / novelty audit

The pattern is **arithmetically real**: the exact M-172 and M-173 cross-network formulas multiply to the physical squarefree class ([2N]). But calling this a new theorem would be a false positive, because M-161's explicit formula for \(\mathcal L_6\) gives the same squareclass in one line.

The appropriate repository classification is therefore:
- exact identity: **proved**;
- cross-network interpretation: **proved**;
- independent theorem/obstruction: **no**;
- new M-number: **not assigned**;
- useful role: consistency check, redundancy audit, and explicit all-prime completion of the M-107 odd-prime parity statement.

No inference that (N) is square, that \(\mathcal L_6\) is square, or that a perfect cuboid is impossible is valid.

## 6. Literature check

A targeted web search used the exact themes “perfect cuboid six normalized matching triangle legs product squareclass”, “primitive triangle areas and hypotenuses product squareclass”, and the quarter-character/even-edge valuation connection. It did not locate the specific identity \([\mathcal L_6]=[2N]\), nor the M-172/M-173 decomposition of its squareclass.

The inspected literature gives adjacent ingredients, not this normalization:
- Tim S. Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), on divisibility restrictions among the seven segment lengths: https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf
- Thomas A. Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, on modulo-125 divisibility constraints and a product divisibility corollary: https://math.colgate.edu/~integers/r3/r3.pdf
- Jaap Top and Noriko Yui, *Congruent Number Problems and Their Variants* (2008), on congruent-number elliptic curves and rational cuboid variants: https://library2.msri.org/books/Book44/files/19yui.pdf
- The standard primitive-Pythagorean-triangle and area literature supplies the Euclid parametrization and individual-triangle facts, not the six-leg/eighteen-object product identity.

The literature search therefore supplied no external answer. The repository itself supplies the answer, and its own M-161 theorem shows the answer was already implicit. This is a targeted search, not an exhaustive priority review.

## 7. Crosslinks and scope

- M-83: physical valuation-leader star.
- M-107/M-112: six normalized matching-leg valuation parity and stronger divisibility.
- M-161: direct six-leg product formula and six-leg/nine-hypotenuse quotient.
- M-172: eighteen-triangle aggregate squareclass and endpoint-minimum valuation law.
- M-173: six-leg/eighteen-triangle quotient and valuation-leader parity.
- M-174: two-adic completion using the individual quarter-character coordinate.

The identity assumes only a hypothetical primitive positive perfect cuboid with integral face and body diagonals. It does not use E1, Kummer rank, or Smith rank, and proves no existence or nonexistence result.
