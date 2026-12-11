# Research-tool literature sweep: implementation-level crosswalk

**Date:** 2026-12-10  
**Branch:** `main`  
**Repository snapshot:** 475 files at the start of this pass.  
**Purpose:** identify published antecedents for the reusable mathematical and computational tools implemented in this repository, and record what can be reused without rediscovery.

This supplement extends `RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md`. It is not a claim that every source worldwide has been found. It records direct source checks and separates general method prior art from the repository's exact cuboid-specific compositions.

## 1. New and sharpened literature matches

### 1.1 Gaussian Pythagorean-triple groups and orientation enumeration

Wongpradit and Sangwisut, “The group of primitive Pythagorean triples over Gaussian integers,” *Heliyon* 9(6) (2023), e16747, DOI 10.1016/j.heliyon.2023.e16747, is open access and its primary text was checked. It proves a free-abelian group structure for primitive Gaussian Pythagorean triples under the composition law, and gives fixed-hypotenuse construction/enumeration. Its prime-Gaussian generator structure and independent conjugate choices are prior art for our one-triangle Gaussian generators. The paper's Lemma 10 gives an exclusive conjugate/direct selector modulo the square of an odd Gaussian prime. This is close in shape to our local Gaussian composition selectors, but it does not itself identify our E1 factors or physical (q_B,q_C) atoms.

**Reuse:** use its fixed-hypotenuse group description as the canonical one-triangle factorization layer. The unresolved problem is the simultaneous six-triangle compatibility imposed by shared physical sides and three common body-diagonal hypotenuses. Do not multiply six independent one-triangle counts without enforcing those shared-coordinate equations.

### 1.2 Pythagorean (n)-tuple parametrizations

Frisch and Vaserstein, “Polynomial parametrization of Pythagorean quadruples, quintuples and sextuples,” *Journal of Pure and Applied Algebra* 216(1) (2012), 184–191, DOI 10.1016/j.jpaa.2011.06.002, establish polynomial parametrizations for (n=4,6) and an integer-valued polynomial parametrization for (n=5). This is prior art for general square-sum/Pythagorean-tuple parametrization tools that appear in our product-only and square-sum reductions. It is not a perfect-cuboid obstruction and does not establish the repository's particular product-only converse or its no-bad-prime hypotheses. The repository's source registry already records this paper; this supplement makes its method relevance explicit.

### 1.3 Genus-five curves from two-cover descent

Daniel R. Hast, “Explicit Two-Cover Descent for Genus 2 Curves,” *Research in Number Theory* 8 (2022), no. 67, DOI 10.1007/s40993-022-00375-0, was checked against the primary PDF. For a genus-two curve with a rational Weierstrass point, the paper constructs genus-five quotients of 16-covers inside twisted desingularized Kummer surfaces, gives explicit maps and Jacobian isogeny descriptions, and combines them with elliptic Chabauty. The paper reports success on 1,045 of 7,692 genus-two curves in its dataset and analyzes failure modes.

This is strong prior art for the general tool pattern “two-cover descent → genus-five Kummer quotient → elliptic Chabauty.” It is **not** the same genus-five curve as Cipollini's master-tuple fibre curve, nor Stoll–Testa's modular (X(8)) curve. Genus equality alone gives no identification. No map from Hast's divisor/Kummer coordinates to our six physical gcd atoms is established.

**Reuse:** borrow explicit quotient/descent constructions and the distinction between a covering curve, its Kummer embedding, and the isogeny class of its Jacobian. Compare actual equations and maps before importing any lemma.

### 1.4 Mordell–Weil sieve algorithms

Bruin and Stoll, “The Mordell–Weil sieve: proving non-existence of rational points on curves,” *LMS Journal of Computation and Mathematics* 13 (2010), 272–306, DOI 10.1112/S1461157009000187, primary PDF read. The paper makes clear that the sieve is a general finite-quotient method using the Mordell–Weil group together with local images. It gives an implementation strategy: select primes with useful (often smooth) Jacobian group orders; optimize a modulus (N); build the surviving residue classes incrementally rather than enumerating all of (J(mathbb Q)/NJ(mathbb Q)); and use bad-reduction or deeper local information when good-reduction data are insufficient.

Two implementation details are especially useful:
- A full Mordell–Weil generating set is not always necessary. A finite-index subgroup can suffice when its index is coprime to the relevant modulus factors, with the required index information checked locally.
- The algorithm can be applied to genus-three-or-higher curves if the required Mordell–Weil rank and independent points are known. It is not restricted in principle to genus two, although practical group-generation technology in the paper is genus-two centered.

The paper explicitly distinguishes a correct sieve computation from a guaranteed-terminating algorithm: termination is not automatic. The sieve is an established method, not a new repository algorithm. Our particular restriction-of-scalars maps, paired quotient constraints, cover residue-disc bookkeeping, and exact cuboid fibre input remain implementation-specific compositions.

### 1.5 Geometric quadratic Chabauty and coefficient-valuation bounds

Juanita Duque-Rosero, Sachi Hashimoto, and Pim Spelier, “Geometric quadratic Chabauty and (p)-adic heights,” *Expositiones Mathematicae* 41(3) (2023), 631–674, DOI 10.1016/j.exmath.2023.05.003; arXiv:2207.10389. The abstract and Proposition 5.2 statement were checked. For the height-coordinate power series on a residue disk, Proposition 5.2 gives the coefficient bound
[
v_p([\nu^n]h)\ge n-1-2\lfloor\log_p n\rfloor+v,
]
where (v) is an explicit constant depending on the filtration splitting and local geometric data, and may be negative. The paper notes the coordinate scaling relative to the cited Nekovář-height estimate.

This is directly relevant to our all-order (p)-adic height-tail work. It is a **known analytic coefficient estimate**, not an automatic proof of our target bound. To apply it, one must identify our exact \\(\rho(T)\\) with the relevant height coordinate or a controlled linear combination, track the change of variable (including factors of (p)), and compute the exact constant (v). A worked example with (v=0) is not a universal bound. The primary publisher page was not fully accessible in this pass; the arXiv abstract and Proposition 5.2 text were inspected. This depth is recorded accordingly.

**Actionable consequence:** our next p-adic tail audit should first compare the Cipollini companion's \\(\rho\\) to this Proposition 5.2 framework and compute the relevant (v), rather than re-derive a generic logarithm/sigma expansion before checking whether the published height theorem already applies.

### 1.6 Certified computation and proof-assistant architecture

Chavarri Villarello and Dahmen, “Formally certifying number field invariants,” arXiv:2607.26230 (2026), abstract checked. The paper describes Lean 4 certification of signatures, unit groups modulo powers, discriminants, and class groups using externally computed certificates, reusable ideal-arithmetic representations, and SageMath-generated proof inputs. This is not a cuboid result and does not formalize our scripts, but it is relevant prior art for the general architecture “fast external computation → compact certificate → kernel-checked theorem.”

The repository's exact integer/F2 audits and its independent replay scripts use standard computation and proof-checking ideas. The novelty, if any, is the exact theorem or cuboid-specific certificate and its verified scope—not the use of Python, SageMath, PARI/GP, Magma, SymPy, Arb, or Lean.

## 2. Repository tool inventory and prior-art disposition

| Repository implementation family | Main files / examples | Literature status and correct interpretation |
|---|---|---|
| Gaussian triple arithmetic, split-prime orientations, and six-triangle gluing | `cuboid/gauss.py`, `coupled_six_gaussian_generator_audit.py`, `three_triangle_gaussian_gluing_audit.py`, `scripts/gaussian_box_pairs.py` | One-triangle Gaussian UFD/group/fixed-hypotenuse machinery is known (Wongpradit–Sangwisut; Busenhart et al.; Yekutieli). Six-way shared-side gluing and the physical-atom orientation dictionary are the candidate cuboid-specific layer. |
| Euclid/master tuple, gcd atoms, and E1/Gaussian channels | `cuboid/model.py`, `cuboid/gauss.py`, `full_physical_atom_e1_support_audit.py`, `verify_e1_gcd_factor_split.py`, `support_stratified_e1_common_content_audit.py` | Master tuples, (f_1=RL), canonical gcd extraction, E1 conjectures, and signed Gaussian channels are prior art (Peschmann). The physical atom dictionary and exact crosswalk are candidate refinements; E1 remains conjectural in the external source. |
| Kummer, Selmer, and local square-class machinery | `cuboid/descent.py`, `cuboid/ksel.py`, `local_2selmer_experiment.py`, `scripts/kummer8_symbolic.py`, `scripts/verify/verify_kummer8.py` | 2-descent, Kummer square-class tests, local Selmer images, and two-cover constructions are established. The local 2-Selmer experiment explicitly remains a prototype, not a certificate; the function-field (E[8]) check is symbolic verification of a specific model, not a new general descent theorem. |
| Restriction-of-scalars Chabauty and cover sieves | `scripts/chabauty_budget.py`, `scripts/cover_chabauty.py`, `scripts/cover_sieve.py`, `scripts/mw_sieve.py` | Chabauty, Mordell–Weil sieving, quotient-cover descent, and rank-budget methods are established (Bruin–Stoll; Hast; general Chabauty literature). The cuboid-specific cover maps and paired residue-disc constraints are the implementation's specific content. |
| Rigorous rank-zero (L)-value certification | `certify_lvalues_ball.py` | Rigorous interval/ball arithmetic combined with modularity and an explicit coefficient/tail bound is a standard certification architecture. The script's exact input ledger, normalization, tail estimate, and per-curve certificate are implementation-specific. A nonzero (L(E,1)) certificate alone is not a complete rank-zero/fibre proof unless the analytic-rank, modularity, root-number, and algebraic-rank hypotheses are all supplied. |
| Local polynomial root/factor sieves | `THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py`, `forced_edge_divisors_modular_scan.py`, `verify_finite_prime_root_sieve_limitation.py` | Congruence/local-solubility sieves, Newton polygons, and Hensel lifting are standard and directly used in Asiryan's polynomial papers. A finite set of primes only supplies necessary local conditions; survival is not existence, and rejection at finitely many primes is not a global theorem without a uniform coverage argument. |
| Exact \\(\mathbb F_2\\) incidence and symmetry audits | `minimal_atom_reconstruction_audit.py`, `three_matching_normalizer_matrix_audit.py`, `s4_atom_representation_audit.py`, `s3_equivariant_atom_decoder_audit.py` | Row reduction, information-theoretic lower bounds, and finite-group representations are standard. The exact observation matrix, atom basis, and proved arithmetic interpretation are the cuboid-specific outputs. |
| Finite combinatorial and valuation enumeration | `four_prime_equality_rigidity_audit.py`, `four_star_product_valuation_audit.py`, `weighted_star_euclid_factor_incidence_audit.py`, `cubic_six_leg_divisibility_audit.py` | Exhaustive finite state enumeration is standard. Each output certifies only the enumerated combinatorial state space and must be paired with a hand proof that the mathematical hypotheses reduce to that state space. |
| Picard lattice / orbifold-volume cross-checks | `picard_lattice_volume_crosscheck.py` | Integral basis changes, Hermitian-form transformations, and index-volume consistency checks are standard exact linear algebra. The script explicitly does not prove the external uniformization, subgroup index, or curve classification. |
| Exact replay and adversarial tests | `adversarial_checks_pure.py`, `adversarial_checks_pure.json`, `tests/`, `scripts/verify/` | Independent exact replay and fault testing are good verification practice, not new mathematics. A replay is independent only to the extent that it does not reuse the same unverified inputs, derivation, or implementation assumptions. |
| Formalized theorem imports | `Mathproj.lean`, `Mathproj/Basic.lean`, external yachi Lean source | Lean kernel checking and certificate architectures are established. The yachi project is external and source-inspected, not built locally; do not report its theorem inventory as a local Lean build. |

## 3. Important implementation lessons from the literature

1. **The Mordell–Weil sieve's arithmetic input must be certified at the right modulus.** A subgroup of finite index is enough only after checking the relevant index coprimality/saturation conditions. A numerical rank interval or a list of points does not establish saturation.
2. **A Chabauty rank budget is a theorem hypothesis, not a heuristic score.** Upper bounds from Selmer groups and lower bounds from known points must be compatible and independently verified. A failed budget does not imply a rational point exists.
3. **A genus-five quotient must be specified by its map.** Hast's general two-cover genus-five curves, Cipollini's master-fibre curve, and Stoll–Testa's modular (X(8)) curve are three different objects.
4. **The geometric quadratic Chabauty coefficient constant is part of the theorem.** The (v)-term in Proposition 5.2 must be computed in the exact local model; one cannot quote the (n-1-2\lfloor\log_p n\rfloor) slope while dropping the constant.
5. **Finite prime sieves are one-sided.** They can disprove a candidate when a local obstruction is found. If a candidate survives the tested primes, no global existence or irreducibility conclusion follows.
6. **External formalization and local replay are different evidence classes.** Source inspection, successful build, kernel checking, and independent mathematical reconstruction should be separately logged.

## 4. Search and reading record

This pass re-scanned the full current `main` tree (including the root scripts, `cuboid/`, `scripts/`, `scripts/verify/`, `tests/`, Lean files, and research registries), inspected the existing research-tool atlas and source registry, and targeted the exact method vocabulary in the literature. Primary materials checked in this supplement:
- Wongpradit–Sangwisut (2023): full PMC primary text.
- Hast (2022): primary PDF, including the genus-five Kummer construction and computational scope.
- Bruin–Stoll (2010): primary PDF, including the sieve algorithm and its finite-index subgroup and termination caveats.
- Duque-Rosero–Hashimoto–Spelier (2023): abstract and Proposition 5.2 statement; full primary article not completely retrieved in this pass.
- Chavarri Villarello–Dahmen (2026): arXiv abstract only.

The source registry is authoritative for exact reading depth and future corrections. This is a broad targeted sweep, not an exhaustive MathSciNet/Zentralblatt, dissertation, multilingual, or unpublished-work priority search.


## 5. Second-pass additions: modular curves, class groups, and the cuboid ball quotient

This pass targeted tool families present in the current `main` tree but not sufficiently explicit in the first implementation table: the X(4) parameter in the mod-3 isogeny check, biquadratic class-group calculations, the Legendre/V4 twist and level-8 centralizer scripts, and the rational-curve/Picard-ball-quotient code. The new comparisons below are prior-art crosswalks, not claims that the repository's specific arithmetic consequences are already in the literature.

### 5.1 The X(4) six-cusp parameter in the mod-3 isogeny check

Livné–Yui, *The Modularity of Certain Non-Rigid Calabi–Yau Threefolds*, arXiv:math/0304497v2, explicitly lists \(\Gamma(4)\) as a torsion-free genus-zero congruence subgroup of index 24 with six cusps, all of width 4, and gives a Legendre-family parameter
\[
\lambda=\frac14(\sigma+\sigma^{-1})^2.
\]
With \(\sigma=i s\), this becomes exactly the repository coordinate
\[
\lambda=-\frac{(s^2-1)^2}{4s^2}.
\]
Thus the six cusp locations \(s\in\{0,\infty,1,-1,i,-i\}\), the Legendre \(j(\lambda)\)-map, and the modular interpretation of this coordinate are established X(4)/X(2) theory. They should not be described as a new modular parametrization.

**Repository tool:** `scripts/isogeny_mod3.py`. Its additional contribution is the finite exact residue computation modulo 9 for the primitive box/face-square hypotheses, together with the mod-3 resultant checks showing no cancellation of the relevant numerator at the six cusp factors. This is a local arithmetic implication built on the standard X(4) parameter, not a global isogeny theorem and not a perfect-cuboid nonexistence result. The finite residue scan is exhaustive for its stated modulus and input variables only.

**Reuse:** import the standard X(4) coordinate and cusp divisor data; keep the repository's mod-9 implication as a separate lemma with its own exact residue certificate. A future global argument must explain how the local cusp reduction interacts with the global elliptic family and its integral model.

### 5.2 Biquadratic class groups and Gaussian Pythagorean groups

Zanardo–Zannier (1991), already recorded in the source registry, give the direct structural antecedent for the class-group experiments: primitive Pythagorean triple classes over a number field are identified with the norm-one subgroup of \(K(i)^\times\), and the free part is described using split prime ideals together with a correction from the ideal class group of the integer ring of \(K(i)\). This is exactly the reason class groups of fields \(\mathbb Q(i,\sqrt D)\) enter the near-cuboid and Euler-brick computations. The class-group computations themselves are standard algebraic number theory, not a new triple-group construction.

**Repository tools:** `scripts/experiments/brick_classgroups.py` and `scripts/experiments/nearcuboid_classgroups.py` use PARI/GP to form \(\mathbb Q(i,\sqrt D)\), reduce a defining polynomial, and compute the invariant factors of the class group. Their output is a finite sample of fields, not a theorem for all \(D\).

A crucial software-status detail: PARI/GP's `bnfinit(P,1)` requests the algebraic/compact unit data; the flag does **not** certify the class group unconditionally. The computed class group remains conditional on GRH until `bnfcertify(bnf)` returns 1. The repository's `docs/13_gaussian_cuboids.md` already correctly labels these class-group outputs GRH-conditional, and this warning should remain attached to any table or conclusion imported from those scripts. The 2-rank may separately be forced by genus theory in the cases where its hypotheses are checked; higher 2-primary structure is not thereby certified.

**Reuse:** use PARI's `bnfinit` for discovery, then certify the specific fields needed with `bnfcertify` before using their class-group structure as an unconditional input. Keep genus-theory deductions separate from provisional PARI invariant factors.

### 5.3 Full cuboid surface: Picard modular uniformization and low-genus curves

The direct geometric prior art now has a particularly important new lead: Shuma Sato, *Curves of Genus at Most One on the Perfect Cuboid Surface*, PDF dated December 10, 2026. The PDF claims that the full seven-coordinate cuboid surface has exactly 92 irreducible curves of geometric genus at most one over \(\mathbb C\): the 32 known conics and 60 known genus-one curves (12 in \(b_k=0\), 48 in \(a_j=\pm a_k\) or \(a_j=\pm i c\)). On the minimal resolution, adding the 48 exceptional curves gives the 140-curve set. The claimed proof uses a level-four Gaussian Picard modular ball quotient, an orbifold Gauss–Bonnet inequality excluding rational curves outside the boundary, and a classification of totally geodesic genus-one curves by their plane images. Its Bombieri–Lang corollary is conditional finiteness, not nonexistence.

The manuscript directly reuses and sharpens a chain of established geometry:
- Kobayashi–Nakamura–Sakai (1989): equality in the log Miyaoka–Yau inequality for normal surface pairs with branch loci characterizes finite-volume ball quotients.
- Uludağ (2004): covering towers of ball-quotient orbifolds on \(\mathbb P^2\) and K3 surfaces; the complete-quadrilateral/three-diagonal arrangement is the relevant intermediate orbifold.
- Holzapfel–Petkova (2013): the Gaussian Picard modular congruence tower and the index-24 Uludağ subgroup.
- Stover (2011): orbifold Euler–Poincaré characteristic \(1/32\) for the standard Gaussian Picard modular group.
- Stoll–Testa (2026): the full cuboid surface's Picard group, geometric automorphism group of order 1536, modular/theta interpretation, and all integral curves of degree at most six.
- Freitag–Salvati Manni (2016): theta-function parametrization of the box variety through level-eight modular curves.

**Source caution:** the Sato PDF's hosting metadata explicitly labels it “Primarily AI-generated” and reports no human-understood portions; it is not peer reviewed. The PDF itself is dated December 10, while the hosting metadata reports a December 9 submission. The manuscript's source repository is public at `https://github.com/aomussi/perfect-cuboid-curves/tree/v1.0.0` (tagged commit `7270ef1`). Its README says `run_all.sh` reproduces Appendix A. The core scripts `g4.py`, `geod_fixed.py`, `sweep_fixed.py`, `prop32/checks.py`, `prop32/cusp.py`, `prop32/mirrors.py`, `prop32/detcheck2.py`, and `crossing_test.py` were source-inspected but not executed in this pass. The manuscript itself says its Appendix A.5 sweeps are consistency checks and are not used in the proofs. The bounded sweep uses Gaussian coordinates of size at most 2, norm parameter at most 10, and an index cap of 192; `geod_fixed.py` searches lattice-saturation denominators only through 64 and checks the resulting minors. These are reproducibility/proof-risk details, not a reason to treat the analytic theorem as independently verified.

**Tool reuse and separation:**
- `picard_lattice_volume_crosscheck.py` checks the integral Hermitian-form basis change and the numerical identity \(1536\cdot(1/32)=48\). This is a consistency check conditional on the reported subgroup index and uniformization, not a proof of either.
- `scripts/rational_curves/ffsearch.py`, `degree_one_curves.py`, `mob5.py`, `octahedral_preimages.gp`, and `scripts/relaxed_congruences.py` use standard function-field square classes, branch-divisor parity, Möbius transformations and the octahedral cusp symmetry. If Sato's classification is correct, the search for additional genus-zero/genus-one curves on the **full box surface** is no longer an open classification target. These scripts remain finite/discovery checks, not a substitute for the global proof.
- Do **not** transfer that conclusion to the repository's product-only K3 surface, six-line double covers, master-tuple fibres, or auxiliary genus-five curves. Those are different models until an explicit map and branch-divisor correspondence is proved.
- `scripts/level8_centralizer.py` works on the Galois module \(E[8]\) and centralizers of a matrix image modulo 8. This is conceptually adjacent to the level-structure interpretation of rational box points in Stoll–Testa/Freitag–Salvati Manni, but it is not the same calculation as Sato's unitary group image modulo 4 in \(\mathrm{PU}(2,1;\mathbb Z[i])\). Do not identify their centralizers or group indices without a functorial comparison.
- `scripts/legendre_v4_twist_checks.py` uses good-reduction point orders to rule out torsion for explicit sections of two Legendre twists. The specialization principle is standard; the selected finite-field point-order computations are exact certificates for those displayed sections and primes, not a general rank theorem.

### 5.4 Genus-two quotients and rank-three point searches

`scripts/genus2_layer.py` applies a 2-Selmer computation to an elliptic quotient over \(\mathbb Q(\sqrt2)\) of a genus-two curve. The general ingredients—2-descent, restriction of scalars, elliptic quotients, and Chabauty over number fields—are established. Hast (2022) is a close general two-cover/elliptic-Chabauty antecedent, but its genus-five curves are not thereby identified with this repository's genus-two quotient. The exact curve and quotient map remain the object-specific data.

`scripts/rank3_points.py` searches bounded Gaussian-rational parameters on elliptic quotients of Selmer rank 3 and uses PARI's numerical height matrix to estimate the number of independent points found. The bounded search is exploratory. A floating-point determinant threshold for a height matrix is not by itself a rigorous independence certificate; promote a point to a proved lower-rank bound only after exact point verification and a certified height/regulator or an independent saturation argument. A 2-Selmer rank of 3 is an upper bound, not a proof that the Mordell–Weil rank is 3.

### 5.5 Reading-depth and coverage update

The new primary items checked in this second pass are:
- Livné–Yui, arXiv:math/0304497v2: primary PDF, including the \(\Gamma(4)\)/X(4) cusp and Legendre parameter data.
- PARI/GP current general-number-fields manual: `bnfinit` and `bnfcertify` documentation.
- Sato, *Curves of Genus at Most One on the Perfect Cuboid Surface*: full PDF read and core tagged computation sources inspected, but the theorem remains unverified and the appendix suite was not run.
- Sato's tagged GitHub repository v1.0.0: README and principal group/geodesic/cusp/sweep scripts inspected; no code execution claimed.

This second pass is still not an exhaustive global priority search across every language, dissertation, unpublished note, or private codebase. It does, however, close several concrete tool-literature gaps in the actual `main` inventory and records where known theory ends and the repository-specific finite computation begins.


## 6. Reconciliation against the consolidated `main` source tree

**Inventory snapshot:** canonical `main` at tree `96976635ee274ffc65b2f218eff2f6ca960b8145` (2026-12-10). The tree contains 477 files including `research/repository_index.json` (476 indexed entries); 154 executable/formalization source files (`.py`, `.gp`, `.lean`, `.m`, `.c`, and related source extensions); and 148 bibliographic source records in `research/sources.json`. This reconciles the older 474/475-file counts above, which describe earlier snapshots rather than the consolidated tree. The source inventory includes the imported legacy `cuboid/`, `scripts/`, `tests/`, PARI/GP, MATLAB, C and Lean work as well as the newer prime-support and matrix audits.

The previous tool-family table is a method-level crosswalk, not a claim that every source filename was individually named there. The complete code inventory was re-enumerated from the current tree and mapped into these prior-art families:

| Main-branch source family | Implementations covered | Literature to reuse; what is not new |
|---|---|---|
| Core cuboid and Euclid models | `cuboid/model.py`, `cuboid/fermat.py`, `cuboid/ec.py`, `cuboid/gauss.py`, `cuboid/mirror.py`, `cuboid/qsqrt2.py`; root `E_Z94_93*.m`, `replay_input_20260908.m`, `TORSION_T_BRANCH_BUTLER_ELSEHANS_RUN_2026-12-09.m`; `scripts/experiments/*` | Euclid/Saunderson parametrizations, Euler-brick searches, Gaussian norm factorization, and classical congruence/prime-divisor arguments are established. Reuse Korec, Matson, Rathbun, Colman, and the Pythagorean-triple group sources. A program-specific parametrization or finite census is not a new global reduction. |
| Gaussian orientation and triangle gluing | `cuboid/gauss.py`, `scripts/gaussian_box_pairs.py`, `coupled_six_gaussian_generator_audit.py`, `three_triangle_gaussian_gluing_audit.py`, `cross_gcd_trident_census.py`, `gaussian_gcd_signed_channel_audit.py`, `legacy_gaussian_*_audit.py`, `qa_gaussian_common_half_angle_twist_audit.py` | Reuse Kubota/Sexauer/Cross as foundational leads, Somboonkulavudi–Harnchoowong, Zanardo–Zannier, Eckert, Busenhart et al., Wongpradit–Sangwisut, and Yekutieli. Gaussian UFD, norm-one torus, group law, split-prime orientation, and one-hypotenuse enumeration are prior art. The unresolved layer is the simultaneous compatibility equations among six triangles sharing physical sides and body-diagonal hypotenuses, with a proved map to physical atoms/E1/Kummer characters. |
| Master tuple, E1 and exact gcd support | `cuboid/model.py`, `verify_e1_gcd_factor_split.py`, `brahmagupta_e1_gcd_square_split_audit.py`, `support_stratified_e1_common_content_audit.py`, `full_physical_atom_e1_support_audit.py`, `master_e1_nested_gaussian_square_audit.py`, `cross_triangle_euclid_factor_compensation_audit.py`, `qb_qc_residual_parity_audit.py`, `plick_mod125_residue_crosswalk.py` | Reuse Peschmann's complete master-tuple theorem, (f_1=RL), canonical gcd extraction, signed Gaussian channels and explicit E1 conjecture; reuse Korec and Plick for global diagonal/segment divisibility. The physical (q_A,q_B,q_C) trident, exact (gcd(R,L)=q_Bq_C) identity and physical-atom transport are separate coordinate refinements. E1 and the exponent-one blocker remain conjectural in Peschmann; finite data are not proofs. |
| Kummer, torsion and local arithmetic | `cuboid/descent.py`, `cuboid/ksel.py`, `cuboid/local.py`, `local_2selmer_experiment.py`, `test_local_2selmer_experiment.py`, `all_odd_kummer_O_branch_audit.py`, `five_factor_kummer_glue_audit.py`, `local_kummer_sparse_image_audit.py`, `torsion_sign_residue_character_audit.py`, `torsion_t_branch_*.py`, `qA_*audit.py`, `positive3_rankzero_*.py`, `adjudicate_*.py` | Reuse Peschmann's genus-three/Kummer/torsion character and 2-descent, Cipollini's four-quotient genus-five/Kummer parity and bounded-fiber methods, Ramsden–Sharipov's earlier 2-/3-descent, and standard explicit two-cover descent. Local 2-Selmer images must be certified; the repository's experiment is explicitly a prototype. Distinguish the rank-two generated subgroup from rank-three cases. |
| Genus-five quotient and character matrices | `genus_five_*_audit.py`, `physical_genus_five_opposite_edge_intertwining_audit.py`, `five_factor_kummer_glue_audit.py`, `unified_prime_fingerprint_audit.py` | Reuse Cipollini for the master-fibre genus-five curve and four elliptic quotients; Hast for the general twisted-Kummer/two-cover/genus-five construction; Stoll–Testa for the unrelated modular (X(8)) genus-five curve. The exact curve equations and quotient maps must be compared: equal genus does not identify these objects. Repository character/atom matrices are coordinate-specific refinements, not a new genus-five descent method. |
| Elliptic curves, rank, covers, Chabauty and MW sieves | `cuboid/ec.py`, `cuboid/descent.py`, `scripts/chabauty_budget.py`, `scripts/cover_*.py`, `scripts/mw_*.py`, `scripts/genus2_layer.py`, `scripts/rank3_points.py`, `scripts/case1_twist_rank_checks.py`, `scripts/mirror_points.py`, `scripts/recheck_mirror.py`, `scripts/verify/*` | Reuse Bruin–Stoll's Mordell–Weil sieve algorithm, Hast's explicit two-cover descent, Peschmann/Cipollini's actual cuboid-fiber applications, and Asiryan's fixed-(N) finiteness and rank-at-least-two results. Chabauty/MW sieving is established; the exact curve maps, finite-index subgroup certificates, local images, and completeness proofs are the load-bearing implementation details. A numerical height-matrix determinant or Selmer rank alone is not a rank certificate. |
| Polynomial and local-root reductions | `THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py`, `forced_edge_divisors_modular_scan.py`, `verify_finite_prime_root_sieve_limitation.py`, `verify_p2q_discriminant_obstructions.py`, `scripts/isogenous_case/*.gp`, `scripts/isogeny_mod3.py`, `scripts/quarter_triangle_rank1_search.py` | Reuse Sharipov's polynomial framework and Asiryan's degree-8 rank-zero, degree-10 genus-two Chabauty and degree-12 (\mathbb Q_2(i)) factor-pattern results. Reuse Livné–Yui for the (X(4)) coordinate/cusps. Finite-prime scans, residue filters and the 22 surviving degree-12 factor patterns remain filters, not rational-root or global exclusions. |
| Global surface, Picard, K3 and rational-curve work | `picard_lattice_volume_crosscheck.py`, `scripts/rational_curves/*`, `scripts/degree_one_curves.py`, `scripts/relaxed_congruences.py`, `scripts/level8_centralizer.py`, `verify_vojta_k3_double_cover.py` | Reuse Stoll–Testa, Freitag–Salvati Manni, Beauville, Top–Yui, Bruin–Thomas–Várilly-Alvarado, García-Fritz–Urzúa, Uludağ, Holzapfel–Petkova, Stover and KNS. Keep the full seven-coordinate box surface, semi-perfect variants, product-only K3, master-tuple fibres, and (X(8)) curve distinct. The Sato manuscript remains unverified and must not be used as an established classification theorem. |
| Prime-support, valuation and incidence audits | `minimal_atom_reconstruction_audit.py`, `joint_incidence_opposite_pair_audit.py`, `s3_equivariant_atom_decoder_audit.py`, `s4_atom_representation_audit.py`, `three_matching_normalizer_matrix_audit.py`, `weighted_valuation_star_audit.py`, `weighted_star_euclid_factor_incidence_audit.py`, `three_triangle_torsion_star_audit.py`, `four_star_product_valuation_audit.py`, `odd_six_leg_product_parity_audit.py`, `cubic_six_leg_divisibility_audit.py`, `four_prime_equality_rigidity_audit.py`, `global_star_divisor_audit.py`, `exceptional_weighted_sum_inert_prime_audit.py`, and the other M-claim regression scripts | Reuse standard (\mathbb F_2) linear algebra, matroid/rank arguments, K4 graph cut/cycle spaces, finite (S_3/S_4) representation theory, and exact valuation methods; Stoll–Testa supplies the geometric (S_4) action, Sharipov/Ramsden the (S_3) coordinate symmetry, and Plick/Korec the relevant classical prime constraints. These scripts audit finite abstract states; the hand proof connecting those states to every hypothetical cuboid is the theorem, not the enumeration. No exact prior formulation of the six-physical-atom decoder or weighted K4 valuation-star reconstruction was located in the reviewed sources; this is a bounded search observation, not a novelty certificate. |
| Search, data, replay, tests and proof-assistant scaffolding | `scripts/experiments/*`, `scripts/run_funnel*.py`, `tests/*`, `adversarial_checks_pure.py`, `audit_m_theorem_consolidation.py`, `Mathproj.lean`, `Mathproj/Basic.lean` | Reuse Matson, Rathbun–Granlund, PARI/GP/Sage/Magma documentation and standard exact-computation practice. Lean kernel checking is standard; the yachi Lean source is external and source-inspected, not a local build. A reproducibility harness, exact-arithmetic audit, or planted-fault test is valuable evidence infrastructure but is not itself a mathematical theorem. |

### 6.1 Newly sharpened external comparisons and reuse priorities

1. **Do not rebuild the one-triangle Gaussian group.** Use the norm-one torus and split-prime orientation descriptions from Zanardo–Zannier and Yekutieli, and the explicit Gaussian composition/local (p^2) selector from Wongpradit–Sangwisut. Work only on the six-way shared-coordinate compatibility and the physical-atom/E1/Kummer pullback.
2. **Do not rediscover the master tuple or E1 normalization.** Peschmann's Theorem 2.4 and (f_1=RL) / signed gcd split are prior art; Cipollini completes the finite (max(m,n)\le100) fiber range. The all-order p-adic height-tail proof in Cipollini's companion package remains a specific independent audit target, not something to assume from a literature citation.
3. **Use existing descent/sieve algorithms rather than reimplementing their theory.** Bruin–Stoll and Hast are the general method references; Peschmann/Cipollini/Asiryan are the closest cuboid applications. Spend effort on exact input maps, rank certificates, local images and completeness.
4. **Treat the p-adic height coefficient estimate as conditional on a normalization check.** Duque-Rosero–Hashimoto–Spelier's geometric quadratic Chabauty estimate has a coordinate/filtration-dependent constant. It cannot be imported into the repository's (\rho)-series until the exact height normalization, local parameter and constant are matched.
5. **Use the published surface geometry, but do not merge unlike models.** Stoll–Testa's (X(8))/Picard/(S_4) geometry is the full cuboid surface; it does not identify Cipollini's genus-five fibre or the repository's product-only K3. Top–Yui's semi-perfect surfaces relax a coordinate and are not the full seven-distance problem.
6. **Use Asiryan's polynomial results as finished inputs within their exact domains.** The degree-8 and degree-10 irreducibility theorems and degree-12 54/76 factor-pattern theorem do not prove the remaining rational-root/third-polynomial problem.
7. **Treat AMRAL as close grey-literature overlap, not peer-reviewed priority or proof.** Its Gaussian common-hypotenuse search, (p^2q) conjugation orbits, 2-adic orbit gate and (448:1073) genus-two/MW-sieve/QC slice overlap directly with repository search tools. Its own sources describe these as bounded or single-slice results, leave 22 (p^2q) orbits open, and identify corrections to an earlier QC series. Retain source-status caveats; do not treat its internal recomputation as external independent verification.
8. **No literature match found is not a novelty result.** The exact six-atom observation matrix, its minimal observation basis, the physical atom-to-signed torsion/Kummer/E1 maps, and the weighted K4 valuation-star decoder remain candidate coordinate-specific contributions. The current search does not establish priority against all languages, theses, private code, or unpublished work.

### 6.2 Inventory caveats

- The 154-file count is by source extension, not 154 independent algorithms. Many files are tests, finite audits, data replayers, or variants of the same method.
- Some legacy scripts are exploratory or incomplete; their presence in the inventory does not promote them to verified tools. Consult `research/COMPUTATION_STATUS.md` and the individual file's evidence notes.
- Source registry reading depth is authoritative: primary-text read, partial read, abstract/metadata only, and unreviewed lead must remain distinct.
- This reconciliation maps the entire current code tree by method family; it does not claim that every source file has a unique published counterpart or that the search is exhaustive worldwide.
