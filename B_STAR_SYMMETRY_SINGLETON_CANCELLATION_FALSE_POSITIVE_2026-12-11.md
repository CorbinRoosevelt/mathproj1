# M-170 — the B-star symmetry does not synchronize the singleton cancellation character

**Date:** 2026-12-11  
**Type:** cross-theorem false-positive audit.  
**Status:** exact logical distinction, conditional on the local table and geometric action recorded in M-166/M-168. It does not prove global realizability of the exceptional local state.

## 1. Main-branch scan and the apparent pattern

I scanned the main-branch theorem map from the foundational physical-atom and F2/Kummer families (M-75–M-84), through the genus-five local fingerprint and its later crosswalks (M-27–M-34, M-46, M-78, M-165–M-168), and compared these with the nine-triangle, valuation, area-energy, and E1 families (M-116–M-169). The scan is not a re-proof of every component; it looks for a coordinate or symmetry appearing in separate theorem families without an explicit bridge.

A particularly tempting seam occurs between:

- **M-166:** a singleton-(B) prime has zero parity in all six physical gcd atoms, but may have a nonzero exceptional sum-form bit
  [
  eta_B=v_p(E+G)pmod2.
  ]
  This defeats any uniform linear map from the six atom parities alone to the six sum parities.
- **M-168:** the symmetric permutation of genus-five parameters (U,V,W) matches the (S_3) point stabilizer in the geometric (S_4)-action on the cuboid surface. It permutes the three B-star triangle labels and the three complementary edges of the second K4, and the four-quotient Kummer map is equivariant.

The seeming pattern is that an (S_3)-symmetry might move the exceptional (E+G) cancellation among the complementary edges and thereby force the three corresponding cancellation parities to agree, perhaps closing the atom-to-sum gap left by M-166.

**Question.** Does the (S_3)-equivariance in M-168 force the singleton-(B) exceptional parity (v_p(E+G)mod2) to synchronize with the parities on the other two complementary sum edges (or otherwise determine it), once the same physical prime-support stratum is transported around the B-star?

## 2. Answer: no; this is a symmetry-versus-fixed-point false positive

The equivariance statement has the form
[
kappa(gcdot P)=gcdotkappa(P),
]
where (P) is a point/fiber datum and (gin S_3). It does **not** say
[
kappa(P)=gcdotkappa(P).
]
The latter would require (P) to be fixed by the relevant group element (or an independently proved invariant arithmetic condition). M-168 establishes an action on the family and on incidence labels; it does not establish that a given positive integral cuboid, or a given prime-local valuation state attached to it, is fixed by this (S_3).

Consequently, equivariance transports a local state to the corresponding state on the relabelled/automorphic point. It does not impose equality among the coordinates of the original state's Kummer vector. In particular, it supplies no equation setting (eta_B) equal to the two other complementary-edge bits at the same prime.

There is a second, independent scope obstruction. The (S_4) action used in M-168 is the **geometric** automorphism action on the projective cuboid surface. The Stoll–Testa generators include transformations involving (i), and the full geometric action is not shown to preserve the positive-real integral chart or the primitive integer normalization used by M-28. A geometric orbit relation therefore cannot silently be read as an arithmetic invariance of the same positive integral cuboid.

This is not a counterexample to a stronger arithmetic synchronization theorem: M-166's exceptional (eta_B=1) remains a locally permitted state, not a demonstrated prime on a global perfect cuboid. The conclusion is narrower and exact: M-168's equivariance alone does not constrain that bit.

## 3. Why the apparent pattern arose

The two results act on different levels:

| Result | What is acted on | What is actually fixed |
|---|---|---|
| M-166 | Prime-local support and valuation-parity coordinates | The singleton-(B) atom vector is zero; the exceptional sum bit is additional data |
| M-168 | Geometric points/fibers and incidence labels | The B-star label is fixed; the other three labels are permuted; the Kummer map commutes with this permutation |

Fixing the B-star **label** is not fixing an arithmetic **point** in that fiber. Likewise, invariance of the all-six Kummer kernel is not invariance of each six-coordinate Kummer vector. The common-twist kernel and the missing local cancellation character remain distinct issues.

## 4. Literature check

The targeted literature search found the geometric symmetry input but no arithmetic synchronization result:

- Stoll–Testa, *The surface parametrizing cuboids*, explicitly describe the geometric automorphism group and the permutation action on the cuboid equations. Their paper also exhibits transformations beyond ordinary permutations of positive edge labels; see the automorphism discussion and the rank-three quadrics. [Source](https://mathe2.uni-bayreuth.de/stoll/papers/Cuboidi.pdf). The paper's automorphism computation supports the geometric action, not a fixed-point condition on a positive integral cuboid.
- Cipollini, *Elimination of René Peschmann's 968 Remaining Hard Fibers*, uses the symmetric genus-five master-fiber curve and its elliptic quotients. [Source](https://arxiv.org/abs/2609.14526). The inspected account supplies the symmetric curve and Kummer framework, not a theorem forcing equality of the singleton cancellation valuations under the geometric (S_3).
- The local exceptional bit and its atom-only linear-map obstruction are already derived internally in M-28/M-166; no external result is needed for that negative linear-algebra conclusion.

No inspected source gives the proposed same-point parity synchronization. More importantly, the proposed implication is not a consequence of equivariance as a matter of logic. This is a targeted literature review, not an exhaustive priority search.

## 5. Research consequence and next legitimate question

M-168 remains a valid incidence-level crosswalk, but it cannot be used as the missing M-166 atom-to-sum map. A viable strengthening would need one of the following, proved rather than assumed:

1. an arithmetic (S_3)-stable subfamily in the positive rational/integral chart on which the relevant point is fixed;
2. a global descent condition showing that the local state and its (S_3)-translates must coincide as the same arithmetic point; or
3. a direct relation among the three complementary sum valuations derived from the cuboid equations and the simultaneous four-quotient Kummer image, without appealing to symmetry alone.

Until such an input exists, (eta_B) must remain an extra local coordinate. This is a false-positive pattern, not a new obstruction.

## 6. Scope

This note records a negative cross-theorem inference audit. It proves no new restriction on a hypothetical perfect cuboid, does not show (eta_B=1) globally realizable, and does not prove E1 or nonexistence.

\square
