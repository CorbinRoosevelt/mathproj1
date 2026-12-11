# Perfect-cuboid research repository




- [Odd six-leg product parity constraint](ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md) — M-92: for every odd p|N, the total p-adic valuation across the six normalized legs of the three matching triangles is odd, so their product has gcd exactly N_odd with N_odd. This is a global weighted corollary of M-83, not a nonexistence result.
- [M-92 bounded audit](odd_six_leg_product_parity_audit.py) — checks all singleton and two-vertex valuation supports up to the stated bound.


- [Four-prime equality rigidity](FOUR_PRIME_EQUALITY_RIGIDITY_2026-12-10.md) — M-94: conditional on M-80, if the odd squarefree area class has exactly four prime divisors, the space diagonal must be a pure power of a unique diagonal-spoke prime p congruent to 1 mod 4, and the remaining three primes have one of exactly three K4 edge-support patterns. This rigidifies M-93's sharp incidence case; it does not prove a five-prime lower bound.
- [M-94 support audit](four_prime_equality_rigidity_audit.py) — exhaustive enumeration of the equality-case incidence patterns.


- [Five-prime global lower bound](FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — M-95: assuming M-80's external edge-prime bounds, Korec's published prime-power diagonal exclusion combines with M-93/M-94 to force at least five distinct odd primes in N_odd. This is a conditional global necessary condition, not a nonexistence result.


- [Five-prime global lower bound](FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — M-95: assuming M-80's external edge-prime bounds, Korec's published prime-power diagonal exclusion combines with M-93/M-94 to force at least five distinct odd primes in N_odd. This is a conditional global necessary condition, not a nonexistence result.



## Prior-art review for the global star-divisor constraint
- [Prior-art audit](LITERATURE_PRIOR_ART_GLOBAL_STAR_DIVISOR_2026-12-10.md) — full reads of Roberts (2010) and Plick (2017), comparison with van Luijk's reviewed thesis, and a bounded novelty assessment. Known modular/prime-divisibility ingredients; no exact six-leg endpoint-product identity located. Not a novelty certificate.

## Global star-divisor constraint
- [Global star-divisor constraint](GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md) — packages the branch-independent weighted-star theorem into four pairwise-coprime squarefree factors `N_A, N_B, N_C, N_D`, with `gcd(N_odd, L_XY) = N_X N_Y` for all six normalized matching-triangle legs. Necessary global divisor pattern, not a nonexistence proof.
- [Global star-divisor audit](global_star_divisor_audit.py) — bounded exact regression over singleton and two-vertex valuation supports.


## New global constraints (2026-12-10)
- [M-96: orientation-sensitive inert-prime parity in the fifth elliptic half](EXCEPTIONAL_WEIGHTED_SUM_INERT_PRIME_CONSTRAINT_2026-12-10.md) — odd prime divisors of each normalized face-leg-square difference are 1 or 7 mod 8; on the A-C face, the inert 7-mod-8 parity in the exceptional weighted Kummer pair is exactly the indicator of C>A.
- [Four-prime lower bound for the odd squarefree area class](FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — conditional on the external M-80 edge-prime theorem: at least four distinct odd primes divide N=sf(ABCD/2); M-83 transports those same primes through all three matching-triangle stars.

**Problem status:** the unrestricted perfect-cuboid problem remains open. This repository is a combined research archive, not a claim that every recorded argument is correct or that the conjecture has been resolved.

## Start here

- [Current research status](research/STATUS.md) — active priorities, established results, and open bottlenecks.
- [Claim ledger](research/CLAIM_LEDGER.md) and [machine-readable claims](research/claims.json) — evidence labels and scope for individual claims.
- [Dependency map](research/DEPENDENCY_MAP.md) — proof dependencies and where implications stop.
- [Computation status](research/COMPUTATION_STATUS.md) — code, tests, formalization, and evidence gaps.
- [File catalog](research/FILE_CATALOG.md) — topic index.
- [Literature registry](research/sources.json) — source metadata and provenance.
- [Research protocol](RESEARCH_PROTOCOL.md) — novelty, verification, and evidence standards.
- [Repository connection atlas](REPOSITORY_CONNECTION_ATLAS_2026-12-09.md) — cross-program structural map.

## Research strands now consolidated

### 1. Master-tuple, Kummer, torsion, and congruent-number work
The current crosslinked research includes the six-gcd-atom representation, valuation-leader star, rank-two Kummer and torsion branches, Gaussian factorization, derived-triangle/congruent-number interfaces, and local prime fingerprints. Start with the status and claim ledger above, then follow the linked notes and audits.

### 2. Legacy computational cuboid program (formerly `ccr-92cf07cd-v02ct4`)
- `cuboid/`: Python arithmetic, descent, elliptic-curve, Gaussian, local-solvability, and model code.
- `scripts/`, `tests/`, `data/`: executable research and supporting data.
- `docs/`: chronological and thematic research archive, including verification reports, literature, finite-length routes, and handoffs.
- [Legacy research handoff](RESEARCH_HANDOFF.md).

Requirements and commands for this strand are documented in its legacy handoff and research docs. Its computational results should retain their stated scope and verification status; code presence alone is not a proof certificate.

### 3. Lean project
The Lean/Mathlib scaffold is in `Mathproj/`, with project configuration at the repository root.

## Evidence and preservation policy

- A proved statement, conditional theorem, conjecture, finite computation, heuristic, and open question are not interchangeable. Use the claim ledger and each document's stated scope.
- Preserve original research notes and scripts. Corrections should be additive and explicit; do not silently erase a failed route or superseded argument.
- The former `main`, `ccr`, and `research/internet-update-2026-12-09` histories are retained as merge parents. Divergent versions of files with the same path are preserved under [`_branch_archive/`](_branch_archive/).
- The separate `968-fibers-(Cipollini)` branch is an external project snapshot and is intentionally not folded into this repository's canonical research tree.

## Branch consolidation record

See [BRANCH_CONSOLIDATION_AUDIT_2026-12-10.md](BRANCH_CONSOLIDATION_AUDIT_2026-12-10.md) for the exact merge strategy, preserved branch heads, path-level conflict handling, and post-merge checks.

## New cross-program matrix synthesis

- [M-94: shared triangle-incidence operator](PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md) — the physical derived-triangle and genus-five fifth-factor maps both factor through the same K3 incidence matrix; the arithmetic input map remains open.

- [M-95: legacy Gaussian twist to physical atom class](LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md) — exact (c_1=[s]) formula as (Z=[eq_A]) with a 2-adic unit correction.

- [M-96: shared 3/5 support channel](LEGACY_TWIST_FIFTH_FACTOR_3_5_SUPPORT_INTERSECTION_2026-12-10.md) — the BC atom is the only possible overlap of legacy (c_1) and fifth-factor weighted sums.

- [M-97: full legacy Gaussian twist dictionary](LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md) — all three legacy twist squareclasses match the physical opposite-edge coordinates.

- [M-98: B-star transversal of the legacy twist matchings](LEGACY_TWIST_BSTAR_OPPOSITE_MATCHING_TRANSVERSAL_2026-12-10.md) — one B-star atom (e,v,q_B) from each opposite pair.

- [M-99: common K3 matching interface](LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md) — the legacy twist triple is a third coordinate chart on the shared three-coordinate interface.

- [M-100: quarter-character normal form](LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md) — the three quarter-character products are fixed pairwise products of the legacy Gaussian twists, with a middle factor of 2.

- [M-101: legacy Gaussian = modular X(8) parameter](LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md) — exact parameter equality and explicit modular/physical twist-class dictionary.

- [M-102: exceptional primes in modular X(8) coordinates](LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md) — translates the 3/5 weighted-sum support restrictions into modular twists and quarter-character signatures.

- [M-103: E1 signatures in modular exceptional-prime channels](LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md) — narrows the possible E1 5-adic support patterns when a fifth-factor weighted sum is divisible by 5.

- [M-104: independence audit and next arithmetic target](INDEPENDENCE_AUDIT_AND_NEXT_ARITHMETIC_TARGET_2026-12-10.md) — distinguishes repeated coordinate operators from complementary arithmetic constraints.

- [M-105: E1 cross-gcds are physical K4 atoms](E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md) — exact gcd equalities linking the Gaussian/E1 and physical K4 descriptions.

## New global prime-allocation constraint

- [M-106: global E1 prime-allocation constraint](GLOBAL_E1_PRIME_ALLOCATION_CONSTRAINT_2026-12-10.md) — the exact E1 common content is q_B q_C; its residual exponents are automatically even, and the q_A Gaussian sign allocates its square contribution to one factor in the all-odd rank-two T branch.
