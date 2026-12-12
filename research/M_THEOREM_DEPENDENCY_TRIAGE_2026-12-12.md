# M-theorem dependency triage: what is structural, what is derived, and what is still live

**Date:** 2026-12-12  
**Status:** preliminary dependency audit of the main cross-network and E1-local families. This is a mathematical triage, not a verification of every M-claim or every proof file. The purpose is to distinguish independent input from consequences and repackaging.

## Executive verdict

The M-number is an index, not an independence certificate. The inspected sequence contains a small number of foundational structural results, a larger number of exact synthesis theorems, and several useful no-go audits showing that a tempting global obstruction is actually automatic. It would be misleading to regard M-116 through M-187 as scores of independent restrictions.

That does **not** mean the work is wasted. The strongest value is the construction of a common arithmetic language in which different networks can be compared. But the current bottleneck is not a shortage of identities: it is the absence of a global compatibility theorem that forces a still-undetermined unit/character or Selmer condition.

## 1. Core cross-network spine

### Foundational inputs

- **M-83 / M-114:** physical valuation support and the four-star decoder. These encode which physical gcd atom supports a prime and, in the weighted version, recover endpoint valuations. They are upstream data, not consequences of the later hypotenuse products.
- **M-116:** the three matching-derived primitive hypotenuses satisfy
  \[
  h_Ah_Bh_C=Z^2,\qquad
  h_A=x_Ex_F,\ h_B=x_Ex_G, h_C=x_Fx_G.
  \]
  This is a genuine cross-matching square-product identity with an explicit integer square root. It is a base theorem for the matching network.
- **M-117:** composes the four-star support decoder with the three primitive body Gaussian triangles. Its active-orientation table and gcd lattice
  \[
  H_AH_BH_C=D^2T,qquad T=D/(q_Aq_Bq_C)
  \]
  are a real interface between physical support and Gaussian representations. The pairwise/triple gcd formulas themselves follow immediately from the pairwise-coprime q-atoms dividing D; the nontrivial content is the support/activation dictionary.
- **M-123 / M-124:** face/body and matching/face gcd matrices, respectively. These are structural matrix descriptions, but their entries are largely controlled by the same atom and x-coordinate factorization. They are important inputs to later energy identities, not independent new restrictions at every entry.

### Immediate composites

- **M-118 is a consequence of M-116 and M-117**:
  \[
  h_Ah_Bh_CH_AH_BH_C=(DZ)^2T.
  \]
  Its squareclass conclusion is exactly the residual class [T]. It is a useful cross-network theorem, but it contributes no independent hypothesis beyond its two inputs.
- **M-119 is a synthesis of M-116, M-117, and the physical support decoder.** It repackages their prime-incidence information into a six-triangle diagonal-prime statement. Useful as a decoder, not a new independent source of arithmetic constraints.
- **M-121** adds the face block to the matching/body blocks:
  \[
  F_AF_BF_C=QZ,\quad H_AH_BH_C=D^2T,\quad h_Ah_Bh_C=Z^2,
  \]
  hence the nine-hypotenuse cube product \((DZ)^3\). The cube identity is a clean three-block synthesis. Its primewise compensation statement is useful, but the product identity is forced by the three block factorizations.
- **M-125** is the aggregate of the M-123/M-124 cross-network gcd matrices and the within-network gcd products. Its 36-pair energy identity is exact and informative, but it is downstream bookkeeping of already-known gcd entries, not a fresh independent obstruction.
- **M-139/M-140 and M-142 onward:** these build valuation spectra, higher gcd energies, and area products from the same nine-triangle architecture. They can reveal refined prime thresholds and detect multiplicity profiles, but identities obtained by multiplying or quotienting these aggregate formulas should be treated as derived crosswalks unless they impose a genuinely new condition.
- **M-159/M-172 and the eighteen-object identities:** the dependency map explicitly records that M-172 transfers from M-159 using an exact square quotient and existing product identities. This is redundancy/closure, not an additional constraint.

## 2. E1 / Kummer branch: which results actually add information?

- **M-179:** five of the six genus-five half-Kummer sum-edge squareclasses are fixed by the physical atoms; only the exceptional [E+G] coordinate remains free. This is a genuine reduction in the number of unknown local coordinates. It is not an obstruction by itself.
- **M-180:** gives a primewise sign selector for the fifth-half weighted factors K+ and K-. It refines an aggregate parity statement, but the selected factors are not yet the E1 Brahmagupta roots.
- **M-181 / M-183:** impose local residue/square conditions on the two normalized E1 roots at primes dividing N. M-183 is the complete local case split, including shared primes with Q. These are real necessary local conditions and eliminate many bounded Master-Hits, but they do not exclude all possibilities.
- **M-182:** establishes that the fifth Kummer valuation-parity vector is exactly the affine image of the old four-quotient state from M-91. This is an explicit redundancy result: the fifth valuation parity does not add independent Kummer rank.
- **M-184 / M-186 / M-187:** the Hilbert reciprocity programme is now audited through the coprime and common-prime cases. The apparent global correction cancels: in the exceptional common-prime case E1 itself forces the exponent even. Thus this particular Hilbert pairing yields no new obstruction. This is not wasted work; it closes a tempting route and prevents false accumulation of constraints.

## 3. The actual independent bottlenecks

After removing the obvious dependency edges, the following are the live gaps in the inspected families:

1. **The residual body content T.** M-118 isolates [T] as the only possible nonsquare contribution to the six-hypotenuse product, but nothing in M-116–M-125 forces T to be square or nonsquare.
2. **The exceptional Kummer coordinate [E+G].** M-179 fixes the other five coordinates. The remaining coordinate needs a global Selmer/height relation, not another local parity table.
3. **The unit-character bridge.** M-181/M-183 give local square conditions on E1 roots; M-180/M-182 describe fifth-Kummer routing. The missing relation is at the unit/residue-character level, not at the already-identified valuation-parity level.
4. **Global realization.** Several local families are explicitly compatible over Q_p. Any successful argument must use simultaneous global arithmetic (a global height, a Selmer obstruction, a reciprocity law that does not collapse to a known congruence, or a genuine descent), not a single-prime exclusion.
5. **The quarter-triangle branch:** its remaining rational-square condition is a separate global Diophantine problem. It should not be conflated with the M-116–M-187 E1/cuboid network unless an explicit map between their parameter spaces is proved.

## 4. What I would retain as the compact core

For future work, I would keep the following as the minimal working dependency spine:

\[
\boxed{\text{physical support decoder (M-83/M-114)}
\to \text{M-116 matching square product}
\to \text{M-117 body activation}
\to \text{M-123/M-124 gcd matrices}
\to \text{M-121/M-125 aggregate identities}.}
\]

For E1, append:

\[
\boxed{\text{M-179 five fixed coordinates}
\to \text{M-181/M-183 root-local conditions}
\to \text{unit-character/Selmer bridge (open)}.}
\]

M-118 and M-119 are valuable named summaries of the first spine, but should not be counted as independent extra constraints. M-182 and M-187 are especially important as *negative dependency results*: they establish that two apparently promising sources of extra rank/reciprocity are already explained by earlier structure.

## 5. Research direction implied by the audit

Do not generate more aggregate products or another valuation-incidence theorem unless it changes one of the live unknowns above.

The highest-leverage next target is to make the M-179 exceptional coordinate and the M-183 local root characters meet in a single global object. Concretely, seek a global pairing or descent whose local terms are the actual unit characters of the normalized E1 roots at primes dividing NQ, while its other side is the exceptional [E+G] Kummer coordinate or a height on the relevant genus-five/elliptic cover.

A pairing that reduces to the mod-8 identity, or a fifth Kummer vector that is only an affine image of M-91, should be rejected as redundant. The target is a relation that is not determined by the existing valuation vectors and whose global product is forced to be nontrivial or impossible.

**Bottom line:** the repository is not a pile of 187 independent obstructions. It is a smaller set of structural inputs with a substantial amount of exact and sometimes genuinely useful synthesis around them. The work has clarified the arithmetic architecture; it has not yet crossed the global-to-local gap needed for E1 or perfect-cuboid nonexistence.
