# Main-branch cross-theorem scan: eighteen-object character is already accounted for

**Date:** 2026-12-11  
**Scope:** ledger-level scan of the active M-claims on `main` (127 claim records in `research/claims.json`), with targeted inspection of the early physical/K4, quarter-character, Gaussian/E1, matching-triangle, nine-triangle, and eighteen-triangle theorem families. This is a scan log, not a new M-claim.

## 1. The question raised by the scan

The early theorems M-75–M-100 describe six pairwise-coprime physical gcd atoms and their F2/quarter-character encodings. The later theorems M-139, M-142, M-159, and M-172 describe the nine primitive hypotenuses, nine primitive areas, their higher gcd energy, and the eighteen-object aggregate.

A natural apparent pattern is:

> **Question.** Does the product of all eighteen primitive triangle objects carry an additional squareclass character beyond the six physical atom parities, or is it just another realization of the total six-atom character?

This was the strongest candidate encountered in this scan because it links the earliest physical-support layer directly to the latest aggregate geometry.

## 2. Exact answer

Let
[
P=uveq_Aq_Bq_C,qquad Z=EFG/P,
]
and let (Pi_A), (Pi_H) denote respectively the products of the nine primitive areas and the nine primitive hypotenuses. Put (Pi_{18}=Pi_APi_H). The established identities are
[
Pi_A=2DEFG,W^2,qquad
Pi_H=(DZ)^3,qquad EFG=PZ.
]
Consequently
[
Pi_{18}=2EFGZ(D^2ZW)^2
        =2PZ^2(D^2ZW)^2,
]
so
[
oxed{[Pi_{18}]=[2P].}
]

The comparison with the nine-area / three-fold hypotenuse-gcd-energy aggregate is even sharper. If
[
mathfrak G_3=DZ,R^8Delta^2
]
is the M-140 three-fold gcd energy, then
[
rac{Pi_{18}}{Pi_Amathfrak G_3}
=rac{(DZ)^3}{DZ,R^8Delta^2}
=oxed{left(rac{DZ}{R^4Delta}ight)^2}.
]
Thus the two aggregates differ by an explicit rational square and both have squareclass ([2P]).

In the early F2 language, because the six atoms are pairwise coprime, the odd-prime parity of (P) is the sum of their six parity coordinates. The eighteen-object product therefore reads only this one scalar functional of the six-bit atom vector. It does not add a seventh independent observation to M-77's six-observation decoder.

## 3. Is this an unaccounted-for theorem pattern?

**No: it is a real identity, but not an unaccounted-for result.** The main branch already records it in:

- `EIGHTEEN_TRIANGLE_PHYSICAL_ATOM_SQUARECLASS_REDUNDANCY_CROSSWALK_2026-12-11.md`, which states the question, the common class ([2P]), the exact square quotient, and the F2 interpretation;
- M-172, which proves the eighteen-object product and its local endpoint-minimum valuation law;
- M-159/M-160, which independently tie the area/three-fold-energy aggregate to the same physical atom character.

The scan therefore produces a **false positive for novelty/independence**, not a false mathematical pattern. It independently rediscovers a crosswalk already present on `main`. No new M-number is warranted, and duplicating the theorem would make the repository less clear.

Other candidate cross-era links encountered in the ledger are likewise already separated into explicit notes: M-94's physical/genus-five K3 incidence intertwining and its common-twist limitation; M-100/M-160/M-162/M-174's quarter-character comparisons; M-161/M-173/M-175's product and valuation-leader quotients; and the M-142/M-171 area-content versus balanced-overlap coprimality audits. These were treated as existing dependencies/crosswalks, not promoted to new theorems.

## 4. Literature check

A targeted web search for the specific cuboid statement—squareclass of the product of the nine normalized primitive areas and nine normalized primitive hypotenuses, compared with the six physical gcd atoms—did not return an equivalent published result.

The located sources establish adjacent material rather than this normalized eighteen-object identity:

- Plick, *A New Constraint on Perfect Cuboids*, `Integers` 17 (2017), A3, gives a modulo-(125) divisibility alternative and a product-divisibility consequence for the seven original segment lengths, not the eighteen normalized triangle objects: https://math.colgate.edu/~integers/r3/r3.pdf
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), treats prime restrictions on the seven cuboid lengths: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Korec, *Lower Bounds for Perfect Rational Cuboids*, `Mathematica Slovaca` 42 (1992), 565–582, develops body-diagonal prime restrictions: https://dml.cz/handle/10338.dmlcz/132903
- Leech, *A Remark on Rational Cuboids*, `Canadian Mathematical Bulletin` 24 (1981), 377–378, concerns rational-cuboid constructions and simultaneous quadratic conditions: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/26C1C29173FCB3E94C343C4ED8669FB3/S0008439500063608a.pdf

The web search did not supply an external proof or an equivalent formula. The answer above is obtained internally by exact multiplication of the already-proved identities. The literature conclusion is only that no equivalent statement was located in this targeted search; it is not an absolute priority claim.

## 5. Research consequence and limits

- The aggregate squareclass is exactly ([2P]), not a new character.
- M-77 still contains more information: it reconstructs all six atom parity coordinates, while (Pi_{18}) records only their total.
- The identity does not show (P) is square, does not identify the physical six-bit vector with the genus-five Kummer common-twist kernel, and does not prove E1 or perfect-cuboid nonexistence.
- The local M-172 formula (6\max(r,s)+\min(r,s)) is compatible with the same conclusion: its parity on a two-vertex atom is the smaller endpoint valuation, i.e. the atom valuation modulo two; singleton support contributes an even exponent.

**Disposition:** recorded scan result; existing crosswalk is the canonical mathematical record. No new M-number and no duplicated theorem file.
