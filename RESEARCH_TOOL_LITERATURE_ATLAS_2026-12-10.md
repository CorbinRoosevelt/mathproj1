# Research-tool literature atlas: methods, software, and mathematical interfaces

**Audit date:** 2026-12-10  
**Repository snapshot audited:** `main`, 474 tracked files before this addition  
**Scope:** research methods, reusable mathematical constructions, symbolic/computational tools, formalization interfaces, and their closest prior art. This atlas complements (does not replace) the claim-by-claim constraint audit and the existing focused literature crosswalks.

## 1. Executive result

The repository's *method families* are mostly established mathematics. The potentially distinctive work is in the exact cuboid-specific coordinate dictionaries and the way several established structures are coupled.

The strongest prior-art conclusions are:

1. **Master tuples and the residual E1 problem are already explicit in Peschmann.** The complete primitive Euler-brick parametrization, the master norm (f_1), its (RL) split, canonical gcd extraction, signed Gaussian gcd channels, the p-adic equal-valuation/cancellation condition, and E1 as a universal nonsquare conjecture all predate the repository's refinements. The 1,072 and 968 fiber exclusions are published preprint claims with bounded (max(m,n)le100) scope.
2. **The individual-triangle Gaussian orientation machinery is known.** Euclid parametrization, Gaussian UFD factorization, primitive-triple group laws, split-prime orientation choices, and fixed-hypotenuse enumeration are classical or published. Wongpradit–Sangwisut (2023), Busenhart et al. (2021), and Yekutieli (2023) are particularly close. The six-triangle shared-side compatibility problem is not solved by these one-triangle results.
3. **The elliptic/Kummer/descent toolkit is established.** Congruent-number curves, 2-descent, Kummer surfaces, genus-three and genus-five covers, torsion intersections, Mordell–Weil sieves, Chabauty and quadratic Chabauty are prior methods. Peschmann, Cipollini, Asiryan, Ramsden–Sharipov, Top–Yui, and the general two-cover literature are direct references. Our exact physical-atom-to-torsion/Kummer maps remain a separate question and must not be inferred from similar curve genera.
4. **The global cuboid surface and its modular/K3 geometry are prior art.** Stoll–Testa's cuboid surface, the (X(8)) modular-curve model, Freitag–Salvati Manni's theta parametrization, Beauville's product/quotient surfaces, and Top–Yui's Kummer treatments establish the geometric environment. The (X(8)) curve, Peschmann's genus-three master curve, and Cipollini's genus-five master-fibre curve are different objects.
5. **The F2 matrices, atom decoder, and K4 incidence vocabulary use standard linear algebra and symmetry methods.** Sharipov/Ramsden establish the cuboid's (S_3) symmetry; Stoll–Testa give the geometric (S_4) action on square-coordinate labels; ordinary row reduction and finite representation theory are standard. The exact six-physical-atom observation matrices and their specific E1/Kummer/torsion crosswalks were not located in the sources reviewed.
6. **Polynomial and local methods have substantial prior art.** Sharipov's degree-8/10/12 polynomials and (S_3)-invariant factor equations are established; Asiryan's rank-zero elliptic and rank-one genus-two Chabauty arguments and the 54/76 (2)-adic factor-degree classification are direct prior art. A finite root sieve or residue scan is only a local/finite filter unless accompanied by a uniform proof.
7. **Search, finite enumeration, and proof-assistant infrastructure are established techniques.** Rathbun/Granlund, Matson, de Grey–Gibbs–Helm, and the yachi Lean library are relevant prior implementations. Our exact scripts remain evidence for the exact claims they test, not separate mathematical theorems.

The candidate repository-specific work is therefore best described as **coordinate refinements, incidence/valuation decoders, and cross-model compatibility maps**—not invention of Gaussian factorization, Kummer descent, elliptic sieves, or cuboid symmetry.

## 2. Tool-by-tool prior-art map

### A. Euclid parameters, master tuples, and gcd atom decomposition

**Repository tools:** primitive Euler-brick/master-tuple conversion; ((U_i,V_i,W_i)) Euclid triples; six physical gcd atoms ((u,v,e,q_A,q_B,q_C)); cross-gcd trident; one-partial-coordinate principle; master E1 gcd split; (g_0=delta c); (q_A,q_B,q_C) normalization; 5-adic E1 signatures; support-stratified prime allocation.

**Known antecedents:**
- Saunderson (1740) and later classical Euler-brick parametrizations.
- Peschmann, arXiv:2604.28072, Theorem 2.4: complete master-tuple parametrization of primitive Euler bricks (with its stated labeling convention).
- Peschmann, arXiv:2605.00573: (f_1) master norm, canonical gcd extraction, signed Gaussian gcd channels, E1 conjecture, and the local valuation asymmetry/cancellation criterion.
- Peschmann's (f_1=RL) factorization and (g_+g_-=g) gcd decomposition are direct antecedents for the repository's E1 algebra.
- Korec and Plick provide independent classical segment-divisibility restrictions; they are not the same as the six-atom coordinate split.

**Assessment:** the parameterization and the basic gcd/Gaussian factor architecture are known. The exact physical atom dictionary, the three-orientation (q_A/q_B/q_C) trident, the physical common-content identity (gcd(R,L)=q_Bq_C), and the (q_B/q_C) residual orientation translation are candidate refinements. Do not claim the complete master tuple, (f_1=RL), or E1 itself as repository inventions.

**Repository references:** `SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md`, `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md`, `CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md`, `SUPPORT_STRATIFIED_E1_COMMON_CONTENT_AND_SIGNED_CHANNELS_2026-12-10.md`.

### B. Gaussian integers, Pythagorean-triple groups, and prime orientations

**Repository tools:** Gaussian-square normalization of all six face/body triangles; split-prime exponent generators; conjugate-prime orientation bits; Gaussian gcd sign channels; Brahmagupta composition; shared-side gluing matrix; coupled six-triangle generator matrix; common-hypotenuse compatibility.

**Known antecedents:**
- Kubota (1972), Cross (1986), and Sexauer (1966): Gaussian/UFD parameterization of Pythagorean triples (primary texts not all retrieved in this audit).
- Zanardo–Zannier (1991): primitive Pythagorean triple classes over number fields identified with a norm-one subgroup of (K(i)^	imes), with free part described using split prime ideals and class-group corrections.
- Somboonkulavudi–Harnchoowong (2012): Gaussian-integer primitive triple factorization and group identification.
- Busenhart–Halbeisen–Hungerbühler–Riesen (2021), Theorem 4/Proposition 5: primitive representations of (M) as two squares obtained by independent conjugate choices at split primes; exact (2^{k-1}) count for unordered positive representations in the stated setting.
- Wongpradit–Sangwisut (2023), Theorems 9–12: group of primitive Gaussian Pythagorean triples, free abelian prime-generator structure, and fixed Gaussian-hypotenuse enumeration. Their Lemma 10 gives a local (p^2) conjugate/direct composition selector.
- Yekutieli (2023), Theorem 19/Corollary 20: fixed integer hypotenuse parametrization by split-prime orientation signs, with the complementary sign vector accounting for unordered legs.
- Eckert (1984) and later work: group law on primitive integer Pythagorean triples under complex multiplication.

**Assessment:** prime-by-prime orientation choices and the group structure for a *single* triangle are known. The repository's six triangles are not independent: they share physical sides and three body-diagonal hypotenuses. The exact six-triangle exponent generator, shared-side linear constraints, and map from physical atom/torsion characters to the one-triangle orientation signs are not supplied by the cited one-triangle papers. This coupling is the candidate contribution, but priority is not established.

**Critical warning:** a theorem about all primitive triples with a fixed hypotenuse is not a theorem about six triples with shared legs. Do not multiply six independent counts without imposing the shared-coordinate equations.

**Repository references:** `LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md`, `COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md`, `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md`, `GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md`.

### C. F2 incidence, minimal atom reconstruction, and symmetry decoders

**Repository tools:** six-atom incidence matrix; six-observation F2 reconstruction; minimal observation bases; product-only selector; atom visibility matrix; S3 orbit/basis representation; S4 atom representation; genus-five Kummer incidence matrices; rank/kernel audits; local fingerprint matrices.

**Known antecedents:**
- Linear algebra over (mathbb F_2), binary incidence matrices, matroid/rank methods, and finite group representations are standard tools.
- Sharipov's multisymmetric-polynomial/factor-equation program and Ramsden–Sharipov's inverse/symmetry work establish the natural (S_3) permutation symmetry of edge/face-diagonal coordinate pairs.
- Stoll–Testa determine the automorphism group and geometric (S_4)-action on the four square-coordinate labels of the global cuboid surface.
- Beauville and Freitag–Salvati Manni provide the product/quotient and modular interpretations underlying the global surface's character framework.
- The yachi Lean source formalizes the relevant Beauville/quarter-character square-class results; this is external formalization, not a local Lean theorem in this repository.

**Assessment:** the *method* (F2 row reduction and equivariant representation) is standard, and the ambient cuboid symmetries are known. No exact match was located for the repository's six physical gcd-atom observation matrix, its minimal six-observation basis family, the product-only residual kernel (langle e q_B q_Cangle), or the specific S3/S4 action transported into that atom basis. These are finite exact combinatorial statements; their novelty is in the selected cuboid coordinates and proved arithmetic interpretation, not in row reduction itself.

**Repository references:** `ATOM_VISIBILITY_MATRIX_2026-12-09.md`, `REPOSITORY_CONNECTION_ATLAS_2026-12-09.md`, `LITERATURE_CROSSLINK_ATOM_GAUSSIAN_RAY_KUMMER_2026-12-10.md`, `LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md`.

### D. Congruent-number curves, half-angle points, torsion, and Kummer classes

**Repository tools:** common-area derived triangles; half-angle parameters (t_i); square-class identity ([t_1t_2t_3]=[N]); rank-two Kummer relation tables; O/T torsion targets; sum/difference valuations; torsion index and magnitude; signed residue characters; local denominator allocation; all-odd/two-odd parity branches; genus-five half-Kummer matrices.

**Known antecedents:**
- Top–Yui (2008), §§6–8: full rational cuboid surface and distinct semi-perfect variants; congruent-number curves, Kummer surfaces of products of elliptic curves, elliptic fibrations, and modular forms. Their surface models must be kept separate by which coordinate is relaxed.
- Paulsen–West (2022): congruent-number elliptic curve configuration for a hypothetical cuboid and a rank-one obstruction (later proof issue addressed by Asiryan).
- Asiryan (2026), arXiv:2610.10643: the three points of every positive cuboid configuration generate a subgroup of rank at least two; this is a necessary condition, not a rank-two-only global theorem.
- Peschmann (2026): Kummer function, torsion-translation square-class character, genus-three Klein-four elliptic quotients, and 2-descent.
- Cipollini (2026): genus-five master-fibre curve, four elliptic quotients, correlated halves, Kummer parity, rank-zero/torsion/lift-count and p-adic height-sieve methods on bounded fibers.
- Ramsden–Sharipov (2013): earlier 2- and 3-descent for elliptic families associated with cuboids.
- Skorobogatov–Swinnerton-Dyer (2005) and general explicit two-cover descent literature: Kummer surfaces and 2-descent are established general techniques.

**Assessment:** the elliptic/Kummer/torsion toolkit and many cuboid-specific curve models are known. The repository's local atom-to-half-angle index/magnitude/sign maps and its exact physical support fingerprints are refinements, but the curves must be identified by equations and maps, not by genus. Peschmann's function-field torsion character is not automatically the same as the repository's prime-local signed torsion character. No direct map between them is established merely by both being called a Kummer/torsion character.

**Repository references:** `RANK_TWO_KUMMER_RESEARCH_2026-12-09.md`, `TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md`, `TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md`, `LITERATURE_CROSSLINK_KUMMER_TRANSLATION_AND_LOCAL_FACTORIZATION_2026-12-10.md`, `GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md`.

### E. Genus-three/genus-five curves, K3/Kummer surfaces, modular X(8), and Picard data

**Repository tools:** genus-three hyperelliptic master curve; genus-five fibre and elliptic-half covers; fourth quotient; infinity-divisor characters; Kummer atom crosswalk; X(8) / theta / Beauville character comparisons; Picard/Galois and Vojta-related curve-bound research.

**Known antecedents:**
- Peschmann's (C_A:w^2=lambda^8+Alambda^4+1) genus-three curve and its three Klein-four elliptic quotients.
- Cipollini's genus-five master-tuple fibre curve and four elliptic quotients.
- Stoll–Testa (2026), “Curves on the surface of cuboids”: global cuboid surface, Picard/Galois structure, geometric automorphisms, and a genus-five modular (X(8)) product-quotient model.
- Freitag–Salvati Manni (2016): theta-function parametrization of the box variety via level-eight modular curves.
- Beauville (2013): product/quotient surface construction and related genus-two quotients.
- Top–Yui (2008): Kummer and elliptic K3 descriptions for the *semi-perfect* variants.
- Hast (2022): explicit two-cover descent for genus-two curves using genus-five curves as twisted Kummer constructions; this is general descent machinery, not the same cuboid fibre curve.

**Assessment:** all three broad geometric toolkits—K3/Kummer surfaces, modular curves/theta functions, and Picard/Galois analysis—are established. The exact global surface (X(8)), Peschmann genus-three curve, and Cipollini genus-five fibre curve are distinct. The repository's physical six-atom to divisor/Picard/Kummer coordinate map is still a target, not an established identification. Vojta-style curve bounds are a general method; any application must state the exact surface, divisor, exceptional locus, and height inequality.

### F. Polynomial cuboid equations and local factorization/root tools

**Repository tools:** Sharipov degree-8/10/12 polynomial reductions; polynomial irreducibility and factor-degree analysis; rational-root and fixed-prime sieves; (2)-adic valuation profiles; Newton polygon/Hensel checks; quartic-to-elliptic maps; rational-root exclusions and finite residue enumerations.

**Known antecedents:**
- Sharipov's first, second, and third cuboid polynomials and the associated (S_3)-symmetric factor equations.
- Asiryan arXiv:2510.11768: rank-zero elliptic method for irreducibility of the first degree-8 polynomial in its stated parameter range.
- Asiryan arXiv:2610.25319: fixed genus-two curve and rank-one Chabauty–Coleman proof for the second degree-10 polynomial in its stated coprime parameter domain.
- Asiryan arXiv:2611.10012: uniform (mathbb Q_2) factorization normal form for the third degree-12 polynomial, using Newton polygons, Hensel lifting, and a (mathbb Q_2(i))-norm obstruction; excludes 54 of 76 nontrivial complete factor-degree patterns, leaving 22 necessary patterns.
- Standard local methods: (p)-adic valuations, Newton polygons, Hensel lifting, norm obstructions, and rational-point sieves.

**Assessment:** the polynomial models and Asiryan's exact irreducibility/factor-pattern tools are prior art. A repository sieve on a different specialization or coordinate is not automatically equivalent; compare the polynomial, parameter domain, and exact conclusion. Finite residue scans are filters, not proofs of rational-root absence unless all possible valuations/residue classes are covered by a uniform argument.

### G. Product-only normal forms, square-sum parametrization, and Pythagorean n-tuples

**Repository tools:** product-only three-parameter reduction; (h,r,s,t) normal forms; complementary gcd/support split; quarter-triangle model; squared-edge residue census; product-only/E1 crosswalk.

**Known antecedents:**
- The Pythagorean equation (x_1^2+cdots+x_{n-1}^2=x_n^2) and polynomial parametrizations of Pythagorean quadruples/quintuples/sextuples are classical.
- Frisch–Vaserstein (2012), “Polynomial parametrization of Pythagorean quadruples, quintuples and sextuples,” gives polynomial parametrizations for (n=4,6) and integer-valued parametrization for (n=5).
- Kantharr's external Lean reduction and the product-only converse/no-bad-prime condition are already recorded in the repository; retain all converse hypotheses.
- The product-only model must be distinguished from the full seven-coordinate cuboid surface and from the two semi-perfect six-coordinate surfaces in Top–Yui.

**Assessment:** parametrizing square sums and using Pythagorean n-tuples are known. The exact product-only reduction and its corrected support/valuation crosswalk may be useful cuboid-specific refinements; the no-bad-prime converse condition is essential. No equivalence to the E1 model should be claimed without the explicit rational/integer map.

### H. Fixed-fiber arithmetic geometry and computational certificates

**Repository tools:** rank-zero elliptic certificates; modular-symbol (L(E,1)/Omega_E) evaluations; 2-descent; Mordell–Weil group generation; torsion intersection/lift counts; genus-two Chabauty; quadratic Chabauty; Mordell–Weil sieves; p-adic height tails; exact point/torsion adjudication; fixed-(N) finiteness.

**Known antecedents:**
- Peschmann (2026): PARI/GP `ellrank` 2-descent, Sage modular-symbol (L)-value certificates, modularity/Kolyvagin/Manin-constant inputs, and torsion-intersection fiber exclusions.
- Cipollini (2026): remaining 968 bounded fibers, genus-five quotient geometry, Kummer parity, rank-zero/torsion methods, Chabauty/quadratic Chabauty and p-adic height sieves.
- Asiryan (2026): fixed-squareclass finiteness by quantitative Mordell–Lang; rank-at-least-two theorem.
- General explicit two-cover descent (including Hast) and standard Mordell–Weil sieve/Chabauty literature provide reusable methods beyond cuboids.

**Assessment:** these are established computational arithmetic-geometry techniques and in several cases already applied directly to the cuboid fibers. The repository should reuse verified external certificates rather than rebuild the 2,040 (max(m,n)le100) package absent a specific gap. Any local 2-Selmer prototype remains provisional until local Kummer images are independently certified. A numerical (L)-value alone is not a rank certificate; retain exact interval/modularity hypotheses and the precise theorem used.

### I. Search, enumeration, and formal verification

**Repository tools:** primitive Euler-brick census; cross-gcd trident enumeration; finite prime-support/valuation state audits; exact SymPy factorization and matrix rank; PARI/Sage scripts; Lean starter files; regression tests; certificate metadata and repository index checks.

**Known antecedents:**
- Rathbun–Granlund's Integer Cuboid Table and Rathbun's later catalogue provide extensive Euler-brick databases and Pythagorean-group search.
- Matson (2015) gives published computational lower bounds.
- de Grey–Gibbs–Helm (2024) develop efficient search algorithms and necessary aspect-ratio properties.
- The yachi/lean-playground external library contains extensive Lean 4/Mathlib formalizations: prime support, diagonal restrictions, quarter-triangle Gaussian characters, polynomial-cuboid results, and bounded fiber certificates. The repository has source-inspected this project but has not built/imported its cuboid theorems locally.
- Exact finite enumeration, symbolic algebra, and proof-assistant checking are standard evidence tools; novelty resides in a new theorem/certificate and its verified scope, not in using Python, Sage, PARI, SymPy, or Lean.

**Assessment:** reuse external search databases and formalized lemmas where their licenses, source revisions, and hypotheses permit. Do not claim local formal verification for external Lean files. Preserve independent input/output hashes and fault tests for any computational claim.

## 3. Important non-equivalences that prevent rediscovery errors

1. **Three different genus-five objects:** Stoll–Testa's global modular (X(8)) curve; Cipollini's genus-five master-fibre curve; and the genus-five curves arising in general two-cover descent are not identified by their genus.
2. **Full cuboid vs semi-perfect cuboid:** Top–Yui's two semi-perfect models relax different one-of-seven coordinate conditions. Their Kummer surfaces and elliptic fibrations cannot be imported as if they were the full seven-coordinate problem.
3. **One Gaussian triangle vs six coupled triangles:** prime orientation is known one triangle at a time; shared physical legs/hypotenuses impose extra simultaneous equations.
4. **Peschmann's function-field character vs physical local torsion signs:** both are square-class characters, but no map has been proved between their domains.
5. **S3/S4 symmetry vs atom-basis equivariance:** ambient coordinate symmetry is known; its exact representation on the repository's six atom coordinates is a separate finite calculation.
6. **Finite fiber exclusion vs universal E1:** 2,040 fibers with (max(m,n)le100) do not cover all master tuples.
7. **A finite local sieve vs a global obstruction:** nonempty residue classes or finite-prime avoidance cannot rule out all rational/integer points.

## 4. Highest-value literature to reuse immediately

- Peschmann, arXiv:2604.28072 and 2605.00573 — master tuple, E1, Gaussian gcd channels, rank-zero fiber workflow.
- Cipollini, arXiv:2609.14526 — genus-five quotient/Kummer parity, 968 remaining fibers, p-adic height and Chabauty techniques.
- Wongpradit–Sangwisut (2023), Busenhart et al. (2021), Yekutieli (2023) — individual primitive-triangle prime orientation and fixed-hypotenuse enumeration.
- Stoll–Testa (2026), Freitag–Salvati Manni (2016), Beauville (2013), Top–Yui (2008) — global cuboid surface, (X(8)), theta and Kummer surface geometry.
- Asiryan, arXiv:2510.11768, 2610.25319, 2611.10012 — degree-8/10/12 polynomial methods.
- Asiryan, arXiv:2609.38650 and 2610.10643 — fixed-(N) finiteness and rank-at-least-two configuration theorem.
- yachi/lean-playground — external formalization and theorem inventory, source-inspected only.

## 5. Literature-search protocol and coverage limits

This pass scanned the full `main` file tree, the active claim registry, source registry, computation-status records, and existing literature crosswalks. Web searches used the repository's exact vocabulary and broader variants: Gaussian Pythagorean group, fixed-hypotenuse orientation, norm-one torus, split-prime generators, six-triangle gluing, gcd-atom incidence, F2 observation matrix, Kummer translation character, genus-five two-cover, modular X(8), Sharipov polynomial factorization, Mordell–Weil sieve, Chabauty, and finite-fiber certificates.

Primary-source depth varies:
- Full/section-level reading is recorded in `research/sources.json` for the key Peschmann, Cipollini, Asiryan, Top–Yui, Stoll–Testa, and Gaussian-triple papers.
- Some foundational older sources (Kubota, Cross, Sexauer, Eckert) are known through metadata and citations in later full papers; do not claim their originals were all read.
- The 2025 Tou survey's publisher abstract was reviewed, but the publisher full text was inaccessible in this pass.
- External AMRAL packages are provisional/self-hosted evidence, not peer-reviewed literature; retain their existing source-status cautions.
- Search-engine absence is not a proof of novelty. Exact priority searches across all languages, books, theses, proceedings and unpublished work remain incomplete.

For every tool family, the source registry should be treated as the canonical record of what was read, what was only abstract/metadata inspected, and what was not independently replayed. This atlas is a map to avoid redoing known work, not a novelty certificate.


## 6. Implementation-level literature crosswalk

A detailed tool-by-tool review of the actual Python modules, scripts, exact audits, and Lean files is in [RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md](RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md). The consolidated reuse map and new Gaussian common-hypotenuse comparison are in [RESEARCH_TOOL_LITERATURE_REUSE_CROSSWALK_2026-12-10.md](RESEARCH_TOOL_LITERATURE_REUSE_CROSSWALK_2026-12-10.md). It adds primary-source comparisons for Gaussian Pythagorean groups, two-cover genus-five descent, Mordell–Weil sieve implementation, geometric quadratic Chabauty coefficient bounds, and certificate-oriented Lean formalization. The main conclusions are that the general methods are established; the possible repository-specific content lies in exact cuboid coordinate maps, six-triangle compatibility, and independently checked certificates with clearly delimited scope.


## 7. Second-pass findings from the actual script inventory

The second pass adds explicit prior-art links for the X(4) six-cusp parameter used by `scripts/isogeny_mod3.py` (Livné–Yui), the class-group correction in Gaussian Pythagorean groups (Zanardo–Zannier), PARI/GP's GRH/certification semantics for `bnfinit`, and the Gaussian Picard ball-quotient/low-genus curve literature (Kobayashi–Nakamura–Sakai, Uludağ, Holzapfel–Petkova, Stover, Stoll–Testa, Freitag–Salvati Manni, and the unverified Sato manuscript). The implementation-level details and status distinctions are in the final section of the [literature sweep supplement](RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md).

Important reuse boundaries:
- The \(X(4)\) coordinate and six cusps are standard; the mod-9 residue implication in our script is a separate local lemma.
- Biquadratic class groups are standard inputs to the Zanardo–Zannier norm-one torus description; PARI `bnfinit(P,1)` does not certify the class group unconditionally.
- The Sato manuscript, if correct, resolves the geometric genus-≤1 curve classification on the full seven-coordinate box surface, but it is unrefereed and explicitly marked AI-generated by its host. Its conclusion does not transfer to the product-only K3 or master-tuple fibre models.
- The level-8 \(E[8]\) centralizer calculation is not the same finite group as the level-4 Gaussian unitary lattice calculation in the ball-quotient paper.


## 8. Consolidated-main inventory reconciliation

The implementation-level literature sweep has been reconciled against the consolidated `main` tree, rather than the earlier pre-consolidation snapshot. The current inventory contains 154 source files and 148 registered bibliographic records. See Section 6 of [the implementation-level supplement](RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md) for the complete method-family mapping, reuse priorities, and scope cautions. In particular, the imported legacy `cuboid/`, `scripts/`, `tests/`, PARI/GP, MATLAB, C and Lean files are now included in the same literature crosswalk.

The central prior-art distinction remains: individual-triangle Gaussian orientation, master-tuple/E1 normalization, Kummer descent, genus-five covers, MW sieves, Chabauty, modular (X(8)), polynomial factorization, and generic finite-state linear algebra are established. Candidate repository-specific content is the exact six-triangle/physical-atom coupling and its verified arithmetic cross-model maps. No novelty certificate is claimed.
