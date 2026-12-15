## M-214 fixed 7/25 elliptic-curve audit

The independent standard-library Python script
scripts/m214_fixed_7_25_exact_audit.py was executed with exact
fractions.Fraction arithmetic. It checks the equal-index discriminants,
rational Taylor bounds for log(10)>2.302 and log(30800)<10.336, the exact
45,729-digit numerator/denominator height of x(256P), the rational lower bound
hhat(P)>1.606, and |n^2-m^2|<16. It scans 4,096 bounded index/torsion
configurations, performs 826 admissible exact x-coordinate comparisons, and
finds zero matches. This verifies the finite arithmetic conditional on the
supplied Mordell-Weil basis and CPS bounds; it does not certify the group.

The accompanying Magma script
scripts/m214_fixed_7_25_magma_certificate.m asserts both rankKnown and
groupKnown, the reported generators, the CPS bounds, and the same finite
search. The full Magma output in the uploaded proof was user-supplied and
has not yet been independently replayed. The Python workflow is
.github/workflows/m214-fixed-7-25-audit.yml.

## M-211 fixed 4/5 ratio arithmetic audit (2026-12-13)

The companion standard-library audit checks all eight quartic-cover residue enumerations used in the hand two-isogeny descent:
- E, d=±2 modulo 25; E, d=±3,±6 modulo 9;
- E', d=2,10 modulo 16.
It confirms that each resulting residue set is disjoint from the square residues. It also checks the explicit d=5 point on E', the exact point counts #E(F7)=8 and #E(F11)=16, and all seven listed affine rational points on E. The committed script ran successfully in GitHub Actions: [run 49217534048](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49217534048) completed with conclusion success. The log prints every residue set, both group orders, and the final PASS line. The audit is a finite arithmetic regression; the rank-zero result is established by the hand descent in M211, not by the script.

See [M-211 proof](../M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md), [audit script](../scripts/m211_fixed_4_5_ratio_audit.py), and [workflow](../.github/workflows/m211-fixed-4-5-ratio-audit.yml).

## M-204 — two-rotation finite-field audit (2026-12-13)

The standard-library script scripts/two_rotation_finite_field_audit.py was executed successfully. It reproduces:
- For \(E_{\lambda=25/9}\), good reductions at \(p=7,11\) have group orders \(8,16\), bounding the generic torsion subgroup by order \(8\).
- For \(E_{\lambda=4}\) at the \(z=2\) specialization, the points \(P=(-1,\sqrt{-10})\) and \(R=(5,2\sqrt5)\) have reduction orders \(8,12\) at \(p=11,41\), respectively for \(P\), and \(4,3\) for \(R\). These certify both sections are nontorsion.
The exact output is:
\[
\#E(\mathbb F_7)=8,\quad \#E(\mathbb F_{11})=16;\qquad
\operatorname{ord}(P\bmod 11,41)=(8,12),\quad
\operatorname{ord}(R\bmod 11,41)=(4,3).
\]
This audits the finite-field inputs only. The branch, twist, and Shioda--Tate calculations are algebraic arguments in TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md. It does not test or classify rational points on specialized genus-five fibers.



## Peschmann audit closeout — 2026-12-13

The final literature/code disposition is in [PESCHMANN_PROGRAM_FINAL_CLOSEOUT_2026-12-13.md](../PESCHMANN_PROGRAM_FINAL_CLOSEOUT_2026-12-13.md).

- Paper 1 actual (E_A'): exact 119-pair comparison completed. The paper's companion script computes the twist (d(s)=-s(1-s^2)), not the actual quartic quotient. Actual ranks: 0 zero, 119 positive, 0 uncertain; code-model rank-zero cases: 54, all mismatches. The generic family has a proved non-torsion section (rank >=1), but exact generic rank is unknown. CI: [49182956598](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598); model/twist check: [49181578578](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49181578578).
- Paper 2 full database was not rebuilt because the PostgreSQL data/factorisation artifacts are external; universal blocker/E1 claims remain conjectures, not computation-status upgrades.
- Paper 3's public full scan is internally consistent: 2,040 records, 1,072 proven (827 E3, 245 EuV). Cipollini's complementary 968-fibre result is recorded as a published claim; the all-order p-adic height-tail proof in the companion package has not been independently re-derived here.
- The bounded 2,040-fibre result does not resolve the unbounded parameter tail or the fixed (s=4) genus-five problem.

## M-200 — base-versus-twist Sha[2] audit

The successful PARI workflow 49184008505 checks the actual Peschmann quartic quotient Jacobian and its 2-isogenous target:
- F₁: ellrank=[1,1,0,[[-4,1920/289]]], T=2, rank=1, s=0, hence Sha[2∞]=0;
- F₂: ellrank=[1,1,0,[[4,2704/289]]], T=1, rank=1, s=0, hence dim Sha[2]=0.

The same audit verifies that the companion-code model is a -15 twist of F₁, has rank zero, and is not Q-isomorphic to the quotient. It then rechecks the common -1 twist:
- E: ellrank=[0,0,2,[]], T=2, rank=0, dim Sha[2]=2, 2Sha[4]=0;
- J: ellrank=[0,2,0,[]], T=1, rank=0 by 2-isogeny, dim Sha[2]=2, 2Sha[4]=Sha[2].

The script verifies the exact j-invariant matches, the c6 twist ratio, and outputs the descent records. No PARI diagnostics; [strengthened run 49184008505](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49184008505) passed. It also prints database labels F1=38640cf4, F2=38640cf5, E=4830bh3, J=4830bh6. Full derivation: [M-200](../M200_PESCHMANN_S4_QUADRATIC_TWIST_SHA_ACTIVATION_2026-12-13.md).

## M-199 — exact comparison of Sha[2] divisibility in a 2-isogeny pair

The PARI script prints ellrank(E)=[0,0,2,[]] for E:y²=x(x−49)(x−529) and ellrank(J)=[0,2,0,[]] for J:y²=x³+3448x²+4477456x. From the exact rank-zero results, rational 2-torsion dimensions T_E=2,T_J=1, and PARI's identities r₂=C−T−s and C=T+R+S, it prints:
- E: [T,C,S,s,dim(2 Sha[4])] = [2,4,2,2,0];
- J: [T,C,S,s,dim(2 Sha[4])] = [1,3,2,0,2].

This proves equal Sha[2] dimension 2 but 2 Sha(E)[4]=0 and 2 Sha(J)[4]=Sha(J)[2]. The 2-isogeny is given by E_A'' ≅ E0:y²=x³−1724x²−376320x followed by the standard quotient isogeny to J. The updated script and exact outputs are checked by [successful PARI workflow run 49184008505](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49184008505). The log confirms E Sha data [2,4,2,2,0] and J Sha data [1,3,2,0,2], with no PARI diagnostics. Since 2 Sha(E)[4]=0, the entire 2-primary subgroup of Sha(E) is (Z/2)^2; since 2 Sha(J)[4]=Sha(J)[2], Sha(J) contains (Z/4)^2.
## M-196 Jacobian 2-Selmer basis enumeration

PARI `ell2cover(J)` returns a three-element basis of everywhere locally
soluble 2-covers, with quartic representatives
-120x^4-431x^2+196, -8x^4-431x^2+2940, and
-12x^4-431x^2+1960. The M-196 quartic 2x^4-1724x^2-188160 is not
coefficient-identical to any representative. No claim is made that this
identifies its Selmer coordinates; those coordinates and an explicit
4-covering preimage remain open. The audit passed at
[run 49164212760](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49164212760).

## M-197 PARI descent on the M-196 Jacobian

The PARI workflow was extended to compute ellrank on
J: y^2=x^3+3448x^2+4477456x. At efforts 0 and 10 it returns
[0,2,0,[]]. The third component is documented as the F_2-rank of
Sha(J)[2]/2Sha(J)[4], and is zero. Combined with the explicit nonzero
order-two M-196 class, this implies an order-four element in Sha(J).
The [workflow run](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49162692995)
completed successfully. The rank interval [0,2] from this J-model is
not used for rank zero; that follows by isogeny from M-191.

## M-196 local-solubility regression

The M-196 script verifies the quartic discriminant factorization, the
Jacobian coefficients, and the explicit local evaluations at 2,3,5,7,23.
The infinite family of good primes is handled mathematically by the
Hasse bound, not by finite computation. CI passed at run
[49162431767](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49162431767).

## M-195 exact coprime-factor audit

The updated `scripts/m195_d2_factor_coprimality_audit.py` verifies the
quartic factorization, exhausts the nonzero projective pairs modulo 7 and
23, and checks both complementary mod-3 cases. The proof now handles all
nonzero integer pairs by homogeneity, with no coprimality or divisibility
hypothesis in the theorem statement. The updated factor-audit workflow completed successfully at run
[49177017264](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49177017264).
Its log prints the mod-7 and mod-23 nonvanishing checks and
M-195 factor-coprimality audit: PASS. This is a regression check;
the integer proof is in M-195.

## M-185 combined N- and Q-prime E1 local audit

The updated e1_all_prime_root_square_sieve.py tests M-183's full p-adic square criterion at every odd p|N and, for every odd p|Q=a⁴+b⁴ with p∤N, tests both unit-root Legendre symbols (R/H|p) and (L/H|p). At common primes p|Q,N, the full M-183 test is used. The Q-side test follows from RL≡−W₁²N (mod p), p≡1 (mod 8), and p∤H.

| Exact run | Bound 100 | Bound 150 | Bound 200 |
|---|---:|---:|---:|
| Master-Hits | 270 | 462 | 698 |
| Odd p occurrences over Q | 481 | 834 | 1,338 |
| Common p occurrences p|Q,N | 38 | 60 | 91 |
| Disjoint p occurrences p|Q, p∤N | 443 | 774 | 1,247 |
| Master-Hits failing a Q-prime test | 230 | 392 | 606 |
| Master-Hits passing all Q-prime tests | 40 | 70 | 92 |
| Master-Hits passing both N- and Q-prime families | 0 | 1 | 1 |
| Master-Hits satisfying both global E1 square conditions | 0 | 0 | 0 |

At bound 200, 592 Master-Hits fail both local families, 91 fail only the N-family, 14 fail only the Q-family, and one passes both. That one is (117,44,48,25), for which R/H=1679² but L/H=842209 is not square. This is exact bounded evidence, not a proof. Reproduce with python3 e1_all_prime_root_square_sieve.py 200.

## M-183 all-prime E1 root local-square audit

The new `e1_all_prime_root_square_sieve.py` uses the correct Master-Hit norm (M=(V_1U_2)^2+(U_1V_2)^2), then tests the full p-adic square criterion for both (R/H,L/H) at every odd prime dividing (N=V_2^2-U_2^2). It distinguishes the common-prime case (p\mid a^4+b^4), where exactly one root is divisible and the other is congruent to (2W_1W_2/H).

| Exact run | Bound 100 | Bound 150 | Bound 200 |
|---|---:|---:|
| Primitive Euclid pairs | 2,040 | 4,582 | 8,156 |
| Master-Hits | 270 | 462 | 698 |
| Master-Hits satisfying both global E1 square conditions | 0 | 0 | 0 |
| Odd prime occurrences tested | 905 | 1,625 | 2,527 |
| Common-prime occurrences | 38 | 60 | 91 |
| Disjoint occurrences | 867 | 1,565 | 2,436 |
| Master-Hits failing at least one local test | 266 | 454 | 683 |
| Master-Hits passing all local tests | 4 | 8 | 15 |

These are exact finite computations, not a proof. Reproduce with `python3 e1_all_prime_root_square_sieve.py 200`.

# Computation and formalization status

This page records what the current repository actually contains. A script's existence is not evidence that it was executed; a test that checks internal consistency is not an independent proof.

## M-150 local triple-incidence regression

The local valuation regression passed 891,760 ordinary-edge cases (including equal-endpoint excess hypotenuse valuations) and 176,960 strict diagonal cases through endpoint-valuation bound 80, for 1,068,720 cases total. It checks the 81-entry capped-gcd sum against the closed formula. The committed `m150_product_only_triple_incidence_audit.py` is the reproducible companion. This is a local arithmetic transcription regression only; it does not verify cuboid realizability, prove imported support theorems, or constitute an independent proof.

## Local Lean project

The tracked Lean files are:
- `Mathproj.lean`: imports `Mathproj.Basic`;
- `Mathproj/Basic.lean`: two elementary Mathlib examples and a small inequality;
- `lakefile.toml`, `lean-toolchain`, `lake-manifest.json`.

There is **no local formalization of the perfect-cuboid reductions or theorems** in these Lean files. The substantial Lean results discussed in the notes belong to external projects and have only the specific source/build-log audit level recorded in those notes.

## External computations and formalizations inspected but not replayed

- `yachi/lean-playground`: source-inspected, not cloned/built locally. In addition to the 91 finite fiber certificates, quarter-triangle Kummer work, prime-support theorems and third-polynomial certificates, the inspected main snapshot includes QuarterCharacters.lean (Gaussian gcd-class square/twice-square identity for derived triangles), OctahedralJ.lean (non-real Legendre j-invariant), and Contradiction.lean (no fixed-modulus congruence obstruction via the flat cuboid (0,3,4)). The local Lake build was not run; record all these as external source inspection only.
- `nkc-daiki/perfect-cuboid-chabauty`: repository and paper/scripts inspected; full Magma 2-Selmer/Chabauty run not reproduced. Its finite (r=2..500) claim remains an external bounded claim; generic-rank inference from finitely many specializations is invalid as written.
- AMRAL `fixed-slice` and `search-to-1e12`: published evidence pages inspected; no code archive cloned or run here. The 448:1073 p-adic series/subdivision and (10^{12}) exhaustive search were not independently reproduced in this repository.
- Weilun Da Gaussian criterion and Yi Yu prime-cofactor bound: abstracts/metadata inspected; proof scripts not audited. The latter is AI-assisted and unreviewed.

## Python and symbolic checks

| Script | Purpose | Evidence status |
|---|---|---|
| `m149_product_only_area_energy_audit.py` | Check M-149 nine-area valuation profiles in the ordered M-146 branch for every content exponent | 360,560 ordinary-edge and 176,960 diagonal local-profile cases passed through bound 80; exact transcription regression only, not a proof or cuboid search |
| `m147_product_only_qA_root_allocation_audit.py` | Check the strict/equal signed-gap local profiles for h_{1,z}=gcd(q_A,d_{++}) and M-146 valuation transfer | 6,420 exact local profiles passed; transcription regression only, not a proof or cuboid search |
| `product_only_m1_valuation_audit.py` | Bounded exact consistency scan for product-only valuation formulas | Run reported in note; diagnostic only |
| `product_only_support_split_local_regression.py` | Local exponent regression for corrected support split | Bounded consistency check; not a proof |
| `all_odd_kummer_O_branch_audit.py` | Check branch-specific algebraic identities | Internal audit only |
| `torsion_t_branch_local_valuation_audit.py` | Local valuation calculations in T branch | Internal audit only |
| `torsion_t_branch_denominator_divisibility_audit.py` | Denominator divisibility checks | Internal audit only |
| `torsion_t_branch_3adic_asymmetry_audit.py` | 3-adic asymmetry check | Internal audit only |
| `torsion_t_branch_galois_action.py` | Galois-action consistency | Internal audit only |
| `torsion_t_branch_real_component_audit.py` | Real-component check | Internal audit only |
| `torsion_t_branch_rational_integral_sections.py` | Rational/integral section search | Search/check only |
| `plick_mod125_residue_crosswalk.py` | Exhaustive mod-125 enumeration of all admissible squared-edge triples and the three E1 pair 5-adic patterns | Run in analysis: PASS; 53 square residues, 2,113 admissible triples, all satisfy Plick's modulo-125 alternative. Finite local census only |
| `cross_gcd_trident_census.py` | Exhaustive primitive Euler-brick enumeration for odd edge A<=100,000 (no bound on even edges); checks all six gcd atoms, trident support, master-tuple allocation, prime classes and product-only complementary gcds | Run in analysis: PASS; 120 primitive Euler bricks, all six gcd atoms pairwise coprime and all invariants passed; 17/20/24 nontrivial q_A/q_B/q_C respectively. Independent Python reproduction of the added 5-adic assertions also passed: exactly one atom contains 5 and the E1 gcd support counts are 000:53, 111:36, 010:17, 001:14. The script now carries matching assertions. Finite regression only |
| `e1_inert_prime_local_square_sieve.py` | Adaptive p≡7 mod 8 local residue test on the two E1 root factors for every Master-Hit | Exact runs at bounds 100 and 150: respectively 270/462 Master-Hits, 264/452 with inert support, 250/424 fail the full two-root residue test, and 14/28 pass locally; finite necessary-condition audit only |
| `verify_e1_gcd_factor_split.py` | Exact finite regression for \\(g_0=\\gcd(U_1,U_2)\\gcd(W_1,V_2)\\), coprimality, primitive E1 coordinates and split-prime support | Run in analysis: PASS on 1,442,000 admissible tuples; the universal proof is in `MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md` |
| `verify_p2q_discriminant_obstructions.py` | Exact raw discriminant map for all 22 frontier representatives plus the 14 closure/conjugate checks, quartic-to-elliptic birational identity, and finite-field point counts | Latest run PASS: 14 closure/conjugate checks, all 22 frontier representatives, quartic identity, and point counts. These are symbolic/finite checks only; the written 2-isogeny descent in `AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md` carries the rank-zero proof |
| `verify_split_line_curves.py` | Exact SymPy check of six split lines | Regression check; classification scope is only the tested line arrangements |
| `verify_rational_line_pencil_branch_count.py` | Exact SymPy branch-count check for one pencil | Symbolic regression; fixed slope only |
| `verify_vojta_k3_double_cover.py` | Checks branch nodes, identities, tangents in double-cover model | Symbolic regression; not independent AG proof |
| `verify_finite_prime_root_sieve_limitation.py` | Checks construction evading a fixed finite prime sieve | Algebraic example check |
| `forced_edge_divisors_modular_scan.py` | Bounded modular scan for forced edge divisors | Finite scan; cannot establish global absence |
| `THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py` | Finite residue computation for degree-12 polynomial | Necessary sieve only |
| `local_2selmer_experiment.py` | Prototype global 2-Selmer dimension from proposed local bases | Provisional; local bases not independently certified |
| `test_local_2selmer_experiment.py` | Unit tests for prototype | Internal consistency only, not external validation |
| `positive3_rankzero_80_33_audit.py` | Sage audit for isolated fiber (80,33) | Replay script; requires Sage and external transcript |
| `positive3_rankzero_parameterized_audit.py` | Sage audit for parameterized rank-zero fiber work | Requires Sage; scope in associated note |
| `adjudicate_80_33.py`, `adjudicate_94_93.py` | Exact point/torsion adjudication for two fibers | Requires Sage; do not call independently run unless output is preserved |
| `certify_lvalues_ball.py` | Certified L-value interval helper | Supporting computation; not by itself a rank proof |
| `verify_uw23_adjudication.py` | Verify stored root adjudication | Replay check; inspect JSON inputs first |

There are also four Magma `.m` inputs and five `.txt` transcripts/reports in the root. See `research/FILE_CATALOG.md` for the complete list.

- `CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md` — hand proof only; no script is needed for the primitive-Pythagorean square-class argument. It has not been formalized in the local Lean starter project. The proof's only imported structural inputs are the six-gcd identities and the established 2-adic separation of the two even edges.

## Important evidence gaps

1. The former 25-entry `ARTIFACT_INDEX.json` referred to nested `10_POSITIVE_THREE_SQUARE_ALGEBRAIC/artifacts/...` paths that are all absent from the current tree. It is preserved in `archive/`; do not cite those missing paths as present evidence.
2. `METHOD.json` previously claimed the full `artifacts/` tree was present. That statement is being corrected.
3. `PROOF.txt` describes replay files under `agents/`, `audit/`, and `scripts/` subdirectories that are not present in this snapshot. Some selected transcripts and scripts exist at the repository root, but the original evidence layout is incomplete.
4. The isolated fiber proof notes are not a global parameter exhaustion. A full independent replay of both cases from clean Sage/Magma sessions has not been established by this repository cleanup.
5. The 2-Selmer prototype and its unit tests validate internal consistency, not the proposed local Kummer bases.
6. No local Lean cuboid theorem is present; external Lean repositories are not imported as local proof dependencies.

## Reproducibility rule

For every future computational claim, preserve: exact source input, software/version, deterministic seed, complete output, verifier script, expected result, and an explicit statement of what mathematical proposition the computation certifies. If any of these is absent, label the computation provisional or partial.

- `THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md` — hand derivation only; no computation or local Lean formalization. The algebraic identities are exact consequences of the cited primitive-triangle and gcd formulas; no script was run for this note.


## M-27 reproducibility

`genus_five_half_kummer_sum_matrix_audit.py` symbolically verifies the three physical-coordinate Kummer factor triples and computes the pairwise-product matrix rank over ℔_2 by explicit row reduction. The audit was executed successfully in this session; it verifies identities only, not cuboid existence or a valuation obstruction.


## M-28 reproducibility

`genus_five_sum_kummer_local_fingerprints_audit.py` checks the six sum–difference identities symbolically and the `9×6` Kummer incidence matrix over `F_2`; it confirms rank 5, kernel `{000000,111111}`, and all 64 input vectors. The script was executed in the current analysis session and passed. It does not verify the hand proof of the atom-stratum valuation table, full valuation magnitudes, or a global obstruction.


## M-29 reproducibility

`genus_five_fourth_quotient_kummer_audit.py` checks the three algebraic factorizations of the fourth half's Kummer coordinates, the full `12×6` matrix rank/kernel, the row-span expressions for the fourth face, and all 64 input vectors. It was executed in the current analysis session and passed. It does not reprove Cipollini's imported doubling formula or establish a local Selmer obstruction.


## M-30 reproducibility

The updated `genus_five_fourth_quotient_kummer_audit.py` also checks all six one-edge basis states: each has exactly two nonzero quotient Kummer vectors, each of Hamming weight two. This passed in the current analysis session. The check certifies the F2 incidence consequence only; it does not validate M-28's hand valuation proof.


## Three-triangle torsion star audit (2026-12-10)

Added `three_triangle_torsion_star_audit.py`, a finite valuation-pattern regression for the star-code theorem. The corresponding hand theorem is in `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md`. A direct execution of the same bounded enumeration at limit 12 checked 378 permitted valuation patterns: 114 each with A-, B-, and C-center and 36 with D-center, with no failures. This is a finite consistency audit, not proof of the universal theorem or cuboid realizability.


## Valuation-leader star regression

- `valuation_leader_star_audit.py` — finite regression of the normalized-leg valuation formulas for every support-size-one or support-size-two valuation vector with odd total valuation and coordinates in [0,8]. The session's independent exhaustive run checked 208 vectors. This is a consistency check only; the universal valuation-leader star theorem is proved by the symbolic six-leg/minimum calculation in `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md`.


## M-94 matrix audit (2026-12-10)

The exact GF(2) matrices for \(T=HO\) and \(\Phi=H\Pi\) were independently executed in the analysis session. Checks passed for the matrix products, ranks \((2,3,2,3,2)\) of \((H,O,T,\Pi,\Phi)\), the common kernel of \(H\), all six one-hot fifth-factor outputs, and all 64 six-edge input vectors. The committed script is \`physical_genus_five_opposite_edge_intertwining_audit.py\`. This is a finite linear-algebra verification of M-94, not a valuation theorem or cuboid obstruction.

## M-95 Gaussian twist / atom audit (2026-12-10)

The committed \`legacy_gaussian_twist_atom_crosswalk_audit.py\` routine was independently reproduced in the analysis session. With Euclid parameters \(m,n\le12\), it checked 1,702 compatible pairs of primitive Pythagorean triangles sharing the same \(G\), with \(\gcd(q_A,e)=1\): 851 cases in each parity orientation. The exact Gaussian-square identity passed in every case. This is a bounded consistency audit of the two-triangle algebra, not a search for perfect cuboids and not the proof of M-95; the universal proof is the hand derivation in the linked note.


## M-97 symbolic identity audit (2026-12-10)

The committed \`legacy_gaussian_full_twist_opposite_edge_audit.py\` routine was independently executed in the analysis session with SymPy. The two Gaussian norm identities and the two weighted numerator factorizations pass modulo \(D^2=A^2+B^2+C^2\), as do the \(s^2\pm1\) numerator reductions. This verifies the polynomial algebra only; the prime-by-prime gcd valuation argument and Gaussian square orientation are the hand proof in M-97.


## M-107–M-111 bounded audit status (2026-12-11)

- `odd_six_leg_product_parity_audit.py` — bounded singleton/two-vertex valuation-pattern regression for M-107 (endpoint valuations through 12). The hand valuation argument is the proof; no cuboid realization is tested.
- `four_odd_prime_global_bound_audit.py` — finite incidence-count/sharpness audit for M-108. It does not verify external M-80.
- `four_prime_equality_rigidity_audit.py` — exhaustive abstract support-pattern audit for M-109. It does not establish that any pattern is cuboid-realizable.
- M-110 is a composition of M-108, M-109, and Korec 1992 Theorem 5.1; it has no separate computational proof.
- `exceptional_weighted_sum_inert_prime_audit.py` — 792 primitive Pythagorean triples with hypotenuse at most 5000 passed the residue and orientation-sensitive (7\bmod8) valuation-parity checks for M-111. This is a regression test; the universal proof is the primitive-triple argument in the theorem note.


\n## M-112 cubic six-leg divisibility audit (2026-12-10)

Added `cubic_six_leg_divisibility_audit.py`. The bounded valuation-pattern check through endpoint valuation 12 covers 456 admissible local patterns (24 singleton-support and 432 two-vertex-support patterns) and verifies the exact six normalized-leg valuations, total exponents \(3r\) and \(3r-s\), and the lower bounds 3 and 5. This is a local valuation regression, not a cuboid search and not a proof that any pattern is globally realizable. The universal proof is in `CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md`.


## M-143 local valuation audit (2026-12-11)

Added nine_triangle_area_hypotenuse_cross_gcd_audit.py. The committed script source was fetched from main and replayed verbatim in-session with exact integer arithmetic: 1,600 unequal diagonal-support pairs (edge and D valuations through 40), 1,260 admissible matching-support triples (x_E,x_F,x_G valuations through 20, at least one zero), and 40 singleton-D profiles all passed. This checks the finite local arithmetic table only; it is not a cuboid search, does not establish realizability of valuation profiles, and is not a substitute for the hand proof. The committed script was added to main; no local Lean formalization or independent second implementation is claimed.

## M-144 local row/column valuation audit (2026-12-11)

Added nine_triangle_cross_gcd_row_column_audit.py. The exact committed source (Git blob SHA 2bced6214885a532329195c2e1b0b4adeafa923d) was replayed and passed: 1,600 unequal diagonal-support profiles (edge and D valuations through 40), 1,260 matching-support profiles (x_E,x_F,x_G valuations through 20, at least one zero), and 40 singleton-D profiles. Every one of the nine row and nine column local sums agreed with its formula. This is bounded exact algebraic regression only; it is not a cuboid search, does not prove realizability of the valuation profiles, and does not replace the hand proof. No Lean formalization or independent CAS proof is claimed.


## M-144 erratum and M-145 verification (2026-12-11)

A fresh independent exact-integer replay of the matching-support valuation table checked all 1,260 triples (alpha,beta,gamma) in [0,20]^3 with at least one zero and at least one positive. All nine row sums and all nine column sums agree with the formulas in the committed audit script. This confirmed that the script's h_C column formula is h_C*r_EF*r_EG; the theorem prose had a transcription typo h_C*r_EF*r_FG, now corrected. The explicit profile (0,1,1) detects the typo: the correct h_C column valuation is 2, while the misprinted formula gives 3.

M-145 is a hand proof obtained by substituting M-141's E1-root allocation into M-144's row/column identities. No separate numerical or formal verification is claimed.


## M-claim verification audit (2026-12-11)

See [M_CLAIMS_VERIFICATION_AUDIT_2026-12-11.md](../M_CLAIMS_VERIFICATION_AUDIT_2026-12-11.md). The formerly unresolved M-80 external Lean theorem is now verified by a successful core `lake build` at its theorem-introducing commit. Independent replays of the M-108 and M-109 finite support enumerations passed (258 and 48 admissible assignments respectively); the M-81 local matrix/volume arithmetic passed. M-108/M-109/M-110/M-113/M-115 are upgraded from conditional to hand-proof-in-scope. M-81 remains conditional on unverified external geometric claims.


## M-201 — systematic companion-code twist discrepancy

The actual quartic quotient model and the companion-code model have
\[
j_{\rm actual}=j_{\rm code},\qquad
c_6({\rm code})/c_6({\rm actual})=-1/(8V^3)
\sim -s(1-s^2).
\]
At \(s=1/4\), the actual quotient and target both have exact rank one; the code model and its target both have exact rank zero. Exact outputs and \(c_6\) ratio are checked in successful PARI audit 49184008505.

A successful full comparison of all 119 coprime pairs \(1\le a<b\le19\) is in [workflow run 49182956598](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598). The log confirms actual quotient ranks positive for all 119, no uncertain rank bounds, and code-model rank zero for 54; all 54 are positive-rank mismatches. The script uses 119 explicit top-level PARI calls, captures stderr, and fails on diagnostics.


## M-202 — generic rank lower bound for the actual \(E_A'\) quotient

The actual quotient Jacobian has a rational section \(P(s)=(-4,4V(s))\). At \(s=1/4\), the specialization \(P_0=(-4,1920/289)\) reduces to order 8 modulo 19 and order 10 modulo 31; both primes are good. Mazur's torsion theorem and injectivity of prime-to-\(p\) torsion under good reduction prove \(P_0\) nontorsion, hence \(P(s)\) nontorsion over \(\mathbb Q(s)\). Therefore the generic rank is at least one. The all-119 scan independently confirms every tested actual quotient has positive rank. Full proof and references: [M-202](../M202_PESCHMANN_EAP_GENERIC_RANK_ONE_SECTION_AND_SCAN_CORRECTION_2026-12-13.md).
