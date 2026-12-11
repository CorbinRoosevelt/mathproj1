# M-theorem consolidation: seven overarching theorem families

**Date:** 2026-12-10  
**Canonical snapshot:** `main` (all other branches read-only).  
**Active M-claims:** 7 (M-75–M-81)  
**Preservation:** all 54 original component claims and both intermediate family layers are archived.

## Executive result

A three-stage consolidation has reduced the active M-claim count from **54 to 7** (an 87% reduction), without deleting any original claim record, proof note, or audit script.

- Original component claims M-01–M-54: verbatim archive at `archive/M_CLAIMS_PRECONSOLIDATION_2026-12-10.json`.
- First-pass theorem families M-55–M-66: verbatim registry snapshot at `archive/M_THEOREM_FAMILIES_PRESECOND_CONSOLIDATION_2026-12-10.json`.
- Second-pass theorem families M-67–M-74: verbatim registry snapshot at `archive/M_THEOREM_FAMILIES_PRETHIRD_CONSOLIDATION_2026-12-10.json`.
- The active registry is `research/claims.json`; every old ID is mapped transitively to exactly one active family below.

This is consolidation of logical structure and evidence, not a claim that seven new independent theorems have been proved.

## 1. Active theorem families and transitive component map

| Active ID | Overarching theorem family | Intermediate family IDs | Original component IDs |
|---|---|---|---|
| M-75 | Physical atom / master-tuple support and normalization | M-67 | M-01–M-09, M-14, M-18, M-43 |
| M-76 | Derived-triangle congruent-number and squareclass theorem | M-68 | M-10, M-12, M-13, M-15, M-17, M-20 |
| M-77 | F2 incidence and minimal six-observation decoder | M-69 | M-16, M-19, M-21, M-22 |
| M-78 | Unified odd-prime torsion / genus-five Kummer local fingerprint | M-70 | M-23–M-32, M-34–M-38, M-46 |
| M-79 | Gaussian triangle network and E1 square-factor architecture | M-71, M-72 | M-39–M-42, M-44–M-45, M-47–M-54 |
| M-80 | External edge prime-factor lower bound | M-73 | M-11 |
| M-81 | Gaussian Picard lattice / orbifold-volume consistency check | M-74 | M-33 |

The active family aliases M-67–M-74 are archived. The original component claims M-01–M-54 are assigned exactly once in the transitive map. The metadata audit script checks the two archive layers and source-file coverage.

## 2. The unifying structure

The core discovery is that many lemmas are not independent arithmetic restrictions. They are successive coordinate projections of one prime-local physical state, with a Gaussian-integer global layer:

[
oxed{
	ext{physical atom support}
	o
	ext{torsion index, magnitude, sign}
	o
	ext{genus-five Kummer edge state}
	o
	ext{Gaussian channel/content}
	o
	ext{E1 residual square condition}.
}
]

The F2 matrix results form the finite-dimensional observation/decoder layer over the physical atoms. The Gaussian triangle network is the geometric bridge from the physical lengths to the master-tuple E1 norm.

### Crossed visibility synthesis (M-75–M-79 component composition)

The separate physical, genus-five Kummer, and E1/Gaussian maps have now been composed in `CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md`. The resulting table distinguishes Kummer-visible/E1-invisible states from E1-exclusive/Kummer-zero states, and splits the ordinary atoms u and v by prime support inside or outside the master gcd g. This is a crosslink among the consolidated theorem families, not an eighth independent theorem family. The qB/qC residual orientation and simultaneous three-Gaussian-representation compatibility remain open.

### M-75 — Physical atoms and master-tuple normalization

For primitive Euler bricks, the six pairwise-coprime atoms (u,v,e,q_A,q_B,q_C) are exactly the six pairwise gcds of (A,B,C,D), with the four length-incidence relations. The master-tuple gcd splits and the strict 2-adic gap are compatible normalizations of this same physical data. The one-atom 5-divisibility law and its E1 pullback, the one-partial-coordinate product-only rule, and the odd-prime valuation-gap formula for (N=\operatorname{sf}(ABCD/2)) are additional support projections.

**Important scope distinction:** the atom/trident theorem is for primitive Euler bricks; the product-only and (N) statements require a hypothetical perfect cuboid; the master gcd and 2-adic statements require the standard primitive opposite-parity master tuple. These hypotheses are not silently merged.

### M-76 — Derived triangles and congruent-number squareclasses

The three derived right triangles have gcds (K_A,K_B,K_C) given by the six-atom products and quarter-character orientation determined by the 2-adic ordering of the even edges. The three half-angle parameters satisfy
[
[t_1t_2t_3]=[N]quad	ext{in }mathbb Q^*/mathbb Q^{*2}.
]
In the all-three-odd rank-two T branch, the remaining (prod(1-t_i))-square condition has exact physical and primitive-Euclid reformulations. The opposite-edge squareclass quotient loses one common twist, recovered by the total six-atom class. The external yachi three-class result remains source-inspected, not locally rebuilt.

### M-77 — One F2 observation/decoder theorem

The physical incidence rows, product-only selectors, opposite-edge pairings, and derived-triangle character rows observe the same six atom parity bits. The derived-triangle rows add no rank beyond physical incidence. The joint system has rank six; an explicit six-observation decoder is dimension-minimal. The opposite-edge quotient's common twist is fixed by the total atom class.

This is a reconstruction theorem for formal parity/squareclass data, not a proof that all formal states are realized by cuboids, and not a lift to valuation magnitudes or torsion signs.

### M-78 — Unified torsion and genus-five local fingerprint

For odd (pmid N) in the all-odd rank-two Kummer-T branch, the physical support stratum determines the unique nonunit (t_i), its exact valuation magnitude, and—through the normalized residue character—its sign. The same support state determines at most one of six genus-five pair-sum parity edges. The four elliptic quotient half-points observe that edge on its two incident faces. The unrestricted 12-by-6 Kummer map has rank five and common all-six-edge twist kernel, but is injective on the admissible seven-state local image (zero or one edge).

The Q5 and master-involution examples show both torsion signs occur locally. Thus the support and magnitude data do not determine the sign. A nonzero Kummer image is not forced, so this is not a local Selmer contradiction. None of these branch-specific statements is extended to O-targets or generated rank three.

### M-79 — Gaussian triangle network and E1 factorization

The normalized master/E1 Gaussian integers are physical primitive triangle representations after division by their exact atom gcds. The six atoms normalize the six face/body right triangles; their shared sides form a Gaussian gluing network.

The four signed master gcd channels factor
[
G_+=d_{+-}d_{-+},qquad G_-=d_{++}d_{--}.
]
For q_A primes, the torsion sign selects the Gaussian channel and corresponding E1 square-extraction side. Independently, the E1 norm has the exact Brahmagupta factorization
[
f_1=RL,qquad H=\gcd(R,L)=q_Bq_C.
]
Consequently E1 is equivalent to the two coprime square conditions (R/H=X^2), (L/H=Y^2), or equivalently to
[
H(r^2+s^2)=W_1W_2,qquad Hrs=2abmn
]
for coprime opposite-parity (r,s). The even member has the exact 2-adic valuation recorded in the component proof.

q_B/q_C primes occupy common content, not the (G_\pm) channels. Their Gaussian composition allocation is known, but their residual leading-unit selector remains unresolved. The 13-adic countermodels show that the local six-Gaussian-square conditions do not force a preferred orientation. The side-gluing equations and the two coprime E1 square conditions have not been shown insoluble.

### M-80 — External edge prime-factor lower bound

The inspected yachi Lean project reports the three distinct-prime-factor lower bounds for edges and the odd edge. This remains an external source-inspected theorem, not locally rebuilt.

### M-81 — Independent conditional Picard-lattice check

The determinant-one integral change of basis and conditional orbifold-volume consistency check are unrelated to the cuboid prime-local/E1 chain. The underlying Sato index and uniformization remain unverified.

## 3. The central unresolved arithmetic bottleneck

The consolidation isolates the remaining E1 question more cleanly than the component list did:

- q_A primes: support, torsion sign, signed Gaussian channel, and the side receiving a square-extracted factor are known.
- q_B/q_C primes: exact common content (H=q_Bq_C) and Gaussian composition allocation are known.
- What is not known: whether the *residual* exponents in both coprime factors (R/H) and (L/H) can simultaneously be even under the Master-Hit quartic and the physical Gaussian triangle gluing equations.

The attempted coprime descent is exact but stalls without that coupling. The local q_B/q_C countermodels prevent assuming a universal local orientation sign. The next proof must therefore be global: it must use the master-hit quartic and the shared physical triangle geometry, not only atom support, local residue conditions, or separate factor congruences.

## 4. Research questions after consolidation

1. **Weighted atom-to-genus-five map:** Can endpoint valuation gaps/sums and torsion signs be lifted to full valuations of the six genus-five pair sums, not just parity?
2. **q_B/q_C residual square selector:** Can the normalized physical ratio (lambda_p=(EF/p^h)/(BC/p^h)), with (lambda_p^2-1) a square mod p, be coupled to the Master-Hit quartic to force residual exponent parity on (R/H) or (L/H)?
3. **q_A Gaussian residual parity:** Once the torsion sign selects (G_+) or (G_-), can the remaining conjugate Gaussian-prime contribution be controlled strongly enough to contradict simultaneous squareness?
4. **Gaussian triangle gluing:** Can the six primitive Gaussian triangle representations and shared-side equations be combined with the signed channel table into one compatibility identity?
5. **Unified 2-adic closure:** Can the master 2-adic gap and the E1 coprime-descent even-member valuation be expressed in the same Euclid coordinates without discarding the Master-Hit quartic?
6. **Rank extension:** Which parts of M-78 survive beyond rank-two T, and what new state variables are required for generated rank three?

## 5. Evidence and non-results

- Hand proofs, external source-inspected claims, exact finite audits, local p-adic countermodels, and conditional geometry remain explicitly distinguished in `research/claims.json` and the archives.
- External yachi Lean claims are not locally rebuilt.
- Q5/Q13 examples are local points, not global positive integer cuboids.
- No family proves E1 universally or excludes a perfect cuboid.
- No all-odd rank-two T theorem is silently extended to O-target or rank-three cases.
- The original source notes and scripts are unchanged.

## 6. Reproducibility

Run `python audit_m_theorem_consolidation.py` from the repository root. It checks:
- seven active family claims;
- complete one-to-one coverage of M-67–M-74 in the second-pass archive;
- complete one-to-one coverage of M-01–M-54 in the original archive;
- preservation of all legacy supporting-file references.

This is a metadata/losslessness audit, not a mathematical proof checker.


## Cross-family corollary: Kummer–E1 common-content parity synchronization (2026-12-10)

A new exact corollary composes M-28/M-30–M-31 with M-44/M-48 and M-53. For p|q_B, the genus-five BD edge bit is v_p(q_B) mod 2; for p|q_C, the ED edge bit is v_p(q_C) mod 2. Since H=gcd(R,L)=q_Bq_C, these are exactly v_p(H) mod 2. Under the E1 square condition R/H,L/H squares, both v_p(R) and v_p(L) have that same parity. Without imposing the square condition, the two residual parity defects v_p(R/H), v_p(L/H) measure the discrepancy. This supplies a three-way dictionary q_B: conjugate Gaussian product Z_B ↔ BD Kummer edge ↔ common-content parity, and q_C: direct product Z_C ↔ ED edge ↔ common-content parity. Full proof and scope limits: `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`. This is a corollary within M-78/M-79, not a new family or obstruction.

The diagonal atoms have a useful trichotomy inside M-78/M-79: q_A is the GD Kummer edge plus an exclusive signed (G_+/G_-) channel; q_B is the BD edge plus common content and conjugate composition (Z_B); q_C is the ED edge plus common content and direct composition (Z_C). The q_B/q_C parity synchronization does not extend to q_A: q_A's Kummer bit and torsion sign are independent coordinates. See Section 6 of `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`.


### M-82 component corollary inside M-79: common-content parity closes

For every odd p|H=q_Bq_C, the normalized residual valuations are exactly {0,2(v_p(D)-v_p(q_i))}; if the two summands have unequal valuations, both are zero. This follows from the product-diagonal identity (EF-BC)(EF+BC)=(AD)^2 and the exact physical/master rescaling. Thus q_B/q_C residual parity is automatic, even though the residual side and lambda_p remain undetermined. This is a refinement of M-79, not an eighth overarching family. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.


### M-78/M-79 interface refinement from M-82

The diagonal support-to-torsion index theorem (M-78's component M-25) and the E1 common-content theorem (M-79) now meet exactly at q_B/q_C. In the all-odd rank-two T branch, a q_B/q_C prime p|N has v_p(D)=v_p(q_i), so its normalized E1 residual valuations vanish. At any q_B/q_C prime, including p\nmid N, the general residual pair is {0,2(v_p(D)-v_p(q_i))}. Thus the common-content parity test is automatic, and the only unresolved q_B/q_C datum is which side carries a possibly positive even residual at primes outside N. This does not determine lambda_p or prove E1.


### M-78/M-79 product-triangle support map

In the all-odd rank-two T branch, M-82 composes the exact torsion-index table with the primitive product triangle (AD/K_A,BC/K_A,EF/K_A), K_A=uvq_Bq_C. Every odd p|N divides exactly one of its two legs: AD/K_A precisely when t_1 is selected, and BC/K_A precisely when t_2 or t_3 is selected. For q_B/q_C support this uses v_p(D)=v_p(q_i), forced by M-25 exact-one torsion and M-82's product-diagonal valuation. The primitive hypotenuse is p-unit. This is a support dictionary within M-76/M-78/M-79, not an additional rank obstruction; see QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.


## Three-matching normalizer matrix (cross-family organization)

The three derived-triangle gcd normalizers form the complementary four-cycles of the physical K4; their pairwise gcds recover the three perfect matchings. At F2 level their rows are \(b+c,a+c,a+b\), so they add no rank to M-77. The first normalizer \(K_A=uvq_Bq_C=uvH\) is the one used in M-82's E1 residual-parity theorem; the cyclic normalizers \(K_B,K_C\) are not thereby covered by that E1 valuation statement. This is a structural completion of M-76/M-77/M-79, not an eighth theorem family. See THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.


## Cross-family corollary: three-triangle torsion star code

`THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` composes M-76's three primitive matching triangles with M-78's complete atom-to-torsion-index table and M-82's q_B/q_C valuation equality. For every odd p|N in the all-odd rank-two T branch, exactly one leg in each primitive triangle is divisible by p, and the three selected legs form one vertex-star of the physical K4. The star center is B for t2, C for t3, and A or D for t1 according to the q_A valuation leader. This is a corollary inside the existing seven-family architecture, not an eighth family or a global obstruction.


## Coupled six-Gaussian prime generator: orientation quotient (2026-12-10)

The six primitive Gaussian triangles now have a common split-prime exponent generator (12 exponent coordinates from six normalized hypotenuse valuations and six orientation bits) together with exact physical shared-side equations. On q_A/q_B/q_C support, the M-35 torsion characters are the pairwise body-orientation products rho_1=-sigma_B sigma_C, rho_2=-sigma_A sigma_C, rho_3=-sigma_A sigma_B. The stacked orientation-incidence matrix has rank two and formal common-flip kernel <111>; its rows apply on three mutually exclusive atom-support strata, not simultaneously at one prime. This gives an explicit M-78/M-79 interface, while keeping the M-53 conjugate/direct composition bit and the residual EF/BC selector distinct. The shared-side equations remain nonlinear in Gaussian exponents. Full derivation and algebraic audit: COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md and coupled_six_gaussian_generator_audit.py.


## M-85: cross-triangle factor parity layer

The all-odd rank-two Kummer-T branch now has a prime-local Euclid-factor code: for p|N, the unique nonunit t_i has v_p(C_i)=max(0,-v_p(t_i)), C_i=m_i(m_i+n_i), and the other two factors have odd valuation precisely at unit coordinates t_j=-1 mod p. Since C_1C_2C_3 is square, the two other parities sum to 1 exactly when t_i has negative valuation. On q_A, this reads the M-42 G_+/G_- channel from C_2C_3. It does not yet determine the individual six Gaussian orientations or q_B/q_C composition selectors. See CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md.


## M-86: local weighted-star to Euclid-factor completion

The weighted physical star and the all-odd T half-angle signs now determine, for each odd p|N, the exact Euclid half-factor carrying p in each of the three matching triangles. Triangles 1,2 use the odd-leg factors m-n or m+n when selected and even-leg factors n or m when unit; triangle 3 uses the complementary even/odd roles. This completes local factor incidence but not global simultaneous realization with the Gaussian gluing and E1 square conditions. See WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md.


## Component crosslink M-88 (2026-12-10)

M-88 is a cross-branch corollary inside the existing genus-five/Kummer and K4/Gaussian theorem families, not an eighth overarching family. It identifies the genus-five point as the B-star (v,e,q_B) cover, its six half-Kummer forms as a second K4, and the repeated rank-two three-bit pairwise-sum operator shared abstractly with O2. It does not identify the arithmetic inputs, define the full-five descent, or give a global obstruction. Full statement and audit: GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md.


## Component crosslink M-89 (2026-12-10)

M-89 refines the genus-five/Kummer family by computing the divisors of the six half-Kummer linear forms at the eight rational infinity points. The resulting six weight-one/weight-two character columns are part of the 8-by-8 Hadamard table; the missing weight-three character is the triple-product genus-two quotient and accounts for the last two elliptic factors. The divisors are principal, so this is a geometric organization result rather than a new arithmetic obstruction. See GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md.


## Component crosslink M-90 (2026-12-10)

M-90 completes the five-factor genus-five geometry at the level of rational points: the complementary elliptic factor E_B has an induced point with trivial Kummer image and an explicit half Q_B. The new Kummer input is a triple of weighted sums and again uses H3. This is a component result inside the existing genus-five family, not a reconstruction of the full-five descent or a full Jacobian Selmer computation. See GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md.


## Component crosslink M-91 (2026-12-10)

M-91 derives the affine gluing relation for the fifth elliptic factor's Kummer vector in terms of the other four quotient vectors and a fixed Euclid-triple offset. The combined 15-by-6 observation matrix remains rank 5 with the common all-six twist in its kernel. The fifth factor therefore does not resolve M-29's ambiguity, but supplies a concrete compatibility condition for any genuine five-factor descent. See FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md.


M-91 also composes the fifth-factor map with M-28's sparse local edge image: its rank-two linear part identifies opposite sum-K4 edges in pairs, while M-46's four-quotient map remains injective on the seven admissible local states. This is a deterministic coarsening, not new local discrimination.


## Component crosslinks M-83–M-87 (2026-12-10)

- **M-83 — weighted K4 star reconstruction.** For odd \(p\mid N\), the three normalized legs at the valuation-leading physical vertex have profile \((r+s,|r-s|,|r-s|)\) on a two-vertex atom support, or \((r,r,r)\) on singleton support. The star identifies the supporting atom and recovers both endpoint valuations. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md.
- **M-84 — physical S4 edge representation.** The four square-coordinate labels induce the natural six-edge permutation representation of \(S_4\); the first three M-22 star observations form an invariant quotient block. See S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md.
- **M-85 — Euclid-factor parity.** The selected Kummer-T valuation sign determines the parity of the selected matching-triangle Euclid factor; on q_A it also controls the M-42 Gaussian \(G_+\) channel. See CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md.
- **M-86 — exact selected-leg allocation.** Each matching-derived primitive triangle has exactly one \(p\)-divisible leg; the weighted star and Kummer index/sign determine which Euclid factor carries \(p\). See WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md.
- **M-87 — q_A Gaussian orientation synchronization.** The two Gaussian orientation signs and the two unit half-angle residues have the same product; their common sign is determined up to simultaneous flip, completing the matching-triangle Euclid factors. See QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md.

## Component crosslinks M-92–M-95 (2026-12-10)

- **M-92 — fifth-factor weighted-sum prime support.** Every odd prime dividing either fifth-quotient weighted sum divides the physical B edge or is \(1,7\bmod8\); therefore primes \(3,5\bmod8\) in those sums are confined to the B-star support. See WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md.
- **M-93 — omitted-character opposite-edge pairing.** The six genus-five half-function characters are paired by addition of the omitted triple character; the stabilizer is \(S_4\), and its six-point action is the natural K4 edge action. See GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md.
- **M-94 — shared triangle-incidence factorization.** The physical derived-triangle character map \(T\) and the genus-five fifth-factor map \(\Phi\) both factor through the same K3 vertex-edge incidence matrix \(H\): \(T=HO\), \(\Phi=H\Pi\). Their compressed common-twist kernels agree, but their arithmetic inputs are not identified. See PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md.
- **M-95 — legacy Gaussian twist to physical matching class.** The old twist coordinate \(c_1=[(B+iC)/(D-A)]\) is exactly \([2eq_A]\) or \([eq_A]\), selected by the 2-adic ordering of \(B,C\); it is the physical opposite-edge class \(Z=[eq_A]\) with the Gaussian unit correction. See LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md.


## Component crosslink M-96 (2026-12-10)

For \(p=3,5\), the legacy twist support window from M-95 is \(\{e,q_A\}\), while M-92 forces any such prime dividing a fifth-factor weighted sum \(VE\pm UG\) to divide \(B\), whose atom window is \(\{v,e,q_B\}\). Their intersection is only \(e=\gcd(B,C)\). At \(p=5\), M-75's unique-atom theorem gives the full six-atom possibility table; at \(p=3\), q-atoms are units. This is support localization only, not a local obstruction. See LEGACY_TWIST_FIFTH_FACTOR_3_5_SUPPORT_INTERSECTION_2026-12-10.md.


## Component crosslinks M-97–M-98 (2026-12-10)

- **M-97 — full legacy twist dictionary.** The older Gaussian twist triple is \((c_1,c_2,c_3)=(2^\epsilon Z,Y,X)\), where \(X=[uq_B]\), \(Y=[vq_C]\), \(Z=[eq_A]\), and \(\epsilon=1\) iff \(v_2(B)<v_2(C)\). The proof uses the two Gaussian norm-square identities for \(s^2\pm1\) and prime-by-prime gcd valuations. See LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md.
- **M-98 — B-star transversal.** For \(p=5\), M-92 and M-75 give the B-star support \(\{v,e,q_B\}\); it intersects the three M-97 twist pairings \(\{e,q_A\},\{v,q_C\},\{u,q_B\}\) in \(\{e\},\{v\},\{q_B\}\), one atom per matching. At \(p=3\), the possible shared channels are \(c_1/e\) and \(c_2/v\), while \(c_3\) is excluded. See LEGACY_TWIST_BSTAR_OPPOSITE_MATCHING_TRANSVERSAL_2026-12-10.md.

## Component crosslink M-99 (2026-12-10)

M-94's physical derived-triangle map \(T=HO\) and genus-five fifth-factor map \(\Phi=H\Pi\) share the same \(K_3\) incidence operator \(H\). M-97 gives the legacy twist chart \((X,Y,Z)=(c_3,c_2,2^\epsilon c_1)\). Thus the old \(Q(i)\) twist triple is a third coordinate chart on the common matching-character interface; the precompressions and covering curves remain distinct. See LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md.


The product is \([c_1c_2c_3]=[2^\epsilon XYZ]\), so after the known 2-adic correction the legacy twist triple also supplies the total-product normalizer for the diagonal common-twist kernel of the pairwise-product quotient.


The matrix \(H\) is exactly the additive \(\mathbb F_2\) matrix of M-20's pairwise-product quotient \((X,Y,Z)\mapsto(XY,YZ,XZ)\), including its diagonal common-twist kernel. The common K3 interface is therefore the same operator as the opposite-edge squareclass quotient.


## Component crosslink M-100 (2026-12-10)

The quarter-character square/twice-square rules combine with M-97 to give
\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3),\qquad
[W_AW_BW_C]=[2].
\]
The 2-adic branch cancels, leaving a fixed factor 2 in the middle coordinate. After removing it, the triple is exactly the M-20 \(K_3\) pairwise-product map; the total twist product fixes the common-twist ambiguity. See LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md.


## Component crosslink M-101 (2026-12-10)

The cuboid identity \((D-A)(D+A)=B^2+C^2\) gives
\[
s=\frac{B+iC}{D-A}=\frac{A+D}{B-iC}=\xi.
\]
Hence the modular \(X(8)\) twist classes are \((d_1,d_2,d_3)=(2c_1,c_3,c_2)=(2^{1+\epsilon}Z,X,Y)\). This directly assigns the three modular twist classes to the physical opposite-edge matching classes, without identifying the legacy and modular covering curves. See LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md.


## Component crosslink M-102 (2026-12-10)

For \(p=5\) dividing a fifth-factor weighted sum, M-92 and M-75 place the unique atom in \(\{e,q_B,v\}\), selecting \(d_1,d_2,d_3\) respectively; M-100 then places the prime in exactly two quarter-character \(W\)-classes. At \(p=3\), only the \(d_1/e\) and \(d_3/v\) overlap channels remain. These are conditional support intersections, not obstructions. See LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md.


## Component crosslink M-103 (2026-12-10)

If 5 divides a fifth-factor weighted sum, the unique atom lies in \(\{e,q_B,v\}\), so the E1 support patterns reduce to \(000,010,111\). At 3, the three E1 normalization gcds have equal valuation because the q-atoms are 3-units. See LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md.


## M-107–M-111 global constraint crosslinks

- **M-107:** odd total valuation of the product of the six normalized matching-triangle legs at every odd prime of (N); a scalar corollary of M-83.
- **M-108:** conditional (omega(N_{\rm odd})\ge4) from M-80 edge-prime incidences and primitivity.
- **M-109:** conditional classification of the four-prime equality case; it forces a prime-power body diagonal.
- **M-110:** conditional (omega(N_{\rm odd})\ge5) by composing M-108/M-109 with Korec 1992, Theorem 5.1.
- **M-111:** orientation-sensitive inert-prime parity in the fifth elliptic half, with parity (1_{C>A}).

The exact statements, scope limits, and audits are in ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md, FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md, FOUR_PRIME_EQUALITY_RIGIDITY_2026-12-10.md, FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md, and EXCEPTIONAL_WEIGHTED_SUM_INERT_PRIME_CONSTRAINT_2026-12-10.md. These do not establish nonexistence; M-108–M-110 remain conditional on external M-80.



## M-114 component theorem crosslink

M-114 compresses the six M-83 normalized-leg valuations into four incident-star products
\[
Q_X=\prod_{Y\ne X}L_{XY}.
\]
For each odd \(p\mid N_{\rm odd}\), their valuation profile is \((3r,r,r,r)\) for singleton support at leader \(X\), or \((3r-s,r+s,r-s,r-s)\) for atom support \(\{X,Y\}\) with leader \(X\). The unique maximum and second level recover the two support vertices; the levels recover the exact positive endpoint valuations. All four valuations are positive odd, hence N_odd divides gcd(Q_A,Q_B,Q_C,Q_D). This is a four-coordinate injective decoder on the admissible local valuation states, not a new Kummer obstruction. See [FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md](FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md) and [its bounded audit](four_star_product_valuation_audit.py).


## E1 parameter-product gcd corollary (within M-79)

The new exact cross-content law is
\[
S^2=f_1,\qquad \boxed{\gcd(S,abmn)=q_Bq_C}
\]
for every hypothetical perfect cuboid in the standard master tuple. It follows because
\[
S^2+(V_1V_2)^2=(W_1W_2)^2,
\quad \gcd(W_1W_2,V_1V_2)=q_Bq_C,
\quad V_1V_2=4abmn.
\]
Thus the q_B/q_C atoms are exactly the prime-power common content of S and the four Euclid parameters. Alongside M-39/M-40's (gcd(S,U_1U_2)=gq_A), this gives a two-channel exact gcd fingerprint for the E1 square root. This is a derived corollary within M-79, **not** an eighth active theorem family and not an independent obstruction. See [the theorem note](E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md) and [its exact audit](e1_parameter_product_gcd_audit.py).
