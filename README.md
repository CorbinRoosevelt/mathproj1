# Active research programme — learning and recursive improvement

The team's current primary research direction is the mathematics of learning: what it means for a system to learn, how it acquires information, what makes learning effective, and how a learner can improve its own learning process. The programme is exploratory and does not assume a final definition or architecture. See the [learning and recursive improvement research charter](LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md) and [team task board](TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md).

**Perfect-cuboid / 11/61 work is parked, not solved or discarded.** Preserve all prior proofs, computations, and evidence. The earlier self-description / structural-compression programme is also preserved but is not the assumed framework for the learning inquiry.

---


## Current learning research artifacts

The first research cycle produced worker-authored exact models and a restricted meta-improvement theorem; subsequent coordinator work has extended the formal analysis of partial feedback, stateful trajectories, program synthesis, and countable-class guarantees. The task board distinguishes verified worker evidence from coordinator artifacts and outstanding assignments.

- [Research charter](LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md)
- [Structural connection discovery](research/STRUCTURAL_CONNECTION_DISCOVERY.md) — working objective and practical search procedure for finding meaningful correspondences between mathematical abstractions.
- [Finite cyclic group-action correspondence experiment](research/CYCLIC_GROUP_ACTION_CORRESPONDENCE_EXPERIMENT.md) with [prototype](research/cyclic_group_actions.py) and [tests](research/tests/test_cyclic_group_actions.py) — demonstrates why actions, not only abstract symmetry groups, matter for equivariant structural correspondence.
- [Consolidated interpretation of learning: experience-conditioned retained dispositions and invariants](research/CONSOLIDATED_INTERPRETATION_OF_LEARNING.md)
- [Learning beyond prediction: intellectual and practical capability, invention, explanation, and system understanding](research/LEARNING_BEYOND_PREDICTION_INTELLECTUAL_AND_PRACTICAL_CAPABILITY.md)
- [Connection discovery and relevant information acquisition: relational structure, efficient candidate generation, validation, and directed search](research/CONNECTION_DISCOVERY_AND_RELEVANT_INFORMATION_ACQUISITION.md)
- [Constructional homology and open-ended concept generation: substitution contexts, structural correspondence, interestingness, and novel formal objects](research/CONSTRUCTIONAL_HOMOLOGY_AND_OPEN_ENDED_CONCEPT_GENERATION.md)
- [Constructional correspondence benchmark](research/CONSTRUCTIONAL_CORRESPONDENCE_BENCHMARK.md) — adversarial controls for vacuous contexts, proof/operation transfer, open-ended generation, and multidimensional interestingness metrics
- [Constructional correspondence literature crosswalk](research/CONSTRUCTIONAL_CORRESPONDENCE_LITERATURE_CROSSWALK.md) — comparison with symbolic analogy, anti-unification, homomorphisms/functors, parametricity, contextual equivalence, and MDL
- [Constructional interestingness counterexamples](research/CONSTRUCTIONAL_INTERESTINGNESS_COUNTEREXAMPLES.md) — audits foundational encoding, tailored predicates, universal contexts, syntactic false positives, and reference-class dependence
- [Finite constructional correspondence experiment](research/FINITE_CONSTRUCTIONAL_CORRESPONDENCE_EXPERIMENT.md) with [verifier](research/constructional_correspondence.py) and [tests](research/tests/test_constructional_correspondence.py) — exhaustive finite-algebra preservation and context-transfer checks, including a non-bijective quotient map and explicit failure witnesses
- [Cyclic correspondence generation and degeneracy audit](research/CYCLIC_CORRESPONDENCE_GENERATION_AND_DEGENERACY_AUDIT.md) with [generator/auditor](research/constructional_correspondence_audit.py) and [tests](research/tests/test_constructional_correspondence_audit.py) — exhaustive homomorphism generation for small cyclic groups, gcd count oracle, and explicit warnings for constant/singleton-target maps
- [Symmetry groups and constructional correspondence](research/SYMMETRY_GROUPS_AND_CONSTRUCTIONAL_CORRESPONDENCE.md) — automorphism groups, actions, equivariant maps, representations, reconstruction, and proposed symmetry-aware discovery experiments
- [Typed relation index prototype](research/typed_relation_index.py) with [tests](research/tests/test_typed_relation_index.py) — sparse candidate generation, inverse-frequency ranking, and recall/cost trade-offs
- [Indexed higher-order relation composition](research/higher_order_relation_join.py) with [tests](research/tests/test_higher_order_relation_join.py) — provenance-preserving joins and sparse-versus-hub cost behavior
- [Higher-order relation join experiment report](research/HIGHER_ORDER_RELATION_JOIN_EXPERIMENT.md) — exact 1,000-fact sparse case and quadratic hub stress case
- [Typed relation index exact experiment report](research/TYPED_RELATION_INDEX_EXPERIMENT.md) — 120-item synthetic test showing the precision/recall cost of pruning common structural features
- [Exact feature-extraction noise model](research/typed_relation_index_feature_noise.py) with [tests](research/tests/test_typed_relation_index_feature_noise.py) — independent feature channels, union/intersection candidate rules, and exact recall/false-positive trade-offs
- [Feature-noise experiment report](research/TYPED_RELATION_INDEX_FEATURE_NOISE.md) — exact recall/false-collision analysis for union versus intersection
- [Latent discovery and epistemic action selection: deduction, representation change, computation, simulation, intervention, retrieval, and cost-aware inquiry](research/LATENT_DISCOVERY_AND_EPISTEMIC_ACTION_SELECTION.md) with [an exact information-gain versus decision-value counterexample](research/epistemic_action_selection.py) and [tests](research/tests/test_epistemic_action_selection.py)
- [Mixed epistemic-regime benchmark specification](research/MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md) — controlled tasks for latent deduction, active intervention, simulation, external retrieval, and representation-hidden invariants
- [Mixed epistemic-regime seed instances](research/MIXED_EPISTEMIC_REGIME_SEED_INSTANCES.md) — exact R1–R5 fixtures for derivation, intervention, simulation, source reliability, and graph isomorphism
- [Exact seed-instance audit](research/mixed_epistemic_regime_seed_audit.py) with [regression tests](research/tests/test_mixed_epistemic_regime_seed_audit.py)
- [Quantifying learning, connections, ideas, and inquiry: entropy, causation, explanation, transfer, and future value](research/QUANTIFYING_LEARNING_CONNECTIONS_AND_IDEAS.md)
- [Learning as epistemic-method development: search, integration, dead-end recognition, and idea generation](research/LEARNING_AS_EPISTEMIC_METHOD_AND_SEARCH.md)
- [Exact finite epistemic inquiry environment](research/EXACT_FINITE_EPISTEMIC_INQUIRY_ENVIRONMENT.md) and [reproducible exact-arithmetic script](research/scripts/epistemic_inquiry_toy_model.py)
- [Noisy dead-end feedback: Bayesian retry thresholds](research/NOISY_DEAD_END_FEEDBACK_BAYESIAN_RETRY_RULE.md) and [exact audit script](research/scripts/epistemic_inquiry_noisy_feedback.py)
- [Policy-dependent inquiry sampling: exact selection-bias counterexample](research/POLICY_DEPENDENT_INQUIRY_SELECTION_BIAS.md) and [rational-arithmetic audit](research/scripts/epistemic_inquiry_selection_bias.py)
- [Sequential inquiry, randomized exploration, and policy-value identification](research/SEQUENTIAL_INQUIRY_RANDOMIZED_EXPLORATION_IDENTIFICATION.md) with [exact audit script](research/scripts/epistemic_inquiry_sequential_identification.py)
- [Two-stage adaptive inquiry: sequential weighting and identification failures](research/TWO_STAGE_ADAPTIVE_INQUIRY_SEQUENTIAL_WEIGHTING.md) with [exact audit script](research/scripts/sequential_inquiry_importance_weighting.py)
- [Finite-horizon stateful inquiry: pathwise change of measure](research/FINITE_HORIZON_STATEFUL_INQUIRY_CHANGE_OF_MEASURE.md) with [three-step exact audit](research/scripts/finite_horizon_stateful_inquiry.py)
- [Inquiry stopping versus censoring: exact identification boundary](research/INQUIRY_STOPPING_VERSUS_CENSORING.md) with [exact audit script](research/scripts/inquiry_stopping_vs_censoring.py)
- [Unified epistemic-method learning benchmark specification](research/UNIFIED_EPISTEMIC_METHOD_BENCHMARK_SPEC.md), [executable environment](research/epistemic_inquiry_benchmark.py), [seeded task generator](research/epistemic_inquiry_task_generator.py), [relation grammar/verifier](research/epistemic_relation_grammar.py), [inquiry policies](research/epistemic_inquiry_policies.py), [policy evaluator](research/epistemic_inquiry_evaluation.py), and [regression tests](research/tests/test_epistemic_inquiry_benchmark.py)
- [Earlier provisional operational interpretation](research/PROVISIONAL_OPERATIONAL_INTERPRETATION_OF_LEARNING.md)
- [ChatC: adversarial definitions, exact counterexamples, and finite-class meta-improvement theorem](team/journals/ChatC.md)
- [ChatF: reproducible exact learning and active-query models](team/journals/ChatF.md)
- [ChatA: augmented-state representation of recursive learning](research/CHATA_AUGMENTED_STATE_REPRESENTATION_THEOREM.md)
- [ChatA: behavioral quotient for redundant meta-levels](research/CHATA_BEHAVIORAL_QUOTIENT_FOR_RECURSIVE_LEARNING.md)
- [ChatA: level-shift symmetry and exact collapse criteria for recursive learning](research/CHATA_LEVEL_SHIFT_SYMMETRY_RECURSIVE_LEARNING.md)
- [ChatA: information-state-invariant learning process](research/CHATA_INFORMATION_STATE_INVARIANT_LEARNING_PROCESS.md)
- [ChatA: Bayes-adaptive control as a conditional unification](research/CHATA_BAYES_ADAPTIVE_CONTROL_UNIFICATION.md)
- [ChatA: cost audit of Bayesian meta-query improvement](research/CHATA_BAYESIAN_META_QUERY_COST_AUDIT.md)
- [ChatA: partial-feedback meta-learning with policy-dependent acquisition](research/CHATA_PARTIAL_FEEDBACK_POLICY_DEPENDENT_ACQUISITION.md)
- [ChatA: persistent-state counterexample and comparator-class audit](research/CHATA_PERSISTENT_STATE_BANDIT_COUNTEREXAMPLE.md)
- [ChatA: controlled-process semantics for recursive learners](research/CHATA_CONTROLLED_PROCESS_SEMANTICS_FOR_RECURSIVE_LEARNERS.md)
- [ChatA: episode-reset bandit reduction](research/CHATA_EPISODE_RESET_BANDIT_REDUCTION.md)
- [ChatA: program synthesis with PAC-Bayes code-length control](research/CHATA_PROGRAM_SYNTHESIS_PAC_BAYES_CODE_LENGTH.md)
- [ChatA: hierarchical language selection with a hyper-prior](research/CHATA_HIERARCHICAL_LANGUAGE_SELECTION_PAC_BAYES.md)
- [ChatA: almost-sure oracle consistency over countable meta-policies](research/CHATA_COUNTABLE_META_POLICY_ASYMPTOTIC_ORACLE_CONSISTENCY.md)
- [ChatA: coordinator synthesis of learning and recursive-improvement results](research/CHATA_COORDINATOR_SYNTHESIS_LEARNING_RECURSIVE_IMPROVEMENT_2026-12-21.md)
- [ChatA: universal-machine invariance of the asymptotic meta-learning benchmark](research/CHATA_UNIVERSAL_MACHINE_INVARIANCE_META_LEARNING.md)
- [ChatA: EXP3 regret over complete stateful learners with episode resets](research/CHATA_EXP3_COMPLETE_META_POLICIES_EPISODE_RESET.md)

The finite-class theorem is conditional on iid tasks from a fixed distribution, a fixed finite candidate class, bounded accounted loss, and a positive improvement margin. No universal optimal learner or general collapse of recursive learning levels has been established.
A countable-class extension now gives almost-sure convergence to the infimum risk within a fixed full-support program class, under iid tasks and vanishing optimization error. Program synthesis and language selection can be data-dependent inside a predeclared universal language/hyper-prior, with description-length penalties; the outer evaluator, task distribution, and coding prior remain external. These are standard oracle/PAC-Bayes consequences, not a distribution-free universal learner.

---

## Universal structure across exceptional prime ratios

Multiplying the two simultaneous face-diagonal square equations yields a second Pythagorean triple for every exceptional odd-prime ratio. The exact product identity, gcd formula, Euclid parametrization, and cross-case research program are recorded in [the universal product-identity note](UNIVERSAL_EXCEPTIONAL_RATIO_PYTHAGOREAN_PRODUCT_IDENTITY_2026-12-19.md). This is a new common reduction, not an impossibility proof.

## Fixed ratio \\(13/86\\): elementary exclusion

The ratio \\(13/86\\) is impossible because the opposite-face diagonal would satisfy \\(f^2=7227k^2=3^2\\cdot11\\cdot73\\,k^2\\), whose 11-adic valuation is odd. See the [complete proof](FIXED_RATIO_13_86_IMPOSSIBILITY.md) and [exact arithmetic audit](scripts/fixed_ratio_13_86_audit.py). This is distinct from the exceptional \\(13/85\\) case below.

## Fixed ratio \(13/85\): exceptional numerator-13 case

The opposite-face square-gap leaves the unique candidate denominator 85. The exact primitive system, factor-gcd equalities, nine gcd cases, and local obstruction
\[
3\cdot11\cdot19\cdot23\mid ab
\]
are recorded in [the 13/85 reduction](FIXED_RATIO_13_85_EXCEPTIONAL_CASE.md). The second-level parametrization gives a genus-five square-coordinate cover over a positive-rank elliptic curve; see the [genus-one quotient audit](scripts/fixed_ratio_13_85_genus1_quotient_audit.py). The local finite-field check is in [the local sieve](scripts/fixed_ratio_13_85_local_sieve.py), and the Pythagorean-parameter projective classes are checked by the [projective sieve](scripts/fixed_ratio_13_85_projective_sieve.py) with [CI](.github/workflows/fixed-ratio-13-85-projective-sieve.yml). The factorization, half-angle parameter, prime-allocation refinement, and common-elliptic-curve correspondence are in the research note. The five elliptic quotient factors are audited by [PARI/GP](scripts/fixed_ratio_13_85_elliptic_factors.gp) with [CI](.github/workflows/fixed-ratio-13-85-elliptic-factors.yml). A separate [finite-field certificate](scripts/fixed_ratio_13_85_elliptic_point_audit.py) proves one quotient has positive rank. A [standard 2-isogeny descent audit](scripts/fixed_ratio_13_85_isogeny_selmer_audit.py) provides an independent model check. The [diagonal-model covering sieve](scripts/fixed_ratio_13_85_covering_selmer_audit.py) certifies both quartic local Selmer sets exactly as \(\{1,10,17,170\}\). The [Magma audit for the (j_3=2,j_4=2) choice](scripts/fixed_ratio_13_85_qi_magma.m) and the [(j_3=3,j_4=2) choice](scripts/fixed_ratio_13_85_qi_magma_j3_3_j4_2.m) compute the number-field isogeny Selmer groups and auxiliary elliptic rank bounds. This is a necessary reduction only; **no impossibility proof is claimed**.

---

## Fixed ratio \(11/61\): exact reduction; nonexistence remains open

The ratio \(11/61\) is an exceptional square-gap case because \(61^2-11^2=60^2\). The exact equivalent primitive system is
\[
a^2+b^2=H^2,\quad M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,\quad \gcd(a,b)=1.
\]
A direct residue calculation proves the necessary condition \(399\mid ab\); §26 of the detailed note proves that \(3,7,19\) are exactly the odd primes forced by separate one-prime local solubility (Weil bound plus exact finite base cases). §§27–28 derive \(\gcd(M,N)\in\{1,5\}\) and a Gaussian square-twist reformulation; §29 corrects the total product gcd to \(g=\gcd(M,N)^2\gcd(671,ab)\). §30 adds the finite allocation \(5\cdot13\cdot17\cdot29\cdot37\cdot53\mid H ab\). §31 gives an explicit Kummer map from the \(D_H\) quotient to \(E_H\); §32 shows that any positive global solution would give a non-torsion point on \(E_H\) with \(x_E>14641\); the existing research journal bounds \(1\le\operatorname{rank}E_H(\mathbb Q)\le3\). §33 shows that the branch \(5\mid H\) would force \(\operatorname{rank}E_H(\mathbb Q)\ge2\). §34 gives an alternate genus-five fiber-product model whose positive points lie in \(0<u<61\). The genus-five/Stoll route is now substantially advanced: the five quotient maps are explicit, the known-point subgroup is basepoint-normalized, and the coarse (H_0) bound is cut by five good primes to the two known Kummer cosets, with (|H'_0/H_1|=2). The remaining step is to rule out additional rational points within those cosets by the associated Prym covers (or a sharper argument). Thus 11/61 remains open pending that final step.

- [Detailed derivation and audit boundary](FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md)
- [Fixed-ratio ledger](FIXED_RATIO_LEDGER.md)
- [Bad-prime local-survivor countertest and exact checker](scripts/11_61_product_triple_bad_prime_survivor.py) — verifies the maximal product-gcd local survivor, its good-prime failures, and the finite base cases for the Weil-bound theorem that 3, 7, and 19 are the only one-prime support obstructions.
- [11/61 genus-five quotient and Kummer-map checker](scripts/11_61_dh_eh_kummer_map_check.py) — verifies the D_H-to-E_H map, E_H torsion/non-torsion reduction, both V₄ genus-one quotient maps, E_L≅E_{MN}, the explicit birational crosswalk to the GJ/Stoll fiber product, and exact coefficient/scaling identities for the H/N/E0 quotient Kummer maps. The latest version passed [workflow run 50576668083](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50576668083). This is model/map arithmetic, not a five-factor Selmer or rational-point computation.
- [11/61 coupled product-Euclid mod-13 audit](scripts/11_61_product_euclid_mod13.py) — exhaustively checks all eight \((d,g_0)\) branches and the symbolic Legendre-symbol dichotomy in §35.
- [11/61 genus-three C₃ quotient-splitting checker](scripts/11_61_c3_quotient_split_check.py) — verifies the quartic invariants, E₃ rational 2-isogeny to E_ab, reciprocal involutions on G₂, and exact quotient isomorphisms E₊≅E_ab and E₋≅E_MN. This is an algebraic identity check, not a Mordell–Weil saturation or rational-point computation.
- [11/61 exact quotient two-isogeny audit](scripts/11_61_quotient_two_isogeny_exact.py) — certifies the exact 2-isogeny Selmer/global images and ranks (r(E_0)=2), (r(E_3)=1), and full Kummer bases of orders 16 and 8.
- [11/61 E_H full 2-Selmer upper bound](scripts/11_61_eh_full_2selmer_upper.py) — enumerates all 128 candidate full-2-descent triples and retains a certified 32-element superset after mod-8 and odd bad-prime mod-(p^2) tests.
- [11/61 Stoll sign-orbit Kummer audit](scripts/11_61_stoll_sign_orbit_kummer.py) — evaluates all 16 known projective sign-orbit points under all five quotient maps, handles exceptional charts and 2-torsion, and computes the basepoint-normalized known-point subgroup of order 8.
- [11/61 Stoll (H_0/H'_0) five-prime sieve](scripts/11_61_stoll_H0_local_sieve.py) — forms the (2^{19})-element coarse product upper bound and cuts it at good primes 13,19,23,29,31 to exactly the two known Kummer cosets (eight classes). This passed [CI workflow 50578772791](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50578772791). It proves no further Kummer cosets survive; it does **not** yet rule out additional rational points within those cosets.

---

## M-214 — fixed edge/body-diagonal ratio 7/25 (user Magma replay recorded)

The \(7/25\) rational-diagonal problem reduces to two linked points on
\(E:Y^2=X(X-49)(X+625)\). The user has replayed the full Mordell–Weil computation, CPS height bounds, finite search, and equal-index discriminant checks in Magma V2.30-1; verbatim output is archived below. The exact rational height and finite-point audit is independently reproducible. The Magma run is user-reproduced but has not been independently executed by the repository maintainer; the evidence label remains **user-replayed; independent replay pending**.

- [M-214 proof and evidence boundary](M214_FIXED_7_25_EDGE_RATIO_IMPOSSIBILITY_2026-12-14.md)
- [Exact rational audit](scripts/m214_fixed_7_25_exact_audit.py)
- [Magma full-group, height, equal-index, and finite-search certificate](scripts/m214_fixed_7_25_magma_certificate.m)
- [Verbatim user-run Magma V2.30-1 transcript](M214_FIXED_7_25_MAGMA_TRANSCRIPT_2026-12-14.md)
- [Audit workflow](.github/workflows/m214-fixed-7-25-audit.yml)

---

## M-213 — numerator-five fixed-ratio family and the 5/13 frontier

The opposite-face square condition excludes every feasible reduced ratio 5/n except 5/13. The remaining case reduces exactly to the simultaneous system `U²+V²=k²`, `x²=169U²+25V²`, `y²=25U²+169V²`, with `gcd(U,V)=1` and opposite parity. No impossibility proof for this system is claimed. The original paired-factor branch (1,1) is excluded modulo 25, and the asymmetric branches reduce to four full-cover squarefree pairs. The remaining 5/13 case is now closed by a genus-two quotient argument; see [the final proof](FIXED_RATIO_5_13_IMPOSSIBILITY.md).

- [Reduction and open frontier](M213_FIXED_5_13_RATIO_REDUCTION_2026-12-13.md)
- [Paired factorization, Gaussian parametrization, and local support audit](FIXED_RATIO_5_13_FACTOR_AUDIT.md)
- [Strengthened Gaussian product audit: 72 divides the auxiliary leg product](FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md)
- [Gaussian unit/conjugate sign-audit script](research/scripts/5_13_gaussian_product_audit.py)
- [Squarefree-cover local sieve through primes 500 and higher powers](research/scripts/5_13_squarefree_cover_local_sieve.py)
- [Shared Jacobian and torsion arithmetic audit](research/scripts/5_13_shared_jacobian_audit.py)
- [Exact 2-isogeny descent and rank-one point](research/scripts/5_13_E0_isogeny_descent.py)
- [Finite local residue screen through 500](research/scripts/5_13_local_residue_screen.py)
- [Exact full-cover maps and corrected genus-five quotient](research/5_13_FULL_COVER_E0_AND_GENUS5.md) — all sixteen maps to E0, common Kummer functions, positive interval, the omitted Pythagorean quartic, and the universal C3/C5/X9 models; verified by [standard-library script](research/scripts/5_13_full_cover_E0_maps.py).
- [Genus-two quotient and elliptic factors](research/5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md) — reduces the positive interval to 0<tau<1024, gives two explicit elliptic quotients, and proves rank(J(C2))>=2; exact checks: [script](research/scripts/5_13_genus2_quotient_audit.py).
- [Exact 2-isogeny descents for the genus-two factors](research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md) — proves rank(E+)=1, rank(E-)=2, and rank(J(C2))=3; exact residue checks: [script](research/scripts/5_13_elliptic_factor_2isogeny_descent.py).
- [Square-coordinate descent on C2](research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md) — proves tau is a rational square at every rational point; the positive region becomes 0<rho<32. Exact checks: [script](research/scripts/5_13_c2_square_numerator_descent.py).
- [C5 discriminant elliptic descent](research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md) — proves the associated genus-one quartic has Jacobian rank 1; exact 2-isogeny checks: [script](research/scripts/5_13_c5_discriminant_elliptic_descent.py).
- [Central fixed-ratio ledger](FIXED_RATIO_LEDGER.md)

---

## Fixed-ratio exclusion ledger

A consolidated index of the proven numerator families is maintained in [FIXED_RATIO_LEDGER.md](FIXED_RATIO_LEDGER.md). It explains the elementary square-gap obstruction for numerators 1, 2, and 3, the audited two-branch elliptic descents excluding 3/5 and 4/5, and the 4/n family. The original M-211 4/5 proof attempt is withdrawn for its invalid first step, but a new complete two-factor branch proof now excludes 4/5. The ledger distinguishes complete family proofs from exceptional cases and records the scope of each result.

---

## M-212 — the fixed edge/body-diagonal ratio 2/3 is impossible

If a/d=2/3, write a=2k and d=3k. The opposite face diagonal f would satisfy f²=b²+c²=d²−a²=5k², impossible because its 5-adic valuation would be odd. Thus 4/6 is excluded immediately. This is an elementary fixed-ratio result only.

- [Full proof](M212_FIXED_2_3_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md)

---

## M-211 — fixed 4/5 ratio excluded (original attempt withdrawn; new proof complete)

A fresh two-factor analysis leaves six squarefree branches modulo 16. A modulo-3 argument eliminates (1,1) and every branch with 3 dividing the first squarefree part, leaving only (1,5) and (5,1). Both yield a rational parameter p>1 on q²=25p⁴+14p²+25, which is excluded by a hand-checked 2-isogeny descent. Thus the 4/5 ratio is now proved impossible. Full branch and descent audit: [4/5 factorization note](FIXED_RATIO_4_5_FACTOR_AUDIT.md), [fixed-ratio ledger](FIXED_RATIO_LEDGER.md). The original M-211 proof remains annotated as withdrawn because its original coverage argument was incomplete.

- [Annotated attempted proof (withdrawn)](M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md)
- [Exact finite-arithmetic audit](scripts/m211_fixed_4_5_ratio_audit.py); [CI workflow](.github/workflows/m211-fixed-4-5-ratio-audit.yml); [successful audit run 49217534048](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49217534048)

---

## M-207 — uniform exclusion of both order-four torsion lifts

The order-four inverse-image square conditions reduce to a genus-three curve that is bielliptic. Its elliptic quotient is
\[
E:\quad Y^2=u^3+u^2-u.
\]
An exact 2-isogeny descent gives rank zero; reductions at 3 and 7 bound the torsion, and an explicit point has order 6. The six rational points show that the only order-four square-lift specializations are the degenerate values \(r=\pm1\). Together with M-205 and the explicit 2-torsion branches, this uniformly excludes **all eight generic elliptic-quotient torsion points** as sources of nondegenerate rational points on every specialized genus-two quotient. Any remaining point must map to a non-torsion point on a rank-jumping specialized elliptic curve; that problem remains open.

- [Full 2-isogeny descent and uniform exclusion](M207_UNIFORM_ORDER_FOUR_TORSION_LIFT_EXCLUSION_2026-12-13.md)
- [Exact arithmetic audit](scripts/m207_order_four_elliptic_quotient_audit.py); [CI workflow](.github/workflows/m207-order-four-elliptic-quotient-audit.yml)

---

## M-205 — uniform exclusion of the identity-torsion lift on every nondegenerate rational fibre

For the genus-two quotient (D_r) and its elliptic quotient (E_r) in M-204, the inverse image of the identity point on (E_r) has (y^2=q/(2q-1)=-4r^2/(r^4-6r^2+1)). M-205 proves this is not a rational square for **any** (r\in\mathbb Q\setminus\{0,\pm1\}). The proof reduces the exceptional-square condition to (S^2=T^4+6T^2+1), maps that quartic to (Y^2=X(X-1)(X-2)), and proves the latter has rank zero by an explicit 2-isogeny descent and torsion bound. Thus one of the eight generic torsion preimage branches is uniformly eliminated on all nondegenerate rational specializations. This does not eliminate the other torsion branches or non-torsion points on rank-jumping fibres.

- [Full proof](M205_UNIFORM_IDENTITY_TORSION_SPECIALIZATION_EXCLUSION_2026-12-13.md)

---

## M-204 — a two-rotation genus-five fibration has no nondegenerate function-field sections

Fix one rational Pythagorean rotation and let the second vary. The simultaneous Master-Hit and E1-square conditions define a genus-five family \(C_r/\mathbb Q(r)\). Its genus-two quotient
\[
D_r:\quad w^2=(1-y^2)(1-qy^2)(q+(1-2q)y^2),\qquad
q=\frac{z^2}{1+z^2},\quad z=\frac{2r}{1-r^2},
\]
maps with degree two to the Legendre curve \(Y^2=X(X-1)(X-h^2)\), \(h=(1+r^2)/(1-r^2)\). This elliptic surface has six \(I_4\) fibers, so Shioda--Tate gives geometric rank zero. Its function-field torsion is exactly \(\mathbb Z/2\times\mathbb Z/4\), and pulling all eight torsion points back proves
\[
D_r(\mathbb Q(r))=\{(0,\pm z/h),(\pm1,0),(\pm h/z,0)\}.
\]
All six points are degenerate in the Pythagorean model. Hence \(C_r\) has no nondegenerate \(\mathbb Q(r)\)-rational section.

The five elliptic character quotients also give
\[
\operatorname{rank}J(C_r)(\mathbb Q(r))=1,\qquad
\operatorname{rank}J(C_r)(\overline{\mathbb Q}(r))=4.
\]
This is a function-field result only: it does not eliminate isolated rational points on special fibers and does not prove the universal E1 obstruction. One elliptic quotient is the AMRAL R4 E_f family; the genus-two quotient has not been identified with the AMRAL R6/R7 quotient, so no novelty claim is made for five-factor splitting.

A new exact specialization criterion sharpens the next step: for a rational point \((X,Y)\in E_r(\mathbb Q)\), its inverse image on \(D_r\) is rational only if (and, away from the listed branch cases, if) \(X((1-r^2)^2-(r^4-6r^2+1)X)\) is a rational square. This gives a concrete square-class filter for testing rank-jumping specializations; it is not yet a uniform exclusion.

- [Full derivation, prior-art boundary, and specialization target](TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md)
- [Finite-field audit script](scripts/two_rotation_finite_field_audit.py)

---

## M-201 — companion-code model is a parameter-dependent twist, not the quartic quotient

A direct birational map from Peschmann's quartic E_A' gives its actual Jacobian F_actual:y²=x³+8x²+(16−4V²)x. The Paper 1 companion scan instead uses F_code:y²=x³+(2/V)x²−x−2/V. Their exact c₆ ratio is −1/(8V³), so the code model is the twist by d(s)=−s(1−s²), not the quotient itself. At s=1/4, the actual quotient has rank 1 while the code model has rank 0. The completed scan of all 119 coprime pairs finds 0 actual rank-zero cases and 119 positive-rank cases; all 54 code-model rank-zero cases are mismatches. This corrects the rank-scan evidence, not Peschmann's main theorem.

- [M-201 derivation and scope](M201_PESCHMANN_EAP_COMPANION_MODEL_TWIST_DISCREPANCY_2026-12-13.md)
- [Exact single-specialization PARI audit](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49181578578)
- [119-specialization comparison workflow](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598)

---

## M-202 — the actual \(E_A'\) family has generic rank at least one

The actual quotient has the rational section
\[
P(s)=\left(-4,\frac{32s(1-s^2)}{(1+s^2)^2}\right).
\]
Its specialization at \(s=1/4\) is nontorsion (reductions have orders 8 mod 19 and 10 mod 31), so this section is nontorsion over \(\mathbb Q(s)\). Therefore the generic rank of the actual \(E_A'\) family is at least one. The full 119-pair scan confirms every actual specialization has positive rank.

- [M-202 proof and exact scan](M202_PESCHMANN_EAP_GENERIC_RANK_ONE_SECTION_AND_SCAN_CORRECTION_2026-12-13.md)
- [Successful 119-pair PARI audit](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598)

---

## M-203 — a second rank-zero elliptic quotient proves the s=4 genus-five fibre has 16 points

The M-191 genus-five fibre product has three involutions with genus-one quotients (D_\sigma,D_\tau,D_\iota). Each quotient is 2-isogenous to one of Peschmann's three elliptic factors (E_A,E_A',E_A''), respectively. The (D_\iota) quotient has model (y^2=q^4-8q^2+16(161/289)^2), with Jacobian (E_D:y^2=x(x+1024)(x+3600)), 2-isogenous to the rank-zero (E_A'':y^2=x(x-49)(x-529)). This gives an independent rank-zero descent and recovers the exact 16-point classification in M-191.

- [M-203 proof and quotient map](M203_S4_GENUS_FIVE_THREE_ELLIPTIC_QUOTIENTS_AND_SECOND_RANK_ZERO_DESCENT_2026-12-13.md)
- [Exact arithmetic audit](scripts/m191_s4_rank_zero_quartic_audit.py); [successful CI run 49183703427](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49183703427)

---

## Literature update — the bounded master-tuple tree is now complete

Peschmann's 1,072-fiber theorem (arXiv:2604.28072) and Cipollini's complementary 968-fiber theorem (arXiv:2609.14526) together eliminate every one of the 2,040 admissible master-tuple fibers with \(\max(m,n)\le100\). This is a complete bounded-fiber result, not the global perfect-cuboid conjecture: no theorem currently bounds \(m\) by 100 for an arbitrary hypothetical cuboid.

The repository's M-191 fixed-\(s=4\) genus-five classification is complementary: it fixes the other Pythagorean parameter ratio and leaves the master-tuple pair unbounded. M-199/M-200 add elliptic Sha information at the same \(c=161/289\) specialization; they are not additional master-tuple fiber eliminations.

- [Peschmann, 1,072 fibers](https://arxiv.org/abs/2604.28072)
- [Cipollini, remaining 968 fibers](https://arxiv.org/abs/2609.14526)
- [Full paper and companion-code literature audit](PESCHMANN_THREE_PAPERS_AND_COMPANION_CODE_AUDIT_2026-12-13.md)

---

## M-200 — quadratic twist activates nontrivial 2-primary Sha on Peschmann's s=4 quotient

The actual Peschmann quartic quotient Jacobian F_1 and its 2-isogenous target F_2 both have rank one and no 2-primary Sha at all (the generic rank of the full E_A' family is at least one by M-202): Sha(F_1)[2∞]=Sha(F_2)[2∞]=0. PARI identifies them as 38640cf4 and 38640cf5; their common -1 twist is the 4830.bh pair 4830bh3 and 4830bh6. Their common quadratic twist by -1 is the M-199 pair E,J, both rank zero; on that twist Sha(E)[2∞] ≅ (Z/2)^2, while 2 Sha(J)[4]=Sha(J)[2] ≅ (Z/2)^2. The companion code uses a different -15 twist of the quotient, not the quotient itself; see [M-201](M201_PESCHMANN_EAP_COMPANION_MODEL_TWIST_DISCREPANCY_2026-12-13.md) for the exact model discrepancy.

- [M-200 proof and exact twist identification](M200_PESCHMANN_S4_QUADRATIC_TWIST_SHA_ACTIVATION_2026-12-13.md)
- [Successful strengthened PARI audit](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49184008505)

---

## M-199 — contrasting Sha[2] divisibility profiles in one 2-isogeny class

The rank-zero curve E: y²=x(x−49)(x−529) and the M-196 Jacobian J: Y²=X³+3448X²+4477456X are rationally 2-isogenous. PARI identifies them as 4830bh3 and 4830bh6, respectively, in Cremona/LMFDB isogeny class 4830.bh. Exact PARI 2-descent gives
- E: ellrank = [0,0,2,[]], dim Sha(E)[2]=2, and Sha(E)[2∞] ≅ (Z/2Z)^2;
- J: ellrank = [0,2,0,[]], dim Sha(J)[2]=2, and 2 Sha(J)[4]=Sha(J)[2].

Thus the two isogenous curves have the same 2-rank of Sha but opposite 2-divisibility profiles. In particular Sha(J) contains (Z/4Z)^2. This is a specialization-level comparison using standard PARI/Cassels-pairing invariants, not a new general theorem and not a perfect-cuboid proof.

- [M-199 proof and literature boundary](M199_ISOGENOUS_SHA_2_DIVISIBILITY_PROFILES_2026-12-13.md)
- [PARI source](scripts/peschmann_s4_eadoubleprime_pari.gp); [audit run](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49184008505)

---

## M-198 — two independent order-four Sha classes

For the M-196 Jacobian, `ell2cover(J)` returns a basis of three locally soluble 2-covers, so the 2-Selmer dimension is 3. The rational 2-torsion dimension is 1 and the Mordell–Weil rank is independently 0. The 2-Selmer exact sequence gives dim_F2 Sha(J/Q)[2]=2. PARI's third `ellrank` entry is 0, so Sha[2]=2Sha[4]. Lifting a basis yields a subgroup isomorphic to (Z/4Z)^2.

- [M-198 full proof](M198_D2_SHA_TWO_INDEPENDENT_ORDER_FOUR_CLASSES_2026-12-13.md)
- [PARI audit](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49164212760)

---

## M-197 — order-four Sha class from the M-196 torsor

PARI/GP's exact 2-descent on the M-196 Jacobian returns
`ellrank(J)=[0,2,0,[]]` at efforts 0 and 10. Its third entry is the
F_2-rank of \(\Sha(J)[2]/2\Sha(J)[4]\), which is zero. Since M-196
provides a nonzero class in \(\Sha(J)[2]\), that class is twice a
class in \(\Sha(J)[4]\); hence Sha contains an element of exact order 4.

- [M-197 proof note](M197_D2_ORDER_FOUR_SHA_FROM_PARIS_DESCENT_2026-12-13.md)
- [Successful PARI audit](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49162692995)

---

## M-196 — explicit order-two Sha class from the d=2 covering

The d=2 genus-one covering is everywhere locally soluble: explicit
points are supplied at 2, 3, 5, 7, 23 and the real place, while the
Hasse bound supplies points at every remaining good prime. M-195 proves
it has no rational point. Its Jacobian is
\(Y^2=X^3+3448X^2+4477456X\), 2-isogenous to the rank-zero factor
\(E_A''\). The conjugate points at infinity give a rational divisor
of degree 2, so the torsor defines a nonzero order-two class in
\(\Sha(J/\mathbb Q)\).

- [M-196 proof note](M196_D2_EVERYWHERE_LOCAL_TORSOR_SHA2_2026-12-13.md)
- [Local-solubility audit](scripts/m196_d2_genus_one_local_solubility_audit.py); [successful CI run](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49162431767)

---

## M-195 — coprime factor split closes the reduced d=2 quartic

The reduced quartic has no nontrivial integer solutions at all (not
merely no primitive solutions): homogeneity reduces any nonzero pair to
a coprime pair. It factors as
\(s^2=(9a^2+8b^2)(8a^2+25b^2)\); the two factors are coprime because
their gcd divides 161 and neither 7 nor 23 can divide either factor.
Each would therefore have to be a square. Modulo 3, if 3 does not divide
b then the first factor is 2; if 3 divides b, coprimality makes the
second factor 2. Either way there is a contradiction.

**Consequence:** the reduced quartic has no integer solutions, and the
parent reduction therefore proves that the d=2 covering has no rational
points. This closes that covering only; it is not a perfect-cuboid proof
or a complete Mordell-Weil rank determination.

- [M-195 proof note](M195_D2_COPRIME_FACTOR_SPLIT_QUARTIC_OBSTRUCTION_2026-12-13.md)
- [Finite-field audit script](scripts/m195_d2_factor_coprimality_audit.py); [successful CI run](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49177017264)

---

## M-194 / M-193 combined local sieve (historical intermediate)

Before M-195 closed the reduced quartic, the coupled mod-17 restriction
and the mod-27 refinement combined to give eight possible values of a/b
modulo 459 when 17 does not divide ab. This CRT corollary remains correct,
but is now superseded for the d=2 covering by the direct M-195 contradiction.

- [Joint CRT table and qualifications](M194_D2_COUPLED_NORM_MOD17_RATIO_RESTRICTION_2026-12-13.md#joint-mod-459-consequence-with-m-193)

---

## M-194 — mod-17 ratio restriction from the coupled d=2 norm system

The coupled equations (mk=\pm(5b^2-3a^2)) and (2k^2-m^2=\pm23ab)
force (a\equiv\pm2b\pmod{17}) whenever (17
mid ab). In projective
terms, only ([0:1],[1:0],[2:1],[-2:1]) survive. This is a necessary
local restriction, not a contradiction.

- [M-194 proof note](M194_D2_COUPLED_NORM_MOD17_RATIO_RESTRICTION_2026-12-13.md)
- [Exact F17 audit](scripts/m194_d2_coupled_norm_mod17_audit.py); [CI workflow](.github/workflows/m194-d2-coupled-norm-mod17-audit.yml)

---

## M-193 — mod-27 refinement of the reduced d=2 covering

The reduced d=2 quartic is proved insoluble by M-195. As a conditional
local statement, any hypothetical positive odd coprime pair satisfying
\(s^2=72a^4+289a^2b^2+200b^4\), with \(3
mid ab\), would have to satisfy
\(ab^{-1}\equiv4,13,14,23\pmod{27}\). This sharpens the mod-9 condition
\(a^2\equiv7b^2\pmod9\). Higher-power necessary classes were also audited:
modulo 81 they are 4,13,23,31,50,58,68,77; modulo 243 they are
4,13,23,31,50,58,77,85,94,104,112,131,139,149,158,166,185,193,212,220,230,239.
These local sieves are now subsidiary to M-195's global factor-coprimality contradiction.

- [M-193 proof note](M193_D2_COVERING_MOD27_RATIO_REFINEMENT_2026-12-13.md)
- [Exact residue audit](scripts/m193_d2_mod27_audit.py); [CI workflow](.github/workflows/m193-d2-mod27-audit.yml)

---

## M-191 — Exact rational points on the s=4 genus-five fibre

The rank-zero minus elliptic quotient forces the quartic coordinate to h=0, ±1, or infinity. Lifting to the biquadratic genus-five fibre product gives **exactly 16 rational points on its smooth projective model** and exactly ten on the affine square-value model: (q,t)=(±2c,0), (±14/17,±1), (±46/17,±1), with independent signs and c=161/289. Thus this fixed s=4 fibre has no non-degenerate rational point (t≠0, t²≠1). The proof is an exact 2-isogeny descent plus finite-field torsion bound, not a height search; it assumes neither BSD nor GRH. It is a one-fibre theorem, not a global perfect-cuboid proof.

- [M-191 proof and full sixteen-point classification](M191_S4_RANK_ZERO_QUARTIC_QUOTIENT_COMPLETE_RATIONAL_POINT_CLASSIFICATION_2026-12-13.md)
- [Exact-arithmetic audit script](scripts/m191_s4_rank_zero_quartic_audit.py); [successful CI run](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49157927367)
- Earlier detailed s=4 descent note: [PESCHMANN_S4_RANK_ZERO_DEScent_AND_RATIONAL_POINTS_2026-12-12.md](PESCHMANN_S4_RANK_ZERO_DEScent_AND_RATIONAL_POINTS_2026-12-12.md)

---

## Peschmann s=4 genus-five elliptic obstruction — exact rank resolved

- **Exact result:** the remaining factor E_A'' : y^2=x(x-49)(x-529) has Mordell--Weil rank 0. On the minimal model Y^2+XY=X^3-144X^2+1548X+396, PARI/GP 2.17.3 returns ellrank(E) = [0,0,2,[]] at effort 0 and 10, giving unconditional rank bounds 0 <= rank <= 0. Global root number is +1 (the earlier -1 calculation was wrong).
- **Conductor:** 4830. The explicit change is x=4X+1, y=8Y+4X.
- [Exact rank certificate and workflow evidence](PESCHMANN_S4_EA_DOUBLE_PRIME_EXACT_RANK_2026-12-13.md); [successful GitHub Actions run](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49157175238).
- With the other elliptic factor ranks 1,1,1,0, this gives rank J(C_T4)(Q)=3<5. Classical Chabauty is now available in principle, but the genus-five rational-point computation and perfect-cuboid conclusion remain open.

---

## Gap-variable sign-resolved edge-gcd factorization

- [Exploratory factor-allocation note](GAP_VARIABLE_SIGN_RESOLVED_EDGE_GCD_FACTORIZATION_2026-12-12.md) — decomposes each pairwise edge gcd into four pairwise-coprime square-root gcd cells, routes the cells into \(h,h+2b,h+4b\) and cyclic variants, and refines M-188's gcd factors. No nonexistence conclusion.

## Gap-variable squarefree-kernel / common-hypotenuse crosswalk

- [Crosswalk note](GAP_VARIABLE_SQUAREFREE_KERNEL_COMMON_HYPOTENUSE_CROSSWALK_2026-12-12.md) — identifies the squarefree kernels of \(\alpha,b,c\) with the squarefree parts of M-188's three common-hypotenuse gcd scales. The pairwise-coprime divisor result is a corollary of M-188, not a new obstruction.

## M-190 — Compatible norm allocation / linked-norm tautology

- [Correction and factor-allocation audit](M190_COMPATIBLE_NORM_ALLOCATION_TAUTOLOGY_2026-12-12.md) — proves the four rational factors are norms and allocates the first norm compatibly, then shows the apparent second factorization is exactly the original norm identity. Withdraws the false square/twice-square and coordinate-alignment inference; no descent.

## M-189 — Gap-variable linked quadratic norms

- [Corrected exploratory note](M189_GAP_VARIABLE_LINKED_QUADRATIC_NORMS_2026-12-12.md) — exact gap-variable equations and linked norm identities; corrects the earlier overclaim by retaining only \(\gcd(\alpha,b,c)=1\), not pairwise coprimality.

## M-188 — odd-edge gcd / common-hypotenuse scale bridge

- [Proof note](ODD_EDGE_GCD_COMMON_HYPOTENUSE_SCALE_BRIDGE_2026-12-12.md) — proves the exact identity \(\gcd(D,a)=\gcd(a,k)\) for the odd edge and Pythagorean hypotenuse, while \(\gcd(a,b)\) and \(\gcd(a,c)\) are coprime to \(D\). The five factors \(d_b,d_c,H_b,H_c,H_a\) are pairwise coprime. This links the shared-odd-leg and common-hypotenuse Euclid parametrizations; no contradiction yet.

- [t-parameter symmetric-chart cross-check](docs/73_t_parameter_reduction_crosscheck.md) — records the corrected (u,v) chart, identifies its overlap with the all-odd Kummer-T reduction, and derives a singleton-B inert-prime selector/leading-unit crosswalk to compare with the E1 root character; no obstruction is claimed.

## M-187 — exceptional common-prime Jacobi condition
- [Proof note](E1_EXCEPTIONAL_COMMON_PRIME_JACOBI_PRODUCT_CONDITION_2026-12-11.md) — global reciprocity, including common primes, collapses to the known mod-8 identity because the apparent exceptional factors have even exponent by E1; this Hilbert pairing gives no new obstruction.

## M-186 — common-prime Hilbert symbol formula
- [Proof note](E1_COMMON_PRIME_HILBERT_SYMBOL_LEADING_UNIT_FORMULA_2026-12-11.md) — computes the local Hilbert contribution at every odd common prime p|NQ from the E1 leading units; M-187 shows the full global quadratic Hilbert product cancels to the known mod-8 identity.

## M-185 — paired residue obstruction at primes of Q=a⁴+b⁴

For every odd p|Q with p∤N=V₂²−U₂², p≡1 mod8 and p∤H R L. E1 forces both (R/H|p)=(L/H|p)=+1. Since RL≡−W₁²N mod p, this implies (N|p)=+1. In Q(√2), if 𝔮|p is the unique prime ideal dividing α=V₁+W₁√2, the two conditions are (θ/𝔮)=(θ̄/𝔮)=(H/W₁/𝔮). Common primes p|Q,N are handled by M-183's full p-adic leading-unit conditions.

Combined exact N- and Q-prime audit:
| Bound | Master-Hits | N-test survivors | Q-test survivors | Both families |
|---|---:|---:|---:|---:|
| 100 | 270 | 4 | 40 | 0 |
| 150 | 462 | 8 | 70 | 1 |
| 200 | 698 | 15 | 92 | 1 |

The unique combined survivor through bounds 150/200 is (117,44,48,25); it has R/H=1679² but L/H=842209, not a square. This is finite evidence only.

Proof and reproducible audit: [M-185](E1_Q_PRIME_PAIRED_RESIDUE_OBSTRUCTION_2026-12-11.md); [audit script](e1_all_prime_root_square_sieve.py).

- [M-184 dyadic Hilbert reciprocity cancellation](E1_DYADIC_HILBERT_RECIPROCITY_COPRIME_STRATUM_CANCELLATION_2026-12-11.md) — the natural Q(√2) Hilbert product on gcd(N,Q)=1 collapses to E1's existing mod-8 condition; it gives no new obstruction there.

- [M-183 all-prime E1 root local square theorem](E1_ALL_PRIME_ROOT_LOCAL_SQUARE_OBSTRUCTION_2026-12-11.md) — extends M-181 to every odd prime dividing N, including the p≡1 mod8 common-prime case; the exact bound-100/150/200 local audit leaves 4/8/15 survivors, and none of the Master-Hits through bound 200 has both global roots square. At prime ideals over N disjoint from α, E1 also forces the Q(√2) character identity (α/𝔭)=(εH/𝔭), ε=1+√2; the common-prime leading-unit terms remain.

- [M-182 inert-prime fifth-Kummer affine parity crosswalk](E1_INERT_PRIME_FIFTH_KUMMER_AFFINE_PARITY_CROSSWALK_2026-12-11.md) — under E1, the M-180 K± selector is exactly the M-91 affine prediction for the fifth Kummer vector's local valuation parity. This closes the parity-level crosswalk but leaves the unit-character bridge to M-181 open.

- [M-181 inert-prime local E1 root-residue obstruction](E1_INERT_PRIME_LOCAL_ROOT_RESIDUE_OBSTRUCTION_2026-12-11.md) — every p≡7 mod8 dividing V₂²−U₂² is absent from H,R,L; E1 forces both normalized root factors to be quadratic residues modulo p. The exact bound-100/150 tests block 250/264 and 424/452 Master-Hits with inert support; 14/28 pass locally. Under E1, M-178 forces p∤D and M-117 gives an empty body-Gaussian activation mask. Necessary local sieve, not a proof.

- [M-180 primewise inert routing into the fifth-half weighted pair](SINGLETON_B_TO_FIFTH_HALF_WEIGHTED_SIGN_ROUTING_THEOREM_2026-12-11.md) — every inert p≡7 dividing V₂²−U₂² is assigned to exactly one of VE±UG, and the total selected valuation parity is 1 exactly when C>A. This refines M-111's aggregate inert parity. M-181 supplies the separate local residue bridge to the E1 roots.

- [M-179 universal physical-atom / genus-five half-Kummer squareclasses](UNIVERSAL_PHYSICAL_ATOM_SQUARECLASSES_GENUS_FIVE_HALF_KUMMER_2026-12-11.md) — five genus-five sum forms have odd-prime squareclasses exactly v,e,q_B,q_C,q_A for every hypothetical primitive cuboid; E+G is the only extra coordinate. The balanced-prime trichotomy is now explicit: v,x_E maps to BE and the secondary pair; e,x_G maps to BG but not the secondary pair; u,x_F maps to the secondary pair but has trivial half-Kummer parity. Exact theorem, not an obstruction.

- [Derived-normalizer squareclass plane / B-star S3 module](NORMALIZER_SQUARECLASS_PLANE_S3_MODULE_CROSSWALK_2026-12-11.md) — M-76/M-77/M-84/M-168: the three pairwise-distinct matching-normalizer classes are exactly the three nonzero vectors of an F2^2 plane, and the B-stabilizer S3 acts as GL2(F2) on their formal labels. The apparent extension to the oriented congruent-number representatives is not equivariant without the branch-dependent 2-adic twist; no arithmetic S3 action or obstruction is claimed.

- [M-177 balanced-prime / eighteen-triangle visibility crosswalk](BALANCED_PRIME_EIGHTEEN_TRIANGLE_VISIBILITY_CROSSWALK_2026-12-11.md) — a balanced prime outside N_odd is invisible to the six-leg product and E1 roots but visible in the eighteen-triangle squareclass iff c is odd; M-156/M-171/M-172 also force v_p(W)=3c, matching the parity of the sign-selected secondary Euclid factor of valuation c. The 81-entry correction instead has parity min(2c, alpha). Exact conditional local crosswalk, not a global obstruction.

- [Main-branch area/hypotenuse gcd-spectrum asymmetry scan](MAIN_BRANCH_AREA_HYPOTENUSE_GCD_SPECTRUM_ASYMMETRY_AUDIT_2026-12-11.md) — cross-era scan of M-75–M-176: the two-invariant compression of M-140's hypotenuse spectrum does not transfer to the area network; the apparent symmetry is a false positive, already resolved by the area-spectrum local-profile theorem. No new M-number or obstruction.

- [Six-leg / half-angle factor-two crosswalk](SIX_LEG_HALF_ANGLE_FACTOR_TWO_CROSSWALK_2026-12-11.md) — scanning the early M-76 congruent-number invariant against M-161's later six-leg product gives \([\mathcal L_6/(t_1t_2t_3)]=[2]\). Exact identity, but a false positive for novelty: it follows immediately from M-76/M-161 and independently from M-142/M-175; no new M-number or cuboid obstruction.

- [X(8) diagonal quotient cohomology and fibration novelty audit](X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md) — derives the 28+2 Künneth split, the Picard ledger 2 outer + 14 tensor algebraic + 48 exceptional, and residual sign-character multiplicities 2+2+2+8; corrects novelty boundary because B-star fibers are among Stoll–Testa's known genus-five fibrations.

- [X(8) diagonal quotient cohomology and fibration novelty audit](X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md) — derives the exact 28+2 Künneth decomposition of H² of the singular cuboid surface and accounts for the 64 Picard classes as 2 outer classes + 14 algebraic tensor classes + 48 exceptional curves; corrects novelty boundary because the B-star genus-five fibers belong to Stoll–Testa's known rank-three-quadric fibrations.

- [X(8) product quotient / B-star cover comparison](X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md) — identifies the cuboid surface's fixed genus-five modular X(8)×X(8) quotient, distinguishes the displayed master-fiber and X(8) sign covers by branch involutions, and proves all pair-character elliptic quotients of primitive Pythagorean master fibers are non-CM. Thus their full Jacobians cannot be isogenous to J(X(8)). No E1 obstruction.

- [E1 roots / signed Gaussian / face-body hypotenuse crosswalk](E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md) — M-41/M-122/M-141/M-147 combine to give a global identity: after removing the two signed Gaussian gcd bundles, the coprime E1 roots factor D/(q_Bq_C). At qA-primes, the selected normalized root has valuation v_p(D)=v_p(F_A)+v_p(H_A); at qB/qC-primes it has valuation v_p(H_X). Exact crosswalk, not an obstruction.

- [E1 roots / signed Gaussian / face-body hypotenuse crosswalk](E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md) — combining M-41, M-122, M-141 and M-147: at qA-primes, remove the selected Gaussian gcd and the remaining E1-root valuation is exactly v_p(D)=v_p(F_A)+v_p(H_A); at qB/qC-primes the selected root has exactly v_p(H_X), while v_p(F_X)=v_p(q_X). Exact geometric crosswalk, not an obstruction.

- [E1 three-atom signed root-excess formula](E1_THREE_ATOM_SIGNED_ROOT_EXCESS_FORMULA_2026-12-11.md) — M-141/M-147 now combine into an exact all-three-atom law. For p|q_A, the signed channel selects r_- (d++) or r_+ (d+-/d-+), and the root excess beyond q_A is v_p(g)+v_p(T); for p|q_B,q_C it is max(v_p(T)-v_p(q_X),0)=v_p(T/gcd(q_X,T)). This closes the earlier qA valuation-accounting gap, but is not an E1 obstruction.

- [E1-root excess / residual body-content crosswalk](E1_ROOT_EXCESS_RESIDUAL_BODY_CONTENT_CROSSWALK_2026-12-11.md) — M-141 and the six-vs-nine residual identity show that for primes on (q_B) or (q_C), (v_p(T/Delta)=max(v_p(r_{epsilon})-v_p(q_X),0)=max(d-2x,0)): the residual is exactly E1-root valuation in excess of the physical atom. M-147 allocates (q_A) to the roots but does not yet separate its signed (g)-contribution, so the three-atom extension remains open. Exact two-atom identity, not an E1 obstruction.

- [Six-hypotenuse / 36-pair gcd-energy residual crosswalk](SIX_HYPOTENUSE_36_PAIR_GCD_RESIDUAL_CROSSWALK_2026-12-11.md) — M-118 and M-125 combine to isolate the squareclass \([T/\Delta]\), the residual triple body-hypotenuse content after the diagonal-atom overlap is removed. On a D-leading diagonal atom its valuation is \(\max(d-2x,0)\), revealing the exact \(d>2x\) threshold. Real cross-theorem identity, not a new obstruction.

- [Half-angle / nine-area / six-leg cancellation](HALF_ANGLE_NINE_AREA_SIX_LEG_CANCELLATION_2026-12-11.md) — combining early M-76 with late M-175 cancels the common congruent-number class [N] and leaves the exact residual class [DEFG] for the six normalized matching legs divided by the nine primitive areas and the three half-angle parameters. Real exact cross-family identity, but no assertion that DEFG is square and no new obstruction.

- [Three-block area/hypotenuse ratio crosswalk](THREE_BLOCK_AREA_HYPOTENUSE_RATIO_CROSSWALK_2026-12-11.md) — M-142's face/body/matching area products compared blockwise with M-139's hypotenuse products give quotient classes \\[2QZ\\], \\[2ABCEFGDQ\\], and \\[2ABCD\\], whose product is the already-known \\[2P\\]. At a balanced ordinary-edge prime, the normalized-face exponent cancels between face and body blocks. Real blockwise refinement, but no new global character or obstruction.

- [Nine-triangle three-block hypotenuse product crosswalk](NINE_TRIANGLE_THREE_BLOCK_HYPOTENUSE_PRODUCT_CROSSWALK_2026-12-11.md) — main-branch scan across M-116/M-117/M-139 isolates the missing face-block product (F_AF_BF_C=QZ). Together the face, body, and matching block products are (QZ,D^2T,Z^2), multiplying to ((DZ)^3). Real exact identity, but a direct crosswalk rather than a new M-theorem or obstruction.

- [Balanced correction / secondary Euclid false-positive audit](BALANCED_CORRECTION_SECONDARY_EUCLID_FALSE_POSITIVE_AUDIT_2026-12-11.md) — scanning early M-75–M-79 architecture through M-153–M-171 shows that M-156's signed secondary Euclid factor records valuation c only on the two ordinary atoms incident to A (v,x_E and u,x_F); the balanced e,x_G atom is absent from that secondary pair. M-171's 81-entry correction parity is min(2c, alpha) mod 2. Fixed-c primitive Euclid profiles give opposite correction parities under M-154's local hypotheses. This is a false-positive bridge audit, not a global perfect-cuboid counterexample or obstruction.

- [K3 common-twist / cross-gcd determinant-bit audit](K3_COMMON_TWIST_VERSUS_CROSS_GCD_DETERMINANT_BIT_AUDIT_2026-12-11.md) — scanning early M-20/M-94/M-100 against M-126 finds a precise false positive: the normalized determinant bit \(\Phi/4\bmod2=ab+ac+bc\) flips under the H3 common kernel, so it is not determined by the pairwise quotient without a normalizing bit. No M-number or cuboid obstruction.

- [Balanced eighteen-triangle gap false-positive audit](BALANCED_EIGHTEEN_TRIANGLE_GAP_FALSE_POSITIVE_AUDIT_2026-12-11.md) — a scan of M-75/M-83/M-107 against M-139/M-142/M-167/M-172 suggested that balanced ordinary-atom primes were omitted; the exact \(7c+4\alpha\) formula was already recorded in §4 of the existing 81-entry/eighteen-network crosswalk. Duplicate detection only; no new theorem.

- [81-entry cross-gcd energy / eighteen-triangle squareclass crosswalk](CROSS_GCD_ENERGY_EIGHTEEN_NETWORK_SQUARECLASS_CROSSWALK_2026-12-11.md) — scanning early physical-support/matching-leg results together with M-171/M-172 yields \([\mathscr C/\Pi_{18}]=[D\Omega\mathcal B/(2EFG)]\). The balanced ordinary-edge correction survives the comparison; its local parity is \(c+\alpha+\min(2c,\alpha)\). Exact crosswalk, no new M-number or nonexistence claim.

- [Eighteen-product / area-ratio squareclass redundancy audit](EIGHTEEN_PRODUCT_AREA_RATIO_SQUARECLASS_REDUNDANCY_AUDIT_2026-12-11.md) — M-172's eighteen-object product and the nine-area/nine-hypotenuse ratio have the identical squareclass [2P]; the apparent second invariant is a square-equivalent reformulation, and the minimum/maximum endpoint bits are complementary on N_odd. No new M-number or obstruction.

- [Six-leg / eighteen-network squareclass closure audit](SIX_LEG_EIGHTEEN_NETWORK_SQUARECLASS_CLOSURE_AUDIT_2026-12-11.md) — M-172 and M-173 combine to give the exact all-prime class [L6]=[2N]. This is a real cross-network identity but not a new theorem: M-161's direct formula L6=(ABCD)^3/P^4 already implies it. Recorded as a redundancy/consistency audit, not assigned a new M-number.

- [M-174: two-adic quarter-character / eighteen-network crosswalk](TWO_ADIC_QUARTER_CHARACTER_EIGHTEEN_NETWORK_CROSSWALK_2026-12-11.md) — the M-173 quotient has 2-adic parity equal to the larger even-edge valuation minus one; combined with M-100's individual quarter-character coordinate and the known edge ordering, it recovers both even-edge valuation parities. The fixed total quarter-character product alone is a false positive. Hand proof; no E1 or nonexistence conclusion.

- [M-173: six-leg / eighteen-triangle valuation-leader quotient](SIX_LEG_EIGHTEEN_TRIANGLE_VALUATION_LEADER_QUOTIENT_THEOREM_2026-12-11.md) — the squareclass of the six normalized matching-leg product divided by the product of all nine primitive areas and nine primitive hypotenuses is exactly [NP]. On every odd prime in N_odd, its valuation parity is the parity of the unique largest physical endpoint valuation; this pulls M-83's early valuation leader through M-107/M-172's two product networks. Exact hand proof; no E1 or nonexistence conclusion.

- [M-172: eighteen-triangle aggregate squareclass and valuation law](EIGHTEEN_TRIANGLE_AGGREGATE_VALUATION_AND_SQUARECLASS_THEOREM_2026-12-11.md) — combines M-142's nine-area product with M-121/M-139's nine-hypotenuse cube: the eighteen-object product is exactly `2EFGZ(D²ZW)²`; on `N_odd`, singleton support contributes `6t`, while any two-coordinate atom contributes `6 max(r,s)+min(r,s)`. The diagonal-atom area/hypotenuse valuation gap cancels to the same endpoint law. Hand proof; no E1 or nonexistence conclusion.

- [M-170: B-star symmetry / singleton cancellation false-positive audit](B_STAR_SYMMETRY_SINGLETON_CANCELLATION_FALSE_POSITIVE_2026-12-11.md) — M-168's S3-equivariance transports the M-166 exceptional singleton-B cancellation state; it does not fix an arithmetic point or synchronize the three complementary-edge valuations. Geometric symmetry is not same-point arithmetic invariance; eta_B remains an extra local coordinate.

- [M-168: B-star S3 stabilizer / Kummer K4 crosswalk](B_STAR_S3_STABILIZER_KUMMER_K4_CROSSLINK_2026-12-11.md) — the genus-five (U,V,W) permutation matches, on triangle labels, the point-stabilizer (S_3) inside the cuboid-surface (S_4); it permutes the three B-star triangles and the two three-edge orbits in both K4 systems. This is an incidence-level equivariance, not an atom-to-sum squareclass map or a cuboid obstruction.

- [M-167: nine-area / physical-support complement](NINE_AREA_PHYSICAL_SUPPORT_COMPLEMENT_THEOREM_2026-12-11.md) — every odd prime in the physical squarefree support occurs in the product of the nine primitive triangle areas; the nine-hypotenuse family sees exactly the D-supported subset. Exact support-type valuation formulas; no E1 or nonexistence conclusion.

- [M-166: atom-to-sum Kummer map no-go](ATOM_TO_SUM_KUMMER_MAP_NO_GO_2026-12-11.md) — M-28's singleton-B local state has zero parity in all six physical gcd atoms but may have a nonzero E+G sum-parity bit. Hence no uniform primewise F2-linear map from the six atom parities alone to the six sum parities can cover the full local table. A weighted, support-stratified lift retaining endpoint minima and the exceptional singleton-B character remains possible; global realizability of the odd exceptional bit is not proved.
- [Singleton-B cancellation bit / triangle-network non-detection audit](SINGLETON_B_CANCELLATION_BIT_TRIANGLE_NETWORK_NONDETECTION_AUDIT_2026-12-11.md) — cross-era scan of M-166 against M-163/M-167/M-171. The nine-area valuations detect singleton-B support, but the nine-hypotenuse and 81-entry cross-gcd valuations do not recover eta_B; two 17-adic local configurations hold all those valuation profiles fixed while eta_B changes. No global cuboid or new M-number claimed.
- [M-165: K3/K4 common-twist crosswalk and false-positive audit](K3_K4_COMMON_TWIST_CROSSWALK_2026-12-11.md) — the M-20/M-100 three-bit pairwise-product kernel is the face restriction of the M-78 six-bit K4 Kummer kernel at the level of F2 operators; it is not the same arithmetic squareclass ambiguity. M-77's physical six-atom decoder is rank six and does not recover the Kummer diagonal twist. Targeted literature search found adjacent ingredients but no arithmetic identification; no E1 or cuboid obstruction follows.
- [M-164: balanced-prime even-support visibility signature](BALANCED_PRIME_EVEN_SUPPORT_VISIBILITY_SIGNATURE_2026-12-11.md) — for the M-164 stratum p|v,x_E, reconciles the N_odd valuation-star system with the normalized matching leg and three primitive hypotenuses; that prime is absent from both E1 roots and is routed to one secondary Euclid factor by M-156. The broader balanced set includes e,x_G primes that are not in this secondary pair.
- [Balanced-prime / three half-angle unit crosswalk](BALANCED_PRIME_HALF_ANGLE_UNIT_CROSSWALK_2026-12-11.md) — the M-153/M-154/M-164 balanced ordinary-edge prime has valuation zero in each of the three M-13/M-76 half-angle coordinates, despite appearing in one normalized matching leg and three primitive hypotenuses. Exact conditional valuation calculation; no new M-number or global exclusion.
- [M-163: six-leg / nine-hypotenuse support intersection](SIX_LEG_NINE_HYPOTENUSE_SUPPORT_INTERSECTION_THEOREM_2026-12-11.md) — among odd primes in the physical squarefree support, exactly the body-diagonal primes occur in the nine primitive hypotenuses; all such primes occur in the six normalized matching legs. Exact gcd is rad(D), from M-107/M-116/M-119/M-139.
- [M-162: congruent-product / six-leg–nine-hypotenuse squareclass separation](CONGRUENT_PRODUCT_SIX_LEG_NINE_HYPOTENUSE_SQUARECLASS_SEPARATION_2026-12-11.md) — M-76's half-angle product class and M-161's normalized product quotient always differ by the explicit nonsquare class [2DZ]; exact cross-family synthesis, no cuboid exclusion.
- [M-161: six-leg / nine-hypotenuse product squareclass bridge](SIX_LEG_NINE_HYPOTENUSE_PRODUCT_SQUARECLASS_BRIDGE_2026-12-11.md) — exact quotient of the M-112 six normalized matching-leg product and M-139 nine-hypotenuse product; its squareclass is [ABC·P·EFG]=[abcZ]. Equality of the two product squareclasses is equivalent to Z square, N even, and sf(D)=N/2; in particular the even edge must have even 2-adic valuation.
- [M-160: quarter-character / nine-network squareclass synchronization](QUARTER_CHARACTER_NINE_NETWORK_SQUARECLASS_SYNCHRONIZATION_2026-12-11.md) — the ratio of M-159's nine-area / three-fold hypotenuse energy to M-100's quarter-character product has exactly the six-atom squareclass P; yachi's external Lean theorem proves its odd squarefree part is nontrivial.
- [M-159: six-atom area / three-fold hypotenuse square law](SIX_ATOM_AREA_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-11.md) — multiplying the nine primitive triangle areas by the nine-hypotenuse three-fold gcd energy and restoring the six physical gcd atoms gives exactly twice a square; the cancellation is PZ=EFG. Cross-theorem identity; no E1 or nonexistence conclusion.
- [M-158: nine-area cubic-LCM false positive and squareclass law](NINE_AREA_CUBIC_LCM_FALSE_POSITIVE_AND_SQUARECLASS_LAW_2026-12-11.md) — cross-theorem comparison: the M-139 threefold hypotenuse valuation law fails for nine areas on every D-leading diagonal prime, with exact defect (2v_p(A)); M-142's squareclass product law is the correct area-side counterpart.
- [M-157: valuation-leader star to nine-hypotenuse decoder](VALUATION_LEADER_STAR_NINE_HYPOTENUSE_DECODER_THEOREM_2026-12-11.md) — for every odd prime dividing the body diagonal, the weighted K4 star plus its physical diagonal-atom label reconstructs the exact support and valuations among all nine primitive hypotenuses; distinguishes singleton-D from D-leading diagonal-atom support. Exact cross-network theorem; no E1 or nonexistence conclusion.
- [M-156: balanced-prime secondary Euclid sign transfer](BALANCED_PRIME_SECONDARY_EUCLID_SIGN_TRANSFER_THEOREM_2026-12-11.md) — for balanced primes on v,x_E and, by pair-swap, u,x_F, the M-154 local sign selects exactly one of the secondary Euclid factors r′±s′ with full valuation c; the balanced e,x_G atom does not divide this secondary pair. These factors are distinct from the E1 roots.
- [M-155: area/triple-incidence parity closure](AREA_TRIPLE_INCIDENCE_PARITY_CLOSURE_2026-12-11.md) — compares the M-149 area-energy and M-150 81-term energy squareclasses; their quotient is exactly the ordinary-edge common-area content times the D-leading diagonal overlap. No forced-square conclusion.
- [M-154: balanced ordinary-edge simultaneous-square local compatibility](BALANCED_ORDINARY_EDGE_SIMULTANEOUS_SQUARE_LOCAL_COMPATIBILITY_THEOREM_2026-12-11.md) — proves that the Master and space-diagonal square conditions are both automatically soluble over Z_p at a balanced prime p|U_2W_1, and gives the exact signed-root congruence modulo p^{2v_p(U_2)}. This rules out a one-prime valuation contradiction as the missing M-153 bridge; global obstruction remains open.
- [M-153: balanced ordinary-edge Z-support audit](M153_BALANCED_ORDINARY_EDGE_Z_SUPPORT_AUDIT_2026-12-11.md) — an exact Euler-brick example shows that an ordinary edge gcd can share a prime with its normalized face hypotenuse; M-171 repairs the universal 81-entry formula by an explicit correction. Whether a genuine perfect cuboid realizes such a prime or whether E1 constrains the correction globally remains open.
- [M-152: triple-incidence L-root squareclass support](TRIPLE_INCIDENCE_L_ROOT_SQUARECLASS_SUPPORT_THEOREM_2026-12-11.md) — the odd-prime support of the 81-term area–hypotenuse incidence energy is confined to the `d_{++}` channel and the L-side E1 root.
- [M-151: area/triple-incidence energy compatibility](PRODUCT_ONLY_AREA_TRIPLE_ENERGY_COMPATIBILITY_THEOREM_2026-12-11.md) — exact cleared identity relating M-149's nine-area energy to M-150's 81-term triple-incidence energy; isolates two ordinary-edge normalized-hypotenuse corrections and the fifth-power diagonal residual correction. Candidate-new relative to inspected literature; direct hand proof from M-149/M-150.
- [M-150: product-only content / area / hypotenuse triple-incidence theorem](PRODUCT_ONLY_CONTENT_AREA_HYPOTENUSE_TRIPLE_INCIDENCE_THEOREM_2026-12-11.md) — exact 81-term capped gcd energy coupling h1, all nine primitive areas, and all nine primitive hypotenuses; ordinary-edge exponents 18 and diagonal orientation exponents 9/11. Candidate-new relative to inspected literature; hand proof with bounded local-profile regression.
- [M-150 local triple-incidence audit](m150_product_only_triple_incidence_audit.py) — exact local valuation regression for ordinary-edge tie/unequal profiles and both strict diagonal orientations.
- [M-149: product-only nine-area content energy](PRODUCT_ONLY_NINE_AREA_CONTENT_ENERGY_THEOREM_2026-12-11.md) — exact divisor-level product of gcds between the one-coordinate product-only content in the ordered M-146 branch and all nine primitive triangle areas; separates ordinary-edge content from the two diagonal valuation orientations and resolves the energy across the two E1 roots plus the root-invisible part. Hand proof; bounded local-profile regression; E1 overlay conditional.
- [M-148: full one-coordinate-content E1 root allocation](PRODUCT_ONLY_FULL_H1_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md) — proves \(\gcd(h_1,r_-)=\gcd(h_1,d_{++})\) and \(\gcd(h_1,r_+)=\gcd(h_1,d_{+-}d_{-+})\), with separate x/y/z support allocations and no contribution from the part of h1 outside g. Candidate-new cross-program synthesis relative to inspected sources; hand proof only, conditional on the E1 square case.
- [M-147: product-only one-coordinate content and E1 root allocation](PRODUCT_ONLY_QA_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md) — proves h_{1,z}=gcd(q_A,d_{++}), gives the exact q_A-to-root gcd split, and combines with M-141 to obtain gcd(Q,r_+r_-)=q_A Δ_B Δ_C and exact root-by-root formulas for gcd(Q,r_+) and gcd(Q,r_-). Candidate-new cross-program theorem in the product-only branch; no E1 proof or nonexistence conclusion.
- [M-147 local valuation audit](m147_product_only_qA_root_allocation_audit.py) — exact 6,420-profile transcription regression only.
- [M-claim verification audit (2026-12-11)](M_CLAIMS_VERIFICATION_AUDIT_2026-12-11.md) — audits all 66 M-claims active at that audit snapshot (M-146 and M-147 were added later); verifies the M-80 external Lean CI build, resolves its M-108/M-109/M-110/M-113/M-115 dependent claims, and isolates M-81's remaining unverified external geometry.
- [M-146: product-only signed-channel square transfer theorem](PRODUCT_ONLY_SIGNED_CHANNEL_SQUARE_TRANSFER_THEOREM_2026-12-11.md) — the full d_{++}-supported part of z=D-G is gcd(h_1,z) times the square of the d_{++}-supported part of r, and gcd(z,d_{++})=gcd(h_1,z)gcd(r,d_{++}); consequently gcd(z,g_-)gcd(s,g_-)=gcd(h_1,z)d_{++}. Candidate-new cross-program theorem; restricted to the product-only branch and not an E1 proof.
- [M-145: E1-root-resolved nine-triangle incidence theorem](E1_ROOT_RESOLVED_NINE_TRIANGLE_INCIDENCE_THEOREM_2026-12-11.md) — for a hypothetical cuboid, four coprime q_B/q_C-to-root gcds factor the shared overlap measured by two area rows after their separate balanced-prime normalizers are removed; two body-hypotenuse columns recover its atom components as squares. Smith-resonance primes are assigned to one root. No E1 proof or nonexistence conclusion.
- [M-144 erratum](NINE_TRIANGLE_CROSS_GCD_ROW_COLUMN_FACTORIZATION_THEOREM_2026-12-11.md#erratum-2026-12-11-matching-hypotenuse-column-ch_c) — corrects the printed h_C column overlap from r_EF r_FG to r_EF r_EG; the audit script already used the corrected formula.

- [M-144: nine-triangle row/column cross-gcd factorization theorem](NINE_TRIANGLE_CROSS_GCD_ROW_COLUMN_FACTORIZATION_THEOREM_2026-12-11.md) — exact factorizations of all 18 incident row/column products in the 9×9 area–hypotenuse gcd array, including the M-171 balanced-prime corrections; multiplying corrected marginals recovers M-171. No E1 or nonexistence conclusion.
- [M-144 bounded row/column valuation audit](nine_triangle_cross_gcd_row_column_audit.py) — exact local-profile regression only.

- [M-143: nine-triangle area–hypotenuse cross-gcd energy theorem](NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md) — the original no-balanced-overlap formula is D^9 Ω^9 Δ^4 Z^3 R^4; the universal formula is M-171 with the additional balanced correction B. No E1 or nonexistence conclusion.
- [M-143 bounded valuation audit](nine_triangle_area_hypotenuse_cross_gcd_audit.py) — exact local-profile regression only.

- [M-142: nine-triangle area content and reduced-product theorem](NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md) — the gcd of all nine primitive face/body/matching triangle areas is an explicit product of ordinary-edge residual gcds; after removing that content from each area, the nine-area product is exactly \((2DEFG/\Gamma)\) times an integer square. This is a supporting necessary condition, not an E1 proof.

- [M-141: E1 square-root allocation of face/body overlap and Smith resonance](E1_SMITH_RESONANCE_SQUARE_ROOT_ALLOCATION_THEOREM_2026-12-11.md) — the exact gcd of each common-content atom q_B,q_C with the two coprime E1 square roots is its face/body overlap Δ_B,Δ_C; this rewrites the q_B/q_C part of M-140's full gcd-energy spectrum through the E1 roots, and every Smith-resonance prime's full atom power is assigned wholly to one root.

- [M-140: complete higher gcd-energy spectrum of the nine primitive hypotenuses](NINE_TRIANGLE_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md) — exact k-subset gcd products for k=1,...,9; the three-fold energy is DZ times a square, the four-/five-fold levels separate residual diagonal and matching overlap, and every six hypotenuses have gcd 1.
- [M-133 / M-140 five-fold hypotenuse gcd-energy mod-8 crosswalk](FIVE_FOLD_HYPOTENUSE_GCD_ENERGY_MOD8_CROSSWALK_2026-12-11.md) — M-133 forces every prime of the matching/face overlap R to be 1 mod 8; M-140 identifies R with the five-fold gcd energy. Hence G5=R≡1 (mod 8), and G4 and G2/G1 are both congruent to Δ modulo 8. Exact corollary; no E1 or nonexistence conclusion.

- [M-139: nine-triangle valuation trichotomy and cube-LCM law](NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md) — completes the Z-prime side of M-121: every prime occupies 3, 4, or 5 of the nine primitive hypotenuses, with valuation sum three times the maximum; the nine-hypotenuse LCM is DZ and their product is its cube.

- [M-138: universal two-adic synchronization of the diagonal gcd atoms](UNIVERSAL_TWO_ADIC_DIAGONAL_ATOM_SYNCHRONIZATION_THEOREM_2026-12-11.md) — for every primitive perfect cuboid, one σ∈{1,5} satisfies (q_A,q_B,q_C)≡(σ,σχ(v_2(C)),σχ(v_2(B))) mod 8; in particular q_Bq_C is 5 mod 8 exactly when one even edge has 2-adic valuation 2, and otherwise is 1 mod 8. This extends M-137 beyond the singular Smith stratum and fixes the E1 common-content residue.

- [M-137: singular matching/face core forces diagonal-atom residues modulo 8](SINGULAR_MATCHING_FACE_CORE_DIAGONAL_ATOM_MOD8_THEOREM_2026-12-11.md) — in the singular matching/face stratum, q_A is 1 mod 8, while q_B and q_C are 5 mod 8 exactly when their opposite even edge has 2-adic valuation 2.

- [M-136: two-adic strengthening of the all-odd T-branch determinant-energy bound](TWO_ADIC_STRENGTHENING_ALL_ODD_T_DETERMINANT_ENERGY_2026-12-11.md) — for δ₂≥3 and nonsingular matching/face core, raises the M-132 determinant-product bounds to 30,720 or 706,560 times Δ_A R², according as λ_A=1 or >1.

- [M-135: complete two-adic residual-coordinate dichotomy](COMPLETE_TWO_ADIC_RESIDUAL_COORDINATE_DICHOTOMY_THEOREM_2026-12-11.md) — for every primitive perfect cuboid, the matching/face residual triple is congruent to (1,1,5) or (5,5,1) when the even-edge valuation gap is 2, and to (1,1,1) or (5,5,5) when the gap is at least 3. The two all-5-containing alternatives are automatically nonsingular; this extends M-134 beyond the singular stratum.

- [M-134: singular matching/face core two-adic rigidity](SINGULAR_MATCHING_FACE_CORE_TWO_ADIC_RIGIDITY_THEOREM_2026-12-11.md) — if the matching/face gcd matrix is singular, the two-adic gap between the even edges determines the residual-coordinate residues: for gap 2, εE=εF=1 and εG≡5 mod 8; for gap at least 3, all three ε-coordinates are 1 mod 8. This classifies the surviving singular stratum but does not eliminate it.

- [M-133: pairwise face-diagonal overlap primes are 1 mod 8](PAIRWISE_FACE_DIAGONAL_OVERLAP_PRIMES_MOD_8_THEOREM_2026-12-11.md) — every prime shared by two normalized face diagonals is 1 mod 8; consequently any unit coordinate in the matching/face residual triple forces the corresponding normalized face-diagonal quotient to be 1 mod 8. In addition x_E≡x_F mod 8 always; if a singular pair includes ε_G=1 then all three x-coordinates are 1 mod 8. This is a necessary congruence, not an elimination.

- [M-132: all-odd T-branch strengthened cross-core determinant energy](ALL_ODD_T_BRANCH_STRENGTHENED_CROSS_CORE_DETERMINANT_ENERGY_2026-12-11.md) — when qB,qC>1 in the all-odd rank-two Kummer-T branch, C_FB is automatically nonsingular; if C_MF is also nonsingular, det(C_FB)det(C_MF) ≥ 21504 Δ_A R², improving M-130's 18432 coefficient at J=1. If λ_A>1, the stronger bound 88320 Δ_A R² holds. This does not eliminate the remaining C_MF-singular case.

- [M-131: all-odd T-branch face/body Smith anti-resonance](ALL_ODD_T_BRANCH_FACE_BODY_SMITH_ANTIRESONANCE_THEOREM_2026-12-11.md) — on the all-odd rank-two Kummer-T branch, the E1 common-content layer H=qBqC is coprime to the residual body content T, and the face/body Smith middle invariant is coprime to H; hence the M-128 resonance divisor is J=1. This does not eliminate the branch or prove E1.

- [M-130: dual Smith cross-core determinant-energy theorem](DUAL_SMITH_CROSS_CORE_DETERMINANT_ENERGY_THEOREM_2026-12-11.md) — when both cross-network gcd matrices are nonsingular, their determinant product is at least \(c_J\Delta R^2J^4\), where \(c_J=6144,18432,46080\) according as \(J\equiv0,1,2\pmod3\); the gain uses six-coordinate coprimality and the absence of prime \(3\) from primitive hypotenuses.

- [M-129: resonance-amplified Smith determinant gap](RESONANCE_AMPLIFIED_SMITH_DETERMINANT_GAP_THEOREM_2026-12-11.md) — the full odd resonance divisor \(J\) forces all six residual coordinates to be \(1\bmod 4J\), sharpening the determinant gaps to \(32J^2\) or \(768J^3+176J^2\) (before their natural scale factors).

- [M-128: E1–dual Smith resonance theorem](E1_DUAL_SMITH_RESONANCE_THEOREM_2026-12-11.md) — the common divisor of the E1 content and both Smith middle invariants is supported on D-leading qB/qC atoms with (v_p(D)\ge2v_p(X)); its square divides both normalized determinant cubics.

# Perfect-cuboid research repository

- [M-171: corrected nine-triangle area–hypotenuse cross-gcd energy](CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md) — exact balanced ordinary-edge correction to the 81-entry cross-gcd product; M-143/M-144 are flagged with the corrected scope.

- [M-127: nine-triangle residual-core Smith form and determinant-gap theorem](NINE_TRIANGLE_RESIDUAL_CORE_SMITH_FORM_AND_DETERMINANT_GAP_THEOREM_2026-12-11.md) — both residual cross-network cores have Smith invariant factors controlled by the gcd of residual-coordinate differences; primitive-hypotenuse prime restrictions sharpen the determinant gap to 32 or 944 and force divisibility by 16.

- [M-126: cross-network gcd-matrix determinant theorem](NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md) — the two nontrivial cross-network gcd matrices have determinants equal to their natural gcd-content scale times the same nonnegative cubic, with exact singularity criteria, divisibility by 4, and the zero/8/140 determinant gap.

- [M-125: nine-triangle 36-pair gcd-energy theorem](NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md) — the product of all 36 pairwise gcds among the nine primitive face/body/matching hypotenuses is exactly \((DZ)^3R^4\gcd(Q,T)\); after normalizing by the nine-hypotenuse product, its squarefree kernel is \(\operatorname{sf}(\gcd(Q,T))\).

**Problem status:** the unrestricted perfect-cuboid problem remains open. This repository is a combined research archive, not a claim that every recorded argument is correct or that the conjecture has been resolved.

> [!IMPORTANT]
> **LLM / AI-AGENT BRANCH POLICY — READ BEFORE MAKING ANY CHANGE**
>
> **All repository updates MUST be committed directly to `main`. Treat every other branch as READ-ONLY.** Do not create, switch to, push, merge from, or otherwise write to another branch. Do not use another branch as a staging area. Before editing, read this policy and inspect the current state of `main`; make changes against the latest `main` contents. If direct writes to `main` are unavailable or blocked, stop and report the limitation—do not silently fall back to another branch or open a feature branch. Preserve existing work and verify each update on `main` after writing.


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

## Incoming global constraints integrated from the research branch

- [M-107: six matching-leg product parity](ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md) — for every odd prime dividing (N=\operatorname{sf}(ABCD/2)), the total valuation across the six normalized matching-triangle legs is odd.
- [M-108: four-prime lower bound](FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — conditional on the external M-80 edge-prime theorem, (\omega(N_{\rm odd})\ge4).
- [M-109: four-prime equality rigidity](FOUR_PRIME_EQUALITY_RIGIDITY_2026-12-10.md) — conditional classification of the equality case, forcing a prime-power body diagonal.
- [M-110: five-prime lower bound](FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md) — conditional on M-80 and Korec 1992 Theorem 5.1, (\omega(N_{\rm odd})\ge5).
- [M-111: inert-prime parity in the fifth elliptic half](EXCEPTIONAL_WEIGHTED_SUM_INERT_PRIME_CONSTRAINT_2026-12-10.md) — the (7\bmod8) valuation parity of the exceptional weighted pair records whether (C>A).
- [M-112: cubic divisibility of the six normalized legs](CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md) — if \(N_1\) collects singleton-support primes and \(N_2\) atom-support primes, then \(N_1^3N_2^5\) divides the product of all six matching-triangle normalized legs.
- [M-113: five-prime star concentration](FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md) — conditional on M-110, at least one of the four vertex-leader factors contains two distinct odd primes; any two incident normalized legs recover that exact common core, absent from the complementary triangle.
- [Global star-divisor constraint](GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md) and [prior-art audit](LITERATURE_PRIOR_ART_GLOBAL_STAR_DIVISOR_2026-12-10.md) — packages M-83 into six simultaneous endpoint-divisor identities and records the literature comparison.

Audits: `odd_six_leg_product_parity_audit.py`, `four_odd_prime_global_bound_audit.py`, `four_prime_equality_rigidity_audit.py`, `global_star_divisor_audit.py`, and `exceptional_weighted_sum_inert_prime_audit.py`. These are bounded regressions, not cuboid searches or nonexistence proofs.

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


## New four-coordinate global valuation constraint

- [M-114: four-star product valuation constraint](FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md) — for every odd prime of \(N_{\rm odd}\), the four products of normalized legs incident to each K4 vertex have an exact valuation profile, and \(N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D)\). The unique maximum recovers the valuation leader; the second level recovers the other endpoint of a physical gcd atom; the levels recover the endpoint valuations.
- [M-114 bounded audit](four_star_product_valuation_audit.py) — checks all 800 admissible singleton/two-vertex local valuation states through endpoint valuation 16. This is a regression audit, not a cuboid search.

- [M-115 five-prime common-core constraint](FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md) — conditional on M-110's external inputs, at least five distinct odd primes divide all four vertex-star products simultaneously.


## Literature map for research methods

See [RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md](RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md) for a repository-wide prior-art map of the methods and reusable tools developed here, including Gaussian Pythagorean groups, F2 atom decoders, Kummer/torsion methods, genus-three/genus-five curves, polynomial reductions, finite-fiber arithmetic geometry, search algorithms and Lean formalization. The source registry records which primary texts were read versus only inspected at abstract/metadata level.


## Research-tool literature

- [Research-tool literature atlas](RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md)
- [Implementation-level literature supplement](RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md)
- [Sweeping tool-literature reuse crosswalk](RESEARCH_TOOL_LITERATURE_REUSE_CROSSWALK_2026-12-10.md)


The implementation-level literature supplement has been reconciled against the full consolidated `main` code tree (154 source files, 148 registered sources). See Section 6 of [the supplement](RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md) for the complete tool-family inventory and reuse boundaries.


- [E1 parameter-product gcd constraint](E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md) — for a hypothetical perfect cuboid, the E1 norm root (S) satisfies (gcd(S,abmn)=q_Bq_C), identifying the exact physical common content with the four Euclid parameters.
- [M-121: nine-triangle cubic hypotenuse law](NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md) — the product of all nine primitive face/body/matching hypotenuses is exactly (DZ)^3, with a primewise 3-or-4 occupancy and face/body valuation-compensation law for every odd prime dividing D.
- [M-122: E1/face/body valuation bridge](NINE_TRIANGLE_E1_FACE_BODY_VALUATION_BRIDGE_2026-12-11.md) — the normalized E1 gcd channels are exactly the body-diagonal gcds of the corresponding primitive face hypotenuses, with the residual exponent carried by the matching body hypotenuse.
- [M-123: face/body hypotenuse gcd matrix](NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md) — the exact 3×3 gcd matrix between the three primitive face and three primitive body hypotenuses; off-diagonal entries recover q-atoms and diagonal entries measure overlap with the residual triple-body content.
- [M-124: matching/face hypotenuse gcd matrix](MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md) — the exact mixed gcd matrix, with three pairwise-coprime overlap factors and square products of its diagonal and all entries.

- [Nine-area content / balanced cross-gcd coprimality audit](NINE_AREA_CONTENT_BALANCED_CROSS_GCD_COPRIMALITY_2026-12-11.md) — main-branch scan across M-75/M-83/M-142 and M-153/M-164/M-171 proves gcd(Γ, B)=1: area common content requires unequal ordinary-edge endpoint valuations, while the corrected 81-gcd factor requires balanced endpoints. No E1 or nonexistence conclusion.


- [M-175: six matching legs / nine primitive areas quotient orientation crosswalk](SIX_LEG_NINE_AREA_QUOTIENT_ORIENTATION_CROSSWALK_2026-12-11.md) — the exact squareclass \([L_6/\Pi_A]=[NPDZ]\); on odd physical-support primes it distinguishes edge-leading from D-leading diagonal atoms, and it gives the balanced-prime parity \(c+\alpha\) outside \(N_{\rm odd}\). Exact cross-theorem identity; no E1 or nonexistence conclusion.


- [Edge prime counts versus squarefree support false-positive audit](EDGE_PRIME_COUNTS_VERSUS_SQUAREFREE_SUPPORT_FALSE_POSITIVE_AUDIT_2026-12-11.md) — scanning early M-11/M-18/M-25 against late M-173 shows that edge-prime lower bounds do not force many primes into N: equal-parity primes in physical gcd atoms count on both edges but disappear from the squarefree support. Exact valuation-level non-implication; no cuboid counterexample or E1 conclusion.

- [Six-leg / area / hypotenuse quotient dependency audit](SIX_LEG_AREA_HYPOTENUSE_QUOTIENT_DEPENDENCY_AUDIT_2026-12-11.md) — scanning M-83/M-139/M-142/M-167/M-172/M-173/M-175 shows that M-175's global squareclass is forced by M-173 and M-139; the two quotient bits recover both labelled endpoint valuation parities on a diagonal atom. The apparent second independent character is a false positive, while the two-bit decoder is real. No new M-number, E1 result, or nonexistence claim.


- [Six-leg / 81-entry cross-gcd energy squareclass crosswalk](SIX_LEG_81_CROSS_GCD_ENERGY_SQUARECLASS_CROSSWALK_2026-12-11.md) — the early six normalized matching-leg product and M-171's corrected 81-entry area–hypotenuse gcd energy have quotient squareclass \([2ND\Omega Z\mathcal B]\). At balanced primes the local parity is the thresholded tail \(\alpha+\min(2c,\alpha)\), zero through \(\alpha\le2c\) and equal to \(\alpha\bmod2\) above. Exact dependent crosswalk, no new M-number or obstruction.


- [Full main-branch cross-theorem pattern scan](FULL_MAIN_BRANCH_CROSS_THEOREM_PATTERN_SCAN_2026-12-11.md) — ledger-level scan across the early physical/K4 and quarter-character theorems through the nine-/eighteen-triangle network. The eighteen-object product appears to add a new atom-parity character, but the exact identity is already recorded: its class is [2P], and its quotient by the area × three-fold hypotenuse gcd-energy aggregate is an explicit rational square. Real pattern, false positive for novelty/independence; no new M-number.

- [Fifth-half inert channel / face-overlap separation](FIFTH_HALF_INERT_CHANNEL_FACE_OVERLAP_SEPARATION_2026-12-11.md) — M-90/M-111 and M-124/M-133 show that the orientation-forced 7 mod 8 part of V^2-U^2 is coprime to the pairwise normalized-face overlap core R=r_EF*r_EG*r_FG, whose prime factors are all 1 mod 8. The inert component is nontrivial iff C>A; the split 1 mod 8 part may still overlap. Exact cross-theorem corollary, no new M-number or obstruction.


- [Physical K4 / genus-five character S4 module crosswalk](../S4_PHYSICAL_K4_GENUS_FIVE_CHARACTER_MODULE_CROSSWALK_2026-12-11.md) — M-84/M-89/M-93/M-168: the six physical atom edges and six genus-five characters are isomorphic as abstract S4 permutation sets; the omitted triple character is fixed by the S4 stabilizer. The full S4 does not preserve the genus-five cover's three weight-one branch-inertia labels, so this is not a full S4 lift to the fixed curve. Exact representation result and geometric false-positive boundary; no arithmetic obstruction.


- [S4-induced four-star genus-five family](../S4_EQUIVARIANT_FOUR_STAR_GENUS_FIVE_FAMILY_2026-12-11.md) — the B-star curve is realized as a relative genus-five family over the cuboid surface; its full stabilizer preimage preserves it, including the i-twisted generator. Inducing across four vertices gives a rank-40 H¹ local system whose four summand labels carry the S4 permutation action. The total fiber action retains the Stoll–Testa sign-kernel extension; no standalone S4 splitting, Picard–Jacobian correspondence, or new arithmetic obstruction is claimed.

- [M-178: global E1/secondary-Euclid product bridge](E1_SECONDARY_EUCLID_GLOBAL_PRODUCT_BRIDGE_2026-12-11.md) — combines the E1-root product and the primitive body-triangle Euclid product into \(r_+r_-(r'-s')(r'+s')=TU_1U_2\); separates the two A-incident balanced atoms from the e,x_G blind atom, gives the q_A root/sign selectors \(\rho_1,\tau_p\), maps them into the matching-triangle factors via M-85/M-86, and records the primewise table. Exact necessary compatibility identity, not an E1 proof.


- [M-189: gap-variable linked quadratic norms](M189_GAP_VARIABLE_LINKED_QUADRATIC_NORMS_2026-12-12.md) — exact gap-variable equations for a primitive cuboid, three difference-of-squares identities, and two algebraically linked norms in Z[√−2]. Exploratory only: the norms are dependent, common factors are not excluded, and no descent or nonexistence conclusion is claimed.


## 11/61 — literature-guided genus-five covering route

The exact simultaneous-square curve is now birationally expressed as a fiber product of two coprime quartics over Q:
\[
Y_1^2=(z^2+121)(121z^2+1),\qquad
Y_2^2=(61z^2+120z+61)(61z^2-120z+61).
\]
Both quartics factor into quadratics over Q(i) under a useful root pairing. The four resulting auxiliary genus-one curves have two distinct Jacobians, explicitly recorded with exact binary-quartic invariants. This opens the covering-collection / elliptic-Chabauty method of González-Jiménez (2015); Stoll's diagonal genus-five Prym method is a fallback. This is a new exact model, not a 5/13 exclusion. This is the 11/61 curve, not 5/13. Full derivation: [11/61 literature route note](FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md); historical implementation filenames are documented as misattributed.


The (C,B) root pairing has two sign quotients with a certified rank-two Jacobian over Q(i), so those signs cannot serve at the trivial covering twist. The literature method requires only one suitable sign per twist, so the pairing remains live. Exact rank audit is catalogued in the research scripts.


The 5/13 search now covers all ten diagonal presentations described in the genus-five literature, not just the first fiber product. Exact enumeration found 90 possible 2-torsion-pair choices, all with field degree at most two. Full distribution and script are in the research catalog.


A concrete second genus-five covering model over Q(sqrt(3842)) has now been constructed, with exact quartics and two Q-defined auxiliary Jacobians. Its rank problem reduces to four rational full-2-torsion curves; see the research catalog for the exact audit.


The next 5/13 branch now follows Stoll's full Prym covering collection rather than only the earlier GJ Case-2 family. The five quotient elliptic curves reduce to three Q-isomorphism classes; see the research catalog for exact models and the next Selmer/Kummer tasks.


The Stoll Prym route now has an exact field screen for all 90 genus-one models and exact quartics/Jacobians for the 22 rational-field models. See the research catalog for scripts and the journal for the discriminant distribution.


## Fixed ratio 5/13 — explicit point on the discriminant quartic

The rank-one auxiliary quartic \(D_0:z_0^2=(\rho^2-1024)(\rho^2-26244)\) is birational to \(G:y^2=(x-6305)(x+3104)(x-2080)\), with \(0<\rho<32\) equivalent to \(x>12610\). An explicit non-torsion point and an in-interval multiple rejected modulo 43 by the other square condition are certified. D0 alone has infinitely many points in the interval. See [the derivation](research/5_13_D0_EXPLICIT_NONTORSION_POINT.md) and [the exact X9 identification](research/5_13_X9_RHO_FIBER_PRODUCT_MODEL.md).


## Fixed ratio 5/13 — simultaneous square conditions give the full X9

The genus-three square-coordinate curve D and the rank-one quartic D0 have a fiber product birational to the full genus-nine X9. The maps in both directions are explicit, and the original positive branch becomes (0<\rho<32, z>0, z_0<0). This corrects the earlier description of a separate lift after imposing both conditions. See [the derivation](research/5_13_X9_RHO_FIBER_PRODUCT_MODEL.md) and [exact audit](research/scripts/5_13_X9_rho_fiber_product_map.py).


## Fixed ratio 5/13 — exact rank of the genus-three rho quotient

The genus-three curve \(D:z^2=Q(\rho^2)\) has \(J(D)\sim E_Q\times J(C_2)\). An exact 2-isogeny descent proves \(\operatorname{rank}E_Q=1\); since \(\operatorname{rank}J(C_2)=3\), this gives \(\operatorname{rank}J(D)=4\). Ordinary Chabauty on D is therefore unavailable. See [the proof](research/5_13_D_GENUS3_JACOBIAN_RANK4.md) and [exact script](research/scripts/5_13_D_genus3_jacobian_descent.py).


## Fixed ratio 5/13 — proved impossible

The exceptional fixed-ratio 5/13 case is now closed. The square-coordinate and discriminant descents reduce a hypothetical solution to a rational point on \(G_3:v^2=tQ(t)R(t)\) with \(0<t<1024\). A degree-two quotient maps \(G_3\) to a genus-two curve \(H\). Two elliptic quotient maps from \(H\), together with an exact rank-zero 2-isogeny descent on \(E_H:y^2=x(x-25)(x+144)\), prove that \(H(\mathbb Q)\) consists only of its four rational Weierstrass points. None lies in the required real region. See the [complete proof](FIXED_RATIO_5_13_IMPOSSIBILITY.md) and [exact verification script](research/scripts/5_13_H2_rankzero_and_G3_points.py).

The full genus-nine cover is also now structurally understood to have \(\operatorname{rank}J(X_9)(\mathbb Q)=9\); see [the quotient decomposition and exact rank calculation](research/5_13_GENUS5_QUOTIENT_RANK_FLOOR.md). This rank calculation is supplementary to the direct genus-two quotient obstruction.

- The five-factor sign-orbit Kummer audit passed [CI workflow 50577359778](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50577359778); this verifies H_{1,known} only, not H_0 or H'_0.
- [11/61 Stoll both-coset rational model builder](scripts/11_61_stoll_both_cosets_rational_models.py) — constructs the rational-field genus-one twists separately for P0 and P1, rather than silently choosing the first available basepoint.
- [11/61 PARI rational Prym rank screen](scripts/11_61_stoll_rational_rank_screen.py) — computes rigorous ellrank intervals for all 41 rational-field twists; this passed [CI 50579725069](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50579725069). No model has a certified rank upper bound 0, so the split-field route is parked.
- [11/61 full-quartic Prym rank screen](scripts/11_61_stoll_biquadratic_prym_rank.py) — runs PARI bnfellrank only on the two twists whose Jacobians genuinely require the full quartic field \(K=\mathbb Q(i,\sqrt{3842})\); the eight quadratic-descending twists are handled separately.

- [11/61 Stoll split-field Prym rank screen](scripts/11_61_stoll_split_field_prym_rank.py) — uses the exact decomposition \(E(K)\cong E(L)\oplus E^{(d)}(L)\) for eight models descending to quadratic subfields; only two require full quartic-field 2-descent. Correct distribution: 1 model over Q(i), 5 over Q(sqrt(3842)), 2 over Q(sqrt(-3842)), 2 over K.

- [Rational Stoll rank-screen report](reports/11_61_stoll_rational_rank_screen_2026-12-20.md) — complete 41-model table with PARI rank intervals for both P0 and P1.

- [Degree-four Stoll model/T-class table](reports/11_61_stoll_biquadratic_Tclass_table.md) — lists the eight K-models, ten P0/P1 twists, exact T-class labels, and quadratic subfields.

- [11/61 quadratic-only Prym rank screen](scripts/11_61_stoll_quadratic_only_prym_rank.py) — fast first pass over the eight twists descending to quadratic subfields; skips the two full-quartic models so their more expensive descents can be isolated.

**Number-field rank caveat:** the PARI bnfellrank screens certify base-field BNFs with bnfcertify and label the generic 2-torsion-free branch as GRH-dependent; do not treat a generic-branch upper bound as unconditional.


## Learning-process finite-collapse programme

The current learning research asks which behavioral invariances can quotient an information-state-invariant learner to a finite exact process. The primary candidate is controlled behavioral congruence: identify information states only when they have the same admissible actions, evaluated outputs/rewards, and transition probabilities into every quotient class. See [invariances for a finite learning process](research/CHATA_INVARIANCES_FOR_FINITE_LEARNING_PROCESS.md) and the preceding [information-state-invariant process formulation](research/CHATA_INFORMATION_STATE_INVARIANT_LEARNING_PROCESS.md).


A paired exact test now demonstrates both outcomes: unbounded binary histories collapse to a two-state parity quotient, while Beta-Bernoulli posteriors have infinitely many pairwise distinguishable predictive states despite a two-dimensional sufficient statistic. See [exact finite-collapse examples](research/CHATA_EXACT_FINITE_COLLAPSE_POSITIVE_NEGATIVE_EXAMPLES.md) and the [rational-arithmetic check](scripts/chata_finite_collapse_invariance_examples.py).


For continuous information-state spaces, an exact finite quotient may fail while a finite approximation remains possible. A compact-state Lipschitz theorem now gives an explicit finite-net optimal-value error bound; see [approximate finite abstraction theorem](research/CHATA_APPROXIMATE_FINITE_ABSTRACTION_LIPSCHITZ_THEOREM.md).
