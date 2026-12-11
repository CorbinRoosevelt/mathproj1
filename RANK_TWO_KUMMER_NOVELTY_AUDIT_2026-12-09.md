# Novelty audit: corrected rank-two Kummer conditions

**Date:** 2026-12-09  
**Branch:** \`research/internet-update-2026-12-09\`

## Verdict

The corrected two-squareclass table in \`RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md\` is algebraically correct under the stated Kummer convention, but **we do not currently have grounds to claim it is new mathematics**.

The ingredients are standard:
1. the cuboid-to-congruent-number-curve correspondence and the positive compatibility surface;
2. the standard 2-descent/Kummer map for \(Y^2=X(X-N)(X+N)\);
3. reduction of a primitive integral relation modulo \(2E_N(\mathbb Q)\);
4. multiplication of the Kummer coordinate identities and use of \(N\eta_i^2=t_i(1-t_i^2)\).

The exact table may be a useful cleaned-up formulation of the rank-two parity alternatives, but it is a direct calculation from those ingredients. A targeted web search found no indexed source displaying this exact table, but absence from search results is not a novelty proof.

## Relevant prior work and overlap

- Paulsen–West (2022) established the elliptic-curve encoding and compatibility relation.
- Asiryan, arXiv:2610.10643 (2026), proves that the three configuration points generate a subgroup of rank at least two. The rank-one obstruction is not ours.
- Asiryan, arXiv:2609.38650 (2026), proves finiteness of cuboid configurations for each fixed squarefree invariant \(N\), without a rank restriction, using the compatibility surface, exclusion of positive-dimensional real abelian cosets, and quantitative Mordell–Lang. This already treats the full compatibility surface at the level of finiteness, though it does not prove emptiness.
- The public Lean project \`yachi/lean-playground\` contains substantial Kummer and cuboid-coordinate formalization. Its existence further reduces the novelty of isolated Kummer identities.

## Our exact contributions, stated conservatively

1. We identified and corrected a wrong coordinate conversion in our earlier rank-two audit. The actual Weierstrass abscissa is \(X=N(1+t)/(1-t)\), not \(-Nt\).
2. We recomputed the resulting Kummer classes and reduced the primitive-relation parity condition to two squareclasses for each possible odd-index set and each possible torsion sum \(O\) or \((N,0)\).
3. We supplied explicit rational points on \(E_6\) realizing each of the two one-point Kummer torsion classes in the positive \(X>N\) region. These are elementary examples and are not cuboid configurations.

These are useful corrections and diagnostic calculations. We do **not** claim a new theorem, a new obstruction, a new parameterization, or a proof of nonexistence.

## What would qualify as a genuinely new result

A novelty claim should wait until at least one of the following is proved:
- one of the remaining rank-two parity alternatives is excluded using all three points and the compatibility surface;
- the exact primitive relation coefficients are bounded or constrained in a way not implied by the existing rank theorem;
- a new descent or covering reduces a nonempty rank-two branch to a rational-point problem that is completely solved;
- the rank-three case is constrained by a new argument beyond fixed-\(N\) finiteness;
- an unconditional uniform bound is obtained that forces the remaining finite set to be empty.

Until then, label the current work **corrected necessary conditions / audit**, not novel progress toward nonexistence.

## Source pointers

- Asiryan, *On the Rank Condition for Perfect Cuboids*, https://arxiv.org/abs/2610.10643
- Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, https://arxiv.org/abs/2609.38650
- Paulsen and West, *On perfect cuboids and CN-elliptic curves*, Houston J. Math. 48 (2022), 227–240.
- External formalization: https://github.com/yachi/lean-playground
