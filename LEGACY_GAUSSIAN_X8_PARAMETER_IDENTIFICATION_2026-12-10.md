# The legacy Gaussian parameter is exactly the modular X(8) parameter

**Claim:** M-101  
**Date:** 2026-12-10  
**Status:** exact identity of parameters and twist squareclasses after embedding the rational legacy classes into \(\mathbb Q(i)^\*/\mathbb Q(i)^{\*2}\). This is a cross-program coordinate identification, not an identification of the underlying descent curves.

## 1. The two parameters are identical

The legacy Gaussian model uses
\[
s=\frac{B+iC}{D-A}.
\]
The modular \(X(8)\) crosswalk uses, in the same cuboid labeling,
\[
\xi=\frac{A+D}{B-iC}.
\]
Since
\[
(D-A)(D+A)=D^2-A^2=B^2+C^2=(B+iC)(B-iC),
\]
we have the exact identity
\[
\boxed{s=\frac{D+A}{B-iC}=\xi.}
\tag{1}
\]
No squareclass manipulation or local assumption is needed beyond the cuboid equation and nonzero denominators.

## 2. Exact dictionary between the twist triples

The legacy model defines rational squareclasses by
\[
s=c_1\alpha^2,\qquad
s^2+1=c_2\beta^2,\qquad
s^2-1=c_3\gamma^2.
\]
The modular \(X(8)\) crosswalk defines
\[
d_1=[2\xi],\qquad d_2=[\xi^2-1],\qquad d_3=[\xi^2+1]
\]
in \(\mathbb Q(i)^\*/\mathbb Q(i)^{\*2}\). Using \(\xi=s\), the exact class dictionary is
\[
\boxed{d_1=2c_1,\qquad d_2=c_3,\qquad d_3=c_2.}
\tag{2}
\]
Here the positive rational classes \(c_i\) are mapped into the Gaussian squareclass group. The factor 2 is not discarded: it is a genuine global squareclass and may be a nonsquare unit at odd local primes.

Combining (2) with M-97's physical atom formula gives
\[
\boxed{(d_1,d_2,d_3)=
(2^{1+\epsilon}Z,\ X,\ Y),}
\]
where
\[
X=[uq_B],\quad Y=[vq_C],\quad Z=[eq_A],\qquad
\epsilon=\mathbf1_{v_2(B)<v_2(C)}.
\]
Thus the modular \(X(8)\) twists are explicitly allocated to the three physical opposite-edge matchings.

## 3. The quarter-character products in modular coordinates

M-100 gives
\[
([W_A],[W_B],[W_C])
=(c_2c_3,2c_1c_2,c_1c_3).
\]
Substituting (2) yields the orientation-free modular form
\[
\boxed{
([W_A],[W_B],[W_C])
=(d_2d_3,\ d_1d_3,\ 2d_1d_2).
}
\tag{3}
\]
In particular
\[
[W_AW_BW_C]=[2].
\]
This makes the location of the fixed factor 2 completely explicit in the \(X(8)\) twist ordering: it occurs in the \(W_C\) coordinate. The even-edge valuation branch is absorbed into \(d_1=2^{1+\epsilon}Z\), and cancels from the final quarter-character triple.

For comparison, the derived-triangle gcd classes themselves are
\[
[K_A]=d_2d_3,\qquad
[K_B]=2^{1+\epsilon}d_1d_3,\qquad
[K_C]=2^{1+\epsilon}d_1d_2.
\]
The quarter-character square/twice-square rules remove the branch-dependent factors from \(K_B,K_C\), leaving exactly (3).

## 4. Why this is a meaningful crosslink

This identifies the same parameter \(s=\xi\) across:
1. the legacy Gaussian twist descent;
2. the modular \(X(8)\) three-twist description;
3. the physical six-atom opposite-edge classes through M-97;
4. the derived-triangle quarter-character products through M-100.

The modular twist classes \(d_i\) are therefore not merely analogous to the legacy coefficients: they are the same squareclasses, in a different order and with the explicit factor 2 in \(d_1\).

## 5. Limits

- The statement identifies the parameter and the three squareclass coefficients only.
- It does not identify the legacy genus-17 twist-cover family with \(X(8)\), nor does it construct a morphism between their covering curves.
- It does not identify Jacobians, Selmer groups, local conditions, or Chabauty sets.
- The \(X(8)\) twist definitions are imported from the source-inspected yachi Lean files summarized in [LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md](LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md); that external project has not been rebuilt in this repository.
- No E1 contradiction or perfect-cuboid nonexistence follows.

## 6. Crosslinks

- [M-97 full legacy Gaussian twist dictionary](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md).
- [M-99 common K3 matching interface](LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md).
- [M-100 quarter-character normal form](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).
- [Modular X(8) / Gaussian character literature crosswalk](LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md).
- [Opposite-edge quotient](OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md).
- [research/claims.json](research/claims.json), claim M-101.


## 7. Exceptional-prime support (M-102)

M-102 translates the B-star and the 3/5 weighted-sum support into the modular twist windows \(d_1\sim\{e,q_A\}\), \(d_2\sim\{u,q_B\}\), \(d_3\sim\{v,q_C\}\). For 5, the unique B-star atom selects one modular twist and hence exactly two quarter-character products; at 3, only the \(d_1/e\) and \(d_3/v\) channels can overlap. See [M-102](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md).


## 8. Exact E1/K4 atom identity (M-105)

The \(q_A,q_B,q_C\) in the modular twist windows are exactly the physical K4 body-diagonal gcds: \(\gcd(A,G)=\gcd(A,D)\), \(\gcd(B,F)=\gcd(B,D)\), \(\gcd(C,E)=\gcd(C,D)\). Hence the matching windows used in M-101/M-102 are literally the same integer atoms as the E1 normalization factors. See [M-105](E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md).
