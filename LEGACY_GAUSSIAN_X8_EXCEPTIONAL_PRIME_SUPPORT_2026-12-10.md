# Exceptional-prime support in the modular X(8) twist coordinates

**Claim:** M-102  
**Date:** 2026-12-10  
**Status:** exact support-intersection corollary of M-75, M-92, M-98, M-100, and M-101. This is a relabeling and refinement of existing prime-support theorems, not a new obstruction.

## 1. The modular twist matching windows

M-101 gives
\[
(d_1,d_2,d_3)=(2c_1,c_3,c_2)
\]
and, from M-97,
\[
d_1\sim\{e,q_A\},\qquad
d_2\sim\{u,q_B\},\qquad
d_3\sim\{v,q_C\},
\]
where \(\sim\) records the physical atom support of the corresponding squareclass. The factor 2 in \(d_1\) is irrelevant to odd-prime valuation support, though not to odd-prime local unit squareclasses.

The fifth-factor weighted sums are
\[
K_{UV}^{\pm}=VE\pm UG.
\]
M-92 proves that if an odd prime \(p=3\) or \(5\) divides either weighted sum, then \(p\mid B\). Thus its physical atom support, if it lies in one of the six atoms, is restricted to the B-star
\[
\mathcal S_B=\{v,e,q_B\}.
\]

## 2. The 5-adic transversal in modular coordinates

M-75 proves that exactly one of the six physical atoms contains 5 for every primitive Euler brick. If 5 also divides a fifth-factor weighted sum, M-92 forces \(5\mid B\), so the unique 5-atom lies in \(\{v,e,q_B\}\).

Intersecting this B-star with the three modular twist matching windows gives
\[
\{e,q_A\}\cap\mathcal S_B=\{e\},\quad
\{u,q_B\}\cap\mathcal S_B=\{q_B\},\quad
\{v,q_C\}\cap\mathcal S_B=\{v\}.
\]
Therefore the unique 5-atom selects exactly one modular twist coordinate:
\[
d_1\leftrightarrow e,\qquad
d_2\leftrightarrow q_B,\qquad
d_3\leftrightarrow v.
\]

M-100 expresses the quarter-character classes as
\[
([W_A],[W_B],[W_C])=(d_2d_3,d_1d_3,2d_1d_2).
\]
Since 2 is a 5-adic unit, the 5-adic valuation-parity support in the W-triple is the pairwise-product incidence pattern:

| Unique 5-atom | Modular twist carrying 5 | W-classes with odd 5-valuation |
|---|---|---|
| \(e\) | \(d_1\) | \(W_B,W_C\) |
| \(q_B\) | \(d_2\) | \(W_A,W_C\) |
| \(v\) | \(d_3\) | \(W_A,W_B\) |

So a 5-divisor shared by a weighted sum and the modular twist system produces a two-of-three signature in the quarter-character triple. This is an exact support statement; it does not force the weighted sum to be divisible by 5.

## 3. The 3-adic refinement

Every prime divisor of \(q_A,q_B,q_C\) is \(1\bmod4\), so 3 divides none of the q-atoms. Thus the three modular twist support windows reduce at 3 to
\[
d_1:\{e\},\qquad d_2:\{u\},\qquad d_3:\{v\}.
\]

If 3 divides a fifth-factor weighted sum, M-92 forces \(3\mid B\). If the same 3 also occurs in one of the modular twist classes, it cannot occur through \(u\): \(3\mid u=\gcd(A,C)\) and \(3\mid B\) would also imply \(3\mid v=\gcd(A,B)\), contradicting pairwise coprimality of \(u,v\). Hence the only shared channels are
\[
d_1/e\qquad\text{or}\qquad d_3/v.
\]
The \(d_2/u\) channel is excluded.

In terms of quarter-character support, conditional on such a shared 3-divisor:
- the \(e\) channel (\(d_1\)) appears in \(W_B,W_C\);
- the \(v\) channel (\(d_3\)) appears in \(W_A,W_B\).

No claim is made that every 3-divisor of a weighted sum belongs to any of the six atoms; it may divide \(B\) without occurring in a matching class.

## 4. Why the modular coordinates sharpen the graph picture

The B-star \(\{v,e,q_B\}\) is a transversal of the three opposite-edge matchings. M-101 relabels those matchings as the modular \(X(8)\) twists \(d_1,d_2,d_3\). M-100 then applies the same \(K_3\) pairwise-product operator to produce the quarter-character classes. Thus the exceptional-prime support pattern passes through a three-step coordinate chain:
\[
\text{physical B-star atom}
\longrightarrow
\text{one modular twist }d_i
\longrightarrow
\text{the two quarter-character products containing }d_i.
\]

This gives a uniform interpretation of the 5-adic two-of-three table and the two possible 3-adic overlap channels.

## 5. Limits

- The 5-adic conclusion is conditional on 5 dividing a fifth-factor weighted sum; M-75 alone only says one atom contains 5.
- The 3-adic conclusion is conditional on a common divisor of a weighted sum and a modular twist class; M-92 alone only forces \(3\mid B\).
- The factor 2 in \(d_1\) and \(W_C\) is a unit at odd primes, so it does not affect valuation-parity support. It can still affect the full local squareclass via its unit residue.
- No valuation equality, Kummer sign, Selmer condition, E1 contradiction, or nonexistence result follows.

## 6. Crosslinks

- M-75 — unique 5-divisible physical gcd atom.
- M-92 — fifth-factor weighted-sum support.
- M-98 — B-star transversal of legacy twist matchings.
- M-100 — quarter-character normal form.
- M-101 — exact modular \(X(8)\) parameter/twist identification.
- [M-102 source note](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md).


## E1 normalization consequence (M-103)

The modular-channel table also sharpens the E1 normalization support: for 5 dividing a weighted sum, \(e/d_1\) and \(v/d_3\) give equal E1 support \(000\) or \(111\), while \(q_B/d_2\) gives \(010\). At 3, all three E1 normalization gcds have equal valuation because the q-atoms are 3-units. See [M-103](LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md).


## 7. Exact atom identity (M-105)

The \(q_A,q_B,q_C\) appearing here are simultaneously the E1 cross-gcds and the physical K4 body-diagonal atoms, by M-105. Thus the B-star support and E1 normalization support are being intersected on identical integers, not merely similarly named quantities. See [M-105](E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md).
