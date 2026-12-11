# Perfect-cuboid research repository

**Global status:** open problem; no proof of unrestricted nonexistence is claimed.

This repository is a research database, not a single linear proof. Its notes contain results with different scopes and evidence levels. Start with the canonical knowledge base below rather than the chronological handoff.

## New global constraints (2026-12-10)
- [M-97: three-face inert-prime parity law](THREE_FACE_INERT_PRIME_PARITY_LAW_2026-12-10.md) — the aggregate 7-mod-8 prime exponent across all three normalized face differences is fixed by the Vandermonde sign of the three edge lengths, twisted by the 2-adic ordering of the even edges; branch-independent.
- [M-96: orientation-sensitive inert-prime parity in the fifth elliptic half](EXCEPTIONAL_WEIGHTED_SUM_INERT_PRIME_CONSTRAINT_2026-12-10.md) — odd prime divisors of each normalized face-leg-square difference are 1 or 7 mod 8; on the A-C face, the inert 7-mod-8 parity in the exceptional weighted Kummer pair is exactly the indicator of C>A.
- [Four-prime lower bound for the odd squarefree area class](FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — conditional on the external M-80 edge-prime theorem: at least four distinct odd primes divide N=sf(ABCD/2); M-83 transports those same primes through all three matching-triangle stars.

## Current theorem consolidation (2026-12-10)
- [Valuation-leader star theorem](VALUATION_LEADER_STAR_THEOREM_2026-12-10.md) — branch-independent geometric theorem: the three matching-triangle legs divisible by an odd prime of N form the star at the unique largest p-adic vertex; in the all-odd rank-two T branch this recovers the torsion index.
- [M-theorem consolidation map](M_THEOREM_CONSOLIDATION_2026-12-10.md) — consolidates 54 original component M-claims into 7 active theorem families (M-75–M-81), with lossless archives of all original claims and intermediate family layers, plus the unified prime-local/Gaussian structure.
- [Crossed prime-support visibility map](CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md) — one table joining physical atom strata, torsion index/weight, genus-five Kummer edges, and the exclusive/common/invisible E1 layers.

## Canonical navigation
- [Literature novelty assessment for M-75–M-81](NOVELTY_ASSESSMENT_M75_M81_2026-12-10.md) — prior-art comparison, exact scope distinctions, and provisional novelty assessment for each active family.
- [Torsion sum–difference / atom-support bridge](TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md) — rationalizes each half-angle parameter and gives a necessary endpoint-incidence restriction on its prime support.
- [Joint incidence–opposite-pair reconstruction](JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md) — combines physical, product-only, and opposite-edge matrices to recover all six atom parities over F2.


[Repository architecture and preservation protocol](RESEARCH_ARCHITECTURE.md) — stable map of mathematical objects, cross-cutting interfaces, evidence labels, and data-preservation rules.
[Literature supplement: congruent characters and rational cuboids](LITERATURE_SUPPLEMENT_CN_RATIONAL_CUBOIDS_2026-12-09.md) — Paulsen–West, Tou, MacLeod, Sawyer–Reiter, Sokolowsky et al., and strict model-scope comparisons.

- [Targeted atom / Gaussian ray / Kummer literature crosswalk](LITERATURE_CROSSLINK_ATOM_GAUSSIAN_RAY_KUMMER_2026-12-10.md) — new keyword sweep; distinguishes S3/X(8) prior art from the repository's atom decoder and records XDG-15/16/21 as unverified external leads.

[Exact Picard lattice / volume audit](picard_lattice_volume_crosscheck.py) (M-33)

[Beauville / X(8) / Gaussian character literature crosswalk](LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md) — primary sources read, modular quotient and twist classes matched to the six-atom matrix, Picard modular subgroup tower crosslinked to the full automorphism group, Sato curve counts reconciled, the Holzapfel 2004/2013 group discrepancy flagged, and the Stover volume check recorded as M-33.

[Deep modular/Picard/K3 literature crosswalk](DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md) — new primary-source connections to level-8 modular curves, Picard/Galois structure, K3 quotients, low-genus curve bounds, and congruent-number surfaces.

1. [Repository-wide connection atlas](REPOSITORY_CONNECTION_ATLAS_2026-12-09.md) — cross-program dependency map, six-gcd incidence structure, exact F2 matrix calculation, metadata audit, and new research questions.
2. [Atom-visibility matrix](ATOM_VISIBILITY_MATRIX_2026-12-09.md) — combines physical incidence and product-only partial-coordinate data; identifies the residual class [e q_B q_C] and shows either even-edge E1 selector completes the matrix.
3. [Torsion-T / six-atom / Euclid crosswalk](TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md) — prime allocation, signed pair factors, six physical gcd atoms, and complementary Euclid-factor squareclass.
4. [Current research status](research/STATUS.md) — current priorities, what is known, and the next bottlenecks.
5. [Claim ledger](research/CLAIM_LEDGER.md) — theorem/conjecture/conditional/computational/open status by stable claim ID; machine-readable [claims.json](research/claims.json).
6. [Dependency map](research/DEPENDENCY_MAP.md) — which results would imply what, and where the proof chains stop.
7. [Computation and formalization status](research/COMPUTATION_STATUS.md) — what code and formalization actually exist, what has been run, and evidence gaps.
8. [File catalog](research/FILE_CATALOG.md) — topic-based index of the existing research notes and artifacts.
9. [Literature source registry](research/sources.json) — machine-readable bibliography with evidence-quality labels.
10. [Expanded literature bibliography](EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md) — historical and modern literature, surface/elliptic methods, number-field variants, formalization repositories, and research crosswalks.
11. [Second-wave literature sweep](SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md) — newly recovered primary sources on derived cuboids, classical tables, Gaussian-integer cuboids, Luca's square-triangle equivalence, and the modular box surface.
12. [December 9 literature sweep](LITERATURE_SWEEP_2026-12-09.md) — cross-paper method map, evidence audit, and prioritized bridges.
13. [Research protocol](RESEARCH_PROTOCOL.md) — mandatory workflow and evidence standards.
14. [Chronological handoff](RESEARCH_HANDOFF_2026-12-09.md) — historical record only; earlier priorities and claims may be superseded.

- [Genus-five elliptic-half Kummer sum matrix](GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md) — exact Kummer images of the three pairwise elliptic halves, exposing a second K4 on six physical sums.

## Main mathematical routes

- **Master tuple / E1:** [literature synthesis and gcd bridge](LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md) and [new exact E1 gcd factor split](MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md). E1 is a conjecture; the gcd split is proved but is not yet a contradiction.
- **Cross-gcd trident / six-gcd orthogonality:** [three-orientation gcd structure, one-partial-coordinate theorem, and Beauville/congruent-number bridge](CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md), plus the [derived-triangle gcd/Beauville crosswalk](DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md) and [E1 5-adic normalization signature](E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md). The latter proves that only four 5-adic support patterns can occur in the three E1 normalization gcds. This is a global necessary condition, not an E1 proof.
- **Product-only normal form:** [corrected support split](PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md) and [valuation synthesis](PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md). The correction note supersedes invalid claims in the earlier support-split note.
- **Common-hypotenuse (p^2q) slice:** [seven exact orbit closures](AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md) reduce the external 22-orbit frontier to 15; this is a bounded factorization subcase, not a global result.
- **Congruent-number curves:** [corrected Kummer reduction](RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md), [all-parity local audit](RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md), [Asiryan fixed-N method audit](ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md), the [total half-angle product square-class identity](CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md), which gives \([t_1t_2t_3]=[N]\), and the [three-derived-triangle synthesis](THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md), which ties the remaining all-odd T condition to an explicit physical denominator/divisibility identity.
- **Conditional abc/Vojta:** [conditional application](ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md); conditional non-density is not nonexistence.
- **Sharipov polynomial:** [third-polynomial linear-root sieve](THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md); finite-prime sieve alone cannot finish the problem.

## Repository integrity notes

- The local Lean project is a starter project, not a formal proof of cuboid results. External Lean work is labelled as external source inspection.
- The previous 25-entry [artifact manifest](archive/ARTIFACT_INDEX_ORPHANED_2026-12-09.json) pointed entirely to absent paths. [The reconciled artifact index](ARTIFACT_INDEX.json) lists files actually present in this branch.
- Selected isolated-fiber transcripts exist, but the full historical evidence directory is not present. See the computation status page.
- Never modify \`main\`; work only on \`research/internet-update-2026-12-09\`.

- [Second-generation crosslink matrix](SECOND_GENERATION_CROSSLINK_MATRIX_2026-12-09.md) — maps the physical six-atom layer into product-only, E1/master-tuple, Kummer-T, congruent-number, K3/Vojta, polynomial, bounded-fiber, and computational evidence clusters.


[ K4 graph / cycle-cut synthesis](K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md) — explains the six gcd atoms as edges of (K_4), the matrix kernel as its cycle space, product-only visibility as the star at (A), and E1 completion as observing an edge of the opposite triangle.


- [Opposite-edge square-class quotient](OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md) — compresses the six K4 gcd atoms into three opposite-edge products X,Y,Z; the Beauville/derived-triangle character plane is their pairwise-product quotient, with one common square-class twist invisible.


### New matrix result (2026-12-10)
- [Minimal six-observation atom reconstruction](MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md) — M-22 explicit inverse and minimal information basis; accompanied by minimal_atom_reconstruction_audit.py.


## New atom-to-torsion-index completion (M-25)

The diagonal gcd atoms \(q_A,q_B,q_C\) force the unique nonunit all-odd T parameters \(t_1,t_2,t_3\), respectively. A prime supported only on \(D\) is incompatible with the exact-one T allocation. Together with M-23/M-24 this completes the support-to-index classification for odd primes in \(N\) in the all-odd rank-two T branch. See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md. This is not a global obstruction; signed \(\Delta_i^\pm\) selection still requires the sum/difference valuation.


The all-odd rank-two T branch now has a complete physical support-to-index classification (M-23–M-25): its odd invariant factors as \(N_{\rm odd}=N_1N_2N_3\) with pairwise-coprime \(N_i\) and \(N_1\mid A,N_2\mid B,N_3\mid C\). The K4 support graph is oriented toward the selected physical edge endpoint. See DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.


## Deep literature synthesis (2026-12-10)

LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md records primary-source analysis of Peschmann's genus-three/Kummer descent, master-tuple fibers, exponent-one blocker conjecture and Mordell–Weil generator; Sharipov's S3-multisymmetric factor equations; Top–Yui's two distinct semi-perfect Kummer models; Tou's rational-cuboid/elliptic parameterization; and Ramsden–Sharipov's earlier 2-/3-descent. It maps each method to the six-atom matrix, M-22, M-25 and E1, with explicit non-equivalence warnings and a prioritized divisor-incidence research plan.


## S3 decoder crosslink

The minimal M-22 decoder has six transported versions under (S_3) acting on (A,B,C) and fixing (D). Each has rank six; see `s3_equivariant_atom_decoder_audit.py` and `LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md`.


- [Genus-five Kummer / six-atom crosswalk](GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md) — exact master-tuple map to Cipollini's genus-five curve, four correlated elliptic halves, Kummer constraints, and the M-25 edge-prime partition in Euclid variables.


### Genus-five half-Kummer local fingerprints (M-28)

The second K4 on `(B,E,G,D)` is now connected locally to the original six gcd atoms: `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md` gives the six sum–difference identities, the odd-prime atom-stratum parity table, and the rank-5 common-twist kernel of the stacked three-quotient Kummer map. The result is branch-specific and is not a perfect-cuboid obstruction.


### Fourth genus-five half-Kummer quotient (M-29)

`GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md` factors the fourth elliptic half and shows that all four quotient halves correspond to the four faces of the six-sum K4. The full Kummer incidence matrix still has rank 5 with a common-twist kernel; the fourth quotient adds no independent parity observation.


### Two-face local Kummer support (M-30)

The M-28/M-29 incidence calculation now identifies the local support pattern across all four genus-five elliptic halves: a nonzero sum-edge bit is visible on exactly the two quotient faces containing that edge. See `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`.


### Dual quotient K4 (M-31)

`PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md` packages the local physical-support-to-Kummer pattern as a single edge of the dual K4 on the four elliptic quotient halves.


## Latest local valuation crosswalk (2026-12-10)

The M-22–M-32 chain now connects the six-atom F2 reconstruction, the all-odd rank-two Kummer-T prime-to-index map, exact torsion valuation magnitudes, and the genus-five dual-K4 half-Kummer support patterns. M-32 proves that the unique nonunit torsion valuation has magnitude equal to the endpoint valuation gap on ordinary-edge atoms, the endpoint valuation sum on diagonal atoms, and the lone valuation on singleton A/B/C supports. Its sign remains controlled by the sum/difference factor; the earlier M-24 positivity assertion has been corrected. See [EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md](EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md). This is a local theorem, not a global perfect-cuboid obstruction.


## Literature archive sweep (2026-12-10)

A new keyword-guided literature map follows the repository's six-atom/K4, genus-five Kummer, E1/Gaussian, 2-adic, divisor, and global-surface vocabulary into primary sources and archives. It records the exact M-04/Peschmann Lemma 4.13 correspondence, the distinction between physical M-32 primes and E1 blocker primes, the four-quotient genus-five connection, the new common-odd-leg divisor chart, and the evidence limits of recent manuscripts. See [LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md](LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md).


Latest matrix synthesis: [M-34 unified prime-local fingerprint](UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md), with [exact F2 audit](unified_prime_fingerprint_audit.py). It joins the physical gcd atoms to torsion valuation weights and the genus-five two-face Kummer pattern without identifying the underlying graphs or claiming a global obstruction.


Latest torsion-sign refinement: [M-35 signed torsion residue character](TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md) gives an exact residue formula for the sign of the selected nonunit t_i and identifies the missing local orientation bits; the [local audit](torsion_sign_residue_character_audit.py) checks the valuation identity, not global cuboid realizability.


The q_A five-adic sign test is now explicit: [M-36 coupled 5-adic local fiber](Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md) satisfies all four Pythagorean square equations and the unique-nonunit T-index condition with either sign of v_5(t_1). This is a local result, not a global cuboid.


The next master-coordinate test is recorded in [M-37: the 5-adic master-tuple sign involution](MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md). It shows that both torsion signs persist on the Q_5-local master-parameter fiber even after imposing the master square and E1 square. The remaining possible discriminator is global positive/coprime Euclid normalization and exact integer gcd/blocker data.


M-38 now resolves the signed-gcd part of the q_A sign question: the torsion residue is the character of the signed gcd channel containing the prime. Excluding d_{--} for a perfect cuboid still leaves both signs, and two positive Master-Hits realize both signs with the same E1 5-adic signature and exponent-one blockers. The remaining possible discriminator is the additional space-diagonal square condition itself. See [M-38](QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md).


M-39 sharpens the E1 target: because f1−M=(U1U2)^2, simultaneous master and E1 squares force a second primitive Pythagorean triple and two linked Gaussian-square parameterizations. The shared coordinate is controlled by d/g0. This is a new necessary-condition package, not yet a contradiction. See [M-39](NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md).


M-40 identifies the nested Gaussian normalizations with the three physical cuboid triangles: (d=ge), (g_0=gq_C), (h=gq_A). It gives the exact side-gluing equations for their three primitive Pythagorean parameter pairs. This is a coordinate bridge, not yet an obstruction. See [M-40](THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md).

- [Targeted Kummer/atom and surface (L)-function literature sweep](LITERATURE_KEYWORD_SWEEP_KUMMER_ATOM_SURFACE_LFUNCTION_2026-12-10.md) — literature searched using the new six-atom, Kummer-half, master-tuple valuation, and (X(8))/Picard vocabulary; adds Horie–Yamauchi's global surface (L)-function and isolates the missing atom-to-Galois-character map.


### Primary-source E1/Gaussian valuation audit (2026-12-10)

The direct arXiv HTML re-read corrects the Peschmann E1 record: the universal exponent-one blocker and normalized E1 statements remain conjectural; every odd blocker must lie in the equal-valuation cancellation case for the two real coordinates of the Gaussian norm. The audit crosslinks this with M-04, M-32, M-38–M-40 and separates physical atom primes from parameter-coprime blockers. See [primary-source audit](LITERATURE_PRIMARY_SOURCE_AUDIT_E1_GAUSSIAN_ATOM_2026-12-10.md).


### Gaussian gcd / signed master-channel crosswalk (M-41)

Exact Gaussian gcd channel factorization: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md. Peschmann's two disjoint Gaussian gcds are precisely (d_{+-}d_{-+}) and (d_{++}d_{--}); this identifies the q_A torsion sign with the Gaussian channel and shows q_A primes cannot be exponent-one/outside-parameter blockers. The bounded exact audit is gaussian_gcd_signed_channel_audit.py.


### Gaussian channel completes the q_A torsion-sign coordinate (M-42)

M-42 composes the M-35 orientation character with M-41's exact Gaussian gcd factorization: for odd p|q_A, the signed torsion bit is exactly the indicator p|G_+=d_{+-}d_{-+}, while the opposite sign is detected by G_-=d_{++}d_{--}. M-36/M-37 show that this bit flips while the physical support, valuation weight, coupled square equations, and all six half-Kummer sum-parity bits remain fixed locally. The Gaussian channel is therefore the missing signed coordinate; another unweighted F2 incidence matrix cannot recover it. See GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md.


### Crossed triangle gluing and split-prime atom support (M-43)

The M-40 crossed hypotenuse equations imply q_A | r^2+s^2 and q_C | R^2+S^2 for the primitive parameter pairs of the two body-diagonal triangles. Hence every odd prime in q_A or q_C is 1 mod 4 and splits in Z[i]. For p|q_A, E/C and B/C are explicit roots of -1 modulo p; their relative sign is the E/B factor in the M-35/M-42 torsion character. This connects the global atom support, local Gaussian orientation, and signed gcd channel without selecting either torsion sign. See CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md.


### E1 Brahmagupta factor split (M-44)

The E1 norm factors as f1=R L, where R=(am+bn)^2+(an+bm)^2 and L=(am-bn)^2+(an-bm)^2. An exact gcd computation gives gcd(R,L)=q_B q_C, so E1 is equivalent to the two separate coprime square conditions R/(q_Bq_C)=square and L/(q_Bq_C)=square. The q_A torsion sign chooses which side contains the Peschmann square-extracted channel: rho=-1 puts q_A primes in G_+^2|R, while rho=+1 puts them in G_-^2|L. Exact bounded audit: brahmagupta_e1_gcd_square_split_audit.py. See BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.

M-44 also gives the primewise form v_p(R)≡v_p(L)≡v_p(q_Bq_C) mod 2; the two M-38 controls place the q_A prime 5 on the R/L side selected by the torsion sign, while the other coprime factor retains the E1 obstruction.


## E1 coprime-parameter descent attempt
- [E1 coprime-parameter descent attempt](E1_COPRIME_PARAMETER_DESCENT_ATTEMPT_2026-12-10.md) (M-45) — rewrites the M-44 pair of normalized square conditions as a single coprime product-and-sum system, extracts a forced 2-adic valuation on its even parameter, and records exactly where the elementary descent stalls. This is a reduction, not an E1 proof.

[Focused atom-matrix / genus-five Kummer literature follow-up](LITERATURE_FOLLOWUP_ATOM_MATRIX_GENUS_FIVE_2026-12-10.md) — new keyword search, primary-source check of Cipollini's paper, resultant erratum, and exact limits of its 2-primary Kummer saturation argument.

### Peschmann's three-paper programme

[Peschmann complete works synthesis and code audit](PESCHMANN_COMPLETE_WORKS_SYNTHESIS_AND_CODE_AUDIT_2026-12-10.md) — the genus-three/Kummer paper, the 1,072 fixed-fiber theorem, and the Master-Hit/Mordell–Weil/E1 paper, with precise scope labels, companion-code checks, and crosslinks to M-41–M-45. Important: E1 and the universal exponent-one blocker remain conjectures; the 1,072 fiber theorem is not global.


### New local Kummer reconstruction result
- M-46: the four genus-five quotient Kummer observations uniquely recover the six sum-edge valuation parities on the seven-state sparse local image from M-28, even though the ambient linear map has the common all-one kernel. See LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md and local_kummer_sparse_image_audit.py.


- [Signed local-to-global Kummer/Gaussian/E1 fingerprint](SIGNED_LOCAL_TO_GLOBAL_FINGERPRINT_KUMMER_GAUSSIAN_E1_2026-12-10.md) — M-47 combines the sparse Kummer decoder, q_A torsion orientation, Gaussian gcd channel, and coprime E1 square factors; derives the selected-side residual-exponent parity test.

- [Support-stratified E1 common content and signed channels](SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md) — M-48 separates q_A's exclusive Gaussian channel from q_B/q_C's common E1 content and states the exact residual-parity tests.

- [Full physical atom to E1 support stratification](FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md) — M-49 extends the signed Gaussian selector to all primes in g and classifies the six physical atoms into exclusive, common-content, and E1-invisible layers.

- [Six-atom / six-Gaussian-triangle network](SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md) — M-50 identifies each physical gcd atom as the normalizer of one of the six primitive Pythagorean triangles and completes the q_B body-diagonal Gaussian representation.

- [q_B/q_C residual Gaussian orientation factorization](QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md) — M-51 factors the common-content residual selector into the torsion character, the body-triangle Gaussian orientation, and the shared master factor; identifies exactly what the face triangle contributes and what remains open.

- [13-adic q_B orientation countermodel](QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md) — M-52 constructs exact q_B and q_C local six-triangle solutions with full Z_13 Euclid/master lifts and all six normalized Gaussian squares locally; the relevant torsion sign is 1 and theta_i(K/T)=6 mod 13, ruling out the naive first-order identity as a local consequence.


- [Gaussian Pythagorean groups and prime orientations](LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md) — primary-source crosswalk of the 1966–2023 Gaussian/Pythagorean-triple literature plus the 2017 conic-group framework; imports the exact fixed-hypotenuse orientation classification (Busenhart et al. 2021; Yekutieli 2023), the Gaussian-triple free-abelian group results, and Colman's zero-space-diagonal Gaussian cuboid caveat. Sharpens the open target to simultaneous six-triangle shared-side compatibility, not individual-triangle orientation.


- [E1 Gaussian composition translation](E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md) — M-53 translates Wongpradit–Sangwisut Lemma 10 exactly into the two E1-norm Gaussian compositions: q_B selects the conjugate product and q_C the direct product, to full common-content exponent. It does not determine the residual R/L cancellation.


- [E1 residual selector / product-diagonal identity](E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md) — M-54; both q_B and q_C M-51 formulas reduce to the same normalized ratio EF/BC, and the product identity (EF)^2=(BC)^2+(AD)^2 forces lambda_p^2-1 to be a square modulo p. M-52's lambda_13=6 remains compatible; no global obstruction is claimed.


## Expanded classical and computational literature sweep (2026-12-10)
- [Expanded literature keyword sweep](LITERATURE_KEYWORD_SWEEP_CLASSICAL_SURFACES_SEARCH_ALGORITHMS_2026-12-10.md) — primary-text review of de Grey–Gibbs–Helm (plinths, BPCs, SFP and elliptic rank-zero aspect-ratio exclusions), Korec and Roberts (Gaussian factor allocation, split-prime diagonal restrictions, and edge divisibility), Plick (modulo-125 constraint), Colman/Spohn/Chein (Euler-brick and derived-family parametrizations), MacLeod (almost-cuboid elliptic descent), Top–Yui (cuboid surface and semi-perfect K3/Kummer variants), and Bremner (perfect cuboids over number fields). Also records bibliographic-only leads and explicit novelty limits.


## Deep classical literature review (2026-12-10)
- [Deep review: Leech, Bremner, van Luijk, Korec](LITERATURE_DEEP_REVIEW_LEECH_BREMNER_VANLUIJK_KOREC_2026-12-10.md) — Leech's Euclid-pair and derived-cuboid framework; Bremner's quartic Euler-brick surface and elliptic pencils; van Luijk's full perfect-cuboid surface and separate face-cuboid K3 quotient; Korec's p-adic least-edge sieve and the 1984 sequel's formula-error caveat.

## Further literature review (2026-12-10)
- [Sharipov–Ramsden, de Grey–Gibbs–Helm, and AMRAL follow-up review](LITERATURE_DEEP_REVIEW_SHARIPOV_DEGREY_AMRAL_2026-12-10.md) — S3/multisymmetric factor equations and inverse reconstruction; squarefree-part/BPC and elliptic-rank aspect-ratio methods; provisional 2026 Gaussian body-diagonal orbit work and its 22 open (p^2q) orbits.

- [Korec, MacLeod, and Lagrange literature supplement](LITERATURE_SUPPLEMENT_KOREC_MACLEOD_LAGRANGE_2026-12-10.md) — Korec's Gaussian allocation and body-diagonal prime-support restrictions; MacLeod's two elliptic-curve constructions and universal face-diagonal square-difference theorem; adjacent almost-cuboid and generalized square-sum literature.

- [Spohn–Chein–Lagrange derived-cuboid lineage](LITERATURE_SUPPLEMENT_DERIVED_CUBOID_LINEAGE_2026-12-10.md) — primary-source review of the four-quartic factorization, exceptional 5-content gcd cases, 705180 generator restriction, and the later descent proofs excluding the derived Eulerian family.

- [Korec 1992 three-body-triangle/E1 crosswalk](KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md) — formula-level comparison of Korec's Lemma 2.2 and Theorems 3.1–3.3 with the physical q_A/q_B/q_C triangles, M-50 six-Gaussian network, and M-51 residual E1 selectors. Establishes prior art for simultaneous three-body Gaussian allocation and identifies the unresolved translation of Korec's quadratic compatibility relation into the M-51 variables.

- [M-75/M-78/M-79 formula-level literature audit](M75_M78_M79_FORMULA_LEVEL_LITERATURE_AUDIT_2026-12-10.md) — direct comparison with Plick 2017 and yachi Lean on 5-adic localization, Cipollini and Korec on genus-five/three-body Gaussian structures, and Peschmann Theorems 2.1–2.2/Corollary 2.3 and Proposition 4.21 on the E1 norm and signed gcd channels.

- [M-55 Korec-to-residual-slope crosswalk](KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md) — Corrected indexing: (x_1,y_1)=(B,F), (x_2,y_2)=(C,E), (x_3,y_3)=(A,G). Theorem 3.2 is exactly the existing face equation B²+C²=G², so it adds no lambda constraint. Theorem 3.1 still gives parameter formulas for the three body-diagonal slopes.

Research synthesis: [Kummer–E1 common-content parity synchronization](KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md).

- [Product-diagonal primitive triangle / exact atom gcd](PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md) — proves gcd(BC,AD,EF)=uvq_Bq_C=uvH and identifies the q_B/q_C residual selector as a slope in one canonical primitive Pythagorean triangle.


- [QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md](QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md) — M-82: proves every q_B/q_C prime automatically has even residual valuation in both normalized E1 factors; the common-content layer cannot supply an odd-exponent blocker.


- [THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md](THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md) — organizes the three derived-triangle gcd normalizers as complementary four-cycles of the physical K4; their pairwise gcds recover the three omitted perfect matchings. Includes an exact 729-pattern audit.

- [Three-triangle torsion star code](THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md) — composes the complete T-branch prime-to-index map with all three primitive matching triangles: the selected torsion index is exactly a common-vertex star across their six normalized legs; audited by `three_triangle_torsion_star_audit.py`.

## Weighted valuation-leader star reconstruction (M-83)

[WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md](WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md) refines the valuation-leader star theorem: the unique sum-leg identifies the supporting physical gcd atom, while its sum and the repeated endpoint gap recover both endpoint valuations. Singleton support yields three equal star-leg valuations. In the all-odd rank-two T branch, M-32 supplies an independent torsion-magnitude check. The bounded audit is weighted_valuation_star_audit.py (480 patterns through bound 12).

## Third-wave literature: Gaussian common hypotenuses and the p²q frontier

[THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md](THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md) integrates Wongpradit–Sangwisut's free-abelian Gaussian Pythagorean group, Korec's simultaneous three-body-triangle allocations, and the AMRAL common-hypotenuse/2-adic literature. The main new research target is a coupled six-triangle Gaussian generator matrix. The AMRAL (p^2q) case still has 22 open orbits; its fixed-slice and bounded-search results do not imply global nonexistence.

## Genus-five two-cover descent literature

[GENUS_FIVE_TWO_COVER_DESCENT_LITERATURE_CROSSLINK_2026-12-10.md](GENUS_FIVE_TWO_COVER_DESCENT_LITERATURE_CROSSLINK_2026-12-10.md) reviews Hast's explicit genus-two 2-cover descent, genus-five Kummer hyperplane sections, restriction-of-scalars Jacobian isogeny, and divisor-pullback formulas. It is a method source only: Hast's genus-five curve is distinct from Cipollini's cuboid master-fibre curve, and no map between them is currently known.

## S4/K4 atom representation (M-84)

[S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md](S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md) identifies the six physical gcd atoms with the six pair-sum edges on the four square-coordinate vertices of the cuboid surface. Stoll–Testa's geometric S4 action becomes an explicit 6-dimensional F2 representation in the M-22 observation basis; its first three star observations form an invariant quotient block. The result is geometric only, not an arithmetic symmetry or obstruction. Audit: s4_atom_representation_audit.py.

## Earlier Gaussian Pythagorean group prior art

The third-wave literature synthesis now includes Zanardo–Zannier (1991), which identifies primitive Pythagorean triples over number fields with a norm-one torus and explains the split-prime/class-group structure. This is the general prior art behind the later Gaussian group law; it also distinguishes global unit torsion from the repository's local conjugate-prime orientation channel. See THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md.


## Coupled six-triangle Gaussian generator (2026-12-10)

[COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md](COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md) builds the 12-coordinate split-prime exponent generator for all six normalized Gaussian triangles, writes the exact shared-side gluing equations, and derives the rank-two orientation-character matrix relating the three body-triangle Gaussian orientations to the three torsion signs. It identifies the common-conjugation kernel and crosslinks M-22, M-42, M-53, M-83, and the genus-five Kummer map. The audit script is coupled_six_gaussian_generator_audit.py. The gluing remains nonlinear in Gaussian exponents; no global obstruction is claimed.


## Cross-triangle Euclid-factor compensation (2026-12-10)

[CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md](CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md) records M-85: in the all-odd rank-two Kummer-T branch, each odd prime of N has a unique nonunit half-angle parameter, and its sign determines the parity pattern of the three matching-triangle factors m_i(m_i+n_i). On q_A this identifies the G_+/G_- Gaussian channel with the parity of the other two triangle factors. The companion audit is cross_triangle_euclid_factor_compensation_audit.py. This is a necessary global compatibility law, not a nonexistence proof.


## Weighted-star Euclid-factor incidence (2026-12-10)

[WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md](WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md) records M-86, completing the local map from the weighted K4 star to the exact Euclid factor carrying each odd p|N in the all-odd rank-two Kummer-T branch. The companion audit is weighted_star_euclid_factor_incidence_audit.py. The remaining challenge is global simultaneous compatibility, not local factor identification.


## q_A Gaussian common half-angle twist (2026-12-10)

[QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md](QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md) records M-87: the two q_A Gaussian orientation signs determine the two unit half-angle residues up to a single common local twist. Together with M-86 this selects the exact Euclid factors in matching triangles 2 and 3. The companion audit is qa_gaussian_common_half_angle_twist_audit.py. The twist is not yet constrained across primes.






## Prior-art review for the global star-divisor constraint
- [Prior-art audit](LITERATURE_PRIOR_ART_GLOBAL_STAR_DIVISOR_2026-12-10.md) — full reads of Roberts (2010) and Plick (2017), comparison with van Luijk's reviewed thesis, and a bounded novelty assessment. Known modular/prime-divisibility ingredients; no exact six-leg endpoint-product identity located. Not a novelty certificate.

## Global star-divisor constraint
- [Global star-divisor constraint](GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md) — packages the branch-independent weighted-star theorem into four pairwise-coprime squarefree factors `N_A, N_B, N_C, N_D`, with `gcd(N_odd, L_XY) = N_X N_Y` for all six normalized matching-triangle legs. Necessary global divisor pattern, not a nonexistence proof.
- [Global star-divisor audit](global_star_divisor_audit.py) — bounded exact regression over singleton and two-vertex valuation supports.


## Cross-branch genus-five / K4 synthesis
- [Genus-five B-star / physical K4 crosswalk](GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md) — identifies Cipollini's genus-five point as the common scaling of the three physical triangles at vertex B; links the (v,e,q_B) Gaussian rows, M-22 star-incidence channel, the second K4 of six Kummer sums, and the repeated rank-two three-bit operator in Kummer and torsion-orientation maps. The bounded 968-fiber branch and its full-five audit remain separately scoped.
- [B-star exact audit](genus_five_star_k4_crosslink_audit.py) — symbolic identities and F2 rank/kernel check.


- [Genus-five infinity divisor/character matrix](GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md) — exact orders of the six Kummer half-functions at the eight infinity points; the six weight-one/weight-two characters form six columns of the Hadamard table, and the missing triple character is the genus-two quotient contributing the last two elliptic factors. M-89; principal divisors, no new obstruction.


- [Fifth elliptic factor explicit half](GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md) — derives a rational half on the complementary E_B quotient, completing the correlated five-point/five-half package; its new Kummer input is a weighted-sum triple. M-90; not a full-five descent proof.


M-90 also proves that every odd prime dividing the exceptional weighted factor (V^2-U^2) is (1) or (7mod8): the former splits and the latter is inert in (mathbb Q(i)). This is a parameter-prime restriction only, not a statement that the prime divides the cuboid product.


- [Five-factor affine Kummer gluing](FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md) — the fifth E_B Kummer vector is an affine function of the other four quotient vectors; the stacked 15x6 map remains rank 5 with the common all-six twist in its kernel. M-91; a concrete gluing relation, not a full Selmer computation.

M-91 also maps M-28's six one-hot local sum-edge states through the fifth factor to three opposite-edge classes: BE/GD, BG/ED, and BD/EG. The four-quotient map remains injective on the seven local states, so this fifth-factor map is a coarser fingerprint rather than added discrimination.


- [Cross-branch refresh and integrity audit](BRANCH_REFRESH_AUDIT_2026-12-10.md) — records all five branch scopes, index/manifest caveats, and the non-forced boundary between cuboid and cyclotomic research.


- [Odd six-leg product parity constraint](ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md) — M-92: for every odd p|N, the total p-adic valuation across the six normalized legs of the three matching triangles is odd, so their product has gcd exactly N_odd with N_odd. This is a global weighted corollary of M-83, not a nonexistence result.
- [M-92 bounded audit](odd_six_leg_product_parity_audit.py) — checks all singleton and two-vertex valuation supports up to the stated bound.


- [Four-prime equality rigidity](FOUR_PRIME_EQUALITY_RIGIDITY_2026-12-10.md) — M-94: conditional on M-80, if the odd squarefree area class has exactly four prime divisors, the space diagonal must be a pure power of a unique diagonal-spoke prime p congruent to 1 mod 4, and the remaining three primes have one of exactly three K4 edge-support patterns. This rigidifies M-93's sharp incidence case; it does not prove a five-prime lower bound.
- [M-94 support audit](four_prime_equality_rigidity_audit.py) — exhaustive enumeration of the equality-case incidence patterns.


- [Five-prime global lower bound](FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — M-95: assuming M-80's external edge-prime bounds, Korec's published prime-power diagonal exclusion combines with M-93/M-94 to force at least five distinct odd primes in N_odd. This is a conditional global necessary condition, not a nonexistence result.


- [Five-prime global lower bound](FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — M-95: assuming M-80's external edge-prime bounds, Korec's published prime-power diagonal exclusion combines with M-93/M-94 to force at least five distinct odd primes in N_odd. This is a conditional global necessary condition, not a nonexistence result.
