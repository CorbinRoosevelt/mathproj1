## Fixed ratio 5/13 — paired factorization and local support
## Learning research — constructional correspondence and generation
- [Constructional homology and open-ended concept generation](CONSTRUCTIONAL_HOMOLOGY_AND_OPEN_ENDED_CONCEPT_GENERATION.md) — provisional synthesis of context substitution, structural-role correspondence, explanatory compression, and open-ended formal-object generation.
- [Structural connection discovery](STRUCTURAL_CONNECTION_DISCOVERY.md) — simplified working objective and coarse-to-fine procedure for discovering and demonstrating meaningful correspondences between abstractions.
- [Constructional correspondence benchmark](CONSTRUCTIONAL_CORRESPONDENCE_BENCHMARK.md) — adversarial benchmark design covering common-foundation vacuity, tailored contexts, structural preservation, transfer, and novelty generation. Design only; no empirical results yet.
- [Constructional correspondence literature crosswalk](CONSTRUCTIONAL_CORRESPONDENCE_LITERATURE_CROSSWALK.md) — preliminary source-grounded comparison with analogy, anti-unification, category theory, parametricity, semantics, and MDL; no novelty claim.
- [Constructional interestingness counterexamples](CONSTRUCTIONAL_INTERESTINGNESS_COUNTEREXAMPLES.md) — falsifies naive length, compression, and selectivity scores; proposes a certified construction package and conservative evaluation protocol.
- [Finite constructional correspondence experiment](FINITE_CONSTRUCTIONAL_CORRESPONDENCE_EXPERIMENT.md) — executable finite-algebra seed: exhaustive homomorphism and term-context transfer checks, explicit counterexample witnesses, and small-instance enumeration.
- [Finite constructional correspondence verifier](constructional_correspondence.py) with [tests](tests/test_constructional_correspondence.py) — dependency-free prototype over finite algebras; tests include the quotient map Z/4Z→Z/2Z and degenerate-map failure.
- [Cyclic correspondence generation and degeneracy audit](CYCLIC_CORRESPONDENCE_GENERATION_AND_DEGENERACY_AUDIT.md) — enumerates homomorphisms between small cyclic groups, checks the gcd count oracle, and labels constant/singleton-target degeneracies.
- [Symmetry groups and constructional correspondence](SYMMETRY_GROUPS_AND_CONSTRUCTIONAL_CORRESPONDENCE.md) — established theory of automorphism groups, group actions, equivariance, representations, and reconstruction; proposed experiments for symmetry-aware discovery.
- [Finite cyclic group-action correspondence experiment](CYCLIC_GROUP_ACTION_CORRESPONDENCE_EXPERIMENT.md) — action-sensitive orbit/fixed-point profiles and exhaustive equivariant-map search, including homomorphism-mediated transfer.
- [Finite cyclic group-action prototype](cyclic_group_actions.py) with [tests](tests/test_cyclic_group_actions.py) — checks cyclic actions, orbit partitions, fixed points, group-homomorphism images, and equivariant maps.
- [Cyclic correspondence generator/auditor](constructional_correspondence_audit.py) with [tests](tests/test_constructional_correspondence_audit.py).

- [Factorization audit](../FIXED_RATIO_5_13_FACTOR_AUDIT.md) — exact paired factorization of both face-diagonal equations; squarefree branches reduce to \((1,1),(1,5),(5,1)\); the original \((1,1)\) branch is now excluded modulo 25, leaving only the two asymmetric branches.
- [Finite local residue screen](scripts/5_13_local_residue_screen.py) — exhaustive projective residue check for every prime \(p\le500\), proving the necessary support condition \(11\,134\,893\mid UV\). Finite necessary condition only.
- The factorization note also proves \(\gcd(x,y)=1\) and the Gaussian parametrization \(R+iS=\varepsilon(9\pm4i)(m+in)^2\). The full unit/conjugate audit strengthens \(36\mid AB\) to \(72\mid AB\), derives two squarefree normal forms, and reduces the full coverings to five locally surviving pairs \((d,e)\); the original \((1,1)\) paired-factor branch is eliminated modulo 25, and the asymmetric-branch valuation crosswalk leaves four new squarefree pairs. The five pairs surviving the raw local sieve pass projective tests modulo all primes through 500 and selected higher powers; the asymmetric-branch valuation crosswalk removes \((1,1)\), leaving four full coverings. The product-only genus-one quotient has positive rank; retaining both squarefree equations gives a second common Jacobian \(E_0:y^2=x(x+65^2)(x+97^2)\), whose torsion is exactly 8 and whose rank is proved to be 1 by a 2-isogeny descent and an explicit non-torsion point; all four remaining coverings have rational boundary points and therefore infinitely many rational points. See the [Gaussian product audit](../FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md), [sign-audit script](scripts/5_13_gaussian_product_audit.py), [squarefree-cover local sieve](scripts/5_13_squarefree_cover_local_sieve.py), and [shared-Jacobian arithmetic audit](scripts/5_13_shared_jacobian_audit.py), plus the [exact 2-isogeny rank proof](scripts/5_13_E0_isogeny_descent.py).

- [Exact full-cover maps and genus-5 quotient](5_13_FULL_COVER_E0_AND_GENUS5.md) — explicit rational maps for all sixteen surviving full-cover models to \(E_0:y^2=x(x+65^2)(x+97^2)\), common Kummer functions, exact positive interval, the omitted Pythagorean quartic, and the universal genus-three/genus-five/genus-nine pullback models.
- [Full-cover map verification](scripts/5_13_full_cover_E0_maps.py) — standard-library exact check of all sixteen maps and inverse identities, Kummer translation, positivity endpoints, the common \(E_{65}\) quartic coefficient, and squarefreeness/genus of the universal \(C_3,C_5\) models.
- [Genus-two quotient and elliptic factors](5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md) — the positive interval becomes 0<tau<1024; the genus-two Jacobian splits up to isogeny as E+ x E-, with both factors of positive rank. Exact audit: scripts/5_13_genus2_quotient_audit.py.
- [Exact 2-isogeny descents for genus-two elliptic factors](5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md) — exact image sets and ranks 1,2 for E+,E-, proving rank J(C2)=3; checked by scripts/5_13_elliptic_factor_2isogeny_descent.py.
- [C2 square-coordinate descent](5_13_C2_SQUARE_NUMERATOR_DESCENT.md) — every rational C2 point has square tau; positive points map to a genus-three cover and a C5 discriminant quartic. Exact check: scripts/5_13_c2_square_numerator_descent.py.
- [C5 discriminant elliptic descent](5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md) — exact rank 1 for the genus-one quartic D0; checked by scripts/5_13_c5_discriminant_elliptic_descent.py.

## Fixed ratio 4/5 — complete impossibility proof and factorization audit
- [Two-factor branch analysis](../FIXED_RATIO_4_5_FACTOR_AUDIT.md) — exact reversible cuboid reduction; two factorizations with common squarefree parts dividing 15; modulo-16 leaves six branches; modulo 3 eliminates (1,1) and all branches with 3|d, leaving (1,5) and (5,1), both excluded by the hand-checked quartic 2-isogeny descent. This is the complete 4/5 impossibility proof.

## Fixed ratio 3/5 — audited impossibility proof
- [Two-branch factorization and elliptic descent](../FIXED_RATIO_3_5_IMPOSSIBILITY.md) — exact reversible cuboid reduction; complete split of the two squarefree branches; both branches yield a positive square \(X=t^2\) on a rank-zero elliptic curve; the dual descent class \(2\) is excluded modulo \(3\); rational points are classified by reduction at \(7,11\).

## 11/61 quotient rank-sieve script

- [`scripts/11_61_two_isogeny_local_sieve.py`](scripts/11_61_two_isogeny_local_sieve.py) — reproducible finite local sieve for the three elliptic quotient Jacobians; checks necessary quartic-cover solubility modulo every prime up to 199 and outputs coarse 2-isogeny rank upper bounds. It does not compute full descent images or exact ranks.

- [Genus-five fiber-product literature route](../FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md) — preserved Stoll/González-Jiménez route for the 11/61 diagonal genus-five curve; historical implementation filenames containing 5_13 are explicitly marked as misattributed and are not 5/13 evidence.
## Fixed ratio 11/61 — persistent research journal
- [Session journal and mathematical audit protocol](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md) — durable context for successive research sessions; records the exact reduction, proved local condition, audit boundaries, and next mathematical task. Not a numbered claim or proof of nonexistence.

## M-214 — fixed 7/25 edge/body-diagonal ratio candidate
- [Proof and evidence boundary](../M214_FIXED_7_25_EDGE_RATIO_IMPOSSIBILITY_2026-12-14.md) — rational circle parametrization, linked points on \(Y^2=X(X-49)(X+625)\), CPS height reduction, torsion-translation elimination, and bounded exact point-pair search. Full-MW Magma replay remains pending.
- [Exact rational audit](../scripts/m214_fixed_7_25_exact_audit.py) — verifies height constants, the exact height lower bound, equal-index discriminants, and 4,096 bounded configurations using rational arithmetic.
- [Magma certificate](../scripts/m214_fixed_7_25_magma_certificate.m) — asserts full-MW certification and runs the exact finite search.
- [Audit workflow](../.github/workflows/m214-fixed-7-25-audit.yml).

## M-212 — fixed 2/3 edge/body-diagonal ratio exclusion
- [Elementary proof](../M212_FIXED_2_3_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md) — one-line reduction to an impossible square (5k^2).

## M-211 — withdrawn attempted 4/5 edge/body-diagonal ratio proof
- [Withdrawn attempted proof](../M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md) — the quartic descent itself is recorded, but its reduction from a cuboid relies on the false claim that \(-1\) is a nonsquare modulo (5); the (4/5) exclusion remains open.
- [Finite arithmetic audit](../scripts/m211_fixed_4_5_ratio_audit.py) — verifies covering residue sets, finite-field point counts, and the listed rational points; CI workflow is in .github/workflows/m211-fixed-4-5-ratio-audit.yml.

## M-204 — two-rotation genus-five no-section theorem
- [Full proof and scope](../TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md) — genus-five Master-Hit+E1 family, genus-two quotient, rank-zero elliptic quotient, exact torsion-preimage classification, and generic Jacobian rank.
- [Finite-field audit](../scripts/two_rotation_finite_field_audit.py) — reproduces the point counts and reduction orders used in the proof.



## Literature scan — master-tuple tail and recent preprints
- [Literature audit](../LITERATURE_SCAN_MASTER_TUPLE_TAIL_2026-12-12.md) — confirms the three-pair restart is subsumed by Peschmann's complete two-pair master parametrization; records the 2,040 claimed bounded fibres and a specific unverified p-adic tail-bound concern in Cipollini; flags two AI-assisted December preprints as unaudited; identifies the unbounded master-fibre tail as the real frontier.

## M-191 — three odd-edge Euclid-product gcd trident
- [Exact common-gcd theorem](../THREE_ODD_EDGE_EUCLID_PRODUCT_GCD_TRIDENT_2026-12-12.md) — the three Euclid parameter products (rs,pq,mn) have pairwise gcd exactly (g=gcd(B/2,C/2)); after division by (g), the three products are pairwise coprime. This is an exact corollary/crosswalk of M-188 and the primitive ((b,c,k)) triple, not a new obstruction.

## Gap-variable sign-resolved edge-gcd factorization
- [Exploratory factor-allocation note](../GAP_VARIABLE_SIGN_RESOLVED_EDGE_GCD_FACTORIZATION_2026-12-12.md) — decomposes each pairwise edge gcd into four pairwise-coprime square-root gcd cells, routes the cells into \(h,h+2b,h+4b\) and cyclic variants, and refines M-188's gcd factors. No nonexistence conclusion.

## Gap-variable squarefree-kernel / common-hypotenuse crosswalk
- [Crosswalk note](../GAP_VARIABLE_SQUAREFREE_KERNEL_COMMON_HYPOTENUSE_CROSSWALK_2026-12-12.md) — identifies the squarefree kernels of \(\alpha,b,c\) with the squarefree parts of M-188's three common-hypotenuse gcd scales. The pairwise-coprime divisor result is a corollary of M-188, not a new obstruction.

## M-188 odd-edge gcd / common-hypotenuse scale bridge
- [Exact gcd identity and cross-parametrization theorem](../ODD_EDGE_GCD_COMMON_HYPOTENUSE_SCALE_BRIDGE_2026-12-12.md) — proves \(\gcd(D,a)=\gcd(a,k)\), shows \(\gcd(a,b),\gcd(a,c)\) are coprime to \(D\), and obtains five pairwise-coprime gcd factors linking the two Euclidean parametrizations. The factor-pair reformulation is audited as already contained in the common-hypotenuse reduction; no nonexistence conclusion.

- [t-parameter symmetric-chart cross-check](../docs/73_t_parameter_reduction_crosscheck.md) — corrected two-coordinate chart, overlap with the all-odd Kummer-T split-cubic setup, and singleton-B inert-prime selector/leading-unit formula; the E1 unit-character comparison remains open.

## M-187 exceptional common-prime Jacobi condition
- [Global restricted Jacobi condition](../E1_EXCEPTIONAL_COMMON_PRIME_JACOBI_PRODUCT_CONDITION_2026-12-11.md) — combines the local common-prime Hilbert formula with global reciprocity; proves the full quadratic Hilbert product cancels to the known mod-8 condition even on the common-prime stratum.

## M-186 common-prime Hilbert symbol formula
- [Common-prime leading-unit Hilbert contribution](../E1_COMMON_PRIME_HILBERT_SYMBOL_LEADING_UNIT_FORMULA_2026-12-11.md) — exact local rational-prime Hilbert product at every odd p|NQ, conditional on E1; the remaining restricted global product is open.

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

## M-184 dyadic Hilbert reciprocity cancellation
- [Coprime-stratum Hilbert product audit](../E1_DYADIC_HILBERT_RECIPROCITY_COPRIME_STRATUM_CANCELLATION_2026-12-11.md) — proves that the Q(√2) Hilbert product under E1 and gcd(N,Q)=1 reduces to the existing mod-8 condition; common-prime corrections remain open.

## M-183 all-prime local square conditions for the E1 roots
- [All-prime E1 root local square theorem](../E1_ALL_PRIME_ROOT_LOCAL_SQUARE_OBSTRUCTION_2026-12-11.md) — exact p-adic square criterion at every odd p|N, including the p≡1 mod8 common-prime branch p|a⁴+b⁴; identifies the Q(√2) fundamental-unit character ε=1+√2 and a non-common Jacobi product; bound-100/150 audit leaves 4/8 local survivors.
- [All-prime root square audit](../e1_all_prime_root_square_sieve.py) — exact Master-Hit enumeration and p-adic square tests for every odd prime divisor of N.

## M-182 inert-prime fifth-Kummer affine parity crosswalk
- [M-182 local parity compatibility](../E1_INERT_PRIME_FIFTH_KUMMER_AFFINE_PARITY_CROSSWALK_2026-12-11.md) — under E1, the M-180 K± selector is exactly the M-91 affine prediction for the fifth Kummer vector's local valuation parity; no new obstruction, unit-character gap remains.

## M-181 inert-prime local square obstruction
- [E1 root residues at p≡7 mod8 dividing V₂²−U₂²](../E1_INERT_PRIME_LOCAL_ROOT_RESIDUE_OBSTRUCTION_2026-12-11.md) — proves p∤H R L and derives the necessary two-root Legendre condition; under E1, M-178 forces p∤D and M-117 gives empty body-Gaussian activation. Includes the Q(√2) prime-ideal formulation and bounded evidence.
- [Exact parameter-bound audit script](../e1_inert_prime_local_square_sieve.py) — enumerates primitive opposite-parity pairs, tests Master-Hits, factors N, and applies the inert-prime residue conditions without third-party packages.

## M-180 inert-prime / fifth-half weighted-sign routing
- [Inert-prime selector and global weighted-factor parity](../SINGLETON_B_TO_FIFTH_HALF_WEIGHTED_SIGN_ROUTING_THEOREM_2026-12-11.md) — every odd p|U²−V² with p∤EG is routed to exactly one of VE±UG; all p≡7 mod8 are covered for a primitive cuboid, yielding Σ_{p≡7}v_p(K_sel(p))≡1_{C>A}. Primewise refinement of M-111, disjoint from M-128's J|H and M-145 root-overlap channels; under E1, M-178 forces p∤D and M-117 gives empty body-Gaussian activation; not an E1 obstruction.


## M-179 universal physical-atom / genus-five half-Kummer squareclasses
- [Universal five-atom squareclass transfer and balanced e,x_G half-Kummer signature](../UNIVERSAL_PHYSICAL_ATOM_SQUARECLASSES_GENUS_FIVE_HALF_KUMMER_2026-12-11.md) — five sum forms have odd-prime squareclasses v,e,q_B,q_C,q_A for every hypothetical primitive cuboid; E+G is the sole exceptional coordinate. The balanced e,x_G prime maps to the BG edge in two elliptic halves despite blindness in the E1 roots and secondary Euclid pair.
## Derived-normalizer squareclass plane / B-star S3 module
- [Cross-era representation and twist-boundary audit](../NORMALIZER_SQUARECLASS_PLANE_S3_MODULE_CROSSWALK_2026-12-11.md) — the three nonzero normalizer classes form the natural F2² module for the B-stabilizer S3 ≅ GL2(F2). The factor-2 quarter-character correction prevents naïve extension to the oriented congruent-number representatives; no arithmetic cuboid symmetry or obstruction.

## Area/hypotenuse gcd-spectrum asymmetry scan
- [Cross-era scan and false-positive disposition](../MAIN_BRANCH_AREA_HYPOTENUSE_GCD_SPECTRUM_ASYMMETRY_AUDIT_2026-12-11.md) — compares M-140's two-invariant hypotenuse spectrum with the nine-area threshold-count spectrum; the area pair energy is not determined by common content (Gamma) alone. Existing area-spectrum result, no new M-number.

## M-176 balanced-prime cross-energy / E1-root visibility crosswalk
- [M-176 cross-energy detection despite E1-root blindness](../BALANCED_PRIME_CROSS_ENERGY_E1_ROOT_BLINDNESS_CROSSWALK_2026-12-11.md) — a balanced prime is absent from both E1 roots and has even six-leg valuation, yet its 81-entry correction is odd exactly when the normalized face-hypotenuse valuation alpha is odd and alpha<=2c. Prime-local crosswalk only; no global realization or obstruction.

## X(8) diagonal quotient cohomology and B-star novelty audit
- [Künneth/Picard ledger, residual sign eigenspaces, and fibration novelty correction](../X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md) — exact 28+2 quotient cohomology; Picard 2+14+48; residual eigenspaces 2+2+2+8; B-star is a known genus-five rank-three-quadric fibration.

## X(8) diagonal quotient cohomology and B-star novelty audit
- [Exact Künneth/Picard ledger and fibration novelty correction](../X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md) — computes the (28+2) invariant cohomology split, 14 tensor algebraic classes, 48 exceptional classes, and identifies B-star fibers with known Stoll–Testa rank-three-quadric genus-five fibrations.

## X(8) product quotient / B-star cover comparison
- [Modular product quotient, cover distinction, and uniform non-CM test](../X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md) — the cuboid surface is linked to X(8)×X(8); displayed master-fiber and X(8) covers differ; every primitive Pythagorean master fiber has non-CM elliptic pair-quotients and hence cannot have Jacobian isogenous to J(X(8)). Does not rule out selected-factor correspondences or an E1 obstruction.


- [Modular product quotient and branch-involution/Jacobian comparison](../X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md) — Horie–Yamauchi's fixed genus-five X(8) product quotient is the canonical Picard/Jacobian route. The displayed master-fiber and X(8) sign covers are not equivariantly isomorphic; the (3,4,5) master fiber also has a non-CM elliptic quotient, ruling out a full Jacobian isogeny to the CM-factorized J(X(8)). No arithmetic obstruction follows.


- [Modular product quotient and branch-involution comparison](../X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md) — Horie–Yamauchi's fixed genus-five X(8) product quotient is the canonical Picard/Jacobian route. The displayed master-fiber and X(8) sign covers are not equivariantly isomorphic: their inertia-pair branch data admit different base-involution behavior. This does not rule out abstract curve isomorphism or another deck subgroup; no arithmetic obstruction follows.

## E1 roots / signed Gaussian / face-body hypotenuse crosswalk
- [Global coprime factorization and primewise face/body valuations](../E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md) — normalized E1 roots r_+/G_+ and r_-/G_- are coprime and multiply to D/(q_Bq_C). Their qA-supported valuations are v_p(D)=v_p(F_A)+v_p(H_A); their qB/qC-supported valuations are v_p(H_X). Exact M-41/M-122/M-141/M-147 synthesis, not an obstruction.

## E1 roots / signed Gaussian / face-body hypotenuse crosswalk
- [Signed Gaussian extraction and face/body valuations](../E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md) — qA: selected root divided p-adically by its signed Gaussian gcd has valuation v_p(D)=v_p(F_A)+v_p(H_A); qB/qC: selected root has valuation v_p(H_X), with v_p(F_X)=v_p(q_X). Exact M-41/M-122/M-141/M-147 synthesis, not an obstruction.

## E1 three-atom signed root-excess formula
- [All-three-atom signed root-excess law](../E1_THREE_ATOM_SIGNED_ROOT_EXCESS_FORMULA_2026-12-11.md) — M-147's signed qA allocation plus r+r-=gq_AT gives exact qA root excess v_p(g)+v_p(T), with d++ selecting r- and d+-/d-+ selecting r+. For qB/qC the excess remains max(v_p(T)-v_p(qX),0)=v_p(T/gcd(qX,T)) by M-141. Closes the accounting gap, not the E1 conjecture.

## E1-root excess / residual body-content crosswalk
- [Two-atom root-excess identity and qA blind spot](../E1_ROOT_EXCESS_RESIDUAL_BODY_CONTENT_CROSSWALK_2026-12-11.md) — on (q_B,q_C), the residual exponent (v_p(T/\Delta)=\max(d-2x,0)) is exactly the positive excess of the unique E1 root valuation (d-x) over the atom exponent (x). M-147 allocates (q_A) by signed channel but does not separate its (g)-contribution, so the analogous formula remains open. No E1 obstruction.

## Six-hypotenuse / 36-pair gcd-energy residual crosswalk
- [Residual body-content quotient](../SIX_HYPOTENUSE_36_PAIR_GCD_RESIDUAL_CROSSWALK_2026-12-11.md) — combining M-118's six-hypotenuse product \((DZ)^2T\) with M-125's 36-pair gcd energy \((DZ)^3R^4\Delta\) gives \(\mathfrak G_9/((DZ)\mathcal H_6)=R^4/(T/\Delta)\). Its squareclass is exactly \([T/\Delta]\); on a D-leading diagonal atom this has exponent \(\max(d-2x,0)\), so it detects the strict threshold \(d>2x\), while singleton-D primes contribute exponent \(d\). Exact derived crosswalk; no new M-number or obstruction.

## Eighteen-object product / three-fold hypotenuse-energy exact redundancy
- [Exact square-transfer identity](../EIGHTEEN_PRODUCT_THREEFOLD_HYPOTENUSE_ENERGY_EXACT_REDUNDANCY_2026-12-11.md) — M-139/M-140 give \(\Pi_H/\mathfrak G_3=(DZ/(R^4\Delta))^2\), so M-172's 18-object product and M-159's area-product-times-threefold-gcd-energy are exactly rational-square equivalent. This is a genuine cross-theorem identity but a redundancy/consistency link, not a new M-claim or obstruction.

## Singleton-B arbitrary local parity: master-hit and E1 system
- [Arbitrary-depth local construction at 113](../SINGLETON_B_ARBITRARY_LOCAL_PARITY_MASTER_E1_2026-12-11.md) — for every `r,s >= 1`, constructs a 113-adic singleton-B solution with `v_113(B)=r`, `v_113(E+G)=s`, master-hit square, E1 square, and both normalized Brahmagupta factors individually square. Thus every exceptional parity occurs locally at arbitrary depth; no one-prime valuation or local-square argument can force its global vanishing. This is not a global integer cuboid.

## Singleton-B exceptional character: global product descent
- [Global product descent attempt](../SINGLETON_B_EXCEPTIONAL_CHARACTER_GLOBAL_PRODUCT_DESCENT_2026-12-11.md) — defines the squarefree odd-character support `Delta_B`; proves it divides `rad(gcd(B,A^2-C^2))` and every supporting prime is `±1 mod 8`, hence `(2/Delta_B)=1`. This is a genuine global necessary condition but the Jacobi-symbol product is automatic and gives no exclusion. Master-parameter coupling remains open.

## Singleton-B character in master-tuple coordinates
- [Exact cross-intersection and local master-square no-go](../SINGLETON_B_MASTER_TUPLE_CROSS_GCD_LOCAL_NO_GO_2026-12-11.md) — singleton-B support forces `p|2ab` and exactly one of `p|(U−V)` or `p|(U+V)`; eta_B is the parity of that selected valuation. The master radicands are locally squares whenever `(2/p)=1`, so they impose no further parity restriction. Global cross-gcd/Selmer control remains open.

## M-77/M-78 physical-atom to sparse-Kummer transfer
- [Exact transfer and kernel crosswalk](../M77_M78_SPARSE_KUMMER_TRANSFER_CROSSWALK_2026-12-11.md) — in the all-odd rank-two Kummer-T branch, the six Kummer edge parities are exactly `(v,e,q_B,eta_B,q_C,q_A)`: five physical atom coordinates transfer to five distinct sum-K4 edges, the `u` atom is killed, and singleton-B supplies the exceptional `EG` bit. The augmented map has rank six and kernel the `u` coordinate; this is a sparse coordinate transfer, not a graph isomorphism or global obstruction.

## Singleton-B odd-character p-adic family
- [Local family and one-prime obstruction no-go](../SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md) — for every prime p ≡ ±1 (mod 8), take (A,B,C)=(2,p,2(1+p)). All four radicands E²,F²,G²,D² are nonzero quadratic residues mod p and hence squares in Q_p. Choosing E ≡ 2 and G ≡ −2 gives singleton-B support and v_p(E+G)=1. Thus the odd eta_B state survives even after imposing the body-diagonal square locally. This is not a global integral cuboid or global Selmer point.

## Singleton-B correlated-halves character audit
- [Exact character and global-obstruction boundary](../SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md) — proves (E+G)(E-G)=(A-C)(A+C), so on singleton-B support an odd E+G valuation is tied to an odd valuation of the selected A±C factor. The four elliptic halves detect eta_B by the unique two-face signature Q_UV and Q_Sigma; M-46 makes the sparse local decoder injective. This is a detector, not an exclusion: no uniform global Selmer/height relation forcing eta_B=0 is established.

## M-175 / M-166 augmented atom-to-Kummer false-positive audit
- [Cross-theorem audit](../M175_M166_AUGMENTED_ATOM_TO_KUMMER_NO_GO_AUDIT_2026-12-11.md) — asks whether M-175's six-leg/nine-area quotient repairs M-166's atom-to-sum Kummer no-go. It does not: on singleton-B support the six atom parities are zero and the M-175 quotient parity is fixed at 1, while the unresolved E+G cancellation bit eta_B remains free in the local table. Hence even the augmented seven-bit data do not determine the six sum parities. Local-data result only; global realizability and E1 remain open.

## Nine-area higher gcd-energy spectrum

- [Complete local-profile spectrum](../NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md) — exact all-k subset-gcd energies for the nine primitive areas, with exhaustive two-adic, singleton-edge, singleton-D, unequal/balanced ordinary-edge, matching-square-root, and diagonal-atom profiles. Includes M-171 balanced overlaps. Full spectrum exists from local data; compression to common content \(\Gamma\) alone is false. No E1/nonexistence consequence; candidate novelty only.

## Nine-area higher gcd-energy spectrum

- [Complete local-profile spectrum](../NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md) — exact all-k subset-gcd energies for the nine primitive areas, with exhaustive local profiles for singleton-edge, singleton-D, unequal/balanced ordinary-edge, and diagonal-atom support. Includes M-171 balanced overlaps. Full spectrum exists from local data; compression to common content \(\Gamma\) alone is false. No E1/nonexistence consequence; candidate novelty only.

## Nine-area higher gcd-energy duality — false-positive audit

- [Local-profile audit](../NINE_AREA_HIGHER_GCD_ENERGY_DUALITY_AUDIT_2026-12-11.md) — compares M-140's complete nine-hypotenuse gcd-energy spectrum with M-142's nine-area content theorem. The hoped-for area spectrum controlled only by \(\Gamma\) is false: two unbalanced ordinary-atom profiles with the same \(v_p(\Gamma)=1\) give area pair-energy exponents 39 and 69. This is a local-data obstruction, not a global cuboid counterexample; a richer area-side spectrum may still exist. No new M-number or E1/nonexistence result.

## Three-block area/hypotenuse ratio crosswalk
- [Cross-era blockwise audit](../THREE_BLOCK_AREA_HYPOTENUSE_RATIO_CROSSWALK_2026-12-11.md) — derives the three area-block products from M-142 and compares them with M-139's three hypotenuse blocks. The quotient classes multiply to the existing \\[2P\\] character; the balanced-prime normalized-face exponent cancels between face and body blocks. No new M-number or obstruction.

## Nine-triangle three-block hypotenuse product crosswalk
- [Cross-era scan result](../NINE_TRIANGLE_THREE_BLOCK_HYPOTENUSE_PRODUCT_CROSSWALK_2026-12-11.md) — completes the block decomposition latent in M-116/M-117/M-139: face product (F_AF_BF_C=QZ), body product (D^2T), matching product (Z^2), with pairwise coprimality (gcd(Q,Z)=1). Exact hand proof; no new M-number or obstruction; targeted literature search found no exact statement.

## M-87 global local-twist selector
- [Two-factor selector theorem](../M87_GLOBAL_TWIST_TWO_FACTOR_SELECTOR_2026-12-11.md) — the two normalized M-87 ratios define global integers \(C_+=\gcd(X_1,X_2)\), \(C_-=\gcd(Y_1,Y_2)\). Every odd q_A prime in M-87's Kummer-T scope divides exactly one, with \(\tau_p=+1\) on \(C_+\) and \(-1\) on \(C_-\); \(\gcd(C_+,C_-)\mid2\). This is a global support selector, not a quadratic character or E1 obstruction.

## M-87 local twist / early K3 gauge crosswalk
- [Cross-era scan](../M87_K3_COMMON_TWIST_COMPLETION_CROSSWALK_2026-12-11.md) — M-42's q_A torsion product and M-87's two Gaussian/half-angle sign equations complete to the same K3 pairwise-sum matrix as M-20/M-94. The diagonal kernel is the same abstract gauge direction, but no arithmetic identification with M-91's global genus-five all-six twist is established. No new M-number.

## Balanced correction / secondary Euclid false-positive audit
- `../BALANCED_CORRECTION_SECONDARY_EUCLID_FALSE_POSITIVE_AUDIT_2026-12-11.md` — cross-era comparison of M-156 and M-171. The secondary factor records valuation c and a sign, while the 81-entry correction has squareclass parity min(2c, alpha) mod 2; fixed-c balanced primitive Euclid profiles show both parities. No forced bridge follows from the local theorems; global synchronization remains open.

## K3 common-twist / cross-gcd determinant-bit scan
- `../K3_COMMON_TWIST_VERSUS_CROSS_GCD_DETERMINANT_BIT_AUDIT_2026-12-11.md` — compares early M-20/M-94/M-100 with M-126. The normalized determinant bit is a quadratic refinement that flips under H3's common kernel; H3 alone cannot recover it. Adding a common-sum normalizer resolves the abstract ambiguity, but no arithmetic identification with the legacy Gaussian total twist is proved. No new M-number.

## Balanced-prime eighteen-triangle scan — false positive
- [Duplicate-detection audit](../BALANCED_EIGHTEEN_TRIANGLE_GAP_FALSE_POSITIVE_AUDIT_2026-12-11.md) — the apparent extension \(v_p(\Pi_{18})=7c+4\alpha\) at balanced ordinary-atom primes is already proved in §4 of the existing [81-entry/eighteen-network crosswalk](../CROSS_GCD_ENERGY_EIGHTEEN_NETWORK_SQUARECLASS_CROSSWALK_2026-12-11.md). The mathematical pattern is real; the claim that it was unaccounted for is false. No new theorem.

## Balanced-prime extension of the eighteen-triangle valuation law
- [Cross-theorem valuation audit](../BALANCED_SUPPORT_EXTENSION_EIGHTEEN_TRIANGLE_VALUATION_CROSSWALK_2026-12-11.md) — M-172's \(6\max+\min\) law is valid on its stated \(N_{\rm odd}\)-support, but balanced ordinary-atom primes lie outside that support. If such a prime also divides its normalized face hypotenuse to exponent \(\alpha\), the exact eighteen-object valuation is \(7c+4\alpha\), not \(7c\). This is a proved domain-extension/correction, not an E1 or nonexistence result.

## M-174 parity redundancy attempt — false positive
- [Corrected audit](../M174_PARITY_REDUNDANCY_AUDIT_2026-12-11.md) — rejects the proposed collapse of M-100's and M-173's 2-adic coordinates. A primitive Pythagorean even leg is divisible by 4, but its 2-adic valuation need not be even (examples: 4 and 24). Thus only M-m≥2 follows; the endpoint parity bits are not shown redundant. No global realizability claim or obstruction.

## Eighteen-product / area-ratio squareclass redundancy audit
- [Exact redundancy audit](../EIGHTEEN_PRODUCT_AREA_RATIO_SQUARECLASS_REDUNDANCY_AUDIT_2026-12-11.md) — proves \([\Pi_A\Pi_H]=[\Pi_A/\Pi_H]=[2P]\); the M-172 aggregate and the existing area/hypotenuse ratio are the same squareclass. Primewise, the minimum-endpoint bit and M-173's leader bit are complementary on \(N_{\rm odd}\), not independent invariants. No new M-number or obstruction.

## Six-leg / eighteen-network squareclass closure audit
- [Exact closure and redundancy audit](../SIX_LEG_EIGHTEEN_NETWORK_SQUARECLASS_CLOSURE_AUDIT_2026-12-11.md) — M-172 and M-173 yield [L6]=[2N], with the atom class P cancelling. This is already implicit in M-161's direct product formula, so it is recorded as a cross-network consistency result rather than a new M-theorem. Targeted literature search found no exact external statement; no obstruction follows.

## Eighteen-triangle aggregate squareclass and valuation law (M-172)
- [M-172 theorem](../EIGHTEEN_TRIANGLE_AGGREGATE_VALUATION_AND_SQUARECLASS_THEOREM_2026-12-11.md) — exact product of all nine primitive triangle areas and all nine primitive hypotenuses is `2EFGZ(D²ZW)²`; for every odd physical-support prime, the combined valuation is `6t` on singleton support and `6 max(r,s)+min(r,s)` on a two-coordinate atom. Its squareclass parity detects the smaller endpoint valuation. Hand-proved synthesis of M-107/M-112/M-121/M-139/M-142/M-163/M-167; targeted literature search found no equivalent statement.

## Three orientation congruent-number classes (cross-theorem result)
- [Pairwise-distinct class crosswalk](../THREE_CONGRUENT_CLASS_PAIRWISE_DISTINCTNESS_CROSSWALK_2026-12-11.md) — identifies the three M-76 normalizers with the pairwise products of the external Beauville (mu_i) classes and proves the three M-100 orientation congruent-number classes are nontrivial and pairwise distinct, with product squareclass ([2]). External Lean source already supplies the ingredients and class labels; this is a normalization crosswalk, not a new theorem or obstruction.

## Nine-area / nine-hypotenuse product-ratio crosswalk
- [Product-ratio crosswalk](../NINE_AREA_NINE_HYPOTENUSE_PRODUCT_RATIO_CROSSWALK_2026-12-11.md) — exact identity [Pi_A/Pi_H]=[2P], derived from M-116/M-139/M-142 and already implicit in M-140/M-159. Recorded as a cross-network synthesis/novelty-control, not a new M-number or obstruction.

## Weighted K4 star versus nine-hypotenuse threefold law (M-169)
- [M-169 crosswalk](../THREEFOLD_HYPOTENUSE_LAW_VERSUS_WEIGHTED_STAR_CROSSWALK_2026-12-11.md) — separates M-83's weight-three support star and sum/gap valuation profile from M-139's distinct exact threefold valuation conservation law on nine hypotenuses; M-158's area profile is the negative control. Targeted literature audit; no obstruction.

## Nine-area / physical-support complement (M-167)
- [M-167 theorem](../NINE_AREA_PHYSICAL_SUPPORT_COMPLEMENT_THEOREM_2026-12-11.md) — the nine primitive areas recover the full physical odd squarefree support, including primes invisible in all nine primitive hypotenuses; gives exact valuation formulas for singleton-edge, ordinary-edge, singleton-D, and diagonal-atom support.

## Six-atom odd-prime budget from edge factor counts
- [Cross-theorem audit](../SIX_ATOM_ODD_PRIME_BUDGET_CROSS_THEOREM_2026-12-11.md) — pulls M-80's edge prime-factor lower bounds back through M-75's six pairwise-coprime atoms, proving at least four distinct odd primes occur in the atom system; if exactly four occur, M-110 forces a singleton-support prime outside the atoms. Incidence-level sharpness only; no cuboid construction or exclusion.

## Six-leg / nine-hypotenuse support intersection (M-163)
- [M-163 theorem](../SIX_LEG_NINE_HYPOTENUSE_SUPPORT_INTERSECTION_THEOREM_2026-12-11.md) — the common support of the physical squarefree class and the nine primitive hypotenuses is exactly (operatorname{rad}(D)), while every odd support prime occurs in the six normalized matching legs. Derived from M-107/M-116/M-119/M-139.

## Congruent-number / six-leg / nine-hypotenuse squareclass separation (M-162)
- [M-162 theorem](../CONGRUENT_PRODUCT_SIX_LEG_NINE_HYPOTENUSE_SQUARECLASS_SEPARATION_2026-12-11.md) — compares M-76's half-angle product class [N] with M-161's normalized six-leg / nine-hypotenuse quotient [2NDZ]; their quotient is the always-nonsquare class [2DZ] because D,Z are odd.

## Quarter-character / nine-network squareclass synchronization (M-160)
- [M-160 theorem](../QUARTER_CHARACTER_NINE_NETWORK_SQUARECLASS_SYNCHRONIZATION_2026-12-11.md) — exact ratio of the M-159 area / three-fold hypotenuse product and M-100 quarter-character product is the six-atom squareclass P; external Beauville theorem makes its odd part nontrivial.

## Six-atom area / three-fold hypotenuse square law (M-159)
- [M-159 theorem](../SIX_ATOM_AREA_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-11.md) — exact identity P times the product of all nine primitive areas times the three-fold gcd energy of the nine primitive hypotenuses equals twice the square (DEFG W R^4 Delta)^2; joins M-83, M-139, M-140, and M-142.

## Nine-area cubic-LCM false positive and squareclass law (M-158)
- [M-158 cross-theorem note](../NINE_AREA_CUBIC_LCM_FALSE_POSITIVE_AND_SQUARECLASS_LAW_2026-12-11.md) — asks whether M-139's nine-hypotenuse threefold valuation law extends to nine areas; proves the exact D-leading diagonal defect (2v_p(A)) and records M-142's area product squareclass as the correct counterpart.

## Valuation-leader star to nine-hypotenuse decoder (M-157)
- [M-157 theorem](../VALUATION_LEADER_STAR_NINE_HYPOTENUSE_DECODER_THEOREM_2026-12-11.md) — exact cross-network prime-local decoder from the weighted K4 star and physical diagonal atom to the full nine-hypotenuse valuation vector; explicitly records the singleton-D false-positive case.

## Balanced-prime secondary Euclid sign transfer (M-156)
- [M-156 theorem](../BALANCED_PRIME_SECONDARY_EUCLID_SIGN_TRANSFER_THEOREM_2026-12-11.md) — identifies the M-154 local sign with the unique secondary Euclid factor r′±s′ on the two A-incident balanced atoms v,x_E and u,x_F; the balanced e,x_G atom is absent from this secondary pair. The result distinguishes this body-secondary pair from the E1 roots.

## Area/triple-incidence parity closure (M-155)
- [M-155 cross-theorem note](../AREA_TRIPLE_INCIDENCE_PARITY_CLOSURE_2026-12-11.md) — exact squareclass quotient of M-150's 81-term energy by M-149's area-only energy, checked independently against M-151 and placed in M-152's E1-root support context; no forced-square conclusion.

## Balanced ordinary-edge local compatibility (M-154)
- [M-154 theorem](../BALANCED_ORDINARY_EDGE_SIMULTANEOUS_SQUARE_LOCAL_COMPATIBILITY_THEOREM_2026-12-11.md) — simultaneous Master/space-diagonal square conditions are locally automatic at the balanced prime, with an exact signed-root congruence; closes the local question raised by M-153 but not its global exclusion.

## Balanced ordinary-edge Z-support audit (M-153)
- [M-153 audit](../M153_BALANCED_ORDINARY_EDGE_Z_SUPPORT_AUDIT_2026-12-11.md) — identifies the original M-143/M-144 balanced-overlap proof gap, records an exact Euler-brick example, and explains why the local square conditions do not exclude it; M-171 subsequently repairs the cross-energy formulas by an explicit correction.

## Triple-incidence L-root squareclass support (M-152)
- [M-152 theorem](../TRIPLE_INCIDENCE_L_ROOT_SQUARECLASS_SUPPORT_THEOREM_2026-12-11.md) — the odd-prime support of M-150's 81-term incidence energy is confined to `h1,z=gcd(q_A,d_{++})=gcd(h1,r_-)`, and is coprime to the R-root.

## Area/triple-incidence energy compatibility (M-151)
- [M-151 theorem](../PRODUCT_ONLY_AREA_TRIPLE_ENERGY_COMPATIBILITY_THEOREM_2026-12-11.md) — exact cleared compatibility identity between the M-149 nine-area energy and M-150 81-term triple-incidence energy, with two ordinary-edge corrections and a fifth-power diagonal residual term.

## Product-only content / area / hypotenuse triple incidence (M-150)
- [M-150 theorem](../PRODUCT_ONLY_CONTENT_AREA_HYPOTENUSE_TRIPLE_INCIDENCE_THEOREM_2026-12-11.md) — exact 81-term product of gcd(n,U,K), coupling the M-149 content divisor to the M-144 area/hypotenuse incidence array; the squareclass retains both diagonal overlap channels.
- [M-150 local audit](../m150_product_only_triple_incidence_audit.py) — bounded exact local-profile regression; not a cuboid search or independent proof.

## Product-only nine-area content energy (M-149)
- [M-149 theorem](../PRODUCT_ONLY_NINE_AREA_CONTENT_ENERGY_THEOREM_2026-12-11.md) — exact divisor-level gcd-incidence energy of the one-coordinate product-only content in the ordered M-146 branch against all nine primitive triangle areas, including the A-leading/D-leading diagonal split and conditional E1-root resolution.
- [M-149 local valuation audit](../m149_product_only_area_energy_audit.py) — exact local-profile regression through endpoint valuation bound 80; 537,520 ordinary-edge and diagonal cases combined; not a cuboid search or independent proof.

## Full one-coordinate-content E1 root allocation (M-148)
- [M-148 theorem](../PRODUCT_ONLY_FULL_H1_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md) — exact gcd allocation of the complete product-only one-coordinate support h1 to the two coprime E1 roots, including the x/y/z coordinate split and the outside-g part invisible to both roots. Hand proof; conditional on E1.

## Product-only signed-channel square transfer theorem (M-146)
- [M-146 signed-channel square transfer theorem](../PRODUCT_ONLY_SIGNED_CHANNEL_SQUARE_TRANSFER_THEOREM_2026-12-11.md) — the full d_{++}-supported part of z=D-G is exactly gcd(h_1,z) times the square of the d_{++}-supported part of r; also gcd(z,d_{++})=gcd(h_1,z)gcd(r,d_{++}) and gcd(z,g_-)gcd(s,g_-)=gcd(h_1,z)d_{++}.
- [M-146 local exponent audit](../m146_signed_channel_square_transfer_audit.py) — exact regression of 2,385 local exponent cases; not a cuboid search or independent proof.

## E1-root-resolved nine-triangle incidence theorem (M-145)
- [M-145 E1-root-resolved incidence theorem](../E1_ROOT_RESOLVED_NINE_TRIANGLE_INCIDENCE_THEOREM_2026-12-11.md) — four pairwise-coprime gcds of q_B/q_C with the two E1 roots factor the common overlap measured by two independent area rows; body-hypotenuse columns recover each atom overlap squared, and Smith resonance primes are root-assigned.

## Nine-triangle row/column cross-gcd factorization (M-144)
- [NINE_TRIANGLE_CROSS_GCD_ROW_COLUMN_FACTORIZATION_THEOREM_2026-12-11.md](../NINE_TRIANGLE_CROSS_GCD_ROW_COLUMN_FACTORIZATION_THEOREM_2026-12-11.md) — exact factorization of each area row and hypotenuse column with the M-171 balanced-prime correction vectors; multiplying corrected rows/columns recovers the universal M-171 aggregate.
- [nine_triangle_cross_gcd_row_column_audit.py](../nine_triangle_cross_gcd_row_column_audit.py) — bounded exact regression for all 18 local row/column valuation formulas.

## Nine-triangle area–hypotenuse cross-gcd energy (M-143)
- [NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md](../NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md) — the original no-balanced-overlap 81-gcd formula D^9 Omega^9 Delta^4 Z^3 R^4; the universal formula is M-171 with the additional balanced factor B. No E1 or nonexistence conclusion.
- [nine_triangle_area_hypotenuse_cross_gcd_audit.py](../nine_triangle_area_hypotenuse_cross_gcd_audit.py) — bounded exact regression of the diagonal, matching, and singleton-D local valuation sums.

## Nine-triangle area content and reduced-product law (M-142)
- [NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md](../NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md) — exact gcd of all nine primitive face/body/matching triangle areas, with \(\Gamma=\frac12\gcd(u,AC/u^2)\gcd(v,AB/v^2)\gcd(e,BC/e^2)\); after dividing each area by \(\Gamma\), the product is \(2DEFG/\Gamma\) times an explicit integer square. Candidate-new supporting necessary condition; not an E1 proof.

## E1 square-root allocation of face/body overlap and Smith resonance (M-141)
- [M-141 E1 square-root allocation theorem](../E1_SMITH_RESONANCE_SQUARE_ROOT_ALLOCATION_THEOREM_2026-12-11.md) — the q_B/q_C part \(\Delta_B\Delta_C\) of the nine-hypotenuse diagonal overlap is exactly the gcd of \(H=q_Bq_C\) with the product of the two coprime E1 square roots; this rewrites the M-140 2-, 3-, and 4-fold energies through those roots, and every resonance prime's full atom power is assigned to one root.

## Complete higher gcd-energy spectrum (M-140)
- [M-140 complete higher gcd-energy spectrum](../NINE_TRIANGLE_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md) — exact products of gcds over every k-subset of the nine primitive hypotenuses; the spectrum isolates the coprime matching-content R and residual diagonal overlap Delta, and proves the three-fold energy is DZ times a square.

## Nine-triangle valuation trichotomy and cube-LCM law
- [M-139 nine-triangle valuation trichotomy and cube-LCM theorem](../NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md) — completes the Z-prime side of M-121: every prime occupies 3, 4, or 5 of the nine primitive hypotenuses, with valuation sum three times the maximum; the nine-hypotenuse LCM is DZ and their product is its cube.

## Universal two-adic diagonal-atom synchronization
- [M-138 universal two-adic diagonal-atom synchronization theorem](../UNIVERSAL_TWO_ADIC_DIAGONAL_ATOM_SYNCHRONIZATION_THEOREM_2026-12-11.md) — one common sign synchronizes q_A,q_B,q_C modulo 8; the sign-free E1 content q_Bq_C is 5 mod 8 exactly when the smaller even-edge valuation is 2.

## Singular matching/face core to physical diagonal-atom residues
- [M-137 singular matching/face core diagonal-atom mod-8 theorem](../SINGULAR_MATCHING_FACE_CORE_DIAGONAL_ATOM_MOD8_THEOREM_2026-12-11.md) — translates the singular residual-coordinate classification into exact mod-8 classes for q_A,q_B,q_C, determined by which even edge has valuation 2.

## Two-adic determinant-energy refinement
- [M-136 two-adic strengthening of the all-odd T-branch determinant-energy bound](../TWO_ADIC_STRENGTHENING_ALL_ODD_T_DETERMINANT_ENERGY_2026-12-11.md) — raises the M-132 constants on the δ₂≥3 nonsingular matching/face subbranch to 30,720 and 706,560.

## Complete two-adic residual-coordinate classification
- [M-135 complete two-adic residual-coordinate dichotomy](../COMPLETE_TWO_ADIC_RESIDUAL_COORDINATE_DICHOTOMY_THEOREM_2026-12-11.md) — the full cuboid class has exactly two possible residual-coordinate mod-8 patterns for each of the two-adic even-edge-gap cases; two complementary patterns force matching/face Smith nonsingularity.

## Singular Smith-core two-adic interface
- [M-134 singular matching/face core two-adic rigidity](../SINGULAR_MATCHING_FACE_CORE_TWO_ADIC_RIGIDITY_THEOREM_2026-12-11.md) — classifies the residual-coordinate mod-8 pattern in the remaining singular matching/face Smith case according to the 2-adic gap between the even edges.

## All-odd Kummer-T / nine-triangle Smith interface
- [M-132 strengthened all-odd T-branch cross-core determinant energy](../ALL_ODD_T_BRANCH_STRENGTHENED_CROSS_CORE_DETERMINANT_ENERGY_2026-12-11.md) — improves the J=1 joint determinant-product coefficient from 18432 to 21504 when qB,qC>1; improves to 88320 if λA>1, provided both cores are nonsingular.

## All-odd Kummer-T / nine-triangle Smith interface
- [M-131 all-odd T-branch face/body Smith anti-resonance](../ALL_ODD_T_BRANCH_FACE_BODY_SMITH_ANTIRESONANCE_THEOREM_2026-12-11.md) — qBqC is coprime to residual body content T in the all-odd rank-two T branch; the face/body Smith middle invariant is coprime to qBqC and the M-128 resonance divisor collapses to 1.

- DUAL_SMITH_CROSS_CORE_DETERMINANT_ENERGY_THEOREM_2026-12-11.md — M-130, joint lower bound for the product of the face/body and matching/face cross-network determinant cubics, using six-coordinate coprimality, primitive-hypotenuse prime support, and a three-way \(J\bmod3\) refinement.
- RESONANCE_AMPLIFIED_SMITH_DETERMINANT_GAP_THEOREM_2026-12-11.md — M-129, full resonance-divisor progression 1 mod 4J for all six residual coordinates and sharp quadratic/cubic determinant-gap amplification.
- E1_DUAL_SMITH_RESONANCE_THEOREM_2026-12-11.md — M-128, common E1/dual-Smith resonance divisor; simultaneous determinant divisibility and localization to D-leading qB/qC atoms with doubled valuation threshold.

- NINE_TRIANGLE_RESIDUAL_CORE_SMITH_FORM_AND_DETERMINANT_GAP_THEOREM_2026-12-11.md — M-127, Smith normal forms of the two residual cross-network cores; 1 mod 4 residual-coordinate theorem, square divisibility, and sharp 32/944 determinant gap.
- MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md — M-124, exact 3×3 gcd matrix between matching-derived and face primitive hypotenuses; three pairwise-coprime overlap factors and square-product corollaries.
- NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md — M-123, exact 3×3 gcd matrix between primitive face and body hypotenuses; off-diagonal q-atoms, diagonal residual-overlap gcds, and primewise support/leader decoder.
- NINE_TRIANGLE_E1_FACE_BODY_VALUATION_BRIDGE_2026-12-11.md — M-122, exact identification of normalized E1 gcd channels with the body-diagonal gcds of the three primitive face hypotenuses; primewise face/body valuation partition.
- E1_RESIDUAL_BODY_OVERLAP_EXPONENT_GAP_THEOREM_2026-12-11.md — corrected M-120, including the q_A|g master-factor correction and normalized q_A gcd channel.
- NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md — M-121, exact cube product of the nine primitive face/body/matching hypotenuses, with a primewise diagonal valuation-conservation and 3-or-4 occupancy law.
- `E1_BODY_COMMON_CONTENT_VALUATION_INTERFACE_2026-12-11.md` — exact comparison of the E1 q_Bq_C common-content/root-gcd channels with M-117's residual body-hypotenuse gcd T; identifies the unproved valuation-gap parity bridge.

# Repository file catalog

## Corrected nine-triangle area–hypotenuse cross-gcd energy (M-171)
- [CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md](../CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md) — repairs M-143's missing balanced ordinary-edge/normalized-face-hypotenuse support by an explicit factor \(\mathcal B\); gives the corrected 81-gcd product, squareclass, and the M-144 row/column local corrections. Hand proof; no E1 or nonexistence conclusion.

- SIX_HYPOTENUSE_CROSS_NETWORK_SQUARECLASS_THEOREM_2026-12-11.md — M-118, exact product identity coupling the three matching-derived and three body-diagonal primitive hypotenuses; its residual squareclass is the common gcd of the body hypotenuses.

- FOUR_STAR_GAUSSIAN_ACTIVATION_THEOREM_2026-12-10.md — M-117, exact inverse map from the four-star valuation decoder to the active subset and exact Gaussian exponents of the three body-triangle representations; includes pairwise and triple gcd identities for the body hypotenuses.


The repository remains mostly flat to preserve established cross-links. The canonical database lives in `research/`; the exact tracked-file inventory is `research/repository_index.json`, the source registry is `research/sources.json`, the claim database is `research/claims.json`, and computational artifacts are indexed in the root `ARTIFACT_INDEX.json`.

## Incoming global constraints and supporting audits

- `ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md` — M-107, odd total valuation across the six matching-triangle normalized legs.
- `odd_six_leg_product_parity_audit.py` — bounded support-pattern regression for M-107.
- `FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md` — M-108, conditional four-prime lower bound from M-80 and the incidence count.
- `four_odd_prime_global_bound_audit.py` — finite incidence/support-count audit for M-108.
- `FOUR_PRIME_EQUALITY_RIGIDITY_2026-12-10.md` — M-109, conditional classification of the four-prime equality case.
- `four_prime_equality_rigidity_audit.py` — exhaustive support-pattern audit for M-109.
- `FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md` — M-110, conditional five-prime lower bound using Korec 1992 Theorem 5.1.
- `FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md` — M-113, conditional two-prime concentration in at least one normalized-leg vertex star.
- `GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md` — simultaneous six-leg endpoint-divisor identities derived from M-83.
- `global_star_divisor_audit.py` — bounded valuation-support regression for the star-divisor identities.
- `EXCEPTIONAL_WEIGHTED_SUM_INERT_PRIME_CONSTRAINT_2026-12-10.md` — M-111, orientation-sensitive inert-prime parity in the exceptional fifth-half weighted pair.
- `exceptional_weighted_sum_inert_prime_audit.py` — primitive-triple residue/valuation regression through hypotenuse 5000.
- `LITERATURE_PRIOR_ART_GLOBAL_STAR_DIVISOR_2026-12-10.md` — bounded prior-art comparison for the global star-divisor formulation.

## Theorem consolidation
- NOVELTY_ASSESSMENT_M75_M81_2026-12-10.md — primary-source prior-art and family-by-family novelty audit for M-75–M-81; records known ingredients, candidate new cross-coordinate connections, evidence limits, and follow-up comparisons.
- `M_THEOREM_CONSOLIDATION_2026-12-10.md` — lossless consolidation of 54 original component M-claims into 7 active theorem families; contains the common prime-local coordinate architecture, exact legacy-ID map, non-results, and next questions.
- `archive/M_CLAIMS_PRECONSOLIDATION_2026-12-10.json` — verbatim snapshot of the original M-01–M-54 claim registry.
- `archive/M_THEOREM_FAMILIES_PRESECOND_CONSOLIDATION_2026-12-10.json` — first-pass 12-family registry snapshot.
- `archive/M_THEOREM_FAMILIES_PRETHIRD_CONSOLIDATION_2026-12-10.json` — second-pass 8-family registry snapshot.
- `archive/M_THEOREM_CONSOLIDATION_FIRST_PASS_2026-12-10.md` — preserved first-pass theorem map.
- `audit_m_theorem_consolidation.py` — reproducible metadata audit for exact legacy-ID coverage and source-reference preservation.

## Cross-coordinate prime visibility
- `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md` — branch-independent valuation-leader theorem: the three matching-triangle normalized legs divisible by an odd prime of N form the K4 star at the unique largest-valuation vertex; its T-branch corollary recovers the torsion index.
- `valuation_leader_star_audit.py` — bounded regression of the six normalized-leg valuations and four star codewords.
- `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md` — exact corollary synchronizing q_B/q_C genus-five sum-edge parity with the common content H=gcd(R,L), the E1 residual parity defects, and the q_B/q_C conjugate/direct Gaussian composition selectors.
- CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md — full prime-stratum crosswalk joining physical atoms, master g-internal/external support, torsion index and magnitude, sparse genus-five Kummer edges, and the exclusive/common/invisible E1 layers.

## Repository-wide synthesis
- `LITERATURE_CROSSLINK_ATOM_GAUSSIAN_RAY_KUMMER_2026-12-10.md` — targeted search using six-atom/K4, opposite-edge squareclass, S3 decoder, Gaussian ray-class, double-angle, and Kummer valuation terms; maps Sharipov, X(8)/theta/Picard literature, and unverified XDG-15/16/21 leads to M-22–M-43.
- `LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md` — primary-source crosswalk of the modular X(8) curve, Stoll–Testa quotient, Freitag–Salvati Manni theta parametrization, Beauville product quotient, yachi's Gaussian twist characters, exact six-atom derived-triangle matrix, low-genus curve bounds, Ramsden–Sharipov descent, and corrected Sato curve count.
- `REPOSITORY_CONNECTION_ATLAS_2026-12-09.md` — cross-program connection atlas, six-gcd incidence matrix and exact F2 row-space/kernel calculation, dependency graph, metadata audit, and exploratory questions spanning E1, product-only, Kummer, Sharipov, theta/Picard, and abc/Vojta tracks.
- `TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md` — prime allocation in the all-odd/two-odd Kummer-T cases, signed half-angle pair factors, the physical six-atom incidence problem, and the complementary Euclid-factor expression for ([N]).

## Genus-five elliptic-half Kummer bridge
- `GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md` — exact Kummer images of the three pairwise elliptic halves; the same rank-two pairwise-product matrix as the opposite-edge quotient appears on a second (K_4) of six physical sums.
- `genus_five_half_kummer_sum_matrix_audit.py` — symbolic factorization and matrix-rank audit for M-27.

## Torsion sum–difference bridge
- `TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md` — exact rationalized half-angle identities, full valuation balance, and physical endpoint-support restriction (M-23).

## Atom-visibility synthesis
- `ATOM_VISIBILITY_MATRIX_2026-12-09.md` — adds the product-only partial-coordinate selector to the six-atom F2 incidence matrix; exact rank 5 and residual kernel [e q_B q_C], killed by either even-edge E1 selector; includes 3-adic/5-adic fingerprints.

## Deep literature connection map
- `DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md` — bibliography-mined crosswalk of Stoll–Testa's Picard lattice, Galois action, K3 quotients and fibrations; symmetric-differential/Vojta curve bounds; Freitag–Salvati Manni level-8 modular interpretation; Top–Yui congruent-number/Kummer literature; Bremner and Colman parameterizations; and prioritized atom/torsion/curve crosswalks.

## Governance and navigation
- `research/repository_index.json` — exact path/blob/size/category index for every tracked file in the indexed snapshot.
- `research/sources.json` — structured literature and external-project registry.
- `research/claims.json` — machine-readable claim ledger.
- `README.md` — landing page.
- `RESEARCH_PROTOCOL.md` — mandatory workflow.
- `research/STATUS.md` — current state and priority authority.
- `research/CLAIM_LEDGER.md` — claim status and evidence classes.
- `research/DEPENDENCY_MAP.md` — implication/dependency graph.
- `research/COMPUTATION_STATUS.md` — scripts, formalization, and reproducibility.
- `research/FILE_CATALOG.md` — this catalog.
- `LITERATURE_SWEEP_2026-12-09.md` — cross-paper synthesis, evidence cautions, and research priorities.
- `EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md` — expanded historical, algorithmic, elliptic, K3/Kummer, number-field, and formalization bibliography; includes evidence tiers and cross-program targets.
- `THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md` — common area, exact gcd-product square, total half-angle square class, and the physical/Euclid/hyperbola forms of the residual all-odd T condition.
- `RESEARCH_HANDOFF_2026-12-09.md` — chronological history; not the current status authority.

## Literature and external method maps
- `LITERATURE_SWEEP_2026-12-09.md` — Peschmann E1, Asiryan congruent curves/polynomials, yachi Lean library, Stoll–Testa surface, Gaussian criterion, AMRAL fixed-slice/search papers, Ando Prym/Chabauty, Plick's modulo-125 (5)-adic restriction, Korec's space-diagonal factorization theorem, Roberts' divisibility restrictions, and classical parameterization/search sources. Includes source-quality cautions and cross-program research targets.
- `research/sources.json` — 142 source records, including classical references, modular X(8)/Beauville literature, number-field cuboids, modern search algorithms, and semi-perfect/K3 antecedents.

## Primary global arithmetic routes

### Master tuple / E1
- `LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md` — primary literature synthesis, gcd split, crossed Pythagorean triples, 2-adic gap.
- `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md` — exact factorization (g_0=\gcd(U_1,U_2)\gcd(W_1,V_2)), coprime factors, and (1\bmod4) support of the cross-factor.
- `CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md` — six pairwise-coprime gcd atoms, three E1 normalization gcds, one-partial-coordinate valuation principle, signed-gcd allocation, and Beauville/congruent-number square-class bridge.
- `DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md` — exact formulas for the gcds of the three derived-triangle leg pairs in terms of the six gcd atoms; imports yachi's Gaussian quarter-character theorem and derives its 2-adic orientation rule.
- `E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md` — exact 5-adic valuation signatures of the three E1 normalization gcds, derived from the unique 5-divisible atom in a primitive Euler brick; includes the 120-brick regression.
- `cross_gcd_trident_census.py` — exact enumeration of primitive Euler bricks with odd edge at most 100,000; verifies the trident and complementary-gcd identities.
- `verify_e1_gcd_factor_split.py` — 1,442,000-case exact regression for the E1 gcd factorization.
- `plick_mod125_residue_crosswalk.py` — exhaustive mod-125 squared-edge residue census and 5-adic pattern table for all three E1 pair orientations.
- `EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md` — external 91-fiber and fifth elliptic quotient audit.
- `PACKAGE_VERIFIER_SCOPE_AUDIT_2026-12-09.md` — scope and integrity audit of external bounded-fiber package.
- `GITHUB_LANDSCAPE_AUDIT_2026-12-09.md` — external Lean/repository landscape; source-level only.

### Product-only normal form
- `PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md` — necessary square/valuation synthesis.
- `PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md` — **authoritative corrected support normalization**.
- `PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md` — contains a valid initial lemma plus a withdrawn continuation; read only with correction note.
- `QUARTER_TRIANGLE_PRIME_SUPPORT_AUDIT_2026-12-09.md` — conditional/branch-specific prime-support filter.
- `UNRESTRICTED_COMMON_HYPOTENUSE_REDUCTION_2026-12-09.md` — exact alternative equivalence; broad framework overlaps prior art, but a targeted (p^2q) orbit refinement is now active.

### Common-hypotenuse (p^2q) orbit refinement
- `AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md` — seven of the 22 externally listed open conjugation-orbits excluded by exact rational discriminants; 15 remain.
- `verify_p2q_discriminant_obstructions.py` — SymPy exact identities, quartic birational map, and finite-field point-count checks.
- `research/sources.json` records `SRC-AMRAL-P2Q-ORBIT` (external seven-state model and 22-orbit frontier; preprint, not an established theorem) and `SRC-DIXIT-MURTY-PATHAK-2DESC` (standard 2-isogeny rank formula used in the quartic proof).

## Congruent-number / elliptic-curve route
- `CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md` — proves the total half-angle product square class is exactly the invariant \([N]\); gives complementary-subset Kummer normalization and clarifies the all-three-odd O/T branches.
- `ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md` — reconstruction of the fixed-\(N\) finiteness architecture.
- `ASIRYAN_FIXED_N_REAL_COSET_AUDIT_2026-12-09.md` — focused real-coset proof audit.
- `RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md` — corrected positive-coordinate Kummer reduction.
- `RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md` — current all-parity local table.
- `RANK_TWO_KUMMER_NOVELTY_AUDIT_2026-12-09.md` — novelty/status caution.
- `ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md` — branch exclusion.
- `TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md` — exact-one allocation for all-odd T branch.
- `ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md` — expanded local signatures and symmetric reformulations.
- `RANK_TWO_PARITY_AUDIT_2026-12-09.md` — historical file with a prominent correction at the top; do not use its withdrawn original coordinates.
- `RANK_TWO_KUMMER_RESEARCH_2026-12-09.md`, `RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md` — exploratory and corrected reduction history.
- `TORSION_T_BRANCH_LOCAL_DENOMINATOR_ALLOCATION_2026-12-09.md`, `TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md`, `TORSION_T_BRANCH_ARITHMETIC_RANK_2026-12-09.md`, `TORSION_T_BRANCH_RATIONAL_INTEGRAL_SECTIONS_2026-12-09.md`, `TORSION_T_BRANCH_REAL_COMPONENT_SPECIALIZATION_OBSTRUCTION_2026-12-09.md`, `SECOND_RATIONAL_SECTION_TORSION_T_BRANCH_2026-12-09.md` — supporting local and section investigations.
- `RANK_TWO_ALL_ODD_CONIC_OBSTRUCTION_2026-12-09.md`, `RANK_TWO_SINGLE_POINT_BRANCH_WITNESSES_2026-12-09.md`, `RANK_TWO_UNIT_COEFFICIENT_RELATION_EXCLUSION_2026-12-09.md`, `RANK_TWO_ELLIPTIC_SURFACE_MW_LATTICE_2026-12-09.md`, `STRATEGIC_AUDIT_RANK_TWO_RANK_THREE_2026-12-09.md` — narrower supporting results/audits.

## Conditional abc/Vojta geometry
- `CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md` — exact standing assumptions and policy.
- `ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md` — abc inequalities, K3 double cover, Vojta reduction.
- `SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md` — restricted six-line calculation only.
- `RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md` — fixed rational-slope pencil; genus-five lift.
- `EXTERNAL_DIRECT_SURFACE_CURVE_CLASSIFICATION_LEAD_2026-12-09.md` — unverified/future-dated Sato lead; not adopted theorem.

## Sharipov polynomial route
- `THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md` and `THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py` — finite residue sieve.
- `FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md` and `verify_finite_prime_root_sieve_limitation.py` — exact obstruction to any fixed finite-prime-only completion.
- `LITERATURE_AUDIT_2026-12-09.md`, `INTERNET_RESEARCH_UPDATE_2026-12-09.md`, `LITERATURE_WATCH_2026-12-09.md` — source and literature records; overlap consolidated in the claim ledger.

## Historical, bounded, and isolated-fiber evidence
- `PROOF.txt`, `METHOD.json`, `80_33_primary_verbose2_frozen.txt`, `E_Z94_93.m`, `E_Z94_93.txt`, `E_Z94_93_adversary_setseed20260908.m`, `E_Z94_93_adversary_setseed20260908.txt` — selected two-fiber proof/transcript material; the full old artifact tree is absent.
- `root_80_33_adjudication.json`, `root_94_93_adjudication.json`, `root_uw23_adjudication.json`, `positive3_rankzero_80_33_audit.json`, `positive3_rankzero_80_33_audit.py`, `positive3_rankzero_parameterized_audit.py`, `adjudicate_80_33.py`, `adjudicate_94_93.py`, `certify_lvalues_ball.py`, `verify_uw23_adjudication.py`, `lvalue_rankzero_all23.jsonl` — bounded proof artifacts; read with computation-status cautions.
- `PACKAGE_VERIFIER_SCOPE_AUDIT_2026-12-09.md` — historical 968-fiber package manifest mismatch; package inactive by standing instruction.
- `fibers.csv` — exactly two isolated parameter pairs, (80,33) and (94,93); not a global fiber list.

## Code and formalization
- `product_only_m1_valuation_audit.py`, `product_only_support_split_local_regression.py` — product-only local regressions.
- `all_odd_kummer_O_branch_audit.py`, `torsion_t_branch_*.py` — Kummer/T-branch checks.
- `verify_*.py`, `forced_edge_divisors_modular_scan.py`, `local_2selmer_experiment.py`, `test_local_2selmer_experiment.py` — checks and prototypes; statuses in `COMPUTATION_STATUS.md`.
- `Mathproj.lean`, `Mathproj/Basic.lean`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain` — local Lean starter only.
- `.github/workflows/*.yml` — CI/release workflows.
- `.gitignore` — repository ignore rules.

## Superseded/withdrawn content to avoid
- The old continuation in `PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md`; corrected by `PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md`.
- Original coordinate formulas in `RANK_TWO_PARITY_AUDIT_2026-12-09.md`; corrected by `RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md`.
- Early three-nonzero all-odd T local possibility; superseded by full-N exact-one allocation.
- Chronological handoff sections before their correction/supersession sections; use `CLAIM_LEDGER.md`.


## Redundancy, supersession, and canonical precedence

The initial tree scan found no byte-identical Git blobs among the original 97 tracked files. The redundancy is primarily semantic: multiple dated notes revisit the same theorem or route, and the handoff repeats their conclusions chronologically.

| Topic | Canonical current record | Older / overlapping records and treatment |
|---|---|---|
| Global status and priorities | research/STATUS.md | README is the landing page; protocol enforces it; handoff and strategy memos are historical |
| Claims and proof scope | research/CLAIM_LEDGER.md, research/claims.json | Repeated status paragraphs in literature notes are not authoritative |
| External literature | research/sources.json, LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md | LITERATURE_AUDIT, DIRECTION_REVIEW, INTERNET_RESEARCH_UPDATE, LITERATURE_WATCH, and GITHUB_LANDSCAPE_AUDIT are dated discovery/audit archives; do not treat their old priority queues as current |
| Product-only support split | PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md | PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md contains an invalid continuation; retain only its initial lemma as explicitly qualified by the correction |
| Product-only square conditions | PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md | Its companion Python scan is a bounded consistency check, not a proof |
| Master tuple / E1 | LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md | Master-tuple material repeated in handoff §§58–60 and §81 is historical duplication; E1 remains conjectural |
| Congruent-number coordinate map | RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md | RANK_TWO_PARITY_AUDIT_2026-12-09.md preserves a withdrawn wrong coordinate conversion; its correction banner is authoritative |
| Rank-two parity branches | RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md | RANK_TWO_KUMMER_RESEARCH, RANK_TWO_KUMMER_REDUCTION_CORRECTED, and RANK_TWO_PARITY_AUDIT preserve development/correction history; all-odd O and T have dedicated detailed notes |
| All-odd T local allocation | TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md and ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md | Early handoff §75 is superseded by §76; do not retain the three-nonzero alternative |
| Asiryan fixed-N finiteness | ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md | ASIRYAN_FIXED_N_REAL_COSET_AUDIT_2026-12-09.md is a focused supplementary audit, not a separate theorem |
| Vojta/K3 geometry | ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md | Handoff §§66–71 and split-line/pencil notes are detailed appendices; Sato is an unverified separate surface model |
| Sharipov third polynomial | THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md plus FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md | Internet-update and handoff §§35–44 contain older sieve priorities; fixed finite primes cannot finish |
| Isolated fibers | PROOF.txt, METHOD.json, and selected root transcripts | Original nested evidence tree is absent; preserve as partial historical evidence only |
| Common hypotenuse | UNRESTRICTED_COMMON_HYPOTENUSE_REDUCTION_2026-12-09.md | Broad framework overlaps prior art; targeted p²q discriminant refinement is active, with 15 orbit classes remaining |

No research note has been deleted in this cleanup. This preserves provenance and established links while moving current navigation and claim status into a small canonical layer. A later physical move of old notes should only happen together with a systematic rewrite and validation of all cross-links and script references.


## Three-triangle congruent-number crosswalk
- `THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md` — canonical synthesis linking the six gcd atoms, the three derived-triangle leg gcds, Asiryan's half-angle parameters, the total product square class, and the residual T-target denominator condition.
- `CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md` — detailed M-13 proof and literature novelty boundary; includes the physical denominator refinement.
- `ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md` — local valuation analysis and Markov-Hurwitz/hyperbola form; §10 adds the physical denominator and Euclid-factor identity.

- `SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md` — primary-source second pass covering Spohn–Chein–Lagrange derived-cuboid results, classical tables, Colman/Luca parameterizations, the modular box surface, and K3/Kummer/elliptic method references.


## Repository architecture and preservation
- `RESEARCH_ARCHITECTURE.md` — canonical conceptual map of mathematical objects and cross-cutting interfaces; defines the four databases (sources, claims, artifacts, files), evidence labels, preservation protocol, and safe migration policy. Existing root files are deliberately not moved.
- `LITERATURE_SUPPLEMENT_CN_RATIONAL_CUBOIDS_2026-12-09.md` — additional literature on Paulsen–West congruent-number/Heron-angle condition, Tou rational-cuboid parameterizations, and adjacent parallelepiped/almost-cuboid literature.


## Repository-wide second-generation crosslinks
- SECOND_GENERATION_CROSSLINK_MATRIX_2026-12-09.md — cross-program graph, local-prime fingerprints, mathematical dependencies, script/data evidence edges, file-by-file topic routing, and prioritized open bridges.


## Third-generation graph synthesis
- `K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md` — interprets the six physical gcd atoms as the six edges of (K_4); explains the incidence rank/kernel via cycle and cut spaces, the product-only selector as the star at (A), E1 completion via an edge of the opposite triangle, and formulates the weighted prime-to-half-angle colouring problem.


## Fourth-generation opposite-edge matrix synthesis
- OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md — pairs the six K4 gcd atoms into three opposite-edge products; factors the derived-triangle/Beauville character map through a 3x3 rank-two matrix and identifies the common square-class twist lost by that map. Includes the exact matrix factorization T=HO and the remaining prime-local bridge.


## Fifth-generation joint matrix reconstruction
- `JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md` — stacks physical K4 incidence M, product-only selector P, and opposite-edge pairing O; proves rank six/trivial kernel over F2, with exact comparison ranks and the residual B-C-D triangle interpretation.
- `joint_incidence_opposite_pair_audit.py` — self-contained F2 Gaussian-elimination and exhaustive 64-state injectivity audit; also checks T=HO.


## Minimal atom reconstruction (2026-12-10)
- MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md — explicit minimal six-observation inverse for all six physical gcd-atom parities (M-22).
- minimal_atom_reconstruction_audit.py — exhaustive 64-vector F2 verification of the inverse.


## Ordinary-edge torsion-index bridge (2026-12-10)
- `ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md` — valuation-leader rule resolving the unique torsion index for odd primes in u,v,e (M-24); exact valuation magnitude is the endpoint gap, while sign depends on the sum/difference factor.


## 2026-12-10: diagonal atom torsion-index completion

- DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md — M-25; exact q_A/q_B/q_C-to-t_1/t_2/t_3 assignment, exclusion of the D-only prime-support stratum in the all-odd rank-two T branch, and complete support-to-index table when combined with M-23/M-24.


## Literature crosslink: descent and symmetry

See LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md for the detailed primary-source crosswalk. In particular, Peschmann's delta_1,delta_2,delta_3 2-descent support rule is a candidate new incidence layer over the six physical gcd atoms; Sharipov's S3-multisymmetric equations motivate constructing all six permuted versions of the M-22 decoder. Both are research tasks, not established equivalences.


## 2026-12-10: S3 decoder audit

- `s3_equivariant_atom_decoder_audit.py` — exhaustive rank/injectivity check for all six (S_3)-translates of the M-22 minimal six-observation matrix (384 cases).
- `LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md` — primary-source literature analysis and cross-program research plan.


## Genus-five / Kummer literature crosswalk
- GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md — exact master-tuple-to-Cipollini genus-five coordinate map, four split elliptic quotient points and explicit correlated halves, Kummer-triviality, M-25 prime-partition translation, bounded 2,040-fiber literature frontier, and the unverified companion-package height-tail audit gap.

- `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md` — M-28 local valuation-parity table from physical gcd atoms to the six genus-five half-point sums; exact sum–difference identities and rank-5 Kummer incidence map with common-twist kernel.
- `genus_five_sum_kummer_local_fingerprints_audit.py` — symbolic identity and exhaustive 64-state F2 matrix audit for M-28; not a proof of the valuation table.

- `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md` — M-29 factorization of the fourth elliptic half and proof that its Kummer rows complete the sum-K4 face system without increasing rank beyond 5.
- `genus_five_fourth_quotient_kummer_audit.py` — symbolic fourth-half factorization and exhaustive 64-state audit of the full four-quotient `12×6` F2 map.

- `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md` — M-30 corollary: a nonzero local sum-edge parity bit produces nontrivial Kummer vectors on exactly the two incident elliptic faces.

- `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md` — M-30 exact corollary: a nonzero local sum-edge parity bit produces nontrivial half-Kummer vectors on exactly the two incident elliptic faces.

- `PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md` — M-31 dual-graph reformulation: the six support strata that can produce a nonzero local bit label the six edges of the dual K4 on the four elliptic quotient halves.

- `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md` — M-32 exact magnitude theorem for the unique odd-prime torsion valuation across all allowed physical support strata; sign remains unresolved.

- `LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md` — keyword-guided archive sweep following the six-atom/K4, Kummer, genus-five, E1/Gaussian, 2-adic, divisor, and cuboid-surface vocabulary; records primary-text reading, proof gaps, bounded scopes, and new cross-program questions.


## Literature refresh (2026-12-10)
- `LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md` — newly added detailed literature crosswalk and source-quality audit.
- New source records in `research/sources.json`: Uludağ (2004), Holzapfel (2004), Holzapfel–Petkova (2013), Bakker–Tsimerman (2018), Kani (2014 conference abstract), KNS (1989), Stover (2011), and the Sato computational companion repository. Holzapfel 2004's binary-octahedral quotient claim is flagged against the later Z/2×S4 computations. Primary-source status and reproduction limits are recorded per source.
- `LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md` — corrected Sato 92/140 count reconciliation and added the modular/Beauville literature cluster.
- `picard_lattice_volume_crosscheck.py` — exact-integer audit of the Hermitian-form change of basis and the Stover/Sato Euler-characteristic identity; supports conditional claim M-33 only.

- `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md` — M-34 combined prime-local table linking physical atom, torsion index/magnitude, second-K4 sum edge, and genus-five quotient faces.
- `unified_prime_fingerprint_audit.py` — exact (mathbb F_2) audit of the M-34 support permutation, face incidence, common-twist kernel, and all six one-edge states.


- TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md — M-35 exact residue-character formula for the sign of the unique nonunit torsion valuation; factors the sign into two local orientation signs.
- torsion_sign_residue_character_audit.py — finite local integer audit of the valuation-sign formula, explicitly not a global cuboid search.


- `Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md` — M-36 explicit Q_5-local q_A model satisfying all four coupled square equations with both signs of v_5(t_1), while t_2,t_3 remain units.
- `qA_5adic_torsion_sign_local_audit.py` — Hensel-lifting congruence audit of the two sign branches through precision 5^8.


- `MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md` — M-37 exact Q_5 master-parameter involution preserving the master and E1 square conditions while reversing the q_A torsion sign; global positive-integer and gcd-lift caveats are explicit.


- `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md` — M-38 exact signed-channel formula for the q_A torsion residue, plus two positive integer Master-Hits with opposite signs, identical E1 5-adic signature, and explicit 29-canonical-expression blocker checks.
- `qA_signed_gcd_torsion_character_audit.py` — exact arithmetic certificate for the two M-38 examples, their master norms, gcd atoms, signed channels, 29 canonical values, and f1 factorizations.


- `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md` — M-39 exact identity linking master and E1 squares; derives a primitive Pythagorean/Gaussian-square condition and the shared-coordinate coupling of the two normalized Gaussian integers.
- `master_e1_nested_gaussian_square_audit.py` — exact audit of the M-38 master Gaussian squares, E1 primitive pairs, gcd normalizations, and the difference identity.


- `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md` — M-40 exact identification of the master/E1 gcd normalizations with physical triangle gcds, plus the three-triangle Euclid side-gluing equations.
- `three_triangle_gaussian_gluing_audit.py` — exact M-40 audit on the two opposite-sign M-38 Master-Hits; leaves E1/space-diagonal square assertions conditional.

- `LITERATURE_KEYWORD_SWEEP_KUMMER_ATOM_SURFACE_LFUNCTION_2026-12-10.md` — targeted literature search using the new Kummer-half, six-atom, master-tuple valuation, and (X(8))/Picard keywords; adds Horie–Yamauchi's cuboid-surface (L)-function and records the unproved atom-to-Galois-character interfaces.


- `LITERATURE_PRIMARY_SOURCE_AUDIT_E1_GAUSSIAN_ATOM_2026-12-10.md` — primary arXiv HTML audit of Peschmann's odd-exponent/E1 blocker paper; corrects title/scope, derives the equal-valuation cancellation criterion for odd blockers, and crosslinks M-04/M-32/M-38–M-40 without conflating physical atom primes and parameter-coprime blockers.


## Gaussian gcd / signed-channel crosswalk
- GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md — M-41 exact factorization of Peschmann's two Gaussian gcd channels into the four signed master-gcd channels; identifies the q_A torsion sign and the E1 blocker exclusion for q_A primes.
- gaussian_gcd_signed_channel_audit.py — bounded exact regression for the two gcd identities and the M-38 example tuples.


- GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md — M-42 composition of the q_A torsion-sign residue, local Euclid involution, genus-five half-Kummer parity blindness, and Peschmann's two Gaussian gcd channels; identifies the missing signed coordinate without claiming a global obstruction.


- CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md — M-43 proof that q_A and q_C have only prime factors 1 mod 4, derived from the crossed primitive-triangle hypotenuse equations; identifies the q_A Gaussian root orientation with the torsion-sign factors.


- BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md — M-44 exact identity gcd(R,L)=q_Bq_C and equivalence of E1 to two coprime square conditions; connects the q_A torsion sign to the R/L Gaussian square-extraction sides.
- brahmagupta_e1_gcd_square_split_audit.py — exact bounded regression for M-44 across 543,169 admissible master tuples and both M-38 controls.



## E1 coprime-parameter descent

- `E1_PARAMETER_PRODUCT_QUADRATIC_RESIDUE_OBSTRUCTION_2026-12-10.md` — exact N-square-mod-M necessary condition; records the failure of the five-prime screen at bound 300 and a nine-prime {3,5,7,11,13,17,19,23,29} normalized-factor screen surviving the exact census through bound 500, without claiming a universal theorem.
- `e1_fixed_prime_screen.cpp` — optimized 128-bit exact Master-Hit and fixed-prime normalized-factor audit; configurable parameter bound.
- `e1_parameter_product_quadratic_residue_audit.py` — Python exact audit of the N-square-mod-M criterion and the nine-prime screen at modest bounds.
- `e1_parameter_product_quadratic_residue_audit.py` — exact bounded enumeration and Legendre-symbol audit for the E1 parameter-product residue sieve.
- `E1_COPRIME_PARAMETER_DESCENT_ATTEMPT_2026-12-10.md` — M-45 exact equivalence between E1 and a coprime product-and-sum system (H(r^2+s^2)=W_1W_2, Hrs=2abmn), with a forced (2)-adic valuation (v_2(	ext{even member})=1+v_2(abmn)); records the failed local descent and the remaining global Master-Hit coupling.

- `LITERATURE_FOLLOWUP_ATOM_MATRIX_GENUS_FIVE_2026-12-10.md` — focused search using M-22/dual-K4/Kummer vocabulary; primary PDF audit of Cipollini's 968-fiber paper, 2-primary saturation caveat, genus-three resultant correction, and next atom-to-sum valuation questions.

- `PESCHMANN_COMPLETE_WORKS_SYNTHESIS_AND_CODE_AUDIT_2026-12-10.md` — one-run synthesis of all three Peschmann perfect-cuboid papers, master tuple/genus-three/E1/Mordell–Weil/fiber theorem crosswalk, companion code audit, and prioritized unresolved bridges.

## Literature crosslink: torsion characters and local factorization (2026-12-10)
- LITERATURE_CROSSLINK_KUMMER_TRANSLATION_AND_LOCAL_FACTORIZATION_2026-12-10.md — primary-source crosswalk of Peschmann's Kummer translation character and 2-descent support, Asiryan's all-prime root-valuation/Q2 factorization theorem for the degree-12 polynomial, and the degree-10 3-adic Chabauty proof. Explicitly distinguishes these auxiliary-curve/polynomial objects from the repository's physical six atoms and half-angle torsion coordinates; lists the missing descent pullback and weighted-local-signature research tasks.


## Sparse local Kummer image (M-46)
- LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md — proves injectivity of the four-quotient Kummer observation map on the seven-state Hamming-weight-at-most-one local image from M-28, despite the common-twist kernel on all of F2^6. Nonzero output identifies one sum edge and the corresponding physical support stratum through M-34.
- local_kummer_sparse_image_audit.py — exhaustive F2 audit of rank, kernel, seven sparse images, and two-face/weight-two signatures.


## Signed local-to-global synthesis
- SIGNED_LOCAL_TO_GLOBAL_FINGERPRINT_KUMMER_GAUSSIAN_E1_2026-12-10.md — M-47; composes the physical atom/torsion weight, sparse Kummer reconstruction, q_A Gaussian orientation, and exact E1 R/L square split. Derives the selected-side residual-exponent parity condition.

- support_stratified_e1_common_content_audit.py — bounded regression for M-48's common-content gcd and signed-channel exclusion; proof remains in the companion note.

## Full physical atom / E1 support stratification
- FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md — M-49; extends the signed Gaussian channel to all primes in g and classifies all six physical gcd atoms relative to R,L,H,G_±.
- full_physical_atom_e1_support_audit.py — bounded regression for M-49's g-channel sign table and six-atom support placement.

## Six-triangle Gaussian network
- SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md — M-50; maps all six physical gcd atoms to the six primitive Pythagorean/Gaussian triangles and completes the three body-diagonal representations of the same E1 norm.


## q_B/q_C residual Gaussian orientation
- QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md — M-51; exact factorization of the q_B/q_C residual Brahmagupta selector into torsion sign, body-triangle Gaussian orientation, and the shared master factor K/T. Records the face-triangle contribution and the unresolved gluing factor.


## 13-adic q_B orientation countermodel
- QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md — M-52; exact Hensel-lifted q_B and q_C local solutions to all six cuboid Pythagorean equations with explicit Z_13 Euclid/master lifts and all six local Gaussian-square conditions, showing the residual orientation factor is not forced to 1 locally.


## Gaussian Pythagorean group and prime-orientation literature
- LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md — primary-source synthesis of Gaussian Pythagorean triple groups and the integer fixed-hypotenuse classification; includes exact split-prime orientation variables, scope distinctions, and the remaining six-triangle shared-side compatibility problem.


## E1 Gaussian composition selector
- E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md — M-53; prime-power translation of Wongpradit–Sangwisut Lemma 10. Identifies q_B with the conjugate composition Z_B and q_C with the direct composition Z_C of the two Brahmagupta Gaussian factors; explicitly does not resolve the residual R/L selector.


## E1 residual selector / product-diagonal identity
- E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md — M-54; unifies the q_B and q_C residual formulas as the normalized product ratio EF/BC and derives the local quadratic-residue law lambda_p^2-1 square from (EF)^2=(BC)^2+(AD)^2.


## Expanded classical and computational literature sweep (2026-12-10)
- `LITERATURE_KEYWORD_SWEEP_CLASSICAL_SURFACES_SEARCH_ALGORITHMS_2026-12-10.md` — keyword-diversified literature supplement covering plinth/picture-frame and bi-perfect-cuboid algorithms, elliptic rank-zero aspect-ratio exclusions, Korec's Gaussian body-diagonal arithmetic, Plick's modulo-125 constraint, Top–Yui's cuboid/surface/K3 context, Bremner's number-field constructions, and carefully labeled bibliographic leads.


## Deep classical literature review (2026-12-10)
- `LITERATURE_DEEP_REVIEW_LEECH_BREMNER_VANLUIJK_KOREC_2026-12-10.md` — detailed source review of Leech 1977/erratum, Bremner 1988, van Luijk 2000, Korec 1983, and Korec 1984; includes exact scope distinctions, p-adic prior art, the 1984 formula-error warning, and revised M-75–M-81 novelty boundaries.

## Further literature review (2026-12-10)
- `LITERATURE_DEEP_REVIEW_SHARIPOV_DEGREY_AMRAL_2026-12-10.md` — S3/multisymmetric factor equations, Sharipov's polynomial conjectures, BPC squarefree-part/elliptic rank methods, and provisional AMRAL Gaussian-orbit/search/fixed-slice preprints; includes revised novelty boundaries for M-75–M-81.


## Additional literature supplement
- `LITERATURE_SUPPLEMENT_KOREC_MACLEOD_LAGRANGE_2026-12-10.md` — full-source review of Korec 1992 Gaussian body-diagonal arithmetic, MacLeod 2015 elliptic constructions and square-difference theorem, MacLeod 2013 almost-cuboids, Sawyer–Reiter parallelepipeds, and Lagrange's (n)-square constructions; includes claim-by-claim novelty consequences.

- `LITERATURE_SUPPLEMENT_DERIVED_CUBOID_LINEAGE_2026-12-10.md` — full primary-source review of Spohn 1974, Chein 1977, and Lagrange 1979; exact derived-Eulerian pairwise-product family, four quartic factors, gcd-5 exceptions, 705180 generator restriction, Pocklington quartic, and scope boundaries.

- `KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md` — detailed primary-source comparison of Korec 1992 Lemma 2.2 and Theorems 3.1–3.3 with M-50/M-51; includes the three (k_i) allocation states, common quadratic compatibility equation, physical (q_A,q_B,q_C) interpretation, and precise remaining translation task.

- `M75_M78_M79_FORMULA_LEVEL_LITERATURE_AUDIT_2026-12-10.md` — direct source-by-source novelty audit of M-75 (Plick/yachi), M-78 (Cipollini/Korec), and M-79 (Peschmann/Wongpradit–Sangwisut); distinguishes established components from the remaining six-atom, Kummer, and E1 cross-coordinate refinements.

- M-55 crosslink in `QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md`: corrected Korec 1992 k_i=0 slope identities and the finding that Theorem 3.2 is exactly the pre-existing face equation B²+C²=G², not an independent residual-selector constraint.

## Product-diagonal / Gaussian gluing
- PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md — hand proof that (BC,AD,EF) is a seventh Pythagorean triangle with exact common gcd uvq_Bq_C=uvH; identifies the q_B/q_C E1 residual selector as its primitive hypotenuse/leg slope.


## Automatic q_B/q_C E1 residual parity
- QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md — M-82 component corollary of M-79; proves q_B/q_C residual valuations after removing H are always 0 or twice the excess valuation of D, hence even. Closes the common-content local E1 parity test but not the residual-side selector or global E1.

- qb_qc_residual_parity_audit.py — finite regression audit for M-82; checks the primitive Pythagorean valuation pair over 33,332 scaled-triangle/odd-prime incidences. This is computational corroboration, not the universal proof.


- THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md — K4 perfect-matching organization of the three derived-triangle normalizers; exact pairwise gcds, square product, F2 row-space identities, and crosslinks to Kummer/E1 visibility.
- three_matching_normalizer_matrix_audit.py — exact F2 rank/row audit and 729 pairwise-coprime prime-power checks for the three normalizers; does not prove the cuboid gcd identities.

## Three-triangle torsion star code
- `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` — prime-local star-code theorem linking the unique torsion index to the three normalized legs across the three primitive matching triangles.
- `three_triangle_torsion_star_audit.py` — finite valuation-pattern regression audit for the star-code table.

## Weighted valuation-leader star reconstruction

- WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md — M-83; exact valuation profile of the three normalized legs in the valuation-leader star. The unique sum-leg identifies the supporting physical gcd atom, and the sum/gap recover the two endpoint valuations; singleton support gives three equal valuations.
- weighted_valuation_star_audit.py — exhaustive bounded regression over all singleton and two-vertex support strata, checking 480 patterns through endpoint valuation 12.

## Third-wave literature synthesis

- THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md — primary-source synthesis of Wongpradit–Sangwisut's Gaussian PPT group, Korec's three-body Gaussian allocations, and the AMRAL 2026 common-hypotenuse, p²q, 2-adic, bounded-search, and fixed-slice papers. Identifies the coupled six-triangle Gaussian generator matrix as the next unbuilt bridge; explicitly preserves the 22-orbit open frontier.

## Genus-five two-cover descent literature

- GENUS_FIVE_TWO_COVER_DESCENT_LITERATURE_CROSSLINK_2026-12-10.md — full-source method crosswalk to Hast's explicit genus-two 2-cover descent; distinguishes its Kummer hyperplane-section genus-five curve from Cipollini's master-fibre curve and records the divisor-pullback method.

## S4/K4 atom representation

- S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md — M-84; identifies the cuboid surface's geometric S4 action on four square-coordinate labels with the six K4 physical atom edges, and transports the action through M-22.
- s4_atom_representation_audit.py — exact F2 audit of all 24 S4 permutations, the M-22 basis change, and group relations.

- THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md also includes the full Zanardo–Zannier (1991) norm-one torus and split-prime/class-group framework, which predates the specialized 2023 Gaussian Pythagorean group paper.


## Coupled six-triangle Gaussian prime generator
- COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md — 12-coordinate split-prime exponent generator for all six normalized Gaussian triangles, exact nonlinear shared-side gluing equations, and the rank-two body-orientation/torsion-character matrix on q_A/q_B/q_C support.
- coupled_six_gaussian_generator_audit.py — exhaustive algebraic audit of the six orientation masks, exponent-pair constraints, and the 3x3 F2 character matrix; does not audit shared-side realization.


## Cross-triangle Euclid-factor compensation
- CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md — M-85 signed prime-by-prime parity law for the three matching-triangle Euclid factors, with q_A Gaussian G_+/G_- consequence.
- cross_triangle_euclid_factor_compensation_audit.py — exhaustive 12-state F2 audit of the M-85 parity code; not a global realization test.


## Weighted-star Euclid-factor incidence
- WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md — M-86 exact local map from weighted K4 star legs to Euclid half-factors in all three matching triangles.
- weighted_star_euclid_factor_incidence_audit.py — eight-case audit of the selected/unit and odd/even triangle factor table.


## q_A Gaussian common half-angle twist
- QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md — M-87 common local sign lifting the q_A Gaussian orientation pair to the two unit half-angle residues and exact Euclid-factor locations.
- qa_gaussian_common_half_angle_twist_audit.py — exhaustive F2 audit of the rank-two common-twist map and its simultaneous-flip kernel.


## Cross-branch genus-five / K4 structure
- `GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md` — exact identification of the genus-five master-fiber curve as the physical B-star cover; links the six atom K4, M-22 star decoder, six-Gaussian generator, six-sum Kummer K4, affine torsion-orientation map, and the bounded 968-fiber full-five audit.
- `genus_five_star_k4_crosslink_audit.py` — symbolic verification of the three B-star genus-five identities and exhaustive F2 rank/kernel/image check for the repeated 3-bit operator.

- M-88 is registered in `research/claims.json` and `research/CLAIM_LEDGER.md` as a component crosslink, not a new overarching theorem family.


## Genus-five character/divisor layer
- `GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md` — M-89; exact divisors of the six Kummer half-functions at the eight infinity points, 8-by-8 Hadamard character table, second-K4 edge labels, and triple-character genus-two quotient.
- `genus_five_infinity_character_matrix_audit.py` — exact Hadamard orthogonality, divisor-sign, and second-K4 character-label audit.


## Fifth elliptic quotient
- `GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md` — M-90; explicit rational half on the complementary E_B factor, its pairwise-product Kummer vector, and weighted-sum difference identities.
- `genus_five_fifth_elliptic_half_audit.py` — symbolic duplication-formula and weighted-sum identity audit.

M-90 also records the exceptional-prime splitting corollary (p\mid V^2-U^2\Rightarrow p\equiv1,7\pmod8), with the split/inert distinction in \(\mathbb Q(i)\).


## Five-factor Kummer gluing
- `FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md` — M-91; exact affine relation of the fifth E_B Kummer vector to the four earlier quotient vectors and persistence of the common all-six twist.
- `five_factor_kummer_glue_audit.py` — 15x6 rank/kernel audit and exhaustive 512-input affine identity check.

M-91 also records the rank-two opposite-edge quotient of M-28's sparse local sum-edge states; the full four-quotient map remains injective on those states.

- `BRANCH_REFRESH_AUDIT_2026-12-10.md` — branch-by-branch scope map, snapshot heads, index/manifest integrity caveats, and research-boundary notes.


## Fifth-factor weighted-sum / physical B-star crosslink

- WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md — M-92: Legendre-symbol support dichotomy for the fifth elliptic quotient's exceptional weighted pair; links 1/7 mod 8 primes to Gaussian split/inert behavior and localizes any 5-divisor to the physical B-star atoms v,e,q_B.
- weighted_sum_exceptional_prime_split_audit.py — bounded primitive-Euclid parameter audit for the exceptional prime-support lemma.


## Character-theoretic K4 crosslink

- GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md — M-93: the omitted triple character pairs the six genus-five half-function characters into the three opposite-edge pairs of the second K4; its stabilizer acts as S4.
- genus_five_character_k4_s4_audit.py — finite GL(3,2) stabilizer and S4 K4-edge action audit, including the exact M-88 labeling.


## Main-branch second-generation crosslinks (2026-12-10)
- \`PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md\` — M-94: exact factorization \(T=HO\) and \(\Phi=H\Pi\), identifying the same K3 incidence operator in the physical derived-triangle squareclass map and the genus-five fifth-factor Kummer map; explicitly records the missing arithmetic input map.
- \`physical_genus_five_opposite_edge_intertwining_audit.py\` — pure-Python exhaustive GF(2) audit of M-94, including all 64 six-edge inputs, ranks, kernels, and one-hot opposite-edge collapse.
- \`GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md\` — M-93, omitted triple character, opposite-edge pairing, and S4 stabilizer.
- \`WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md\` — M-83, full weighted star profile, endpoint recovery, and torsion-magnitude cross-check.
- \`WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md\` — M-86, exact selected-leg to Euclid-factor allocation.
- \`THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md\` — four K4 cut-space star states and their matching-triangle incidence.
- \`COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md\` and \`SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md\` — six primitive Gaussian-square triangles, split-prime exponent generator, and shared-side gluing equations.
- \`QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md\` and \`QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md\` — exact q_B/q_C residual valuation magnitudes and the still-free leading-unit selector.
- \`WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md\` — M-92, exceptional fifth-factor weighted-sum support and its B-star/5-adic localization.

## Repository-wide inventory policy
The consolidated canonical tree includes the former \`main\`, \`ccr\`, and \`research/internet-update\` snapshots plus byte-preserved conflict archives. Use \`research/repository_index.json\` for the current exact path/blob inventory and \`ARTIFACT_INDEX.json\` for the executable/data/configuration subset. Archived conflict copies are provenance records, not competing canonical research claims.


## Exhaustive legacy and previously uncatalogued files (2026-12-10)

### Additional research notes and handoffs
- [BRANCH_CONSOLIDATION_AUDIT_2026-12-10.md](../BRANCH_CONSOLIDATION_AUDIT_2026-12-10.md)
- [CLAUDE.md](../CLAUDE.md)
- [DIRECTION_REVIEW_2026-12-09.md](../DIRECTION_REVIEW_2026-12-09.md)
- [LEAN_TABLE_COUNT_AUDIT_2026-12-09.md](../LEAN_TABLE_COUNT_AUDIT_2026-12-09.md)
- [RANK_TWO_ALL_ODD_TORSION_T_BRANCH_REDUCTION_2026-12-09.md](../RANK_TWO_ALL_ODD_TORSION_T_BRANCH_REDUCTION_2026-12-09.md)
- [RESEARCH_HANDOFF.md](../RESEARCH_HANDOFF.md)
- [SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md](../SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md)
- [docs/00_prior_findings.md](../docs/00_prior_findings.md)
- [docs/01_verification_report.md](../docs/01_verification_report.md)
- [docs/02_literature.md](../docs/02_literature.md)
- [docs/03_unramified_rational_curves.md](../docs/03_unramified_rational_curves.md)
- [docs/04_isogeny_degree.md](../docs/04_isogeny_degree.md)
- [docs/05_genus2_layer.md](../docs/05_genus2_layer.md)
- [docs/06_mw_sieve.md](../docs/06_mw_sieve.md)
- [docs/07_cover_chabauty.md](../docs/07_cover_chabauty.md)
- [docs/08_uniform_strategy.md](../docs/08_uniform_strategy.md)
- [docs/09_writeup.md](../docs/09_writeup.md)
- [docs/10_isogenous_case_closed.md](../docs/10_isogenous_case_closed.md)
- [docs/11_rational_curves_search.md](../docs/11_rational_curves_search.md)
- [docs/12_theoremD_verification.md](../docs/12_theoremD_verification.md)
- [docs/13_gaussian_cuboids.md](../docs/13_gaussian_cuboids.md)
- [docs/14_patterns_and_dead_ends.md](../docs/14_patterns_and_dead_ends.md)
- [docs/15_two_adic_depth.md](../docs/15_two_adic_depth.md)
- [docs/16_failure_modes_filter.md](../docs/16_failure_modes_filter.md)
- [docs/17_idea_ledger.md](../docs/17_idea_ledger.md)
- [docs/18_height_methods_survey.md](../docs/18_height_methods_survey.md)
- [docs/19_quotient_transfer.md](../docs/19_quotient_transfer.md)
- [docs/20_status.md](../docs/20_status.md)
- [docs/21_gaussian_product_audit.md](../docs/21_gaussian_product_audit.md)
- [docs/22_adversarial_audit.md](../docs/22_adversarial_audit.md)
- [docs/23_three_triangle_parametrization_audit.md](../docs/23_three_triangle_parametrization_audit.md)
- [docs/24_shared_hypotenuse_gcd_lcm.md](../docs/24_shared_hypotenuse_gcd_lcm.md)
- [docs/25_archive_audit_gaussian_common_hypotenuse.md](../docs/25_archive_audit_gaussian_common_hypotenuse.md)
- [docs/26_finite_length_routes.md](../docs/26_finite_length_routes.md)
- [docs/27_research_operating_system.md](../docs/27_research_operating_system.md)
- [docs/28_route_map.md](../docs/28_route_map.md)
- [docs/29_quarter_triangle_external_audit.md](../docs/29_quarter_triangle_external_audit.md)
- [docs/30_research_handoff.md](../docs/30_research_handoff.md)
- [docs/31_uniform_padic_height_tail_audit.md](../docs/31_uniform_padic_height_tail_audit.md)
- [docs/32_research_strategy_height_sieve.md](../docs/32_research_strategy_height_sieve.md)
- [docs/33_formal_series_tail_criterion.md](../docs/33_formal_series_tail_criterion.md)
- [docs/34_elliptic_sigma_local_height_tail.md](../docs/34_elliptic_sigma_local_height_tail.md)
- [docs/35_exact_alpha_scalar_audit.md](../docs/35_exact_alpha_scalar_audit.md)
- [docs/36_literature_provenance_and_archive_first.md](../docs/36_literature_provenance_and_archive_first.md)
- [docs/37_source_mirror_and_height_sieve_dependency_map.md](../docs/37_source_mirror_and_height_sieve_dependency_map.md)
- [docs/38_existing_local_height_tail_theorems.md](../docs/38_existing_local_height_tail_theorems.md)
- [docs/39_unconditional_eight_fiber_proof_audit_intake.md](../docs/39_unconditional_eight_fiber_proof_audit_intake.md)
- [docs/40_structural_checks_unconditional_eight_fibers.md](../docs/40_structural_checks_unconditional_eight_fibers.md)
- [docs/41_rank_bounds_and_division_polynomial_literature.md](../docs/41_rank_bounds_and_division_polynomial_literature.md)
- [docs/42_magma_descent_provenance.md](../docs/42_magma_descent_provenance.md)
- [docs/43_all_order_tail_sigma_bridge.md](../docs/43_all_order_tail_sigma_bridge.md)
- [docs/44_magma_rank_bound_exact_interpretation.md](../docs/44_magma_rank_bound_exact_interpretation.md)
- [docs/45_novelty_pruning_checkpoint.md](../docs/45_novelty_pruning_checkpoint.md)
- [docs/46_standing_novelty_gate_and_ledger.md](../docs/46_standing_novelty_gate_and_ledger.md)
- [docs/47_external_review_prior_art_and_finite_test_correction.md](../docs/47_external_review_prior_art_and_finite_test_correction.md)
- [docs/48_archive_discoverability_check.md](../docs/48_archive_discoverability_check.md)
- [docs/49_correction_proof_material_already_supplied.md](../docs/49_correction_proof_material_already_supplied.md)
- [docs/49_scope_audit_uniform_height_tail_52_applications.md](../docs/49_scope_audit_uniform_height_tail_52_applications.md)
- [docs/50_independent_lean_fiber_overlap_and_pruning.md](../docs/50_independent_lean_fiber_overlap_and_pruning.md)
- [docs/50_independent_tail_arithmetic_and_scope_check.md](../docs/50_independent_tail_arithmetic_and_scope_check.md)
- [docs/51_exact_44_fiber_list_and_tail_scope.md](../docs/51_exact_44_fiber_list_and_tail_scope.md)
- [docs/52_primary_source_tail_dependency_52_cases.md](../docs/52_primary_source_tail_dependency_52_cases.md)
- [docs/53_accepted_chart_scope_and_variant_mapping.md](../docs/53_accepted_chart_scope_and_variant_mapping.md)
- [docs/54_formal_series_chart_transition_criterion.md](../docs/54_formal_series_chart_transition_criterion.md)
- [docs/55_standing_research_discipline.md](../docs/55_standing_research_discipline.md)
- [docs/56_chart_family_burden_matrix.md](../docs/56_chart_family_burden_matrix.md)
- [docs/57_meta_learning_protocol.md](../docs/57_meta_learning_protocol.md)
- [docs/58_machine_review_finite_test_audit.md](../docs/58_machine_review_finite_test_audit.md)
- [docs/59_branch_chart_torsion_center_classification.md](../docs/59_branch_chart_torsion_center_classification.md)
- [docs/60_end_to_end_968_fiber_completion_target.md](../docs/60_end_to_end_968_fiber_completion_target.md)
- [docs/61_common_full_five_descent_global_gate.md](../docs/61_common_full_five_descent_global_gate.md)
- [docs/62_independent_968_input_set_reconstruction.md](../docs/62_independent_968_input_set_reconstruction.md)
- [docs/63_cipollini_branch_payload_availability_audit.md](../docs/63_cipollini_branch_payload_availability_audit.md)
- [docs/64_rank_one_eight_fiber_first_pass.md](../docs/64_rank_one_eight_fiber_first_pass.md)

### Legacy Python, PARI/GP, Magma, C, and verification source
- [TORSION_T_BRANCH_BUTLER_ELSEHANS_RUN_2026-12-09.m](../TORSION_T_BRANCH_BUTLER_ELSEHANS_RUN_2026-12-09.m)
- [adversarial_checks_pure.py](../adversarial_checks_pure.py)
- [cuboid/__init__.py](../cuboid/__init__.py)
- [cuboid/descent.py](../cuboid/descent.py)
- [cuboid/ec.py](../cuboid/ec.py)
- [cuboid/fermat.py](../cuboid/fermat.py)
- [cuboid/gauss.py](../cuboid/gauss.py)
- [cuboid/ksel.py](../cuboid/ksel.py)
- [cuboid/local.py](../cuboid/local.py)
- [cuboid/mirror.py](../cuboid/mirror.py)
- [cuboid/model.py](../cuboid/model.py)
- [cuboid/qsqrt2.py](../cuboid/qsqrt2.py)
- [replay_input_20260908.m](../replay_input_20260908.m)
- [scripts/case1_twist_rank_checks.py](../scripts/case1_twist_rank_checks.py)
- [scripts/chabauty_budget.py](../scripts/chabauty_budget.py)
- [scripts/check_38_29_quotient_reductions.py](../scripts/check_38_29_quotient_reductions.py)
- [scripts/close_point_orbits.py](../scripts/close_point_orbits.py)
- [scripts/cover_chabauty.py](../scripts/cover_chabauty.py)
- [scripts/cover_quotients.py](../scripts/cover_quotients.py)
- [scripts/cover_sieve.py](../scripts/cover_sieve.py)
- [scripts/degree_one_curves.py](../scripts/degree_one_curves.py)
- [scripts/diagnose_open.py](../scripts/diagnose_open.py)
- [scripts/experiments/bk_points.py](../scripts/experiments/bk_points.py)
- [scripts/experiments/bodycub.py](../scripts/experiments/bodycub.py)
- [scripts/experiments/bq_points.py](../scripts/experiments/bq_points.py)
- [scripts/experiments/brick_classgroups.py](../scripts/experiments/brick_classgroups.py)
- [scripts/experiments/bricks.py](../scripts/experiments/bricks.py)
- [scripts/experiments/edgecub.py](../scripts/experiments/edgecub.py)
- [scripts/experiments/edgecub_all.py](../scripts/experiments/edgecub_all.py)
- [scripts/experiments/edgeperm2.gp](../scripts/experiments/edgeperm2.gp)
- [scripts/experiments/facecub_all.py](../scripts/experiments/facecub_all.py)
- [scripts/experiments/gaussian_cuboid.c](../scripts/experiments/gaussian_cuboid.c)
- [scripts/experiments/nearcuboid_classgroups.py](../scripts/experiments/nearcuboid_classgroups.py)
- [scripts/experiments/nearcuboid_depth.gp](../scripts/experiments/nearcuboid_depth.gp)
- [scripts/experiments/nearcuboid_oddell.gp](../scripts/experiments/nearcuboid_oddell.gp)
- [scripts/experiments/nearcuboid_sqfprimes.py](../scripts/experiments/nearcuboid_sqfprimes.py)
- [scripts/experiments/sqrt2cub.py](../scripts/experiments/sqrt2cub.py)
- [scripts/gaussian_box_pairs.py](../scripts/gaussian_box_pairs.py)
- [scripts/genus2_layer.py](../scripts/genus2_layer.py)
- [scripts/isogenous_case/sp5_cartan_field.gp](../scripts/isogenous_case/sp5_cartan_field.gp)
- [scripts/isogenous_case/sp5_search.gp](../scripts/isogenous_case/sp5_search.gp)
- [scripts/isogenous_case/x049_points.gp](../scripts/isogenous_case/x049_points.gp)
- [scripts/isogenous_case/x049_trace.gp](../scripts/isogenous_case/x049_trace.gp)
- [scripts/isogenous_case/x050_cm_check.gp](../scripts/isogenous_case/x050_cm_check.gp)
- [scripts/isogenous_case/x050_model.gp](../scripts/isogenous_case/x050_model.gp)
- [scripts/isogenous_case/x050_param.gp](../scripts/isogenous_case/x050_param.gp)
- [scripts/isogenous_case/x050_quotient_points.gp](../scripts/isogenous_case/x050_quotient_points.gp)
- [scripts/isogenous_case/x09_norm.gp](../scripts/isogenous_case/x09_norm.gp)
- [scripts/isogeny_mod3.py](../scripts/isogeny_mod3.py)
- [scripts/kummer8_symbolic.py](../scripts/kummer8_symbolic.py)
- [scripts/legendre_v4_twist_checks.py](../scripts/legendre_v4_twist_checks.py)
- [scripts/level8_centralizer.py](../scripts/level8_centralizer.py)
- [scripts/mirror_points.py](../scripts/mirror_points.py)
- [scripts/mw_kummer_check.py](../scripts/mw_kummer_check.py)
- [scripts/mw_sieve.py](../scripts/mw_sieve.py)
- [scripts/quarter_triangle_rank1_search.py](../scripts/quarter_triangle_rank1_search.py)
- [scripts/rank3_points.py](../scripts/rank3_points.py)
- [scripts/rational_curves/ffsearch.py](../scripts/rational_curves/ffsearch.py)
- [scripts/rational_curves/ffsearch_Y.py](../scripts/rational_curves/ffsearch_Y.py)
- [scripts/rational_curves/ffsearch_dc.py](../scripts/rational_curves/ffsearch_dc.py)
- [scripts/rational_curves/mob5.py](../scripts/rational_curves/mob5.py)
- [scripts/rational_curves/octahedral_preimages.gp](../scripts/rational_curves/octahedral_preimages.gp)
- [scripts/recheck_mirror.py](../scripts/recheck_mirror.py)
- [scripts/relaxed_congruences.py](../scripts/relaxed_congruences.py)
- [scripts/run_funnel.py](../scripts/run_funnel.py)
- [scripts/run_funnel_shell.py](../scripts/run_funnel_shell.py)
- [scripts/sieve_by_element.py](../scripts/sieve_by_element.py)
- [scripts/triangle238.gp](../scripts/triangle238.gp)
- [scripts/validate_mw_sieve.py](../scripts/validate_mw_sieve.py)
- [scripts/verify/verify_Eprime_50b.py](../scripts/verify/verify_Eprime_50b.py)
- [scripts/verify/verify_kummer8.py](../scripts/verify/verify_kummer8.py)
- [scripts/verify/verify_l7_divisibility.py](../scripts/verify/verify_l7_divisibility.py)
- [scripts/verify/verify_lemma1.py](../scripts/verify/verify_lemma1.py)
- [scripts/verify/verify_quotient_transfer.py](../scripts/verify/verify_quotient_transfer.py)
- [scripts/verify/verify_theoremC_inputs.py](../scripts/verify/verify_theoremC_inputs.py)
- [scripts/verify/verify_theoremD.py](../scripts/verify/verify_theoremD.py)
- [tests/test_local.py](../tests/test_local.py)
- [tests/test_points_consistency.py](../tests/test_points_consistency.py)
- [torsion_t_branch_3adic_asymmetry_audit.py](../torsion_t_branch_3adic_asymmetry_audit.py)
- [torsion_t_branch_denominator_divisibility_audit.py](../torsion_t_branch_denominator_divisibility_audit.py)
- [torsion_t_branch_galois_action.py](../torsion_t_branch_galois_action.py)
- [torsion_t_branch_local_valuation_audit.py](../torsion_t_branch_local_valuation_audit.py)
- [torsion_t_branch_rational_integral_sections.py](../torsion_t_branch_rational_integral_sections.py)
- [torsion_t_branch_real_component_audit.py](../torsion_t_branch_real_component_audit.py)
- [verify_rational_line_pencil_branch_count.py](../verify_rational_line_pencil_branch_count.py)
- [verify_split_line_curves.py](../verify_split_line_curves.py)
- [verify_vojta_k3_double_cover.py](../verify_vojta_k3_double_cover.py)

### Additional data, workflow, and transcript artifacts
- [.github/workflows/build-research-handoff-pdf.yml](../.github/workflows/build-research-handoff-pdf.yml)
- [.github/workflows/create-release.yml](../.github/workflows/create-release.yml)
- [.github/workflows/lean_action_ci.yml](../.github/workflows/lean_action_ci.yml)
- [.github/workflows/update.yml](../.github/workflows/update.yml)
- [adversarial_checks_pure.json](../adversarial_checks_pure.json)
- [archive/ARTIFACT_INDEX_ORPHANED_2026-12-09.json](../archive/ARTIFACT_INDEX_ORPHANED_2026-12-09.json)
- [data/peschmann_968_residual_fibers.csv](../data/peschmann_968_residual_fibers.csv)
- [docs/research_handoff.pdf](../docs/research_handoff.pdf)
- [replay_output_20260908.txt](../replay_output_20260908.txt)
- [results/funnel100.json](../results/funnel100.json)
- [results/funnel60.json](../results/funnel60.json)
- [results/funnel_shell_100_150.jsonl.gz](../results/funnel_shell_100_150.jsonl.gz)
- [results/funnel_shell_150_200.jsonl.gz](../results/funnel_shell_150_200.jsonl.gz)


## Legacy Gaussian twist / physical atom bridge
- [M-95 exact formula](../LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md) — identifies the old Gaussian twist class \(c_1=[s]\) with \(Z=[eq_A]\) up to the 2-adic unit correction.
- [M-95 finite audit](../legacy_gaussian_twist_atom_crosswalk_audit.py) — 1,702 exact primitive-triangle-pair checks of the two parity orientations; not a cuboid search.
- [Legacy twist model](../cuboid/model.py) and [historical support note](../docs/20_status.md) — original \(Q(i)\) parameter and support-only statement sharpened by M-95.


## Exceptional-prime cross-system localization
- [M-96 shared 3/5 support channel](../LEGACY_TWIST_FIFTH_FACTOR_3_5_SUPPORT_INTERSECTION_2026-12-10.md) — intersection of M-75 unique 5-atom support, M-92 fifth-factor weighted-sum support, and M-95 legacy twist support; only the BC atom \(e\) can be common.


## Full legacy Gaussian twist dictionary
- [M-97 full twist-to-matching theorem](../LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md) — \(c_1,c_2,c_3\) are \(Z,Y,X\) up to the single 2-adic correction in \(c_1\).
- [M-97 symbolic audit](../legacy_gaussian_full_twist_opposite_edge_audit.py) — exact polynomial norm/factor identities modulo the cuboid equation; does not verify the valuation proof.


## Legacy twist / B-star transversal
- [M-98 B-star transversal](../LEGACY_TWIST_BSTAR_OPPOSITE_MATCHING_TRANSVERSAL_2026-12-10.md) — the fifth-factor B-star intersects each legacy twist matching in one atom: \(e,v,q_B\).


## Common K3 matching-character interface
- [M-99 three-way interface](../LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md) — legacy \(Q(i)\) twist coordinates, physical derived-triangle characters, and genus-five fifth-factor characters share the same three-coordinate matching space.


## Quarter-character normal form
- [M-100 legacy twist normal form](../LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md) — the three quarter-character products become fixed pairwise products of the legacy Gaussian twists, with a single middle factor of 2.


## Modular \(X(8)\) parameter bridge
- [M-101 exact legacy/\(X(8)\) parameter identification](../LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md) — the legacy Gaussian parameter equals the modular \(X(8)\) parameter, and their three twist classes are an explicit permutation with a factor of 2.


## Exceptional-prime modular support
- [M-102 modular \(X(8)\) support table](../LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md) — transports the 3/5 weighted-sum support results into modular twist and quarter-character coordinates.


## E1 exceptional-prime signatures
- [M-103 E1 normalization signatures](../LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md) — combines modular twist support and weighted-sum localization with the three E1 gcd normalization valuations.


## Information-content and independence audit
- [M-104 independence audit and next arithmetic target](../INDEPENDENCE_AUDIT_AND_NEXT_ARITHMETIC_TARGET_2026-12-10.md) — separates coordinate redundancies from complementary arithmetic restrictions and identifies the valuation/sign-level bottleneck.


## Exact E1/physical atom identification
- [M-105 E1 cross-gcds equal physical K4 atoms](../E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md) — proves exact integer equality of the three E1 cross-gcds and body-diagonal K4 atoms.


- GLOBAL_E1_PRIME_ALLOCATION_CONSTRAINT_2026-12-10.md — M-106 global E1 prime allocation: common-content primes, signed q_A channel, and remaining residual-exponent obstruction.



## Global six-leg product valuation constraint
- [M-112 cubic divisibility theorem](../CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md) — proves \(N_1^3N_2^5\mid\mathcal P\), strengthening M-107's parity-only product condition.
- [M-112 bounded audit](../cubic_six_leg_divisibility_audit.py) — checks all admissible local support valuation patterns through endpoint valuation 12; not a cuboid search.


## Four-star product valuation decoder (M-114)
- [FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md](../FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md) — exact four-coordinate aggregate valuation profile; recovers prime support, leader, and endpoint valuations.
- [four_star_product_valuation_audit.py](../four_star_product_valuation_audit.py) — bounded regression of the M-114 decoder (800 admissible local states through endpoint valuation 16).


## Five-prime common-core constraint (M-115)
- [FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md](../FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md) — conditional synthesis of M-110 and M-114: at least five odd primes divide all four vertex-star products simultaneously.

## Global-constraint literature audit
- `GLOBAL_CONSTRAINTS_LITERATURE_AUDIT_2026-12-10.md` — primary-source comparison of M-75, M-80, M-83, and M-106–M-115; separates established prior art, derived corollaries, conditional compositions, and candidate cross-coordinate contributions.

## Broad research-tool literature atlas
- `RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md` — repository-wide prior-art map for the developed method families: master tuples/gcd atoms, Gaussian triple groups and six-triangle gluing, F2 incidence decoders, Kummer/torsion, genus-three/genus-five/K3/X(8), polynomial factorization, product-only parametrizations, fixed-fiber arithmetic geometry, computational search and Lean formalization. Distinguishes known tools from candidate cuboid-specific coordinate crosswalks.

## Research-tool literature sweep supplement
- `RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md` — implementation-level comparison of repository tools with Gaussian-triple group theory, Pythagorean n-tuple parametrization, two-cover genus-five descent, Mordell–Weil sieve algorithms, geometric quadratic Chabauty coefficient bounds, and certificate-oriented Lean formalization.

## Sweeping research-tool literature crosswalk
- `RESEARCH_TOOL_LITERATURE_REUSE_CROSSWALK_2026-12-10.md` — repository-wide tool-family map covering Gaussian triple groups and common-hypotenuse searches, master tuples/E1, F2 atom decoders, Kummer/two-cover descent, Mordell–Weil sieves, Chabauty/p-adic heights, cuboid surface geometry, polynomial factorization, bounded search and Lean certificates; includes reuse priorities and source-status cautions.


## Second-pass tool literature update
- `RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md` — extended with X(4), class-group/PARI certification, and Picard ball-quotient prior-art findings.
- `RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md` — Section 5 records the second-pass literature comparisons for the X(4) mod-3 tool, biquadratic class groups, Gaussian Picard modular uniformization and low-genus curves, genus-two/rank-three tools, and source-reading depth.
- `RESEARCH_TOOL_LITERATURE_REUSE_CROSSWALK_2026-12-10.md` — extended with direct tool-to-source rows and reuse boundaries for the second-pass families.


## Consolidated-main research-tool literature inventory

- `RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md`, Section 6 — reconciles all 154 executable/formalization source files on consolidated `main` with the 148-source bibliography; maps legacy and current tools to published prior art, reuse actions, and proof-scope boundaries.
- `RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md`, Section 8 — summary of the post-consolidation inventory and candidate project-specific coordinate maps.


## New global E1 cross-content constraint

- `E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md` — hand proof that (gcd(sqrt{f_1},abmn)=q_Bq_C) for every hypothetical perfect cuboid in master coordinates; exact prime-power allocation between E1 root and Euclid parameter product.
- `e1_parameter_product_gcd_audit.py` — bounded exact regression audit for the complementary-difference identity and conditional gcd law.

- `THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md` — M-116: exact pairwise factorization of the three primitive matching-derived hypotenuses through three atom-normalized face diagonals; their product is an explicit integer square. Candidate novelty relative to the inspected literature corpus; no nonexistence conclusion.


## Six-triangle prime-incidence synthesis
- [M-119 diagonal-prime isolation theorem](../SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md) — every body-diagonal prime is absent from the matching-hypotenuse block and occupies exactly two or three body hypotenuses; triple occupancy is precisely the residual content \(T\).


## E1/body residual exponent interface
- [M-120 residual body-overlap exponent gap](../E1_RESIDUAL_BODY_OVERLAP_EXPONENT_GAP_THEOREM_2026-12-11.md) — on diagonal-atom primes in \(T\), E1 gcd channels recover the absorbed endpoint exponent, while the residual exponent is the difference \(v_p(D)-v_p(X)\).


## Nine-triangle 36-pair gcd energy (M-125)
- [NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md](../NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md) — exact product of all 36 pairwise gcds among the nine primitive face/body/matching hypotenuses; normalized factorization \(R^4\gcd(Q,T)\) and primewise form.


## Nine-triangle cross-network gcd determinants (M-126)
- [NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md](../NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md) — exact determinant factorizations for face/body and matching/face cross-gcd matrices through the common nonnegative cubic \(\Phi(r,s,t)=1-rs-rt-st+2rst\), including singularity criteria and the sharper zero/8/140 determinant gap.


- `PAIRWISE_FACE_DIAGONAL_OVERLAP_PRIMES_MOD_8_THEOREM_2026-12-11.md` — M-133: every prime shared by two normalized face diagonals is 1 mod 8; unit epsilon coordinates force the associated normalized face-diagonal quotient to be 1 mod 8. Relevant to the unresolved M-132 singular cross-core case.

## Quarter-character / matching-leg / nine-hypotenuse squareclass bridge (M-162)
- QUARTER_CHARACTER_MATCHING_LEG_NINE_HYPOTENUSE_N_SQUARECLASS_BRIDGE_2026-12-11.md — exact squareclass identity eliminating the six-atom class between M-160 and M-161; the quotient recovers sf(ABCD/2).


## Two-adic quarter-character / eighteen-network crosswalk (M-174)
- `TWO_ADIC_QUARTER_CHARACTER_EIGHTEEN_NETWORK_CROSSWALK_2026-12-11.md` — exact 2-adic completion of M-173: the eighteen-network quotient records the larger even-edge valuation parity, while M-100's individual quarter-character records the smaller-edge parity after the ordering correction. The fixed total quarter-character product alone is a false positive.


## Nine-area content / balanced cross-gcd coprimality audit
- [Cross-era audit](../NINE_AREA_CONTENT_BALANCED_CROSS_GCD_COPRIMALITY_2026-12-11.md) — proves the M-142 nine-area common content Γ is coprime to the M-171 balanced-overlap correction B. The disjointness is exactly the unequal-endpoint versus equal-endpoint split; no new M-number or cuboid obstruction.


## Nine-area common content / hypotenuse-blindness crosswalk
- [Exact cross-network separation](../NINE_AREA_COMMON_CONTENT_HYPOTENUSE_BLINDNESS_CROSSWALK_2026-12-11.md) — proves \(\gcd(\Gamma,\prod\mathcal H_9)=\gcd(\Gamma,DZ)=\gcd(\Gamma,\mathcal B)=1\). The common area content comes from unequal ordinary-atom endpoint valuations; M-171 balanced overlaps come from equal endpoint valuations, so the two supports are disjoint. No new M-number or obstruction.


## M-92 / M-111 exceptional fifth-half prime-channel crosswalk
- [Cross-era scan result](../M92_M111_EXCEPTIONAL_FIFTH_HALF_PRIME_CHANNEL_CROSSWALK_2026-12-11.md) — combines M-92's support alternative for the exceptional weighted pair (VE\pm UG) with M-111's orientation-sensitive (7\bmod8) valuation parity. Primes (3,5\bmod8) are forced onto (B) (and 5 into one B-star atom); (1\bmod8) primes are Gaussian-split with parity unresolved; the (7\bmod8) inert-Gaussian contribution has parity (1_{C>A}). Real local crosswalk, no new M-number or global obstruction.

## Five-fold hypotenuse gcd energy modulo 8
- [Crosswalk](../FIVE_FOLD_HYPOTENUSE_GCD_ENERGY_MOD8_CROSSWALK_2026-12-11.md) — composes M-133's prime congruence on the pairwise normalized-face overlap factors with M-140's higher gcd-energy spectrum. The five-fold energy is \(1\bmod8\); the four-fold and normalized pairwise energies are both \(\Delta\bmod8\).

## Eighteen-triangle aggregate / physical atom squareclass redundancy
- [Cross-era squareclass audit](../EIGHTEEN_TRIANGLE_PHYSICAL_ATOM_SQUARECLASS_REDUNDANCY_CROSSWALK_2026-12-11.md) — M-172 and M-159 both encode \([2P]\); their ratio is exactly \((DZ/(R^4\Delta))^2\) by M-139/M-140. The eighteen-object aggregate is therefore not an independent atom-parity observation. Crosslinks M-77/M-100/M-159/M-160/M-165/M-172; no new M-claim or obstruction.


## M-85 / M-111 inert-prime versus Euclid-factor audit
- [Cross-era false-positive audit](../M85_M111_INERT_EUCLID_FACTOR_FALSE_POSITIVE_AUDIT_2026-12-11.md) — compares M-85's square product of the three matching-triangle Euclid factors with M-111's orientation-sensitive (7\bmod8) valuation of the fifth-half weighted pair. They cannot have the same squareclass when (C>A); the (7\bmod8) inert component is not a (q_A) split-Gaussian orientation bit. No new M-number or cuboid obstruction.

## Six-leg / area / hypotenuse quotient dependency audit

- [Cross-era dependency and endpoint-parity decoder](../SIX_LEG_AREA_HYPOTENUSE_QUOTIENT_DEPENDENCY_AUDIT_2026-12-11.md) — M-173 and M-139 force M-175's global squareclass; on diagonal atoms the leader-parity and D-content bits recover both labelled endpoint valuation parities. The apparent independent quotient is a false positive; the decoder is a real cross-theorem interpretation. No new M-number or obstruction.


## Six-leg / 81-entry cross-gcd energy squareclass crosswalk
- [Cross-era squareclass identity](../SIX_LEG_81_CROSS_GCD_ENERGY_SQUARECLASS_CROSSWALK_2026-12-11.md) — compares M-107/M-175's six normalized matching-leg product with M-171's corrected 81-entry area–hypotenuse gcd energy. The quotient class is \([2ND\Omega Z\mathcal B]\); at a balanced prime its parity is \(\alpha+\min(2c,\alpha)\), vanishing for \(\alpha\le2c\) and retaining \(\alpha\) above the threshold. Exact dependent crosswalk, not a new M-number or obstruction; targeted literature search found no equivalent formulation.


## Fifth-half inert channel / face-overlap separation
- [Inert exceptional support misses pairwise face-overlap core](../FIFTH_HALF_INERT_CHANNEL_FACE_OVERLAP_SEPARATION_2026-12-11.md) — M-111's orientation-forced 7 mod 8 squareclass in V^2-U^2 is coprime to M-124's pairwise face-overlap product R=r_EF*r_EG*r_FG, because M-133 forces all prime divisors of R to be 1 mod 8. The inert component is nontrivial iff C>A; split 1 mod 8 overlap remains unresolved. Cross-theorem corollary; no new M-number or obstruction.


## Balanced-overlap three-network valuation fingerprint
- [Three-network threshold character at balanced ordinary-edge primes](../BALANCED_OVERLAP_THREE_NETWORK_VALUATION_FINGERPRINT_2026-12-11.md) — M-172's eighteen-object product sees (c\bmod2), M-175's six-leg/area quotient sees (c+\alpha\bmod2), while M-171's balanced correction sees \(\min(2c,\alpha)\bmod2\). The third bit is not determined by the two endpoint parities; it detects odd \(\alpha\le2c\). Exact local synthesis, not a global obstruction.

## S4 physical K4 / genus-five character module
- [Physical K4 / genus-five character S4 module crosswalk](../S4_PHYSICAL_K4_GENUS_FIVE_CHARACTER_MODULE_CROSSWALK_2026-12-11.md) — M-84/M-89/M-93/M-168: the six physical atom edges and six genus-five characters are isomorphic as abstract S4 permutation sets; the omitted triple character is fixed by the S4 stabilizer. The full S4 does not preserve the genus-five cover's three weight-one branch-inertia labels, so this is not a full S4 lift to the fixed curve. Exact representation result and geometric false-positive boundary; no arithmetic obstruction.

## S4-induced four-star genus-five family
- [S4-induced four-star genus-five family](../S4_EQUIVARIANT_FOUR_STAR_GENUS_FIVE_FAMILY_2026-12-11.md) — the B-star curve is realized as a relative genus-five family over the cuboid surface; its full stabilizer preimage preserves it, including the i-twisted generator. Inducing across four vertices gives a rank-40 H¹ local system whose four summand labels carry the S4 permutation action. The total fiber action retains the Stoll–Testa sign-kernel extension; no standalone S4 splitting, Picard–Jacobian correspondence, or new arithmetic obstruction is claimed.

## M-177 balanced-prime / eighteen-triangle visibility crosswalk
- [M-177 and its secondary-Euclid refinement](../BALANCED_PRIME_EIGHTEEN_TRIANGLE_VISIBILITY_CROSSWALK_2026-12-11.md) — a balanced prime is invisible to the six-leg product and E1 roots but visible in the eighteen-object squareclass iff c is odd; M-171/M-172 additionally force v_p(W)=3c, matching the parity of the sign-selected secondary Euclid factor of valuation c. The 81-entry correction instead has parity min(2c,alpha). Refinement: M-171/M-172 force v_p(W)=3c, three times the selected secondary Euclid factor valuation c. Conditional prime-local crosswalk; no global obstruction.

| `E1_SECONDARY_EUCLID_GLOBAL_PRODUCT_BRIDGE_2026-12-11.md` | M-178 global E1-root / secondary-Euclid product identity, corrected A-incident balanced selectors, and q_A three-network sign map via M-85/M-86/M-87 | M-40, M-41/M-44, M-79, M-85, M-86, M-87, M-117, M-141, M-142, M-148, M-154, M-156, M-164, M-171, M-172, M-177 |

## M-190 — Compatible norm allocation / linked-norm tautology
- [Correction and factor-allocation audit](../M190_COMPATIBLE_NORM_ALLOCATION_TAUTOLOGY_2026-12-12.md) — proves the four rational factors are norms and allocates the first norm compatibly, then shows the apparent second factorization is exactly the original norm identity. Withdraws the false square/twice-square and coordinate-alignment inference; no descent.

## M-189 — Gap-variable linked quadratic norms
- [Corrected exploratory note](../M189_GAP_VARIABLE_LINKED_QUADRATIC_NORMS_2026-12-12.md) — exact gap-variable equations and linked norm identities; corrects the earlier overclaim by retaining only gcd(α,b,c)=1, not pairwise coprimality.

## Literature proof audit — Peschmann Theorem 6.2(a)
- [Exact squareclass counterexample](../PESCHMANN_THEOREM_6_2A_SQUARECLASS_AUDIT_2026-12-12.md) — explicit non-torsion point with δ₃=1 and f(P)=91/289, disproving the paper's intermediate assertion f(P)≡2 mod squares. The stated nonsquare conclusion is not contradicted; its printed proof needs repair.


## M-192 — minus-factor 2-adic Kummer congruence
- [2-adic Kummer congruence](../M-192_MINUS_FACTOR_2ADIC_KUMMER_CONGRUENCE_2026-12-12.md) — every soluble first-isogeny Kummer class has signed representative \(\delta\equiv1\pmod4\), strengthened to modulo eight when one quartic coordinate is even. Combined with the odd-prime local obstruction; necessary condition, not rank determination.


## Dual 2-isogeny local Kummer analysis
- [Odd-prime valuation criterion and dyadic parity split](../PESCHMANN_DUAL_ISOGENY_LOCAL_KUMMER_ANALYSIS_2026-12-12.md) — at \(p\mid a\), \(p
mid b\), \(p\mid\delta\), local solubility is equivalent to \(V\) a unit and \(v_p(U)<2v_p(a)\); dyadic parity conditions distinguish even and odd \(\delta\). No global rank or Kummer-image conclusion.
## Fixed ratio 11/61 exceptional case
- [Exact Diophantine reduction and local support condition](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md) — reversible reduction to a primitive Pythagorean triple with two weighted square norms; proves \(399\mid ab\). The fixed-ratio nonexistence problem remains open after audit.

## Fixed ratio 11/61 exceptional case
- [Exact Diophantine reduction and local support condition](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md) — reversible reduction to a primitive Pythagorean triple with two weighted square norms; proves \(399\mid ab\). The fixed-ratio nonexistence problem remains open after audit.



- [Extended \(E_H\) finite descent audit](scripts/11_61_eh_extended_search.cpp) — exact primitive projective \(p^2\) checks through a configurable prime bound and bounded exact searches of the three remaining coset-representative covering quartics; no global Selmer or non-solubility claim.


- [Higher-precision \(E_H\) local tests](scripts/11_61_eh_local_precision.cpp) — exact primitive projective solubility tests for the three remaining descent representatives modulo the specified prime powers; finite necessary conditions only.


- [Exact local (E_H) isogeny Selmer certificate](scripts/11_61_eh_exact_selmer_local.py) — exhausts all 128 first-isogeny squareclasses at the seven bad primes, proves the 32 survivors locally soluble everywhere, and certifies the dual Selmer group is trivial; not an exact Mordell–Weil rank computation.


- [Higher 2-power (E_H) descent driver](scripts/11_61_eh_higher_2power_magma.m) — prepared Magma script applying the documented six-step higher 2-power descent to each of the three rational 2-torsion kernels; API-audited to keep rank-bound and 4-covering modes separate; not yet executed, so it contains no computed rank result.


## Fixed ratio 11/61 — audited reduction (nonexistence open)
- [Exact Diophantine reduction and local support condition](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md) — exact reversible reduction and the necessary condition (399\mid ab). The former §22 parity exclusion was withdrawn after finding the false factorization (3721=121\cdot31).
- [Session journal, Entry 20](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md) — records the proof audits of (3/5), (4/5), and (11/61), plus the universal simultaneous-Pythagorean reduction (Entries 20–21).


## Fixed ratio 3/5 — complete exclusion proof

- [FIXED_RATIO_3_5_IMPOSSIBILITY.md](../FIXED_RATIO_3_5_IMPOSSIBILITY.md) — exact simultaneous-square reduction; factorization forcing \(5\mid b\); reduction to \(Y^2=X(X+9)(X+25)\); hand-checked 2-isogeny descent proving rank zero and a torsion-point classification. No Magma or computer algebra.
- [Research journal Entry 22](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md) — records the derivation, proof audit, and next task.


## Fixed ratio 5/13 — literature-guided genus-five fiber-product route
- [Fiber-product and literature route](../FIXED_RATIO_5_13_GENUS5_COVERING_LITERATURE_ROUTE.md) — exact birational model as a fiber product of two coprime quartics, quadratic factorizations over Q(i), exact binary-quartic Jacobian invariants, and an adapted covering-collection / elliptic-Chabauty plan. No rank or nonexistence claim.
- [Exact standard-library audit](scripts/5_13_genus5_fiber_product_audit.py) — verifies both quartic factorizations and all four binary-quartic invariant calculations over Gaussian rationals.


- [All nine exact root pairings](scripts/5_13_genus5_all_root_pairings.py) — exact Gaussian-rational enumeration of the three pairings for each monic quartic; records the eight Q(i) combinations and identifies the four combinations whose auxiliary Jacobians all descend to Q. No rank calculation.


- [Congruent-number rank audit for the (C,B) sign quotient](scripts/5_13_congruent_671_monsky_audit.py) — exact Monsky local-kernel enumeration, 2-Selmer rank bound, explicit area-671 triangle, reduction-based torsion bound, and rank-two conclusion over Q(i).


- [Ten diagonal presentations and 90 field choices](scripts/5_13_ten_diagonal_models.py) — exact row reduction for all ten choices of free squared coordinates; computes all alpha squareclasses and verifies the field-degree distribution 37 over Q, 27 over Q(sqrt(3842)), 17 over Q(i), and 9 over Q(sqrt(-3842)). Does not yet construct quartics or Selmer sets.


- [Explicit (H,a) model over Q(sqrt(3842))](scripts/5_13_Ha_model_quartic_audit.py) — exact conic parametrization, monic quartic factorization, four binary-quartic invariant pairs, and two Q-defined auxiliary Jacobians. No rank claim.


- [Stoll quotient elliptic curves](scripts/5_13_stoll_quotient_curves.py) — exact five quotient models (three Q-isomorphism classes), discriminants, j-invariants, full rational 2-torsion, and all ten nonzero 3x3 pivot minors for the Stoll Prym-covering route.


- [Stoll Prym class enumeration](scripts/5_13_stoll_prym_class_enumeration.py) — exact F2 quotient of the ten D_ij classes; verifies 30 represented nonzero classes, 15 in each Prym case, representation multiplicities 1 and 2, the omitted K4 class, and the 60+30=90 genus-one model count.


- [Stoll 90-model field screen](scripts/5_13_stoll_field_screen.py) — exact conic-radical squareclasses and fundamental discriminants for all 60 Case-1 and 30 Case-2 models; finds 22 over Q, 32 over Q(i), 20 over Q(sqrt(3842)), 8 over Q(sqrt(-3842)), and 8 over Q(i,sqrt(3842)).
- [Rational Stoll genus-one quotients](scripts/5_13_stoll_rational_quotients.py) — exact conic parametrizations, gamma twists, binary quartics, invariants I,J, and 12 distinct Jacobian j-invariants for all 22 rational-field models.


## 5/13 Stoll handoff — 2026-12-17
- [Research journal Entry 48](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md) — authoritative next-run handoff, operating expectations, proof-status boundaries, exact start instructions, and corrected dependency order: quotient maps/Kummer functions and compatible Selmer images before any Prym rank computations.


## Fixed ratio 5/13 — explicit D0 rational point
- [Explicit non-torsion point on the discriminant quartic](5_13_D0_EXPLICIT_NONTORSION_POINT.md) — constructs a rational point on (D_0) from the (d=97) dual-descent covering and certifies non-torsion using good reductions at 41, 43, 47.
- [Exact verification script](scripts/5_13_D0_explicit_nontorsion_point.py) — checks the quartic substitution, dual-isogeny map, reductions, and ([8]P
e O).


## Fixed ratio 5/13 — full genus-nine cover in rho coordinates
- [Simultaneous D,D0 fiber product is X9](5_13_X9_RHO_FIBER_PRODUCT_MODEL.md) — explicit birational maps (X_9leftrightarrow D\times_{\mathbb P^1_\rho}D_0), with the original real branch (0<\rho<32,z>0,z_0<0).
- [Exact map audit](scripts/5_13_X9_rho_fiber_product_map.py) — checks the rational-function identities and inverse maps at exact boundary points.


## Fixed ratio 5/13 — genus-three D Jacobian
- [Exact rank-four proof](5_13_D_GENUS3_JACOBIAN_RANK4.md) — identifies the elliptic quotient \(E_Q:y^2=x(x+84240)(x+510705)\), proves its rank is one by 2-isogeny descent, and combines it with \(\operatorname{rank}J(C_2)=3\) to obtain \(\operatorname{rank}J(D)=4\).
- [Exact descent and point-count script](scripts/5_13_D_genus3_jacobian_descent.py) — checks the quartic-to-Weierstrass map, local covering obstructions, rational Kummer representatives, and non-torsion certificate.


## Fixed ratio 5/13 — final impossibility proof
- [Complete fixed-ratio exclusion](../FIXED_RATIO_5_13_IMPOSSIBILITY.md) — combines the square-coordinate descent, the discriminant quartic, a reciprocal genus-two quotient, and the rank-zero curve \(Y^2=X^3+X\) to rule out the required real interval.
- [Exact verification script](scripts/5_13_G2_rankzero_obstruction.py) — checks the quotient identities, all Weierstrass constants, the elliptic rank/torsion certificate, and the interval-to-positive-x implication.


## Fixed ratio 5/13 — corrected reciprocal elliptic quotient
- [Withdrawal and corrected quotient/rank calculation](../FIXED_RATIO_5_13_IMPOSSIBILITY.md) — documents the false twist identification in the attempted closure and gives the correct rank-two elliptic factor \(E_{130}:Y^2=X^3+130^2X\).
- [Exact rank-two audit](scripts/5_13_G2_elliptic_quotient_rank2.py) — verifies the quotient map, local Kummer obstructions, global representatives, and exact rank formula.
- [Deprecated false rank-zero script](scripts/5_13_G2_rankzero_obstruction.py) — retained as a stub pointing to the corrected audit; it proves no impossibility result.


## Fixed ratio 5/13 — further genus-five quotient decomposition
- [Genus-five quotient rank floor](5_13_GENUS5_QUOTIENT_RANK_FLOOR.md) — splits \(C_{5,\rho}\) into genus-two and genus-three factors, proves \(\operatorname{rank}J(G_2)=3\), and gives a non-torsion elliptic quotient of \(G_3\), raising \(\operatorname{rank}J(X_9)\) to at least 9.
- [G3 elliptic quotient certificate](scripts/5_13_G3_elliptic_quotient.py) — exact reciprocal quotient map, good-reduction point counts, and non-torsion certificate.


## Fixed ratio 5/13 — final impossibility proof
- [Complete proof](../FIXED_RATIO_5_13_IMPOSSIBILITY.md) — reduces a hypothetical solution to \(G_3\), maps to the genus-two curve \(H\), proves \(H(\mathbb Q)\) consists only of four rational Weierstrass points using two elliptic quotients of the rank-zero curve \(E_H\), and excludes the required real interval.
- [Exact verification script](scripts/5_13_H2_rankzero_and_G3_points.py) — checks the 2-isogeny descent for \(E_H\), the torsion enumeration, the two quotient maps, and the interval obstruction.
