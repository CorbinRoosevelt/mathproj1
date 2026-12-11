> **Canonical-branch update (2026-12-10):** This handoff was originally authored on \`ccr-92cf07cd-v02ct4\`. The \`main\` branch is now the canonical working branch after the three-parent consolidation of the former \`main\`, \`ccr\`, and \`research/internet-update\` snapshots. All new research updates belong on \`main\`. The branch name and commit SHAs in the historical header/body below describe the source snapshot and must not be followed as current branch instructions. See [the consolidation audit](BRANCH_CONSOLIDATION_AUDIT_2026-12-10.md) and the live [repository index](research/repository_index.json).

# Research handoff — Cipollini 968-fiber audit

Last updated: 2026-12-08
Canonical repository: https://github.com/CorbinRoosevelt/mathproj1
Working branch: ccr-92cf07cd-v02ct4
Latest handoff content commit: 05ea6cdcdf86ea980fbd691f0974f2966e6c576a
Latest research update: 6cfb3746c855d0374f396f069eb7efc43e422a3d
Primary subject repository: https://github.com/mrricky22/968-fibers
Primary paper: Cipollini, arXiv:2609.14526v1
Pinned native-TeX mirror: https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/210328/source0.tex

## Read this first in every new conversation
1. Read this file.
2. Read docs/46_standing_novelty_gate_and_ledger.md before proposing a research task.
3. Read docs/39, docs/40, docs/49, docs/50, docs/51, docs/52, docs/53, docs/54, docs/55, docs/56, docs/57, docs/58, docs/59, docs/60, docs/61, and docs/62 for proof intake, structural checks, scope, independent Lean overlap, corrected 44-fiber list, family-level tail dependency, accepted-chart qualification, formal-series chart-transition criterion, standing research discipline, applied chart-family burden matrix, meta-learning protocol, finite-test audit, branch-chart torsion-center classification, end-to-end 968-fiber completion target, common full-five descent global gate, and independent reconstruction of the 968 input set.
4. Check the current branch head before writing. This SHA is a checkpoint, not a guarantee that no later commits exist.
5. Do not ask the user to resend the proof summary or independent_omega_38_29.json data. Both were supplied in this conversation and are summarized below.
6. Never infer that a file was independently opened merely because its contents were summarized by the user.

## User's standing research instructions
- Seek novelty before doing work. Do not rediscover published results or reproduce existing package computations without a clear audit purpose.
- For every substantial task, state prior art, exact possible new delta, value, and a pruning condition before doing it.
- Periodically interrogate the method and prune redundant paths.
- Add substantive discoveries and corrections to the repository as work progresses.
- Be honest about what is user-supplied, independently checked, or still unverified.
- Do not repeatedly ask for the full archive or same proof file. The user already supplied a detailed proof summary for the eight unconditional replacement fibers.
- Do not claim autonomous background progress between turns.

## Objective and scope
The end goal is a complete, independently auditable proof of Cipollini's bounded residual-fiber theorem: eliminate all 968 residual perfect-cuboid master-tuple fibers in the stated range (m <= 100). This is not a proof of the unrestricted Perfect Cuboid conjecture. The uniform all-order p-adic height-tail estimate is one supporting dependency, not the project goal. The newly identified common full-five 2-descent is a higher-priority shared dependency across all 968 rows. See docs/60 for the full end-to-end completion obligations and current proof-status ledger.

The complete proof must cover the input range, the master-tuple reduction, the exhaustive partition of all 968 fibers, every proof-family hypothesis and certificate, local/global completeness, and the final contradiction back to the original problem. The input set itself is now independently reconstructed from Peschmann's public scan data (docs/62); the main global bottleneck is the full-five 2-descent on every one of the 968 fibers (docs/61). The current independent audit has not yet verified all 968 rows; do not describe the paper's claimed result as independently proved.

## Archive status
The public mrricky22/968-fibers repository exposes one binary artifact, 968_fiber_package.zip (90,276,716 bytes; previously recorded blob SHA 2ed52afdfdb2e285907e6f27316aca0e2a9b675b). Do not repeat archive extraction/search attempts.

New independent input-set source: Peschmann's public repository `renpe/euler-brick-obstructions`, pinned commit `358593717e23b3d867f9aea1e774831dca2deff7`, file `paper3/data/scan_full_M100.jsonl` (blob SHA recorded in docs/62). Exact integer enumeration confirms 2,040 unique admissible pairs, one JSONL row per pair, 1,072 `proven=true`, and 968 `proven=false`. The 968 false rows have been extracted to `data/peschmann_968_residual_fibers.csv` with the upstream rank-interval metadata. All 62 actual fiber pairs explicitly named in Cipollini's paper body are in the 968 complement; none is in the 1,072 proven set. This validates the input complement and its cardinality, not Cipollini's subsequent eliminations. No separate proof file, certificate index, or scripts are publicly indexed. Repeated GitHub searches did not expose the internals. Do not waste time repeating ZIP extraction/search attempts.

The user supplied the substance of proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md in a detailed summary. Treat that summary as available evidence, but distinguish it from direct inspection of the original file. Do not ask for it again.

## Current mathematical state
### Structural facts checked algebraically
- The genus-five fiber curve is the degree-eight cover with three quadratic equations y_i^2=t^2+d_i^2, six geometric branch values, total ramification 24, genus 5.
- The positive master-tuple construction gives a valid forward map into the curve when the two required square conditions hold. No inverse surjectivity is needed.
- The four elliptic quotient models and listed rational half-point Kummer coordinates are algebraically consistent. A new structural reconstruction from the genus-five curve gives a fifth elliptic factor: the product quotient genus-two curve `z^2=(T^2+U^2)(T^2+V^2)(T^2+W^2)` has elliptic quotients `E_A` and `E_B: Y^2=(1+U^2X)(1+V^2X)(1+W^2X)`. Together with the three pair-product elliptic factors, `Jac(C)` is isogenous over Q to a product of five elliptic curves. This makes “full-five” plausibly refer to a five-factor Jacobian descent, but the authors' intended construction is still unverified; see docs/61. Five independent 2-Selmer computations do not automatically give a full Jacobian descent without isogeny-kernel and gluing conditions.
- A finite odd-index subgroup maps surjectively to every finite 2-primary quotient; full odd-prime saturation is not needed.
- These checks validate architecture only; they do not verify actual rank, torsion, component, local-tree, height, or terminal certificates.

### User-supplied summary for eight unconditional replacement fibers
Pairs: (38,29), (41,18), (64,49), (64,55), (73,64), (74,3), (92,13), (100,59).
The supplied summary describes the genus-five curve and forward map; four elliptic quotients and explicit halves; PARI/Magma rank bounds, Kummer parity and torsion tests; exact component/Kummer images; complete bad-prime Omega trees; division-polynomial local heights; rank-one p-adic height equality and exact alpha scalars; the all-order estimate v_p([u^N]rho) >= -4-2 floor(log_p(N+1)); p^20 finite precision with independent expansions and terminal disk searches; and empty final global state sets.
The summary reports detailed per-prime outputs. These claims are not independently source-verified here. Structural parts above were independently checked; computational certificates and the all-order proof remain source-level audit obligations.

### All-order tail lemma and literature
The paper asserts the coefficient bound on every accepted chart and defers its derivation to proofs/PROOF_UNIFORM_HEIGHT_UPGRADES.md. Existing literature (Balakrishnan et al. Lemma 4.5/Prop. 4.6; Duque-Rosero–Hashimoto–Spelier Prop. 5.2) supplies related logarithmic coefficient losses. This is precedent for the logarithmic loss, not Cipollini's exact -4 constant, chart coverage, scalar valuations, or finite precision.
A conditional formal-group derivation is recorded in docs/34_elliptic_sigma_local_height_tail.md: integral formal logarithms and normalized sigma/division-polynomial units give logarithmic losses; exact scalar valuation and chart normalization remain necessary. Do not redo this derivation absent a specific counterexample or missing hypothesis.

### Paper's fiber partition — corrected
The native TeX source says among the final 120 fibers, 46 are handled first; 44 use variants of Proposition 5; two, (80,33) and (94,93), use a purely algebraic higher 2-isogeny rank-zero target.
The other 74 consist of 35 higher 2-isogeny rank-zero cases, 23 central-L-value rank-zero cases, six genus-three/full-five/CM cases, eight rank-one height/Kummer cases, plus (71,64) and (89,40). Thus there are 44 Proposition-5 variants plus eight separate rank-one height/Kummer cases = 52 cases in the broad height/Kummer family.
Do not call all 52 identical computations: the 44 Proposition-5 variants are heterogeneous (three rank-one quotients, direct genus-five calculation, genus-three/CM bridge, extra square/component/Kummer conditions). Proposition 5's proof explicitly relies on the all-order tail estimate for each terminal polynomial test. Exact per-fiber rho/chart/hypothesis mapping still needs extraction from companion records.
The exact displayed 46-fiber list and corrected removal of (80,33),(94,93) are in docs/51_exact_44_fiber_list_and_tail_scope.md
docs/53_accepted_chart_scope_and_variant_mapping.md
docs/54_formal_series_chart_transition_criterion.md
docs/55_standing_research_discipline.md
docs/56_chart_family_burden_matrix.md
docs/57_meta_learning_protocol.md
docs/58_machine_review_finite_test_audit.md
docs/59_branch_chart_torsion_center_classification.md
docs/60_end_to_end_968_fiber_completion_target.md
docs/52_primary_source_tail_dependency_52_cases.md. Earlier wording accidentally called the 46 displayed rows 44; corrected in commit 4ebe6b6497906e2e45f7dc64fb0bdef22470026c.
The direct source audit in docs/52_primary_source_tail_dependency_52_cases.md establishes the family-level dependency: the Proposition-5 terminal disk argument uses the all-order tail estimate, and the paper assigns 44 rows to variants of that principle, in addition to eight separate rank-one height/Kummer cases. Do not describe these as 52 identical applications or claim row-level chart coverage is independently verified. docs/53_accepted_chart_scope_and_variant_mapping.md records the exact limitation: the generic rho formula is stated for two rank-one quotients, while the 44 variants are heterogeneous and the paper body does not map each row to its rho/chart transformations. Companion proof inspection is required to close this uniformity question.

## Novelty gate
Before any substantial task, record: (1) prior art; (2) exact possible new delta; (3) value; (4) pruning condition; (5) result label: known / independently checked / audit finding / new method / new theorem / unresolved.
Do not claim novelty merely because a calculation is repeated independently. Independent verification can still be valuable, but label it accurately.

## Paths already pruned or deprioritized
- Re-deriving genus-five geometry, forward map, Kummer identities, odd-index group theory: established and algebraically checked.
- More generic literature surveys on p-adic sigma functions and rank bounds: sufficient prior art located.
- More finite coefficient experiments: finite samples cannot prove an all-order bound.
- Repeated public GitHub searches for binary package internals: no useful route found.
- Porting the independent Lean rank-zero descent to the eight rank-one target fibers: none of the eight appears in its 91-fiber list, and its README says its method needs rank zero and Sha[2]=0. Keep that project only as a reference for independent finite-certificate checking.

## Latest structural refinement (2026-12-08)

A consistency audit has established the geometric isogeny decomposition `Jac(C) ~ E_UV × E_UW × E_VW × E_A × E_B` over Q. The fifth factor is `E_B: Y^2=∏(1+d_i^2 X)`, obtained as the second elliptic quotient of the genus-two product quotient `D: z^2=∏(T^2+d_i^2)`. This is independently derived from the sign-change group and the two involutions of D. Source nuance: the paper explicitly displays four simple elliptic quotients (`E_UV,E_UW,E_VW,E_A`) and later asserts a “full-five 2-descent” after passing to a four-square coordinate; it never connects that phrase to `E_B` or states the five-factor decomposition. Thus the geometric factorization is established, but interpreting “full-five” as a descent through these five factors remains a hypothesis. Any such descent must account for the 2-primary isogeny kernel and gluing conditions. Details and derivation are in docs/61.

## Highest-priority next research task
Audit the common full-five 2-descent asserted at the start of §2: it is claimed for every one of the 968 fibers and reduces all relevant rational points to the identity and infinity covering classes. This is a common prerequisite to every later fiber method and outranks the tail-bound audit in global importance. See docs/61. Obtain its precise descent object/map, Selmer definition, three degenerate generators, local conditions, sign-orbit argument, per-fiber certificates, and completeness checker. Do not infer the meaning of “full-five” from the phrase alone.

After that common gate is established, build the dependency/coverage matrix for the 44 Proposition-5 variants, not a blanket claim that all 52 are identical. For each of the 44 list: exact variant and geometric reduction; whether a p-adic rho series is used; exact rho expression and quotient(s); primes and chart families; scalar alpha bounds if relevant; all-order tail lemma invocation and matching hypotheses; finite-degree precision evidence separately from the infinite tail; terminal solver completeness.
Then compare with the eight rank-one cases already summarized. The potential contribution is identifying a missing hypothesis or uncovered chart/application. If the companion proof has a uniform theorem and complete table covering all rows, close this question and move to independent source/certificate verification of one representative nontrivial case.
Do not reconstruct the package proof from scratch unless a concrete gap is identified.

## Important existing research notes
docs/39_unconditional_eight_fiber_proof_audit_intake.md
docs/40_structural_checks_unconditional_eight_fibers.md
docs/41_rank_bounds_and_division_polynomial_literature.md
docs/42_magma_descent_provenance.md
docs/43_all_order_tail_sigma_bridge.md
docs/44_magma_rank_bound_exact_interpretation.md
docs/45_novelty_pruning_checkpoint.md
docs/46_standing_novelty_gate_and_ledger.md
docs/47_external_review_prior_art_and_finite_test_correction.md
docs/48_archive_discoverability_check.md
docs/49_scope_audit_uniform_height_tail_52_applications.md
docs/50_independent_lean_fiber_overlap_and_pruning.md
docs/51_exact_44_fiber_list_and_tail_scope.md

## New-conversation bootstrap prompt
Continue the Cipollini 968-fiber proof audit. First read RESEARCH_HANDOFF.md in CorbinRoosevelt/mathproj1 on branch ccr-92cf07cd-v02ct4, then read docs/46_standing_novelty_gate_and_ledger.md and the latest scope notes. Check the current branch head. Do not ask me to resend the proof summary or the 38_29 Omega data. Apply the novelty/pruning gate before every substantial task, avoid repeating completed work, distinguish user-supplied from independently verified evidence, and commit substantive updates to the repository. Continue with the per-fiber dependency matrix for the 44 Proposition-5 variants and the eight rank-one cases; the global fact that the tail bound is load-bearing for all 52 is already established from the paper. Focus on whether the companion proof's all-accepted-chart lemma covers every rho/chart transformation.

## Search-strategy correction (2026-12-08)

The latest consistency pass read native TeX lines 113–205 directly. The paper explicitly lists **four** simple elliptic quotients of the genus-five curve (three pair-product quotients and E_A), then changes to the four-square model and immediately asserts an “exact full-five 2-descent.” The phrase is not defined in the body. Do not assume “full-five” means the independently reconstructed five-elliptic-factor Jacobian isogeny. That is a genuine geometric fact, but no source passage connects it to the descent claim.

A targeted GitHub code search for “full-five”, “full five 2-descent”, “survivor space”, and “perfect cuboid” found no separate definition or exposed companion proof. This is only a negative search result. The public companion repository still exposes the large ZIP as its sole artifact; a direct fetch exceeds the connector's 64 MiB decoded-content limit. Do not repeat broad archive extraction or generic phrase searches.

**Revised next task:** reconstruct the actual descent from the four-square condition: x, x-U^2, x-V^2, x-W^2 all squares. Identify its covering equations, squareclass variables, local conditions, and the origin of the rank-three degenerate subgroup and two sign-orbits. The four elliptic quotient maps and rational halves in the preceding section are correlated necessary images, not by themselves the full Selmer proof. Keep the five-factor Jacobian decomposition as secondary structural context, not as an interpretation of “full-five”.

The status remains unresolved: the paper asserts a full descent for all 968 fibers; no descent definition, row ledger, or certificates have been independently inspected.


## Cross-branch B-star/K4 crosswalk

The genus-five master-fiber curve is the B-star cover of the physical cuboid K4, built from the three triangles (A,B,E), (B,C,G), and (B,F,D), with gcd atoms (v,e,q_B). Its six elliptic-half linear forms form a second K4. The exact crosswalk and F2 audit are recorded in the master-tuple research branch: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md. This is a geometric crosslink, not a reconstruction of Cipollini's full-five descent or a change to the bounded m<=100 scope.


## Genus-five infinity character matrix

The six half-Kummer functions have divisors at the eight rational infinity points given by six weight-one/weight-two characters of the (Z/2)^3 deck group. The omitted triple character defines the genus-two quotient contributing the final two elliptic factors. Exact divisor orders and the Hadamard audit are recorded here: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md. The divisors are principal; no new arithmetic obstruction or full-five descent is claimed.


## Fifth elliptic factor half (M-90)

The genus-five point also maps to the complementary E_B quotient of the triple-product genus-two curve. Its split-cubic Kummer factors are squares, and a generic tangent formula gives an explicit rational half. The new Kummer factors are weighted sums VE+UG, WE+UD, WG+VD. Derivation and audit: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md. This is not a reconstruction of the paper's full-five descent.


## Five-factor affine Kummer gluing (M-91)

The E_B Kummer vector is an affine function of the other four quotient vectors plus a constant depending only on U,V,W. The combined 15x6 matrix has rank 5 and the common all-six twist remains. This is a concrete compatibility relation, not the full-five descent. See https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md.


M-91 also composes this affine gluing with M-28's sparse local image: the fifth-factor map identifies opposite sum-K4 edges in three pairs, while the full four-quotient map remains injective on the seven admissible local states. This is a coarser fingerprint, not additional local discrimination. Details: https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md.


Cross-branch scope and index caveats are recorded in https://github.com/CorbinRoosevelt/mathproj1/blob/research/internet-update-2026-12-09/BRANCH_REFRESH_AUDIT_2026-12-10.md.
