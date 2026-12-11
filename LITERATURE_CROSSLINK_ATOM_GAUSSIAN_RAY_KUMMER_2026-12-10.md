# Literature crosswalk: atom reconstruction, Gaussian ray classes, and modular/Kummer interfaces

**Date:** 2026-12-10  
**Branch:** `research/internet-update-2026-12-09`  
**Purpose:** targeted literature search using the repository's newly developed concepts and keywords. This is a source-discovery and prior-art map, not a novelty certificate or a new cuboid theorem.

## 1. Search vocabulary and scope

Searches were run using combinations of:

- `six gcd atoms`, `gcd atoms`, `K4 gcd graph`, `opposite-edge squareclass`;
- `minimal observation`, `parity incidence matrix`, `squareclass incidence`, `S3-equivariant atom decoder`;
- `Kummer half-angle`, `sum-difference valuations`, `p-adic torsion allocation`, `elliptic curve cuboid`;
- `Gaussian ray class`, `split-prime orientation`, `Gaussian double-angle`, `genus-five lift`;
- `cuboid surface X(8)`, `theta functions box variety`, `Picard Galois module`, `multisymmetric S3 cuboid`.

Exact-phrase searches for `six gcd atoms`, `gcd atoms`, `opposite-edge squareclass`, `minimal observation perfect cuboid`, and `K4 perfect cuboid gcd graph` did not return a direct scholarly match. This is only a bounded search observation: it does not prove that no prior art exists under different terminology or in unindexed literature.

## 2. Direct prior art: the S3 action and multisymmetric invariants

**Ruslan Sharipov, “Perfect cuboids and multisymmetric polynomials,” arXiv:1205.3135 (2012),** and the companion ideal paper, arXiv:1206.6769, explicitly use the natural (S_3)-action permuting the three edge/face-diagonal coordinate pairs. They construct multisymmetric invariants and factor equations for the cuboid equations. Sharipov's later symmetry-based survey with Ramsden reviews the same program.

**Relation to repository:** this is prior art for the ambient (S_3)-symmetry. It is not the same as the repository's (S_3)-orbit of M-22 six-observation bases on the six pairwise-coprime gcd atoms. The latter is a finite linear-algebra construction in (mathbb F_2), with a different coordinate representation and a separate arithmetic interpretation. The symmetry paper does not imply M-22, M-25, or the torsion allocation theorems. The correct claim is “compatible symmetry action,” not “new (S_3)-symmetry.”

Sources:
- https://arxiv.org/abs/1205.3135
- https://arxiv.org/abs/1206.6769
- https://m.mathnet.ru/php/archive.phtml?jrnid=into&option_lang=eng&paperid=358&wshow=paper

## 3. Cuboid surface, X(8), theta functions, and Picard/Galois data

**Freitag–Salvati Manni, “Parametrization of the box variety by theta functions,” Michigan Math. J. 65 (2016), arXiv:1303.6495.** The box variety is represented through a quotient of a product of level-eight modular curves by a diagonal level-four action; the construction is defined over (mathbb Q(zeta_8)).

**Beauville, “A tale of two surfaces,” arXiv:1303.1910.** Gives a genus-five product/quotient construction related to the cuboid surface and its genus-two quotients.

**Stoll–Testa, “Curves on the surface of cuboids,” Math. Comp., DOI 10.1090/mcom/4238.** Determines the Picard group and Galois-module structure of the desingularized global cuboid surface and classifies integral curves of degree at most six. Its genus-five (X(8)) model is part of the global surface geometry.

**Relation to repository:** these are strong prior-art foundations for the modular, Gaussian, theta, Beauville-character, and Picard-lattice layers already represented in the repository. They must be kept distinct from the genus-five curve attached to an individual master-tuple fibre (e.g. Cipollini's curve): same genus does not mean same curve or same moduli problem. The literature does not, in the material reviewed here, identify the repository's six physical gcd-atom coordinates with a basis of the Picard lattice or a Galois submodule. That proposed comparison remains an open crosswalk.

Sources:
- https://arxiv.org/abs/1303.6495
- https://arxiv.org/abs/1303.1910
- https://doi.org/10.1090/mcom/4238

## 4. Newly surfaced AMRAL/FDRS-XDG leads

Three package pages surfaced under the new Gaussian-ray, double-angle, and squareclass-rank vocabulary. They are close conceptual neighbors, but the public pages explicitly say that their status labels are not peer review and that the package site has not itself rerun or reviewed every package. Their global cuboid implications are conditional, and no perfect-cuboid proof is claimed. They are therefore recorded as **unverified external method leads** pending acquisition and line-by-line audit of the canonical papers, code, certificates, and parent assumptions.

### XDG-15 — bielliptic genus-two quotients and Gaussian double-angle lift

The package page reports:
- three genus-two even-sextic curves (K_4,K_5,K_6), each splitting up to (mathbb Q)-isogeny into two elliptic quotients;
- a Gaussian double-angle pullback to genus-five double covers;
- a mod-17 exclusion for two named families and a mod-3 exclusion for another, conditional on parent source-completeness/descent hypotheses;
- a finite prime-coverage table, which is a regression rather than a proof of the global source transfer.

**Repository crosswalk:** compare the double-angle lift with the exact half-angle (t_i) formulas and M-23–M-25 physical-support-to-torsion-index classification. Compare its genus-five covers with the repository's genus-five Kummer bridge, but do not identify the curves until equations, maps, and branch divisors are matched. The mod-3/mod-17 gates may provide independent local filters; the local domains and transfer hypotheses must be checked before combining them.

Page: https://amral.evemisslab.com/en/research-packages/fdrs-xdg/FDRS_XDG_15_Bielliptic_Gaussian_Lift_Mod17_20261123/

### XDG-16 — Gaussian ray classes and local saturation

The page reports:
- a (2)-adic valuation gate for one Gaussian source polynomial;
- simultaneous congruence obstructions for a Gaussian ray class;
- a ray-class prime infinitude input;
- a finite-field squareclass-saturation theorem with independent Python/C++ replay described by the package;
- a conditional transfer to a global (g=p^2q) exclusion.

It also explicitly warns that a zero finite-field value can be a valid residue-class square without certifying a nonzero rational or (ell)-adic square.

**Repository crosswalk:** the closest concepts are M-43's split-prime support and local Gaussian orientation on (q_A,q_C), M-41/M-42's signed Gaussian gcd channels, and the local (p)-adic torsion allocation. This is potentially the most direct external comparison. The missing comparison is a common definition of the Gaussian source polynomial/ray class and a map from its local character to the repository's (ho_1), signed gcd channel, and atom support. Until that is written explicitly, treat it as a parallel construction, not a corroboration.

Page: https://amral.evemisslab.com/en/research-packages/fdrs-xdg/FDRS_XDG_16_Gaussian_Ray_Class_Adic_Gates_Local_Saturation_20261123/

### XDG-21 — effective height locks and 127 squareclass products

The page reports effective nonsquare bounds for three gates in stated parameter ranges and non-square results for all 127 nonempty subset-products of seven Gaussian source classes, with finite-prefix certificates and an independent C++ replay. It expressly does not establish full squareclass independence for arbitrary Gaussian prime sources, does not enumerate all rational exceptions from its parent package, and does not prove perfect-cuboid nonexistence.

**Repository crosswalk:** compare the seven-generator squareclass-rank question with the repository's six-atom (mathbb F_2^6) support space, the rank-two three-character Beauville plane, the opposite-edge squareclass quotient, and the genus-five half-Kummer sum matrix. The dimensions differ (seven generators versus six physical atoms, and a two-dimensional derived-triangle character plane); a direct rank comparison is invalid until the generators are expressed in a common field and common valuation basis. A promising concrete task is to compute the pullback matrix from the seven XDG Gaussian source classes to the six physical atoms plus any genuinely independent vertex/parameter classes, if the canonical formulas permit it.

Page: https://amral.evemisslab.com/en/research-packages/fdrs-xdg/FDRS_XDG_21_Effective_Height_Locks_127_Squareclasses_20261124/

## 5. Other adjacent literature

- **Asiryan, “On the Rank Condition for Perfect Cuboids,” arXiv:2610.10643.** Establishes a rank-at-least-two condition for the subgroup generated by the three cuboid points. This is relevant background for the repository's rank-two Kummer branch, but it does not imply the branch is exhaustive or settle rank three. https://arxiv.org/abs/2610.10643
- **Asiryan, “Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids,” arXiv:2609.38650.** Proves finiteness for each fixed squarefree invariant (N) and a weighted zero-density statement. It does not give global finiteness over all (N). https://arxiv.org/abs/2609.38650
- **Peschmann, “Exponent-one blockers and a Mordell–Weil construction of Euler bricks,” arXiv:2605.00573.** Its universal blocker statement is explicitly conjectural; finite verification must not be upgraded to a theorem. The paper's valuation formula makes cancellation (equal valuations of the two Gaussian summands) the critical odd-exponent case. https://arxiv.org/abs/2605.00573
- **Gaussian parametrization of primitive Pythagorean triples.** The prime-splitting and conjugate-choice mechanism is classical Gaussian-integer arithmetic. It explains why primes (1mod4) and orientation choices appear in triangle gluing; it is not, by itself, a new cuboid obstruction.

## 6. Prior-art assessment by repository concept

| Repository concept | Literature status from this sweep | What remains repository-specific / open |
|---|---|---|
| (S_3)-equivariance | Direct prior art in Sharipov/Ramsden | Six-atom decoder orbit and its explicit basis transport |
| Cuboid (X(8)), theta, Beauville, Picard/Galois | Direct prior art in Freitag–Salvati Manni, Beauville, Stoll–Testa | Explicit map from physical atom valuations to Picard/Galois characters |
| Gaussian split-prime support | Classical Gaussian arithmetic; related Gaussian cuboid programs | Exact atom-to-signed-channel map and simultaneous triangle-gluing constraints |
| Genus-five/Kummer/height methods | Direct adjacent methods in master-tuple fibres and XDG-15 | Exact curve isomorphism/map and common Kummer coordinate conventions |
| Gaussian ray-class/local gates | XDG-16 is a close, unverified external lead | Identify its ray class with M-41/M-42's signed Gaussian channel |
| Seven squareclass generators | XDG-21 is a close, unverified external lead | Pull back to the six-atom valuation space and compare ranks |
| Minimal six-observation (mathbb F_2) decoder | No direct exact-phrase match surfaced | Broader search and formal comparison with multisymmetric/Galois representations |
| (K_4) gcd-atom graph / opposite-edge quotient | No direct exact-phrase match surfaced | Translate to standard graph cut/cycle and (S_3)-module language for wider literature search |

## 7. Prioritized follow-up questions

1. **XDG-16 channel identification:** Can its Gaussian ray-class character be written as a linear functional of the six atom valuations and the signed orientation (ho_1)? This is the highest-priority literature crosswalk because it may interact directly with M-42/M-43.
2. **XDG-21 pullback rank:** Are the seven source squareclasses generated by six physical atoms plus one independent master-tuple/vertex class, or is there a relation? Compute the exact valuation matrix from the canonical formulae before comparing ranks.
3. **XDG-15 curve identity:** Is its genus-five double-angle cover birational/isomorphic to any repository genus-five half-Kummer or master-tuple curve, or is it a different cover with similar genus? Compare function fields, branch loci, and elliptic quotient maps.
4. **Picard/Galois bridge:** Can the six atom parity characters be realized as characters of the Galois action on a natural subquotient of (operatorname{Pic}(S)), or are they only arithmetic functions on integral points?
5. **(S_3)-representation comparison:** Decompose the six-dimensional atom module and the observation-row spaces into irreducible (mathbb F_2[S_3])-modules, then compare with Sharipov's multisymmetric invariant generators. This would turn the current permutation-equivariance audit into a representation-theoretic crosswalk.

## 8. Evidence and limitations

- Search-engine exact-phrase non-hits are not a proof of novelty.
- The Sharipov, Freitag–Salvati Manni, Beauville, and Stoll–Testa sources are established literature references already represented in the repository's source registry.
- XDG-15/16/21 are package-page descriptions, not independently audited primary proofs in this run. Their own page disclaimers are preserved above.
- The search results did not establish that any external source contains the exact M-22 six-observation inverse, M-25 support-to-index classification, or M-43 crossed (q_A,q_C) split-prime orientation.
- No global perfect-cuboid existence/nonexistence claim is changed.

## 9. Internal crosslinks

- `MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md` (M-22)
- `TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md` (M-23)
- `ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md` (M-24)
- `DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md` (M-25)
- `GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md` (M-41)
- `GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md` (M-42)
- `CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md` (M-43)
- `LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md`
- `GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md`
