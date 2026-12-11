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
