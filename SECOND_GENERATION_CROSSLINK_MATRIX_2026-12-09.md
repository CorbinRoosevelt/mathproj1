# Second-generation repository crosslink matrix

**Date:** 2026-12-09  
**Branch:** research/internet-update-2026-12-09  
**Purpose:** connect the mathematical results, source records, scripts, formalization artifacts, audits, and negative results into one navigable graph. This is a cross-reference and dependency map, not a new theorem or a claim that every file was reread line-by-line.

## 1. Navigation rule

Use the repository's object-based architecture: each result belongs to a mathematical object family and may connect to several other families through a named interface. Every edge is labelled as one of:

- **identity:** exact algebraic equality or birational/model identification;
- **input:** a theorem/lemma used in another proof;
- **necessary condition:** a restriction on hypothetical cuboids or a named branch;
- **audit:** independent check, bounded computation, or proof-scope review;
- **analogy/target:** a proposed bridge that still requires a theorem.

Do not read an analogy/target edge as an implication.

## 2. The central graph: one physical cuboid, five arithmetic shadows

\[
\begin{array}{ccccc}
\text{physical cuboid }(A,B,C,D;E,F,G)
&\longrightarrow& \text{six gcd atoms }(u,v,e,q_A,q_B,q_C)\\
&&\downarrow\\
&&\begin{array}{ccc}
\text{derived triangles }K_A,K_B,K_C
&\leftrightarrow&\text{Beauville characters}\\
\text{product-only }(x,y,z;m,S,Q,R)
&\leftrightarrow&\text{partial-coordinate selector }P\\
\text{master tuple }(a,b,m_0,n;g)
&\leftrightarrow&\text{E1 gcd trident}\\
\text{half-angles }(t_1,t_2,t_3;N)
&\leftrightarrow&\text{Kummer-T / Euclid factors}\\
\text{full box surface / K3 covers}
&\leftrightarrow&\text{Picard, modular, Vojta data}
\end{array}
\end{array}
\]

The common physical input is the six pairwise-coprime atoms:
\[
u=\gcd(A,C),\quad v=\gcd(A,B),\quad e=\gcd(B,C),
\]
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
Their support pattern is
\[
A:(u,v,q_A),\quad B:(v,e,q_B),\quad
C:(u,e,q_C),\quad D:(q_A,q_B,q_C).
\]
The derived-triangle gcds are
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B.
\]
Their product \(K_AK_BK_C=(uveq_Aq_Bq_C)^2\) is a square. The individual four-atom square classes form the Beauville/Kummer character plane under the external source-inspected formalization. See CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md, DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md, and REPOSITORY_CONNECTION_ATLAS_2026-12-09.md.

## 3. Exact incidence completion: physical → product-only → E1

Order atom coordinates as \((u,v,e,q_A,q_B,q_C)\). Let \(M\) be the four physical length-incidence rows, \(T\) the three derived-triangle character rows, and \(P\) the product-only partial-coordinate selector:
\[
P=\begin{pmatrix}
0&1&0&0&0&0\\
1&0&0&0&0&0\\
0&0&0&1&0&0
\end{pmatrix},
\]
which records \(x\leftarrow v,\ y\leftarrow u,\ z\leftarrow q_A\) as the only atoms that can support intermediate valuation in the corresponding product-only coordinate.

The established exact linear algebra is
\[
\operatorname{rank}M=3,\quad T\subseteq\operatorname{row}(M),\quad
\operatorname{rank}\binom MP=5,
\]
\[
\ker\binom MP=\langle(0,0,1,0,1,1)\rangle
=\langle[e q_Bq_C]\rangle.
\]
The master-tuple E1 gcds are \(h_A=gq_A,\ h_B=gq_B,\ h_C=gq_C\), with \(q_A\mid g\) and \(q_B,q_C\) coprime to \(g\). Thus either \(h_B/g=q_B\) or \(h_C/g=q_C\) detects the last kernel direction:
\[
\operatorname{rank}\begin{pmatrix}M\\P\\Q_B\end{pmatrix}
=\operatorname{rank}\begin{pmatrix}M\\P\\Q_C\end{pmatrix}=6,
\]
whereas the \(q_A\) selector leaves rank 5. This is the formal support-reconstruction theorem in M-19 and ATOM_VISIBILITY_MATRIX_2026-12-09.md.

**Interpretation:** physical and product-only layers alone leave exactly one atom direction invisible; one even-edge E1 orientation completes the formal incidence data. This does not prove the numerical E1 square condition impossible, determine actual valuation exponents, or identify the half-angle index.

## 4. Local-prime crosslinks: 3, 5, and primes \(1\bmod4\)

### 4.1 Prime 3

Every prime dividing any \(q\)-atom is \(1\bmod4\), so
\[
3\nmid q_Aq_Bq_C,\qquad
3\mid e q_Bq_C\iff3\mid e.
\]
This makes the residual M-19 class a direct detector of the \(e\)-orientation at 3. The T-branch has a separate exact 3-adic asymmetry in TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md; the bridge still to prove is whether its signed half-angle coordinate can be read from the physical atom \(e\). Cross-read ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md, TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md, and TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md.

### 4.2 Prime 5

Exactly one atom contains 5. The E1 signature theorem restricts
\[
(v_5(h_A),v_5(h_B),v_5(h_C))
\]
to supports \(000,010,001,111\), with the valuation refinement distinguishing \(q_A\) from \(u,v,e\) in the \(111\) case. The residual class \([e q_Bq_C]\) has odd 5-adic valuation exactly for atom orientations \(e,q_B,q_C\). Hence it splits the equal-signature \(u,v,e\) group by distinguishing \(e\) from \(u,v\).

Read the three files together:
- E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md — unique 5-atom theorem and E1 signatures;
- MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md — \(g_0=\delta c\), Gaussian split support, and E1 normalization;
- ATOM_VISIBILITY_MATRIX_2026-12-09.md — residual class and 5-adic fingerprint.

Then compare with QUARTER_TRIANGLE_PRIME_SUPPORT_AUDIT_2026-12-09.md, TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md, AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md, and plick_mod125_residue_crosswalk.py. These are complementary local views, not a proven common prime-allocation rule.

### 4.3 Gaussian split primes

The q-atoms and the extra master-tuple factor \(c=\gcd(a^2+b^2,m_0n)\) are supported on primes \(1\bmod4\). The cross-gcd trident says \(q_A\mid g\), \(q_B,q_C\perp g\); the E1 factor split says \(g_0=\delta c\) with \(\gcd(\delta,c)=1\). This is the correct common node for comparing physical Gaussian splitting with the signed master factors \(d_{++},d_{--},d_{+-},d_{-+}\). No equality between \(c\) and any q-atom is currently established.

## 5. Congruent-number, derived-triangle, and Kummer crosslinks

The three derived right triangles
\[
(AD,BC,EF),\quad(BD,AC,EG),\quad(CD,AB,FG)
\]
have common area \(ABCD/2\) and half-angle parameters
\[
t_1=\frac{AD}{EF+BC},\quad
t_2=\frac{BD}{EG+AC},\quad
t_3=\frac{CD}{FG+AB}.
\]
The exact square-class identity is
\[
[t_1t_2t_3]=[ABCD/2]=[N],\qquad N=\operatorname{sf}(ABCD/2).
\]
This joins CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md to the six-atom and Kummer files. It also means the all-three-odd Kummer-T condition \([t_1t_2t_3]=[N]\) is automatic for a hypothetical cuboid; the nontrivial T condition is \(\prod_i(1-t_i)\) square.

The physical denominator product
\[
P_{\rm phys}=(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)
\]
satisfies
\[
P_{\rm phys}=2(ABCZ)^2,\qquad
\prod_i m_i(m_i+n_i)=\left(\frac{ABCZ}{2K_0}\right)^2,
\quad K_0=uveq_Aq_Bq_C.
\]
Thus the half-angle T square condition is also a three-triangle Euclid-factor square condition. This connects CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md, TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md, TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md, and ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md.

For each odd \(p\mid N\), the Kummer-T allocation says exactly one \(t_i\) has nonzero valuation; its sign selects \(\Delta_i^-\) or \(\Delta_i^+\). The physical atom valuation-gap theorem M-18 says whether \(p\) enters \(N\), but not which \(i\) or sign. This is the principal unresolved incidence map:
\[
\text{atom}(p)\to(v_p(L_r),v_p(L_s))\to
i(p)\to\operatorname{sgn}v_p(t_i)\to\Delta_i^\pm.
\]
The residual class and local fingerprints narrow the tests but do not supply this map.

The rank-two files RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md, RANK_TWO_ALL_ODD_TORSION_T_BRANCH_REDUCTION_2026-12-09.md, RANK_TWO_ALL_ODD_CONIC_OBSTRUCTION_2026-12-09.md, RANK_TWO_UNIT_COEFFICIENT_RELATION_EXCLUSION_2026-12-09.md, RANK_TWO_SINGLE_POINT_BRANCH_WITNESSES_2026-12-09.md, SECOND_RATIONAL_SECTION_TORSION_T_BRANCH_2026-12-09.md, and TORSION_T_BRANCH_RATIONAL_INTEGRAL_SECTIONS_2026-12-09.md should be read as a dependency chain, not as independent attacks. The exact split-cubic model and its Mordell-Weil analysis in the rank-two T reduction sit downstream of Kummer branch selection; its real-component specialization obstruction is branch-specific. TORSION_T_BRANCH_REAL_COMPONENT_SPECIALIZATION_OBSTRUCTION_2026-12-09.md and torsion_t_branch_real_component_audit.py are the paired theorem/audit nodes.

## 6. Product-only normal form and master-tuple normal form

For product-only coordinates \(x=E-B,\ y=F-C,\ z=D-G,\ m=xyz\), the corrected support split and valuation synthesis form one chain:
- PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md — corrected support normalization, pairwise gcd/lcm, and shared-prime refinements;
- PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md — \(m_1=m/\gcd(m,\kappa)\) is a square and the companion quotient is a square under the product-only branch hypotheses;
- PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md — h-support continuation, with its explicit correction/withdrawal note respected;
- product_only_support_split_local_regression.py and product_only_m1_valuation_audit.py — finite regression checks, not universal proof substitutes.

The one-partial-coordinate theorem connects the physical six atoms to these coordinates:
\[
\gcd(x,A^2/x)=v,\quad \gcd(y,A^2/y)=u,\quad
\gcd(z,A^2/z)=q_A.
\]
The u,v,q_A atoms are pairwise coprime, so at most one of x,y,z has an intermediate valuation at any \(p\mid A\). This is exactly the selector \(P\) used in M-19.

The master tuple is a second parametrization of the same Euler-brick layer. Cross-read MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md, CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md, E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md, LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md, EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md, and fibers.csv.

The open bridge is to translate the corrected product-only support factors and \(m_1\)-square condition into the signed master-tuple gcd factors, then feed the resulting local data into E1. The earlier withdrawn h-support claims must not be reinstated.

## 7. Other global approaches and how they meet the common substrate

### 7.1 Fixed-N congruent-number finiteness

ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md, ASIRYAN_FIXED_N_REAL_COSET_AUDIT_2026-12-09.md, and THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md connect the common congruent number \(N\) to three rational points/curves. The atom and Euclid-factor descriptions refine this same fixed-N fiber. Finiteness for each fixed \(N\) is not a global bound on \(N\); the missing step is a uniform height bound, a proof every relevant fiber is empty, or a global restriction on \(N\).

### 7.2 Master-tuple E1 and bounded fiber work

LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md, EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md, fibers.csv, E_Z94_93*, root_*_adjudication.json, adjudicate_*.py, and verify_uw23_adjudication.py form the finite-fiber computation/adjudication cluster. The finite fiber results are bounded or externally reported. E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md and M-19 supply structural local constraints that can be attached to each fiber, but no universal E1 blocker is proved.

### 7.3 Sharipov polynomial and finite-prime sieve

THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md, THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py, FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md, and verify_finite_prime_root_sieve_limitation.py form a theorem-plus-computation pair: the fixed finite-prime root condition cannot alone prove nonexistence. The Sharipov polynomial work ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md, positive3_rankzero_80_33_audit.py, adjudicate_80_33.py, and 80_33_primary_verbose2_frozen.txt is a different elliptic/rank-zero branch and should not be conflated with the third-polynomial root sieve. Any future polynomial obstruction must import arithmetic beyond fixed finite local root existence, such as master-tuple height or Kummer/E1 constraints.

### 7.4 Common-hypotenuse p-squared-q orbit work

UNRESTRICTED_COMMON_HYPOTENUSE_REDUCTION_2026-12-09.md supplies the common-hypotenuse setting and AMRAL seven-state frontier. AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md closes seven of 22 listed orbits; verify_p2q_discriminant_obstructions.py checks exact algebraic transformations/counts. forced_edge_divisors_modular_scan.py is a bounded modular scan, not the same proof. The 5-adic E1 signature and residual atom class are possible local annotations on the remaining 15 orbits, but no map from AMRAL state labels to the six atoms is currently proved.

## 8. Geometry, modularity, abc, and Vojta

Keep the geometric models distinct:
1. full projective box/perfect-cuboid surface;
2. Euler-brick/rational-cuboid surface;
3. semi-perfect relaxed surfaces;
4. product-only K3 base and its second double cover;
5. rational line pencils and split-line curves on the auxiliary K3.

DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md and LITERATURE_SUPPLEMENT_CN_RATIONAL_CUBOIDS_2026-12-09.md provide the literature bridge: Stoll–Testa Picard/fibration data, Freitag–Salvati Manni level-8 theta structure, Top–Yui's distinct relaxed surfaces, and Paulsen–West's common congruent-number condition. The current algebraic bridge is the derived-triangle/Beauville character plane and physical atom incidence. The target is to express six atom divisors and the residual class \([e q_Bq_C]\) in Picard/Galois or theta-character coordinates. This requires an explicit map of surfaces and branch divisors; no Picard intersection theorem transfers automatically to the auxiliary K3.

SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md and verify_split_line_curves.py concern six rational split-line components and their genus-one lifts. RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md and verify_rational_line_pencil_branch_count.py concern a different rational pencil whose second-cover lift has genus 5. These constructions should be cross-linked through the common branch divisor but not identified as the same fibration.

ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md, CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md, and verify_vojta_k3_double_cover.py form the conditional Diophantine-geometry chain. Product-only \(m_1\)-square/quotient conditions are the arithmetic input; the K3 double-cover branch divisor and Riemann–Hurwitz analysis are the geometric input; Vojta gives non-density only under conjectural hypotheses and after smooth projective resolution. The rational line pencil and split-line audits help classify low-genus exceptional curves, but conclusions cannot be transferred to the full box surface or vice versa without an explicit morphism and divisor pullback.

## 9. Scripts, formalizations, and data files: evidence edges

Treat each script/data artifact as an audit edge to the theorem it checks, not as an independent proof of the universal statement.

| Mathematical node | Paired scripts/data/formal artifacts | Evidence boundary |
|---|---|---|
| Cross-gcd trident | cross_gcd_trident_census.py | finite census regression |
| E1 gcd factor split | verify_e1_gcd_factor_split.py | exact identity regression on finite tuples |
| Product-only support | product_only_support_split_local_regression.py, product_only_m1_valuation_audit.py | finite local exponent checks |
| Kummer O branch | all_odd_kummer_O_branch_audit.py | branch-specific arithmetic regression |
| Kummer T 3-adic | torsion_t_branch_3adic_asymmetry_audit.py | exact local examples / regression |
| Kummer denominator | torsion_t_branch_denominator_divisibility_audit.py, torsion_t_branch_local_valuation_audit.py | local valuation checks |
| Kummer sections / real components | torsion_t_branch_rational_integral_sections.py, torsion_t_branch_real_component_audit.py, torsion_t_branch_galois_action.py | symbolic / arithmetic checks; inspect each script's actual scope |
| K3 split lines | verify_split_line_curves.py | exact symbolic curve/branch checks |
| K3 rational pencil | verify_rational_line_pencil_branch_count.py | exact branch-place count regression |
| Vojta double cover | verify_vojta_k3_double_cover.py | resolution/divisor calculation regression; geometry still needs independent review |
| p-squared-q orbit closure | verify_p2q_discriminant_obstructions.py | exact identities and finite-field checks supporting written proof |
| Sharipov finite-prime limitation | verify_finite_prime_root_sieve_limitation.py | reproducibility of arbitrary-finite-set construction |
| 80/33 and 94/93 adjudication | adjudicate_80_33.py, adjudicate_94_93.py, E_Z94_93*, root_*_adjudication.json | exact candidate adjudication; not universal |
| Selmer experiment | local_2selmer_experiment.py, test_local_2selmer_experiment.py, certify_lvalues_ball.py, lvalue_rankzero_all23.jsonl | numerical/rigorous-ball data; retain precision and certificate provenance |
| Formalization package | Mathproj.lean, Mathproj/Basic.lean, lakefile.toml, lake-manifest.json, lean-toolchain, METHOD.json, ARTIFACT_INDEX.json, PACKAGE_VERIFIER_SCOPE_AUDIT_2026-12-09.md | local source/package scope; do not label external source inspection as local build |

The archived archive/ARTIFACT_INDEX_ORPHANED_2026-12-09.json is historical/orphaned metadata; preserve it and use the active root ARTIFACT_INDEX.json only after checking its current schema. PROOF.txt, frozen transcripts, replay files, and DIRECTION_REVIEW_2026-12-09.md are provenance/historical evidence and should not be silently rewritten as current theorem statements.

## 10. Literature/source registry crosslinks

The current research/sources.json is the bibliography authority. Link source records to the relevant mathematical nodes:
- Asiryan rank/fixed-N papers ↔ \(N,t_i\), three congruent curves, Kummer branches, and fixed-N finiteness.
- Paulsen–West ↔ common Heron-angle congruent number ↔ derived triangles; exact equality with \(N\) still requires explicit formula comparison in the literature supplement.
- Peschmann master tuple/E1 ↔ cross-gcd trident, \(g_0=\delta c\), E1 normalization signatures, bounded fibers.
- Kantharr ↔ product-only normal form and corrected support split.
- yachi formalization ↔ Beauville characters, quarter characters, 5-divisible atom; inspected but not rebuilt locally.
- Stoll–Testa and Freitag–Salvati Manni ↔ full box surface Picard/modular structures, not automatically the auxiliary K3.
- Top–Yui, Tou, MacLeod, Sawyer–Reiter, Sokolowsky et al. ↔ adjacent relaxed geometries and rational-cuboid layers; retain exact geometric distinctions.
- Sharipov/Asiryan polynomial papers ↔ polynomial root conditions and elliptic/rank-zero reductions.

research/claims.json is the claim authority; research/CLAIM_LEDGER.md is its human-readable companion. research/repository_index.json is the tracked-path/hash/size authority. ARTIFACT_INDEX.json is the script/formalization artifact registry. These four ledgers have different roles and must not be merged into one undifferentiated index.

## 11. File-by-file topic routing for the indexed snapshot

This routing list makes the 126-path inventory navigable. Files are grouped by the mathematical question they serve; scripts and data are colocated with their theorem/audit target.

### Governance, provenance, and ledgers
README.md, RESEARCH_ARCHITECTURE.md, RESEARCH_PROTOCOL.md, RESEARCH_HANDOFF_2026-12-09.md, DIRECTION_REVIEW_2026-12-09.md;
research/STATUS.md, research/FILE_CATALOG.md, research/DEPENDENCY_MAP.md, research/CLAIM_LEDGER.md, research/claims.json, research/sources.json, research/repository_index.json;
ARTIFACT_INDEX.json, archive/ARTIFACT_INDEX_ORPHANED_2026-12-09.json, METHOD.json, research/COMPUTATION_STATUS.md.

### Six atoms, derived triangles, congruent number, and E1
CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md; DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md; THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md; CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md; QUARTER_TRIANGLE_PRIME_SUPPORT_AUDIT_2026-12-09.md; E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md; MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md; ATOM_VISIBILITY_MATRIX_2026-12-09.md; cross_gcd_trident_census.py; verify_e1_gcd_factor_split.py; plick_mod125_residue_crosswalk.py.

### Product-only normal form and abc/Vojta
PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md; PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md; PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md; ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md; CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md; product_only_support_split_local_regression.py; product_only_m1_valuation_audit.py; verify_vojta_k3_double_cover.py.

### Kummer-T/O, rank two, and rational sections
RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md; RANK_TWO_KUMMER_RESEARCH_2026-12-09.md; RANK_TWO_KUMMER_NOVELTY_AUDIT_2026-12-09.md; RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md; RANK_TWO_PARITY_AUDIT_2026-12-09.md; RANK_TWO_ALL_ODD_TORSION_T_BRANCH_REDUCTION_2026-12-09.md; RANK_TWO_ALL_ODD_CONIC_OBSTRUCTION_2026-12-09.md; RANK_TWO_UNIT_COEFFICIENT_RELATION_EXCLUSION_2026-12-09.md; RANK_TWO_SINGLE_POINT_BRANCH_WITNESSES_2026-12-09.md; SECOND_RATIONAL_SECTION_TORSION_T_BRANCH_2026-12-09.md; TORSION_T_BRANCH_ARITHMETIC_RANK_2026-12-09.md; TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md; TORSION_T_BRANCH_LOCAL_DENOMINATOR_ALLOCATION_2026-12-09.md; TORSION_T_BRANCH_3_ADIC_ASYMMETRY_2026-12-09.md; TORSION_T_BRANCH_RATIONAL_INTEGRAL_SECTIONS_2026-12-09.md; TORSION_T_BRANCH_REAL_COMPONENT_SPECIALIZATION_OBSTRUCTION_2026-12-09.md; ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md; ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md; TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md; torsion_t_branch_* scripts; all_odd_kummer_O_branch_audit.py.

### Full-surface/K3/modular geometry and literature
DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md; LITERATURE_SUPPLEMENT_CN_RATIONAL_CUBOIDS_2026-12-09.md; LITERATURE_AUDIT_2026-12-09.md; LITERATURE_SWEEP_2026-12-09.md; SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md; EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md; LITERATURE_WATCH_2026-12-09.md; GITHUB_LANDSCAPE_AUDIT_2026-12-09.md; SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md; RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md; EXTERNAL_DIRECT_SURFACE_CURVE_CLASSIFICATION_LEAD_2026-12-09.md; verify_split_line_curves.py; verify_rational_line_pencil_branch_count.py.

### Master tuple, finite fibers, Sharipov polynomial, and common hypotenuse
LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md; EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md; ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md; ASIRYAN_FIXED_N_REAL_COSET_AUDIT_2026-12-09.md; fibers.csv; E_Z94_93*; root_*_adjudication.json; adjudicate_*.py; verify_uw23_adjudication.py; ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md; 80_33_primary_verbose2_frozen.txt; positive3_rankzero_80_33_audit.*; THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE_2026-12-09.md; THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py; FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md; verify_finite_prime_root_sieve_limitation.py; UNRESTRICTED_COMMON_HYPOTENUSE_REDUCTION_2026-12-09.md; AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md; verify_p2q_discriminant_obstructions.py; forced_edge_divisors_modular_scan.py.

### Numeric Selmer/L-value experiments and formalization package
local_2selmer_experiment.py; test_local_2selmer_experiment.py; certify_lvalues_ball.py; lvalue_rankzero_all23.jsonl; Mathproj.lean; Mathproj/Basic.lean; lakefile.toml; lake-manifest.json; lean-toolchain; PROOF.txt; adversarial_checks_pure.py; adversarial_checks_pure.json; E_Z94_93_adversary_setseed20260908.*; E_Z94_93.*; replay_input_20260908.m; replay_output_20260908.txt.

### External/legacy notes and frozen records
80_33_primary_verbose2_frozen.txt; INTERNET_RESEARCH_UPDATE_2026-12-09.md; RESEARCH_HANDOFF_2026-12-09.md; DIRECTION_REVIEW_2026-12-09.md; PROOF.txt. Preserve their provenance; when a conclusion is corrected, link the correction rather than rewriting the frozen record.

## 12. Prioritized crosslink tasks that could create genuinely new mathematics

1. **Atom → half-angle incidence theorem.** For \(p=3,5\), join M-18 valuation gaps to T-branch one-nonzero valuation allocation and the sign-selected \(\Delta_i^\pm\). Seek a universal formula or find an explicit counterexample. This is the principal missing map.
2. **Residual class → E1 signed factors.** Compare \([e q_Bq_C]\) prime-by-prime with \(c=\gcd(a^2+b^2,m_0n)\), \(d_{++},d_{--},d_{+-},d_{-+}\). Do not assert equality from shared \(1\bmod4\) support.
3. **Product-only \(m_1\) square → master-tuple factors.** Translate valuation parity of \(m_1\) into signed Euclid factors and the E1 square condition.
4. **Five-adic atom → AMRAL orbit label.** Determine whether the unique 5-atom triple can be read from seven-state \(p^2q\) orbit parameters; if not, document why no map exists.
5. **Beauville plane → level-8 theta/Picard characters.** Give explicit divisor or Galois-character representatives for six atom classes and residual direction. This requires an explicit surface morphism and branch-divisor pullback.
6. **Kummer-T symmetric cubic → rational elliptic surface/fibration.** Use \(A^2+B^2=4\) and \(X^3-sX^2+X-q\), with \([q]=[N]\), to parameterize the rationally split cubic and determine whether \(t_i\in(0,1)\) and coordinatewise square conditions cut out a genus-one or higher-genus curve.
7. **Vojta exceptional curves → branch-count pencils.** Compare 8/4 intersection bounds only after constructing the exact map from the auxiliary double cover to the relevant K3 base and pulling back the branch divisor.
8. **Finite-fiber local annotations.** Add M-19 atom selectors and E1 5-adic signatures to rows of fibers.csv only if fiber parameters determine physical atom data; otherwise mark unknown/not transported rather than guessing.

## 13. Preservation and audit note

This note is additive. It does not move, delete, or overwrite any earlier research file. Canonical authorities remain:
- research/sources.json — bibliography/source IDs;
- research/claims.json and research/CLAIM_LEDGER.md — claims and evidence labels;
- ARTIFACT_INDEX.json — scripts/formal artifacts (check schema);
- research/repository_index.json — paths, blob hashes, and byte sizes;
- research/STATUS.md — current global status.

The perfect-cuboid problem remains open. External Lean source inspection is not a local build; finite regressions are not universal proofs; abc/Vojta consequences remain conditional; rational cuboids, Euler bricks, perfect cuboids, semi-perfect surfaces, and non-orthogonal parallelepipeds remain distinct.


## 14. Third-generation crosslink: graph structure behind the matrices

The six-atom incidence structure is the edge set of (K_4) on physical vertices (A,B,C,D). The physical matrix (M) is the binary vertex-edge incidence matrix; its rank 3 is (4-1), and its kernel is the 3-dimensional cycle space. The three old kernel generators are triangles (ACD,ABD,BCD). The derived-triangle characters are the three 4-edge cuts (delta(AD),\delta(BD),\delta(CD)), hence are already in the cut space/row space of (M). The product-only selector is exactly the star of (A), leaving the opposite triangle (BCD); either E1 selector (q_B=BD) or (q_C=CD) observes an edge of that triangle and completes rank six. The (q_A=AD) selector is already in the observed star.

This is an exact graph interpretation of the existing algebra, documented in `K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md`. It yields a clean next target: a weighted, prime-by-prime (K_4) model in which vertex weights are valuations, atom labels are edges, (N)-membership is valuation-gap parity, and Kummer-T supplies a still-unknown signed 3-colouring of the edge/vertex states by the exceptional half-angle coordinate. No such colouring theorem is claimed yet.


## 9. Opposite-edge quotient crosslink

The six physical gcd atoms are paired by opposite K4 edges. With X=[u q_B], Y=[v q_C], Z=[e q_A], the three derived-triangle characters are XY,YZ,XZ. The 3x3 map has rank 2 and common-twist kernel, so Beauville characters determine only the quotient class of (X,Y,Z). This is a different kernel from the six-edge K4 cycle space and the M-19 residual visibility direction. See OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md. The quotient has not yet been connected to the Kummer-T prime-index/sign allocation.


## 10. Joint reconstruction theorem (M-21)

Stacking physical incidence M, product-only selector P, and opposite-edge pairing O gives rank 6 over F2. Only O's first two rows are needed once M and P are present. The M+P residual cycle is the B-C-D triangle; M+O alone has rank 4 and a two-dimensional kernel. The combined three views therefore reconstruct all six atom parity bits. This is not the same as the M-20 common-twist recovery: M-20 reconstructs three opposite-pair square classes from the Beauville classes plus L, while M-21 reconstructs the six underlying atom parity coordinates from three incidence projections. See the joint reconstruction note and audit script.


## 12. Minimal basis refinement (M-22)

M-21 used the full M,P,O stack. A sharper basis selects only six rows: the physical A,B,C incidence rows, the P rows selecting u and v, and O_1=u+q_B. If the observations are (a,b,c,U,V,X), then the inverse is
\[
u=U,\ v=V,\ q_B=X+U,\ q_A=a+U+V,\ e=b+V+X+U,\ q_C=c+b+V+X.
\]
This is dimension-minimal and gives a constructive decoder for all six atom parities. It removes the D incidence row, the q_A product-only selector, and two opposite-pair rows from the full stack. It remains a parity-only result. See MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md and minimal_atom_reconstruction_audit.py.


## Sum–difference valuation interface (M-23)

The torsion-T layer has an exact interface to physical endpoint support: t1=(EF−BC)/(AD), t2=(EG−AC)/(BD), t3=(FG−AB)/(CD). A nonunit t_i requires p on the associated endpoint pair. For atom supports this excludes one index for u,v,e respectively, while q_A,q_B,q_C leave all three possible. The valuation sign is the difference between the two factors' valuations around their common midpoint v_p(L_iD); it is not encoded by the F2 matrices. This connects the six-observation decoder (M-22) to T allocation without conflating support and weighted valuation. Full derivation: TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md.


| Genus-five curve / correlated Kummer halves | Peschmann master tuple + Cipollini curve | Exact coordinate map \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\); four explicit doubled quotient points; M-25 edge partition becomes Euclid-factor support | Pullback of six atom divisors to the four halves; audit all-order height tail proof | GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md |


## M-28: physical atoms to genus-five half-Kummer sums

M-25 gives the prime support and unique torsion index; M-27 factors the half-point Kummer coordinates into six sum classes; M-28 gives their local parity fingerprints using the five square-product identities and the exceptional `A^2-C^2` identity. The stacked half-Kummer map has rank 5 and common-twist kernel. The fourth elliptic quotient `E_Sigma` remains to be incorporated into a complete simultaneous local image analysis. See `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`.


## M-29: fourth quotient completes, but does not enlarge, the Kummer map

The fourth genus-five elliptic half `Q_Sigma` gives the missing triangle `(EG,ED,GD)` on the six-sum K4. Its three Kummer rows are explicit linear combinations of the first nine rows, so the full four-quotient `12×6` map remains rank 5 with common-twist kernel. This closes the face-incidence bookkeeping while leaving the arithmetic local-image comparison open. See `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`.


## M-30: the local two-face law

M-28's atom-to-sum parity table and M-29's full four-quotient matrix imply that a nonzero local sum-edge bit is seen on exactly the two elliptic quotient faces containing that edge. This gives a compact physical-support-to-quotient-support law, including the diagonal-atom correspondence `q_A→GD`, `q_B→BD`, `q_C→ED`. The parity bit may vanish, and no local Selmer contradiction is claimed. See `GENUS_FIVE_TWO_FACE_LOCAL_KUMMER_SUPPORT_2026-12-10.md`.


## M-32 exact valuation-magnitude crosslink

M-22 recovers the six atom support parities; M-23–M-25 identify the unique torsion index; M-32 now gives its exact valuation magnitude on every allowed odd-prime support stratum. Ordinary-edge atoms give the endpoint gap, diagonal atoms the endpoint sum, and singleton A/B/C supports the lone valuation. The sign remains a sum-versus-difference choice. This is complementary to M-28–M-31, which map the same physical support to the dual genus-five quotient K4. See `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md`.


## Literature sweep augmentation: X(8), Gaussian twists, and Picard tower

The Beauville/X(8) literature is now crosslinked to the six-atom matrix. Stoll–Testa's global surface is a quotient of X(8)×X(8); yachi's exact Gaussian identities yield the three twist classes and pairwise elliptic twists, and the derived-triangle gcd classes are a rank-two projection of the six physical atoms. The detailed formula-level source audit is LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md.

Following Sato's bibliography to Uludağ and Holzapfel–Petkova identifies the index-24 intermediate Picard subgroup with the Uludağ surface group. The index-64 level-four kernel is (Z/2)^6 and matches the coordinate sign deck group; the full quotient's order-1536 extension by S4 matches Stoll–Testa's automorphism group. Sato's proof remains unaudited; this is a cross-paper consistency check, not a new theorem adopted by the repository. The group-order literature is not unanimous: Holzapfel 2004 §7 calls Γ/Γ(2) binary octahedral, whereas Holzapfel–Petkova 2013 and Sato 2026 compute Z/2×S4 (19 involutions, not one). Sato explicitly flags the 2004 statement; the later group computation is consistent with the observed automorphism sequence, but the discrepancy must remain visible pending a kernel-by-kernel audit.

The Sato curve count is reconciled: 92 curves on the singular surface (32 conics + 60 genus-one curves), plus 48 exceptional curves on the resolution, gives 140. The PDF has a bibliography; its metadata's structured reference field is empty. The paper is AI-generated and not peer-reviewed. Its companion scripts were inspected but not run, and the finite Appendix A.5 sweeps are not proof inputs.

The common-odd-leg divisor chart in Solovyov's archive manuscript remains distinct from the six-atom K4 coordinates (no map established). The exact incidence of the Gaussian E1 channels with δ,c, the six physical atoms, and residual exponent-two primes is also still open.

## Literature sweep augmentation (2026-12-10)

The archive sweep adds a proposed Gaussian two-channel layer to the existing master-tuple/E1 matrix. Peschmann's Proposition 4.21 proves that the prime supports of \(\gcd(am+bn,an+bm)\) and \(\gcd(am-bn,an-bm)\) are disjoint; M-04 already decomposes \(g_0=\gcd(W_1U_2,U_1V_2)\) into coprime \(\delta c\). The exact incidence of these Gaussian channels with \(\delta,c\), the six physical K4 atoms, and the residual exponent-two primes is not yet derived. Keep a separate residual column for exponent-two primes invisible to all three gcd channels.

The same sweep distinguishes the common-odd-leg divisor chart in Solovyov's archive manuscript from the six-atom K4 coordinates (no map established), and distinguishes Sato's global cuboid surface from Cipollini's genus-five master-tuple fibre (no rational correspondence established). See LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md.


## M-34: unified prime-local fingerprint

M-34 combines M-23–M-25 and M-28–M-32 into one prime-indexed row: physical support → unique torsion index and exact valuation magnitude → potentially odd edge of the second genus-five K4 → the two incident quotient faces when its parity bit is nonzero. The six nonzero-capable physical strata map bijectively to the six second-K4 edges; the full four-face Kummer matrix retains its common-twist kernel. Crucially, (u), singleton (A), and singleton (C) can have a fully determined torsion contribution but zero half-Kummer parity image. See `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md` and its exact F2 audit.


## M-41 Gaussian gcd / signed-channel crosslink (2026-12-10)

The two Gaussian gcds in Peschmann's §4.5 are exactly the complementary pairings of the four signed master-gcd channels:
\[
\gcd(am+bn,an+bm)=d_{+-}d_{-+},\qquad
\gcd(am-bn,an-bm)=d_{++}d_{--}.
\]
For p|q_A, this means the M-38 torsion residue is +1 exactly on the second Gaussian gcd channel and −1 on the first. In the perfect-cuboid setting d_{--} is excluded, but d_{++} and d_{+-}/d_{-+} still realize opposite signs. Since Peschmann's Remark 4.20 says the square of either Gaussian gcd divides f1, every q_A prime has v_p(f1)>=2 and cannot be an exponent-one blocker; it also divides canonical entries U1,U2, so it cannot be an outside-parameter blocker. This does not exclude exponent 3 or higher. Exact proof and bounded audit: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md and gaussian_gcd_signed_channel_audit.py (M-41).


## Three-matching normalizer / dual-Kummer crosslink

The derived-triangle normalizers are the complementary four-cycles of the physical K4, and their pairwise gcds are the three omitted perfect matchings. Their parity rows are \(b+c,a+c,a+b\), so they add no rank to M-22/M-77. Under M-31, the three omitted matchings map to the Kummer support pairs \(\{BG,GD\}\), \(\{0,BD\}\), and \(\{BE,ED\}\), respectively. This is a support-label crosswalk, not simultaneous nonzero Kummer data. See THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.
