The fixed-ratio problem is exactly equivalent to the primitive integer system
\(a^2+b^2=H^2\), \(M^2=3721a^2+121b^2\), \(N^2=121a^2+3721b^2\).
A local residue calculation forces \(399\mid ab\). This auxiliary fixed-ratio node has no dependency on the universal E1 line and is not closed: the simultaneous-square system remains open. See M215_FIXED_11_61_EDGE_RATIO_REDUCTION_2026-12-16.md.

## M-214 — fixed 7/25 ratio candidate

The rational geometry reduces the problem to \(R,S\in E(\mathbb Q)\), where
\(E:Y^2=X(X-49)(X+625)\), \(x(R)>2800/9\), and
\(x(S)=-175(x(R)+175)/(x(R)-175)\). If the reported Magma full-MW certificate
is reproduced, \(E(\mathbb Q)=\mathbb Z(-175,4200)\oplus(\mathbb Z/2)^2\).
CPS height bounds force unequal generator indices into \([-8,8]\); the
equal-absolute-index torsion translates are excluded algebraically. The exact
finite rational audit finds no admissible pair. Evidence status remains
not_independently_verified until the Magma group computation is replayed.
See M214_FIXED_7_25_EDGE_RATIO_IMPOSSIBILITY_2026-12-14.md and the two
companion scripts.

## M-211 — fixed 4/5 ratio exclusion

A hypothetical primitive cuboid with a/d=4/5 gives two primitive Pythagorean triples with common hypotenuse k:
C²+(5U)²=k² and v²+(3U)²=k². Euclid parametrization in the two parity cases gives q²=25p⁴+14p²+25 with p>1. The quartic maps to E: w²=x(x−64)(x+36). A hand two-isogeny descent proves rank(E/Q)=0; finite-field reductions bound torsion and the complete rational-point list excludes p>1. Thus the fixed ratio is impossible. This node has no dependency on the universal E1 line and does not settle the unrestricted conjecture. Full proof: M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md.

## M-204 — two-rotation genus-five fibration

The normalized master/E1 square conditions give \(C_r\) (genus five) and its genus-two quotient \(D_r\). The degree-two map \(D_r\to E_r\) lands on a Legendre elliptic surface with six \(I_4\) fibers, hence geometric rank zero. Exact torsion and preimage analysis proves \(D_r(\mathbb Q(r))\) consists of six degenerate points; therefore \(C_r\) has no nondegenerate function-field section. Kani--Rosen decomposition gives generic Jacobian ranks 1 over \(\mathbb Q(r)\), 4 over \(\overline{\mathbb Q}(r)\). This is a function-field statement only; specializations may have rank jumps. See TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md and scripts/two_rotation_finite_field_audit.py.



## M-200 — negative twist Sha activation at c=161/289

The actual Peschmann quartic quotient Jacobian F₁ and its 2-isogenous target F₂ have rank one and Sha[2]=0. Their common -1 twist is the M-199 pair E,J, rank zero with Sha(E)[2∞] ≅ (Z/2)^2 and 2Sha(J)[4]=Sha(J)[2] ≅ (Z/2)^2. The companion-code model is a separate -15 twist of F₁; see M-201. Exact models and PARI outputs are in M200_PESCHMANN_S4_QUADRATIC_TWIST_SHA_ACTIVATION_2026-12-13.md; audit run 49181578578.

## M-197 — order-four Sha class from PARI's 2-descent invariant

M-196 constructs a nonzero alpha in Sha(J)[2]. PARI's exact ellrank
output on J has third entry s=0; the PARI manual identifies s with the
F_2-rank of Sha(J)[2]/2Sha(J)[4]. Hence alpha=2 beta for some beta
killed by 4, and beta has exact order 4. The PARI rank interval [0,2]
is not used for the rank-zero claim, which follows by isogeny to E_A''.
Exact descent log: workflow run 49162692995. Proof: M197_D2_ORDER_FOUR_SHA_FROM_PARIS_DESCENT_2026-12-13.md.

## M-196 — nontrivial Sha class from the d=2 covering

M-195 proves the d=2 genus-one covering has no rational point. Explicit
local witnesses at 2,3,5,7,23 and R, together with good reduction and
the Hasse bound at every other prime, prove it is everywhere locally
soluble. Its Jacobian is Y^2=X^3+3448X^2+4477456X; the degree-two
rational divisor at infinity forces the torsor class to have order 2.
Thus it gives a nonzero element of Sha(J/Q)[2]. This is a statement
about this Jacobian and covering, not a perfect-cuboid conclusion.
Exact proof: M196_D2_EVERYWHERE_LOCAL_TORSOR_SHA2_2026-12-13.md.

## M-195 — d=2 covering closure

The parent Peschmann s=4 reduction maps every rational point on the d=2
covering to coprime integers a,b and the quartic
\(s^2=72a^4+289a^2b^2+200b^4\), with 3 not dividing b.
M-195 factors this quartic into coprime positive integers
\(9a^2+8b^2\) and \(8a^2+25b^2\): their gcd divides 161, while
quadratic-nonresidue checks modulo 7 and 23 exclude both prime divisors.
Each factor would be a square. If 3 does not divide b, the first factor
is 2 modulo 3; if 3 divides b, coprimality makes the second factor 2
modulo 3. Thus the quartic is impossible without any mod-3 hypothesis.
Thus the d=2 covering has no rational points. This does not by itself
settle the remaining descent classes, the full rank problem, or the
perfect-cuboid conjecture. Exact proof: M195_D2_COPRIME_FACTOR_SPLIT_QUARTIC_OBSTRUCTION_2026-12-13.md.

## M-187: exceptional common-prime Jacobi condition

M-183/M-185/M-186 compute every odd local Hilbert contribution for (γ,θ). The only apparent correction is at p|Q,R with vₚ(Q)<vₚ(N), but E1 forces vₚ(Q)=vₚ(R) even there. Thus the correction is termwise 1 and the full Hilbert product cancels to the known mod-8 identity on all strata. This pairing is exhausted and yields no new obstruction. Exact proof: E1_EXCEPTIONAL_COMMON_PRIME_JACOBI_PRODUCT_CONDITION_2026-12-11.md.

## M-186: common-prime Hilbert symbol formula

M-183's p-adic leading-unit conditions determine the Hilbert-symbol product at every odd p|NQ. With s=vₚ(Q), e=vₚ(N), the contribution is 1 for p|R and s<e, and otherwise (H/W₁|p)^s. By M-187, the exceptional case has even s by E1, so the full product including M-184's dyadic and q|H terms cancels to the known mod-8 identity. Exact proof: E1_COMMON_PRIME_HILBERT_SYMBOL_LEADING_UNIT_FORMULA_2026-12-11.md.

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

## M-184: dyadic Hilbert reciprocity cancellation on the coprime stratum

Under E1 and gcd(N,Q)=1, the Hilbert product for γ=α/((1+√2)H) and θ=W₂−V₂√2 gives 1=(2/W₂)(−N/H)(HW₁/Q). Quadratic reciprocity, (NQ/H)=(2/H), and E1's W₁W₂/H≡1 mod8 reduce it to the already-known H≡1 mod4. This route gives no new obstruction in the coprime stratum; common prime ideals and their leading units remain open. Exact proof: E1_DYADIC_HILBERT_RECIPROCITY_COPRIME_STRATUM_CANCELLATION_2026-12-11.md.

## M-183: all-prime local square conditions for the E1 roots

M-183 extends M-181 to every odd prime p|N. The prime support is p≡1 or 7 mod8 and p∤H. For p∤Q=a⁴+b⁴, both normalized roots are units and E1 requires both Legendre symbols +1. For p|Q, p≡1 mod8, exactly one root is divisible, and the other is congruent to 2W₁W₂/H; E1 forces the unit-root residue condition and the full p-adic square condition on the divisible root. Bounds 100/150/200: 266/270, 454/462, and 683/698 Master-Hits fail; 4/8/15 pass, and none of the Master-Hits through bound 200 satisfies both global E1 square conditions. The same proof identifies the fundamental unit ε=1+√2: at every prime ideal 𝔭|θ disjoint from α, E1 forces (α/𝔭)=(εH/𝔭), and multiplying gives a Jacobi-symbol identity on the non-common part of (θ). Exact proof: E1_ALL_PRIME_ROOT_LOCAL_SQUARE_OBSTRUCTION_2026-12-11.md. Script: e1_all_prime_root_square_sieve.py.

## M-182: inert-prime fifth-Kummer affine parity crosswalk

Under E1, for p≡7 mod8 dividing V₂²−U₂², the local valuation parity of δ_B is (e,e,0) iff κ=σ, and zero otherwise. M-91's affine four-quotient formula predicts exactly the same vector from the six sum-edge parities; M-180's primewise K± selector is therefore the affine image of the old quotient state, not an independent Kummer rank. This closes the parity-level crosswalk but leaves the M-181 unit-character bridge unresolved. Exact proof: E1_INERT_PRIME_FIFTH_KUMMER_AFFINE_PARITY_CROSSWALK_2026-12-11.md.

## M-181: inert-prime local square conditions on the E1 roots

For every p≡7 mod8 dividing N=V₂²−U₂², one has p∤H R L. Therefore E1 requires both normalized Brahmagupta factors R/H,L/H to be quadratic residues modulo p; a weaker corollary is (a⁴+b⁴|p)=1. The local condition is expressible as a residue symbol in Q(√2) at the prime ideal selected by W₂−V₂√2. These inert primes are disjoint from M-128's Smith resonance divisor J and M-145's four root-labelled overlaps because those divisors are supported in H. Under E1, M-178 forces p∤T and p∤D; M-117 then gives an empty body-Gaussian activation mask. Exact proof: E1_INERT_PRIME_LOCAL_ROOT_RESIDUE_OBSTRUCTION_2026-12-11.md. The exact bound-100/150 audit eliminates 250/264 and 424/452 Master-Hits with inert support, respectively; 14/28 pass locally.; no universal exclusion is claimed. Reproducible code: e1_inert_prime_local_square_sieve.py.

## M-180: inert-prime routing into the fifth-half weighted pair

For every odd p|U²−V² with p∤EG, write U≡κV and E≡−σG. Exactly one K±=VE±UG is divisible: K+ iff κ=σ, otherwise K−, with v_p(K_sel)=2v_p(B)+v_p(U²−V²). For p≡7 mod8, primitiveness forces p∤EG, so every inert prime in M-111's exceptional factor is covered. Summing gives Σ_{p≡7}v_p(K_sel(p))≡1_{C>A} mod2. This upgrades M-111's aggregate product parity to a primewise signed allocation, but still supplies no link to the E1 roots and no E1 proof. Full proof: SINGLETON_B_TO_FIFTH_HALF_WEIGHTED_SIGN_ROUTING_THEOREM_2026-12-11.md.

## M-179: universal physical-atom squareclasses in genus-five half-Kummer data

The five primitive right triangles (A,B,E), (B,C,G), (B,F,D), (C,E,D), (A,G,D) imply [B+E]=[v], [B+G]=[e] or [2e], [B+D]=[q_B], [E+D]=[2q_C], [G+D]=[q_A]. Therefore the first five coordinates of the M-27 half-Kummer sum graph are universally fixed at every odd prime; only [E+G] is an extra squareclass. This extends M-77/M-78 beyond their all-odd rank-two T-branch scope.

The balanced-atom routing is complementary: v,x_E gives the BE Kummer edge and one secondary Euclid factor; e,x_G gives the BG Kummer edge but no secondary factor; u,x_F gives one secondary factor but zero parity on all six half-Kummer edges. For u,x_F, F^2=A^2+C^2 with v_p(A)=v_p(C)=c and v_p(F)=c+alpha implies v_p(A^2-C^2)=2c; hence (E+G)(E-G)=A^2-C^2 makes the exceptional E+G valuation either 0 or 2c, always even. This is not an obstruction: the general exceptional [E+G] class and global Selmer/height compatibility remain open. Full proof: UNIVERSAL_PHYSICAL_ATOM_SQUARECLASSES_GENUS_FIVE_HALF_KUMMER_2026-12-11.md.

## Cross-theorem scan — area versus hypotenuse subset-gcd spectra

M-140 compresses the nine-hypotenuse energies into (R,Delta). The nine-area energies instead obey the threshold-count formula (v_p(\mathfrak E_k)=\sum_t\binom{N_p(t)}k), with the full local profile required: the two ordinary-atom profiles ((r,s)=(2,1),(4,1)) have the same (v_p(\Gamma)=1) but pair-energy exponents 39 and 69. Thus the apparent two-invariant duality is false; the exact asymmetry and its duplicate-detection boundary are recorded in MAIN_BRANCH_AREA_HYPOTENUSE_GCD_SPECTRUM_ASYMMETRY_AUDIT_2026-12-11.md. No new M-number or E1 consequence.

## M-176: balanced-prime cross-energy versus E1-root blindness

M-164 routes a balanced prime p|v,x_E outside N_odd: the six-leg valuation is 2c, both E1 roots are p-units, and exactly one secondary Euclid factor r'-s' or r'+s' has valuation c. M-171 gives the 81-entry correction exponent beta_p=12 min(c,alpha)+3 min(2c,alpha). Hence beta_p is odd exactly when alpha is odd and alpha<=2c. The cross-energy therefore detects a squareclass contribution that the E1 roots do not. This is a conditional local crosswalk, not a global obstruction. Full derivation: BALANCED_PRIME_CROSS_ENERGY_E1_ROOT_BLINDNESS_CROSSWALK_2026-12-11.md.

## Cross-theorem: M-139/M-140 convert M-159 into M-172 by an exact square

Let \(\Pi_A,\Pi_H,\Pi_{18}=\Pi_A\Pi_H\) be the nine-area, nine-hypotenuse, and eighteen-object products, and let \(\mathfrak G_3\) be the three-fold gcd energy of the nine hypotenuses. M-139/M-140 give \(\Pi_H=(DZ)^3\) and \(\mathfrak G_3=DZ R^8\Delta^2\), hence \(\Pi_{18}/(\Pi_A\mathfrak G_3)=(DZ/(R^4\Delta))^2\). Thus M-159's \(P\Pi_A\mathfrak G_3=2(DEFGWR^4\Delta)^2\) transfers exactly to M-172's \(\Pi_{18}=2P(D^2Z^2W)^2\), using \(EFG=PZ\). This is a missing dependency/redundancy edge, not an independent theorem. Full derivation and literature boundary: EIGHTEEN_PRODUCT_THREEFOLD_HYPOTENUSE_ENERGY_EXACT_REDUNDANCY_2026-12-11.md.

## Singleton-B odd-character p-adic family: one-prime exclusion fails

Added [SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md](../SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md). For every p ≡ ±1 (mod 8), (A,B,C)=(2,p,2(1+p)) gives four radicands E²,F²,G²,D² whose residues are 4,4,8,8, all nonzero squares mod p. Hensel gives all four roots in Q_p. With E ≡ 2 and G ≡ −2, p divides only B among A,B,C,D and v_p(E+G)=v_p(A²−C²)=1. Thus singleton-B eta_B=1 is locally compatible even with the body-diagonal square. No global integral realization or Selmer conclusion is claimed; the remaining problem is genuinely global.

## Singleton-B correlated-halves character: exact detection, no global exclusion

Added [SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md](../SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md). The physical identity (E+G)(E-G)=(A-C)(A+C) refines eta_B: if p|E+G in singleton-B support, then E-G is a p-unit and v_p(E+G)=v_p(A-C)+v_p(A+C), with at most one A±C factor divisible by odd p. The four quotient halves map eta_B=1 to the unique two-face Kummer signature on Q_UV and Q_Sigma. M-46 shows this state is distinguishable on the sparse local image. This does not force the state to vanish: the incidence matrix admits it, and a global simultaneous Selmer/height relation is still missing. Literature supports fiberwise correlated Kummer/height methods, not a uniform parity theorem for this character.

## Cross-theorem: M-175 quotient does not supply M-166's missing singleton-B Kummer bit

M-166's singleton-B local row has zero parity on all six physical gcd atoms but retains eta_B=v_p(E+G) mod 2 in the fourth second-K4 sum coordinate. M-175's [L6/Pi_A]=[NPDZ] quotient has parity 1 on singleton-edge support, including singleton B, independently of eta_B. Therefore the augmented input (six atom parities, M-175 quotient parity) is the same for both eta_B alternatives, while the Kummer sum vector differs. No decoder—linear or nonlinear—depending only on these seven bits can recover the six sum parities on the full local table. This is a local-data statement only; the global perfect-cuboid equations may still constrain eta_B. Full audit: M175_M166_AUGMENTED_ATOM_TO_KUMMER_NO_GO_AUDIT_2026-12-11.md.

## Cross-theorem: M-87 local twist has a global two-factor selector

Set \(N_1=ED,M_1=EG+AC,N_2=FD,M_2=FG+AB\), \(g_j=\gcd(N_j,M_j)\), \(X_j=(N_j-M_j)/g_j\), \(Y_j=(N_j+M_j)/g_j\). For each odd p in M-87's q_A/Kummer-T scope, the two normalized ratios equal \(\tau_p=\pm1\). Hence \(\tau_p=+1\) exactly when p divides both \(X_1,X_2\), and \(\tau_p=-1\) exactly when p divides both \(Y_1,Y_2\). Thus \(C_+=\gcd(X_1,X_2)\) and \(C_-=\gcd(Y_1,Y_2)\) are fixed global selector factors, with \(\gcd(C_+,C_-)\mid2\). This gives a global gluing law for the local signs but not a single quadratic character. Full proof: M87_GLOBAL_TWIST_TWO_FACTOR_SELECTOR_2026-12-11.md.

## Cross-theorem scan: M-87 local half-angle twist and the K3 diagonal kernel

For (pmid q_A) in the M-87 branch, write (g_2,g_3,t) for the bits of the two Gaussian orientations and (	au_p), and (r_2,r_3) for the half-angle unit residues. M-87 gives (r_2=g_2+t, r_3=g_3+t); M-42 gives (ho_1=g_2+g_3). Hence ((ho_1,r_2,r_3)^T=H_3(g_2,g_3,t)^T), with the same rank-two K3 pairwise-sum matrix and diagonal kernel as M-20/M-94. This proves a local K3 coordinate completion, not equality of (	au_p) with M-91's global genus-five all-six twist. M-94's arithmetic-input caveat remains decisive: no map from the six genus-five sum-form squareclasses to the normalized p-adic ratios defining (	au_p) is known. Full scan: M87_K3_COMMON_TWIST_COMPLETION_CROSSWALK_2026-12-11.md.

## Cross-theorem scan: K3 common twist versus M-126 determinant bit

There is no dependency arrow from the M-20 H3 quotient to the M-126 determinant parity: for \(r,s,t\) odd and \(r=1+2a,s=1+2b,t=1+2c\), the normalized determinant bit is \(ab+ac+bc\), which changes on H3's kernel vector \((1,1,1)\). The stacked map \((H_3;1,1,1)\) has rank three, so a normalizing sum bit would suffice abstractly. The repository does not identify that sum bit with M-97/M-100's arithmetic total-twist normalizer. Audit: `K3_COMMON_TWIST_VERSUS_CROSS_GCD_DETERMINANT_BIT_AUDIT_2026-12-11.md`.

## Scan audit: balanced-prime extension already present

The candidate local formula \(v_p(\Pi_{18})=7c+4\alpha\) at \(p\mid v,x_E\) (cyclically \(u,x_F\), \(e,x_G\)) is already derived in §4 of CROSS_GCD_ENERGY_EIGHTEEN_NETWORK_SQUARECLASS_CROSSWALK_2026-12-11.md from M-171's area and hypotenuse valuation vectors. This scan adds no dependency theorem; it records that the apparent gap is closed and that the M-172 domain is intentionally \(N_{\rm odd}\). Audit: BALANCED_EIGHTEEN_TRIANGLE_GAP_FALSE_POSITIVE_AUDIT_2026-12-11.md.

## Cross-theorem: balanced-prime extension of the eighteen-triangle valuation law

M-142 gives the nine-area product and M-171 gives the balanced ordinary-atom local vectors. At \(p\mid v,x_E\), with \(v_p(A)=v_p(B)=c\) and \(\alpha=v_p(x_E)>0\), the nine area valuations are \((0,c,c,c,c,c+\alpha,0,0,2c)\), summing to \(7c+\alpha\). The only nonzero hypotenuse valuations are \(\alpha\) on \(F_C,h_A,h_B\), summing to \(3\alpha\). Thus \(v_p(\Pi_{18})=7c+4\alpha\); cyclically for \((u,x_F)\) and \((e,x_G)\). If \(\alpha=0\), the value is \(7c\). These balanced primes are outside \(N_{\rm odd}\), so this neither contradicts nor extends M-172's stated theorem without a correction term. M-171's 81-entry cross-gcd correction is a different quantity and must not be conflated with \(4\alpha\). Full derivation: BALANCED_SUPPORT_EXTENSION_EIGHTEEN_TRIANGLE_VALUATION_CROSSWALK_2026-12-11.md.

## M-173: six-leg / eighteen-triangle quotient and valuation-leader parity

M-161 gives [L6/Pi_H]=[2NDZ]. M-142 gives Pi_A=2DEFGW², and M-139 gives EFG=PZ. Therefore [L6/(Pi_A Pi_H)]=[NP]. For odd p|N_odd, M-75 says support is singleton or one physical atom; in the singleton case p∤P and its valuation is odd, while on a two-coordinate atom with endpoint valuations r,s, v_p(P)=min(r,s) and r+s is odd. Hence v_p(L6/Pi18)≡1+v_p(P)≡max endpoint valuation mod 2. This recovers the parity of M-83's unique valuation leader from the quotient of the early six-leg and later eighteen-triangle networks. It is exact but not an obstruction: parity does not identify the leader vertex, and no primes outside N_odd are controlled. Full proof: SIX_LEG_EIGHTEEN_TRIANGLE_VALUATION_LEADER_QUOTIENT_THEOREM_2026-12-11.md.

## M-172: eighteen-triangle aggregate valuation and squareclass

M-142 gives the nine-area product `Pi_A=2DEFG W²`; M-121/M-139 give the nine-hypotenuse product `Pi_H=(DZ)³`. Multiplication yields `Pi_A Pi_H=2EFGZ(D²ZW)²`. For `p|N_odd`, combine M-167's area valuation with M-163's hypotenuse valuation: singleton edge gives `6t+0`, ordinary edge atom gives `6 max(r,s)+min(r,s)+0`, singleton D gives `3d+3d`, and diagonal atom XD gives `(6a-2d)+3d=6a+d` if `a>d`, or `(a+3d)+3d=a+6d` if `d>a`. Thus the uniform two-endpoint law is `6 max(r,s)+min(r,s)`, and its parity is `min(r,s)`. Singleton support has even aggregate valuation. This is an exact hand-proved cross-network synthesis, not an E1 or nonexistence result. Full proof/literature boundary: `EIGHTEEN_TRIANGLE_AGGREGATE_VALUATION_AND_SQUARECLASS_THEOREM_2026-12-11.md`.

## Cross-theorem: pairwise distinct orientation congruent-number classes

The external Beauville classes (mu_1,mu_2,mu_3) are pairwise distinct. Their pairwise products are the odd squarefree parts of the M-76 normalizers:
[
mu_2mu_3\leftrightarrow K_A=uvq_Bq_C,\quad
mu_1mu_3\leftrightarrow K_B=veq_Aq_C,\quad
mu_1mu_2\leftrightarrow K_C=ueq_Aq_B.
]
Yachi's source-inspected Lean results prove each pairwise product is nontrivial; M-76's product identity makes the three K_i the three nonzero classes of their rank-two plane. M-100's fixed quarter-character dictionary transfers this to (W_A,W_B,W_C): W_A has class K_A, and exactly one of W_B,W_C has an extra factor 2, determined by the strict ordering of v_2(B),v_2(C). Since [2] is outside the normalizer plane (the odd parts of K_B,K_C are nontrivial), the three [W_i] are nontrivial and pairwise distinct; their product is [2]. The external CongruentCharacters theorem makes each W_i congruent. Full proof and literature boundary: THREE_CONGRUENT_CLASS_PAIRWISE_DISTINCTNESS_CROSSWALK_2026-12-11.md. This is a cross-theorem necessary condition already implicit in the external Lean source, not a new obstruction.

## M-167: nine-area / physical-support complement

M-142 gives the nine primitive area coordinates; M-75 gives the exhaustive six-atom support types; M-107 identifies the odd squarefree physical support and its odd total matching-leg valuation; M-163 says the nine-hypotenuse product meets that support exactly in rad(D). For each support type, direct valuation of the M-142 area formulas gives a positive product valuation: 6a for singleton-edge support; 6 max(r,s)+min(r,s) for an ordinary edge atom when r+s is odd; 3d for singleton-D; and 6a-2d or a+3d on diagonal atom XD according as a>d or d>a. Thus gcd(N_odd, product of nine areas)=N_odd, and the area/hypotenuse support partition is exact. The balanced ordinary-edge case r=s is excluded from N_odd because r+s is even; this avoids the M-153 balanced-prime caveat. No E1 or cuboid obstruction follows. Full proof: NINE_AREA_PHYSICAL_SUPPORT_COMPLEMENT_THEOREM_2026-12-11.md.

## Cross-theorem: M-75 / M-80 / M-110 six-atom odd-prime budget

Let A be the odd edge and B,C the even edges. M-75 gives pairwise-coprime atoms with A divisible by u v q_A, B by v e q_B, and C by u e q_C. M-80 gives odd-prime counts at least 3,2,2 on A,B,C. Adding the three incidence inequalities yields
\[
2\omega_o(uve)+\omega_o(q_Aq_Bq_C)\ge7,
\]
so the six atoms contain at least four distinct odd primes. The bound is sharp for the incidence inequalities, not known to be attained by a cuboid. Since M-110 gives \(\omega(N_{\rm odd})\ge5\), the boundary case of exactly four atom primes forces at least one N-odd prime outside all six atoms; M-75's support dichotomy makes it a singleton-support prime. This does not force a singleton when the atom support has at least five primes. Full proof and literature boundary: SIX_ATOM_ODD_PRIME_BUDGET_CROSS_THEOREM_2026-12-11.md.

## M-166: atom-to-sum Kummer map no-go

M-27/M-29 define the six sum-form squareclasses and the rank-five four-quotient Kummer observation map. M-28's local table shows that a singleton-B prime has zero parity in all six physical gcd atoms, but the exceptional E+G sum parity is the unresolved bit eta_B. Therefore no uniform primewise F2-linear map from atom parity to sum parity can cover the full local table if eta_B=1 is admitted. The other nonzero rows also require endpoint-minimum valuation parity. This rules out an atom-only linear decoder at the level of the local data, not every possible global arithmetic correspondence; global realizability of eta_B=1 is not established. Full note: ATOM_TO_SUM_KUMMER_MAP_NO_GO_2026-12-11.md.

## M-165: K3/K4 common-twist operator crosswalk

M-20/M-100 use the three-bit pairwise-product operator H3, with diagonal kernel (1,1,1). M-78/M-29 stack the same facewise operator over the six edges of the second K4, giving rank five and the all-six diagonal kernel; the three-bit kernel is its restriction to a face. This is an exact F2 operator identity, not an identification of the arithmetic inputs. M-77's six-atom decoder has rank six and acts on different physical coordinates, so it cannot supply the missing M-78 Kummer bit. M-160's nontrivial six-atom squareclass is not identified with that Kummer kernel. Targeted literature search found no published cuboid-specific arithmetic comparison. Full audit: K3_K4_COMMON_TWIST_CROSSWALK_2026-12-11.md.

## M-163: exact six-leg / nine-hypotenuse support intersection

M-107 gives (\gcd(N_{\rm odd},\mathcal L_6)=N_{\rm odd}). M-116/M-119 give (\gcd(N_{\rm odd},Z)=1), while (q_X\mid D). Hence if (p\mid N_{\rm odd}) but (p\nmid D), then (p) divides none of the face, body, or matching primitive hypotenuses. If (p\mid D), M-139 gives (prod\mathcal H_9=(DZ)^3) and (\gcd(D,Z)=1), so its valuation is exactly (3v_p(D)). Therefore (\gcd(N_{\rm odd},\prod\mathcal H_9)=\operatorname{rad}(D)). This is a direct cross-family support theorem; it does not add a cuboid obstruction. Full note: SIX_LEG_NINE_HYPOTENUSE_SUPPORT_INTERSECTION_THEOREM_2026-12-11.md.

## M-162: congruent-number product versus six-leg / nine-hypotenuse quotient

M-76 gives [t1 t2 t3]=[N]. M-161 gives [L6/prod(H9)]=[2NDZ]. Dividing yields [L6/(prod(H9)t1t2t3)]=[2DZ]. Since D and Z are odd, v2(2DZ)=1, so this class is nontrivial and the two compared squareclasses are always distinct. The odd component [DZ] is not shown constant. This is an exact early/late cross-family synthesis, not a cuboid obstruction. Full note: CONGRUENT_PRODUCT_SIX_LEG_NINE_HYPOTENUSE_SQUARECLASS_SEPARATION_2026-12-11.md.

## M-160: M-100 quarter-character class to M-159 nine-network class

M-100 proves [W_AW_BW_C]=[2]. M-159 proves [P Pi_A G_3]=[2]. Dividing gives [Pi_A G_3/(W_AW_BW_C)]=[P], exactly synchronizing the early legacy Gaussian/quarter-character coordinates with the later nine-area / nine-hypotenuse incidence network. The external yachi/lean-playground theorem `gcd_prod_ne_two_pow_mul_sq` proves P is not 2^k times a square, so the quotient has nontrivial odd squarefree part. The ratio is a hand-proved composition; the nontriviality theorem is external source-inspected. Full note: QUARTER_CHARACTER_NINE_NETWORK_SQUARECLASS_SYNCHRONIZATION_2026-12-11.md.

## M-159: six-atom / area / three-fold hypotenuse square product

M-83 provides the physical K4 star interpretation of the six pairwise-coprime atoms. M-139 defines Z=EFG/P, where P=uveQ. M-140 proves the three-fold hypotenuse gcd energy G_3=DZ R^8 Delta^2=DZ(R^4 Delta)^2. M-142 proves the product of all nine primitive triangle areas Pi_A=2DEFG W^2. Multiplying the last two identities and using PZ=EFG gives P Pi_A G_3=2(DEFG W R^4 Delta)^2. Thus the area and hypotenuse networks jointly recover the six-atom squareclass, with fixed residual 2. This is an exact synthesis, not an independent obstruction or cuboid exclusion. Full note: SIX_ATOM_AREA_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-11.md.

## M-158: the nine-area analogue of M-139's cubic-LCM law

M-83's K4 valuation-leader star motivates the threefold incidence pattern; M-139 proves its nine-hypotenuse manifestation Σv_p=3 max. M-142 supplies the exact nine-area coordinates and global reduced-product squareclass. Substituting the M-142 area definitions on a D-leading diagonal atom AD gives the valuation vector (a,a,0,0,0,0,a+d,d-a,d-a), while M-139 gives the hypotenuse vector (a,0,0,d-a,d,d,0,0,0). Thus the hypotenuse threefold law survives, but the area sum is a+3d rather than 3(a+d), with exact defect 2a. M-142's product formula, not a cube-LCM law, is the area-side replacement. This is a conditional local contrast, not a proof that such a prime must occur. Full note: NINE_AREA_CUBIC_LCM_FALSE_POSITIVE_AND_SQUARECLASS_LAW_2026-12-11.md.

## M-157: K4 weighted-star to nine-hypotenuse valuation decoder

M-83 supplies the exact six normalized matching-leg valuation vector and its unique valuation-leading star; its weighted refinement gives the atom-edge sum x+d and the repeated endpoint gap |x-d|. The six-atom support theorem distinguishes singleton-D from a diagonal atom XD. M-121/M-139 supply the nine-hypotenuse diagonal-prime vector: F_X=min(x,d), H_X=max(d-x,0), and H_Y=H_Z=d. Combining them gives a decoder: the atom-edge and repeated star valuations recover {x,d}, the star center identifies the leader, and the atom label X identifies the face/body coordinates. Singleton-D is the necessary exceptional case because it also has a D-star but only three occupied hypotenuses. Exact hand proof; no E1 or nonexistence conclusion. Full note: VALUATION_LEADER_STAR_NINE_HYPOTENUSE_DECODER_THEOREM_2026-12-11.md.

## M-156: M-154 balanced-prime signs to the secondary Euclid pair

M-39/M-40 give S²=T²+(U₁U₂)² and the exact common content h=gq_A, so (S/h,T/h,U₁U₂/h) is a primitive Pythagorean triple with Euclid parameters r′,s′. For the M-153 balanced prime on v,x_E, p∤gq_A and v_p(U₁U₂/h)=c; M-154's exact signed valuations identify the factor r′−s′ or r′+s′. Swapping the two primitive Euclid pairs gives the symmetric u,x_F case with its own selector. The balanced e,x_G case is excluded from this secondary pair because p∤A/q_A. All three balanced atoms remain invisible to both E1 roots. This records a distinct secondary-Euclid channel; M-171 separately repairs M-143/M-144's omitted balanced-prime contribution. M-178 now gives the exact global product bridge. Full proof: BALANCED_PRIME_SECONDARY_EUCLID_SIGN_TRANSFER_THEOREM_2026-12-11.md.

## M-155: parity closure of the area and area–hypotenuse energies

M-149 gives the area-only squareclass and the exact identity gcd(h1,Gamma)=gcd(h1,x,g_v)gcd(h1,y,g_u). M-150 gives the 81-term triple-incidence squareclass. Cancelling their common h1,z and Omega_A factors yields [J/E_A]=[gcd(h1,Gamma)gcd(h1,z,Delta_A)]. M-151 independently gives the same class from the ordinary-edge hypotenuse-excess factors and the fifth-power D-leading overlap. M-152 adds that, conditional on E1, sf(J) is supported on h1,z and lies in r_-. The quotient is thus an exact ordinary-edge/diagonal parity character; its triviality is unresolved. Full note: AREA_TRIPLE_INCIDENCE_PARITY_CLOSURE_2026-12-11.md.

## M-154: M-153 balanced ordinary-edge prime to simultaneous square conditions

M-153 isolates p|U₂W₁ with p∤U₁V₁V₂ as the missing balanced ordinary-edge profile. The Master condition is (V₁U₂)²+(U₁V₂)²=t² and the space-diagonal condition is (W₁U₂)²+(U₁V₂)²=s². At this p, U₁V₂ is a unit while V₁U₂ and W₁U₂ are divisible by p, so Hensel at 1 makes both normalized radicands local squares automatically. The Euclid identity W₁²−V₁²=U₁² gives s²−t²=(U₁U₂)², forcing the exact signed congruence s≡±t mod p^{2v_p(U₂)} with exact valuation 2v_p(U₂). This shows that a local one-prime valuation contradiction cannot exclude the balanced profile. M-171 repairs the cross-energy identities by retaining the profile; any exclusion or E1 consequence must use global information. Full proof: BALANCED_ORDINARY_EDGE_SIMULTANEOUS_SQUARE_LOCAL_COMPATIBILITY_THEOREM_2026-12-11.md.

## M-152: triple-incidence parity support to the L-root

M-150 gives the squareclass `[J(h1)]=[h1,z gcd(h1,z,Omega_A) gcd(h1,z,Delta_A)]`, whose every representative prime is supported on `h1,z`. M-147 identifies that exact coordinate content with `gcd(q_A,d_{++})`; M-148 identifies it with `gcd(h1,r_-)` and proves it coprime to `r_+`. Therefore `sf(J(h1))` divides the L-root and is coprime to the R-root. This is a synthesis/corollary, not an independent obstruction. Full proof: TRIPLE_INCIDENCE_L_ROOT_SQUARECLASS_SUPPORT_THEOREM_2026-12-11.md.

## M-151: M-149/M-150 exact energy compatibility

M-149 gives \(\mathscr E_{\mathcal A}(n)=n_x^6n_y^6n_z^3\gcd(n_x,g_v)^3\gcd(n_y,g_u)^3\gcd(n_z,\Omega_A)^3\gcd(n_z,\Delta_A)^2\). M-150 gives \(\mathscr J(n)=\gcd(n_x,x_E)^{18}\gcd(n_y,x_F)^{18}n_z^9\gcd(n_z,\Omega_A)^9\gcd(n_z,\Delta_A)^{11}\). Cubing the first and comparing with the second cancels the common \(n_z^9\) and \(\Omega_A^9\) terms, leaves \(\Delta_A^5\), and retains the ordinary-edge corrections. This proves M-151's cleared identity. The initially tempting formula with only \(\Delta_A^5\) is incomplete because the M-150 ordinary-edge factors do not equal the cubed M-149 ordinary-edge factors in general. Direct hand proof; no independent computation. Full proof: PRODUCT_ONLY_AREA_TRIPLE_ENERGY_COMPATIBILITY_THEOREM_2026-12-11.md.

## M-150: product-only content to area–hypotenuse triple incidence

M-149 supplies the ordered product-only content split h1=h1,x h1,y h1,z and the nine-area local profiles. M-144 supplies the nine-area/nine-hypotenuse profiles, while M-147 identifies h1,z with the q_A component on the diagonal signed channel. Capping the M-144 incidence matrix by n|h1 and summing the 81 minima yields M-150: ordinary-edge tie profiles contribute 18 copies of the normalized face-hypotenuse excess x_E or x_F; the diagonal A-leading profile contributes 9k+9min(k,Omega_A), while the D-leading profile contributes 9k+11min(k,Delta_A). This is a direct bridge between M-149 and M-144, not an E1 proof or cuboid exclusion. Hand proof; bounded local-profile regression only. Full proof: PRODUCT_ONLY_CONTENT_AREA_HYPOTENUSE_TRIPLE_INCIDENCE_THEOREM_2026-12-11.md.

## M-153: balanced-overlap proof gap — repaired by M-171

M-153 correctly identified that M-49's unequal-endpoint calculation was being applied outside its \(p\mid g\) scope. M-154 showed the balanced profile is locally compatible with both square conditions. M-171 then repaired the universal aggregate identity by adding \(\mathcal B\); M-144 now includes the row/column correction vectors and M-145 divides its two row measurements by their separate balanced normalizers. Thus there is no remaining proof-audit dependency in M-143/M-144/M-145. What remains open is whether a genuine perfect cuboid realizes balanced primes and whether global E1/master-tuple constraints impose a squareclass restriction on \(\mathcal B\).


## M-149: product-only one-coordinate content to nine-area incidence energy

M-142 supplies the nine primitive area definitions and their common content Gamma. Within the ordered M-146 product-only branch, the corrected product-only support split and master-tuple crosswalk give h1=h1,x h1,y h1,z, with h1,x supported on the ordinary AB atom v, h1,y on AC atom u, and h1,z on q_A. M-147 identifies h1,z with gcd(q_A,d++); M-144 supplies the nine-area valuation vector on diagonal support. Primewise summation of the nine gcd exponents gives the divisor-level identity in M-149: the two ordinary-edge coordinates contribute n_x^6 gcd(n_x,g_v)^3 and n_y^6 gcd(n_y,g_u)^3, while the diagonal coordinate contributes n_z^3 gcd(n_z,Omega_A)^3 gcd(n_z,Delta_A)^2. The exponents 3 and 2 distinguish A-leading and D-leading diagonal valuations. Under E1, M-148 further splits h1 into the r_- root, r_+ root, and root-invisible parts; applying the same divisor-level identity to these three coprime divisors gives the root-resolved energy factorization. Hand proof; bounded local-profile regression only. Scope is the ordered M-146 branch; no E1 proof or cuboid exclusion. Full proof: PRODUCT_ONLY_NINE_AREA_CONTENT_ENERGY_THEOREM_2026-12-11.md.

## M-148: full one-coordinate-content allocation to E1 roots

The product-only support theorem gives h1=h1,x h1,y h1,z, with each prime dividing exactly one of x,y,z; the master crosswalk gives x=v(a-b)^2, y=u(m-n)^2, A=guv, and h1,z supported on d++. If a one-coordinate prime also divides g, its signed channel is forced: x-only permits d++ or d-+, y-only permits d++ or d+-, z-only permits d++ only; d-- forces simultaneous x,y support and is excluded. If it does not divide g, then p|A but p∤qA, hence p∤D and it is absent from r+r-=gqAT. The signed Gaussian identities G-=d++d--, G+=d+-d-+ and G-²|L, G+²|R put the corresponding channel powers into r- or r+. For d++ x/y-only primes and d+-/d-+ primes, the product identity fixes the root valuation exactly at the channel exponent; for z-only primes, h1,z|d++ suffices. This yields gcd(h1,r-)=gcd(h1,d++) and gcd(h1,r+)=gcd(h1,d+-d-+), plus the coordinate-resolved equations (6). Conditional on E1; no E1 proof or cuboid exclusion. Full proof: PRODUCT_ONLY_FULL_H1_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md.

## M-147: product-only one-coordinate content to E1 root allocation

M-146 proves that the full d_{++}-supported part of z is h_{1,z} times a square, with h_{1,z}=gcd(h_1,z) supported on d_{++}. The cross-gcd trident gives q_A=gcd(A,G)=gcd(z,D+G), q_A|g, and q_A coprime to d_{--}; hence q_A splits across d_{++},d_{+-},d_{-+}. The local equal-/strict-gap valuation table sharpens the support statement to the exact identity h_{1,z}=gcd(q_A,d_{++}). M-41 identifies G_-=d_{++}d_{--} and G_+=d_{+-}d_{-+}; M-44 gives G_-²|L and G_+²|R, while gcd(q_A,q_Bq_C)=1 and E1 gives L/H=r_-², R/H=r_+². Therefore the d_{++} part q_A^{++}=h_{1,z} divides r_-, and the remaining q_A part divides r_+. Since the roots are coprime, gcd(q_A,r_-)=h_{1,z} and gcd(q_A,r_+)=q_A/q_A^{++}. Combining with M-141's q_B/q_C allocations yields gcd(Q,r_+r_-)=q_A Delta_B Delta_C for Q=q_Aq_Bq_C, and the root-by-root formulas gcd(Q,r_+)=q_A^{+-}q_A^{-+}d_{B,+}d_{C,+}, gcd(Q,r_-)=q_A^{++}d_{B,-}d_{C,-}. This closes the exact prime-power bridge from product-only one-coordinate support to the two coprime E1 roots and completes the three physical diagonal-atom root-overlap formula. It is restricted to the M-146 product-only branch and is not an E1 proof or a cuboid exclusion. Full proof: PRODUCT_ONLY_QA_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md.

## M-146: product-only signed-channel square transfer

The corrected product-only support split gives h_1 and its z-only part h_{1,z}=gcd(h_1,z). The master-tuple cross-gcd trident places h_{1,z} in d_{++}=gcd(a+b,m_0+n), and its local exponent table also gives the exact r-valuation on that channel. Combining the strict-gap cases (v_p(z),v_p(r),v_p(h_{1,z}))=(2M,M,0) or (0,0,0) with the equal-gap cases yields v_p(z)=v_p(h_{1,z})+2v_p(r) and v_p(gcd(z,d_{++}))=v_p(h_{1,z})+v_p(gcd(r,d_{++})) for every p|d_{++}. Therefore z_{++}=h_{1,z}r_{++}^2 and gcd(z,d_{++})=h_{1,z}gcd(r,d_{++}). Using d_{++}=gcd(s,d_{++})q_1 and the d_{--}-coprimality of z,s, it also gives gcd(z,g_-)gcd(s,g_-)=h_{1,z}d_{++}. This sharpens q_1^2|z and supplies a signed-channel squareclass interface to E1. It does not eliminate the product-only branch or prove E1. Full proof: PRODUCT_ONLY_SIGNED_CHANNEL_SQUARE_TRANSFER_THEOREM_2026-12-11.md.

## M-145: E1-root-resolved nine-triangle incidence theorem

M-141 gives gcd(q_X,r_+r_-)=Delta_X for X=B,C and coprime roots; hence the four root-labelled atom gcds d_{X,±}=gcd(q_X,r_±) are pairwise coprime and multiply to Delta_B Delta_C. M-144's corrected row formulas give these baseline expressions multiplied by the distinct balanced normalizers B_BC and B_MA. After dividing by those factors, the two rows independently recover the same E1-root overlap. Its H_B,H_C columns recover Delta_B^2,Delta_C^2 separately. M-128/M-141 show every resonance prime is D-leading and its full q_X prime power lies in one root. This is a root-resolved interface between the master-tuple E1 split and the nine-triangle area/hypotenuse incidence matrix; it is conditional and does not prove E1 or nonexistence. Full proof: E1_ROOT_RESOLVED_NINE_TRIANGLE_INCIDENCE_THEOREM_2026-12-11.md.

## M-144: row/column factorization of the nine-triangle area–hypotenuse gcd array

M-144 refines M-143's aggregate 81-entry cross-gcd energy into all 18 incident row and column products. M-139 supplies the exhaustive D/Z prime-support trichotomy; M-142/M-143 supply the nine area valuations and aggregate energy; M-116 supplies Q|D and gcd(D,Z)=1; M-124 supplies gcd(x_E,x_F,x_G)=1 and the pairwise-coprime overlap factors r_EF,r_EG,r_FG; M-75 supplies the six-atom physical support. For a diagonal atom XD, the two valuation orientations are separated in individual rows and columns by Omega_X and Delta_X. On Z-support, each body-area row is controlled by its x-coordinate and the two overlaps incident to it, while each matching-hypotenuse column is the matching hypotenuse times the two overlaps involving its coordinates. Multiplying the nine corrected row identities or the nine corrected column identities independently recovers M-171's universal aggregate. This is a finer structural invariant, not an E1 proof or cuboid exclusion. Full proof: NINE_TRIANGLE_CROSS_GCD_ROW_COLUMN_FACTORIZATION_THEOREM_2026-12-11.md.

## M-143/M-171: nine-triangle area–hypotenuse cross-gcd energy

M-143's original aggregate formula omitted balanced ordinary-edge primes in the Z-support case. For p shared by (v,x_E), (u,x_F), or (e,x_G), write c=v_p(the ordinary atom) and alpha=v_p(the corresponding normalized face hypotenuse). The primitive face triple forces equal endpoint valuations c and the normalized hypotenuse exponent alpha. The nine area valuations are (0,c,c,c,c,c+alpha,0,0,2c), while exactly three hypotenuses have valuation alpha. Hence the true cross-energy contribution is 12 min(c,alpha)+3 alpha+3 min(2c,alpha), rather than the 3 alpha supplied by the atom-unit Z-support row. M-171 multiplies the correction B=product_p p^(12 min(c_p,alpha_p)+3 min(2c_p,alpha_p)) over these balanced primes into the old expression:
C_81=D^9 Omega^9 Delta^4 Z^3 R^4 B.
For primes on singleton D, diagonal atoms, and atom-unit Z-support, the M-139/M-142 cases give the previous D/Omega/Delta/Z/R factors. The squareclass is sf(D Omega Z B). M-153 supplies the motivating Euler-brick overlap, and M-154 proves that it is not excluded by a one-prime local square test. M-171 also records the local corrections to M-144's individual row/column products. Hand proof; no E1 or cuboid nonexistence conclusion. Full proof: CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md.

## M-142: nine-triangle area content and reduced-product law

M-75 supplies the six pairwise-coprime physical gcd atoms and their incidence support; M-76/M-116 supply the exact matching normalizers \(K_A,K_B,K_C\) and \(K_AK_BK_C=P^2\); M-121 organizes the face, body, and matching primitive triangles as one nine-triangle family. M-142 attaches to this same family the nine primitive areas. For odd \(p\), only an ordinary-edge atom can divide all nine areas, and its common exponent is \(\min(h,\delta)\), where \(h\) is the atom exponent and \(\delta\) is the endpoint valuation gap. The 2-adic calculation subtracts one because area is half the product of the legs, giving \(\nu_2(\Gamma)=\min(v_2(e),|v_2(B)-v_2(C)|)-1\). Thus the exact area gcd is \(\Gamma=g_ug_vg_e/2\).

Multiplying the face, body, and matching area blocks gives \(\prod\mathcal A_j=2DEFGW^2\), with \(W=A^3B^3C^3D/(32P^3)\). Primewise estimates show \(\Gamma^4\mid W\) and \(\Gamma\mid2DEFG\), yielding the reduced-area identity \(\prod(\mathcal A_j/\Gamma)=(2DEFG/\Gamma)(W/\Gamma^4)^2\). This is an area-side content invariant complementary to M-139/M-140's hypotenuse valuation and gcd-energy spectrum. It does not feed an E1 contradiction or alter the universal E1 priority. Full proof: NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md.

## M-141: E1 square-root allocation of the face/body overlap and Smith resonance

M-44 gives \(\gcd(R,L)=H=q_Bq_C\) and, under the perfect-cuboid square condition, \(R/H=r_+^2\), \(L/H=r_-^2\), \(\gcd(r_+,r_-)=1\), hence \(S/H=r_+r_-\). For \(p\mid q_B\) or \(q_C\), pairwise atom coprimality gives \(p\nmid gq_{\mathrm{other}}\), so \(v_p(S/H)=v_p(D)-v_p(q_X)=v_p(T)\). Therefore \(\gcd(q_X,r_+r_-)=\gcd(q_X,T)=\Delta_X\). The q_B/q_C part of M-140's diagonal overlap \(\Delta=\gcd(Q,T)\) is thus exactly the common-content divisor seen by the two E1 square roots, and it splits coprimely between them. M-128 adds that each resonance prime has \(v_p(D)\ge2v_p(q_X)\), so the entire q_X prime power at that p is carried by one root; M-54 identifies the local side. Substituting \(\Delta=\Delta_A\gcd(H,r_+r_-)\) into M-140 rewrites its \(\mathfrak G_2,\mathfrak G_3,\mathfrak G_4\) energies directly in terms of the E1 square-root gcd. This is a strict cross-network necessary condition, not an E1 proof or branch elimination. Full proof: E1_SMITH_RESONANCE_SQUARE_ROOT_ALLOCATION_THEOREM_2026-12-11.md.

## M-140: complete higher gcd-energy spectrum of the nine primitive hypotenuses

M-121/M-139 give the D- and Z-prime support profiles on the nine hypotenuses; M-123 identifies the diagonal face/body overlap as \(\Delta=\gcd(Q,T)\); M-124 gives \(\gcd(x_E,x_F,x_G)=1\) and \(R=\gcd(h_A,h_B,h_C)\); M-125 is the k=2 member. For p|D, the positive valuation profile is (d,d,d) or (x,d-x,d,d), with the latter's minimum c=v_p(Delta). Its k-subset minimum sums for k=1,...,4 are 3d, 3d+c, d+2c, c. For p|Z, the profile is (z,z,z) or (a,a,b,b,a+b), with a=v_p(R), z=a+b; the k-subset minimum sums are 3z, 3z+4a, z+8a, 5a, a for k=1,...,5. All k>=6 contributions vanish. Multiplying primewise yields
\[
(\mathfrak G_1,\ldots,\mathfrak G_9)=((DZ)^3,(DZ)^3R^4\Delta,DZ R^8\Delta^2,R^5\Delta,R,1,1,1,1).
\]
Thus the three-fold energy is DZ times a square, the four-fold energy is R Delta times a fourth power, and every six hypotenuses have gcd 1. Full proof: NINE_TRIANGLE_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md.

## M-139: nine-triangle valuation trichotomy and cube-LCM law

M-121 supplies the nine-hypotenuse product and the complete D-prime valuation allocation. M-124 supplies (gcd(x_E,x_F,x_G)=1), the face hypotenuses (q_Ax_G,q_Bx_F,q_Cx_E), and the matching hypotenuses (x_Ex_F,x_Ex_G,x_Fx_G). For a prime p|Z, its valuations ((alpha,\beta,gamma)) on the x-coordinates have at least one zero. The face block has valuations ((gamma,\beta,alpha)), the matching block ((alpha+\beta,alpha+gamma,\beta+gamma)), and the body block is p-unit. Exactly one positive coordinate gives three entries of exponent z; exactly two gives five entries with exponent vector ((alpha,\beta,alpha+\beta,alpha,\beta)) up to permutation. In both cases the total is 3z and the maximum is z. Combining this Z-side classification with M-121's D-side law gives universal occupancy 3/4/5 and (sum v_p(K)=3max v_p(K)). Hence lcm of all nine hypotenuses is DZ and their product is its cube. Full proof: NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md.

## M-138: universal two-adic diagonal-atom synchronization

M-133 gives \(r_{EF},r_{EG},r_{FG}\equiv1\pmod8\), so the normalized face coordinates have the same residues as \(\epsilon_E,\epsilon_F,\epsilon_G\). M-135 says the first two residual coordinates share a common sign \(\sigma\in\{1,5\}\), while the third is \(5\sigma\) at even-edge valuation gap 2 and \(\sigma\) at larger gap. The three primitive face hypotenuses \(G/e,F/u,E/v\) have residues determined by the valuations of their even legs, namely \(\delta_2,v_2(C),v_2(B)\). Since they equal \(q_Ax_G,q_Bx_F,q_Cx_E\), respectively, this yields
\[
(q_A,q_B,q_C)\equiv(\sigma,\sigma\chi(v_2(C)),\sigma\chi(v_2(B)))\pmod8.
\]
Multiplying cancels \(\sigma\) from the E1 common content: \(q_Bq_C\equiv5\) iff one even edge has valuation 2. Under E1 this also fixes the mod-8 class of both Brahmagupta factors. M-137 is the special case \(\sigma=1\) forced by singularity. Full proof: UNIVERSAL_TWO_ADIC_DIAGONAL_ATOM_SYNCHRONIZATION_THEOREM_2026-12-11.md.

## M-137: singular-core diagonal-atom mod-8 allocation

M-134 gives \((\epsilon_E,\epsilon_F,\epsilon_G)\equiv(1,1,5)\) for gap 2 and \((1,1,1)\) for gap at least 3 on the singular matching/face stratum. M-133 gives all three overlap factors \(r_{EF},r_{EG},r_{FG}\equiv1\pmod8\), hence \(x_E,x_F\equiv1\pmod8\) and \(x_G\equiv5\) or \(1\) according to the gap. The primitive face hypotenuses \(G/e,F/u,E/v\) have residue 5 exactly when their normalized even leg has 2-adic valuation 2. Since these are \(q_Ax_G,q_Bx_F,q_Cx_E\), respectively, the q-atom residue allocation follows. Full proof: SINGULAR_MATCHING_FACE_CORE_DIAGONAL_ATOM_MOD8_THEOREM_2026-12-11.md.

## M-136: two-adic strengthening of the all-odd T-branch determinant energy

M-135 restricts the matching/face residual triple to the all-1 or all-5 residue pattern modulo 8 when δ₂≥3. Nonsingularity allows at most one exact unit. The all-5 pattern gives Φ_MF≥Φ(5,13,29)=3184; the all-1 pattern gives Φ_MF≥384 when exactly one coordinate is 1 and ≥32704 when none is 1. If λ_A>1, the face/body factor is at least Φ(5,13,17)=1840, giving 706,560. If λ_A=1 and the matching triple has one unit, its two nonunit coordinates are 1 mod 8; together with q_B,q_C, the four nonunit coordinates are pairwise coprime and yield four indices n with n≠2 mod 3 and at least two even. Their product is at least 120, yielding 30,720. This improves M-132 in the δ₂≥3 nonsingular subbranch. Full proof: TWO_ADIC_STRENGTHENING_ALL_ODD_T_DETERMINANT_ENERGY_2026-12-11.md.

## M-135: complete two-adic residual-coordinate dichotomy

M-133 gives each pairwise overlap factor r_EF,r_EG,r_FG as 1 mod 8, so x_E,x_F,x_G have the same residues as ε_E,ε_F,ε_G. The two primitive matching triangles with hypotenuses h_B=x_Ex_G and h_C=x_Fx_G have even-leg valuation δ₂=|v₂(B)-v₂(C)|; their hypotenuses are both 5 mod 8 for δ₂=2 and both 1 mod 8 for δ₂≥3. Therefore ε_E≡ε_F and ε_Eε_G has the corresponding common hypotenuse residue. M-127 restricts each ε-coordinate to 1 or 5 mod 8, yielding the four possible residual triples. M-126 then shows that the (5,5,1) and (5,5,5) patterns are automatically nonsingular. This extends M-134's singular-only classification to all hypothetical cuboids, but does not eliminate any remaining stratum. Full proof: COMPLETE_TWO_ADIC_RESIDUAL_COORDINATE_DICHOTOMY_THEOREM_2026-12-11.md.

## M-134: singular matching/face core two-adic rigidity

M-126 says C_MF is singular exactly when at least two of εE,εF,εG equal 1. M-133 gives r_EF,r_EG,r_FG≡1 (mod 8), hence x_X≡ε_X (mod 8). The matching hypotenuses h_B=x_Ex_G and h_C=x_Fx_G arise from primitive triangles whose even legs have exact 2-adic valuation δ₂=|v₂(B)-v₂(C)|. Euclid's parametrization gives h_B,h_C≡5 (mod 8) if δ₂=2 and ≡1 (mod 8) if δ₂≥3. In the first case, εG cannot be 1, so εE=εF=1 and εG≡5; in the second, any singular unit pair forces all three x-coordinates, hence all three ε-coordinates, to be 1 mod 8. M-127's 1 mod 4 prime-factor restriction then gives a prime 5 mod 8 in εG in the δ₂=2 case. This is a cross-network classification of the singular stratum, not its elimination. Full proof: SINGULAR_MATCHING_FACE_CORE_TWO_ADIC_RIGIDITY_THEOREM_2026-12-11.md.

## M-132: all-odd T-branch strengthened cross-core determinant energy

M-131 gives Δ_B=Δ_C=1 and J=1; with q_B,q_C>1, the face/body core is nonsingular. M-130 supplies the joint determinant framework, while M-127 supplies residual-coordinate prime-factor restrictions and determinant cubics. In the one-unit/one-unit case, four nonunit residual coordinates are pairwise coprime values 1+4n with n not 2 mod 3. The first four admissible indices {1,3,4,6} give values {5,13,17,25}, which violate pairwise coprimality, so the index product is at least 84 and the cubic product at least 21504. If a residual triple has no unit, its entries have all prime factors 1 mod 4 and are pairwise coprime, so the smallest eligible triple is {5,13,17}, with Φ=1840; a one-unit triple has Φ≥48 from {5,13}. This gives 88320 when λ_A>1, and otherwise the global 21504 bound. The remaining singular possibility is C_MF singular (two ε-coordinates equal 1). Full proof: ALL_ODD_T_BRANCH_STRENGTHENED_CROSS_CORE_DETERMINANT_ENERGY_2026-12-11.md.

## M-131: all-odd T-branch face/body Smith anti-resonance

M-25 says each odd p|N has exactly one nonunit half-angle parameter in the all-odd Kummer-T branch. For p|q_B or q_C, M-82 combines that uniqueness with (EF-BC)(EF+BC)=(AD)^2 to force v_p(D)=v_p(q_X). Since every p|H=q_Bq_C divides D and hence N, this gives gcd(H,T)=1. Thus Δ_B=Δ_C=1 and λ_B=q_B, λ_C=q_C. Since p|q_X then p|λ_X but p∤λ_X-1, the face/body Smith middle invariant δ_FB is coprime to H; the M-128 resonance divisor J is therefore 1. This branch-specific theorem needs no E1 square condition. If q_B,q_C>1, M-126's singularity criterion also makes the face/body gcd matrix nonsingular. Full proof: ALL_ODD_T_BRANCH_FACE_BODY_SMITH_ANTIRESONANCE_THEOREM_2026-12-11.md.

## M-130: dual Smith cross-core determinant-energy theorem

Builds on M-116 and M-123–M-129. The six residual coordinates \((\lambda_A,\lambda_B,\lambda_C,\epsilon_E,\epsilon_F,\epsilon_G)\) are pairwise coprime across both triples because the \(\lambda\)'s divide \(D\), the \(\epsilon\)'s divide \(Z\), and \(\gcd(D,Z)=1\). Each also has only prime factors \(1\bmod4\). Combining these facts with the common \(1\bmod4J\) progression gives \(\Phi_{FB}\Phi_{MF}\ge c_JJ^4\), where \(c_J=6144,18432,46080\) for \(J\equiv0,1,2\pmod3\). After restoring the matrix scales, \(\det C_{FB}\det C_{MF}\ge c_J\Delta R^2J^4\ge c_JR^2J^5\). This holds only when both matrices are nonsingular; it does not prove nonsingularity or exclude a cuboid. Full proof: DUAL_SMITH_CROSS_CORE_DETERMINANT_ENERGY_THEOREM_2026-12-11.md.

## M-129: resonance-amplified Smith determinant gap

Builds on M-126 determinant factorizations, M-127 pairwise-coprime \(1\bmod4\) residual triples, and M-128's \(J\mid\Delta_B\Delta_C\mid\Delta\), \(\gcd(J,R)=1\). If \(J>1\), then \(J\) is odd and all six residual coordinates are \(1\bmod4J\). Pairwise coprimality yields the sharp progression-sensitive gap \(0\), \(32J^2\), or \(768J^3+176J^2\), according as at least two, exactly one, or none of a residual triple equal 1. The two cross-network determinants inherit the bounds with scales \(\Delta\) and \(R^2\). This is a quantitative refinement, not a branch elimination or E1 proof. Full proof: RESONANCE_AMPLIFIED_SMITH_DETERMINANT_GAP_THEOREM_2026-12-11.md.


# Dependency map: what would actually imply what

## M-171: corrected nine-triangle area–hypotenuse cross-gcd energy

M-171 repairs the missing matching-square-root support case identified by M-153. For a prime simultaneously dividing an ordinary atom and its corresponding normalized face hypotenuse, e.g. \(p\mid v,x_E\), pairwise-coprime physical atoms force \(p\nmid C,D,F,G,q_A,q_B,q_C\). The primitive face triangle \((A/v,B/v,E/v)\) then forces \(v_p(A)=v_p(B)=c\) and \(v_p(E)=c+\alpha\). Its area vector is \((0,c,c,c,c,c+\alpha,0,0,2c)\), and its hypotenuse vector has exactly three nonzero entries \(\alpha\). Thus the 81-gcd valuation is \(12\min(c,\alpha)+3\alpha+3\min(2c,\alpha)\), rather than the \(3\alpha\) predicted by the atom-unit Z-support formula. Multiplying this correction over the balanced primes gives \(\mathcal B\) and the exact universal identity \(\mathscr C=D^9\Omega^9\Delta^4Z^3R^4\mathcal B\). M-139/M-142 supply the other prime cases; M-153 supplies the motivating Euler-brick local overlap; M-154 shows it is not eliminated by a one-prime local square test. M-144's row/column formulas now incorporate the corrections in M-171 §6. Hand proof; no cuboid existence or nonexistence result.


This is a logical map, not a list of interesting topics. Arrows mean "would imply" under the stated hypotheses.

## 0. Cross-program incidence structure

The six pairwise-coprime gcd atoms form the common support layer for the master tuple, product-only coordinates, and derived-triangle Kummer data. The exact incidence matrix and its rank over \\(\\mathbb F_2\\) are computed in `REPOSITORY_CONNECTION_ATLAS_2026-12-09.md`. The derived-triangle character rows are exactly the edge-incidence rows plus the space-diagonal row; the combined row rank remains 3. Thus the Beauville/quarter-character results add arithmetic constraints beyond the incidence skeleton, rather than independent incidence equations.

The next cross-program bridge is recorded in `TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md`: all-odd and two-odd Kummer-T cases allocate each prime of (N) to one half-angle coordinate; its valuation sign selects a signed pair factor \\(\\Delta_i^\\pm\\). The same note combines the all-odd T denominator identity with M-15 to express ([N]) through three complementary Euclid factors. The physical six-atom to signed-pair-factor incidence table remains open; equal numbers of objects do not establish a bijection.

#

## 0.2 Crossed visibility: physical support versus Kummer and E1 observation

The note `CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md` composes the current M-22/M-25/M-28–M-32/M-34/M-41–M-50 results into one prime-stratum dictionary. The key distinction is three different visibility systems:

- M-22/M-77 decodes the six physical gcd-atom parities; it does not see the master-internal versus external split of u,v without the extra g-membership data.
- M-46/M-78 decodes the sparse second-K4 sum-edge parity. It can see singleton B and the qB/qC/e/v strata, while u and singleton A/C have zero sum-edge state.
- M-47–M-49/M-79 divide the E1 primes into exclusive (qA, u_in, v_in, singleton A), common-content (qB,qC), and invisible (e,u_out,v_out,singleton B,C) layers.

In particular, v_in and v_out share the potential BE Kummer edge but occupy different E1 layers; singleton B is Kummer-visible but absent from R,L; singleton A and u_in are E1-exclusive but Kummer-zero. These are exact compositions under the stated all-odd rank-two T-branch hypotheses, not a single invertible matrix. The remaining global target is simultaneous compatibility of the three primitive Gaussian representations of the common norm, especially the qB/qC residual selector and the signed orientation data.

## 0.1 Product-only visibility refinement (M-19)

The physical incidence matrix M has rank 3. The derived-triangle character matrix T is already in row(M). The product-only partial-coordinate selector
\[
P=\begin{pmatrix}0&1&0&0&0&0\\1&0&0&0&0&0\\0&0&0&1&0&0\end{pmatrix}
\]
records x<-v, y<-u, z<-q_A. Exact F2 elimination gives rank([M;P])=5 and
\[
\ker([M;P])=\langle(0,0,1,0,1,1)\rangle=\langle[e q_B q_C]\rangle.
\]
Thus product-only information detects two of the three old incidence-kernel directions, leaving exactly the even-edge common atom times the two even-edge E1 cross-gcds as the blind formal class. This is a linear-algebra statement only: it does not determine actual valuations, the half-angle index, or a signed Delta factor. See `ATOM_VISIBILITY_MATRIX_2026-12-09.md` and claim M-19.


## 1.2 Four-star decoder to Gaussian body-orientation activation (M-117)

M-114's four star valuations recover, for each odd p dividing N_odd, the support type, supporting K4 edge, valuation leader, and endpoint weights. M-117 composes this inverse decoder with the three body Gaussian norms D/q_A,D/q_B,D/q_C. The active body-orientation mask is empty on singleton A/B/C and ordinary-edge support; all three are active on singleton D; on a diagonal edge XD, the two orientations other than X are always active and alpha_X is active exactly when D is the valuation leader. The corresponding Gaussian prime exponent total is 2v_p(D/q_X). On diagonal support AD/BD/CD, the two always-active orientations are also the pair entering the M-35 torsion character products. This is an exact cross-model activation theorem, not a sign decoder or a contradiction.

## 1.1 Five-prime star concentration (M-113)

Conditional on M-110 (M-80 plus Korec 1992, Theorem 5.1), the four pairwise-coprime leader factors satisfy
\[
\omega(N_A)+\omega(N_B)+\omega(N_C)+\omega(N_D)=\omega(N_{\rm odd})\ge5.
\]
Hence at least one vertex factor \(N_X\) has at least two distinct prime divisors. The global star-divisor theorem then gives, for every pair of distinct neighbors \(Y,Z\) of \(X\),
\[
\gcd(N_{\rm odd},L_{XY},L_{XZ})=N_X,
\]
and \(N_X\) is coprime to each leg on the complementary triangle. This is a conditional concentration corollary, not an additional independent prime lower bound. Full statement and proof: `FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md`.

## 1. Direct master-tuple obstruction

```text
hypothetical perfect cuboid
    -> primitive Euler brick
    -> Peschmann standard master tuple (external Thm 2.4)
    -> master square condition M is a square
    -> additional space-diagonal square condition F is a square
    -> primitive E1 pair (xi, eta) has square sum
E1 universal conjecture: xi^2 + eta^2 is never a square
    -> contradiction
    -> no perfect cuboid
```

The final implication is valid only if E1 is proved for every admissible Master-Hit (master square condition satisfied) in the theorem's range. Current work proves neither E1 nor a weaker universal blocker. The \(g,d,e\) gcd split is a refinement of the pair, not an additional contradiction.

### E1 normalization gcd refinement

For the standard master tuple, let \(\delta=\gcd(U_1,U_2)\) and \(c=\gcd(W_1,V_2)=\gcd(a^2+b^2,mn)\). Then
\[
g_0=\gcd(W_1U_2,U_1V_2)=\delta c,\qquad \gcd(\delta,c)=1,
\]
and every prime of \(c\) is \(1\bmod4\). Thus the primitive E1 pair factors as
\[
(\xi,\eta)=((W_1/c)(U_2/\delta),(U_1/\delta)(V_2/c)).
\]
This is proved in \`MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md\` and regression-tested on 1,442,000 tuples. It makes the E1 gcd support explicit but does **not** prove E1. The open task is to combine \(c\)'s support with the four signed gcd factors and product-only support split.

### E1 parameter-product local residue sieve

Let \(H=q_Bq_C\), \(N=W_1W_2/H\), and \(M=2abmn/H\). M-45 gives E1 iff there are coprime opposite-parity \(r,s\) with \(r^2+s^2=N\), \(rs=M\). Hence E1 forces \(N\equiv1\pmod8\) and \((N/p)=1\) for every odd prime \(p\mid M\), equivalently \(N\) is a square modulo \(M\). The exact lemma and bounded audit are in E1_PARAMETER_PRODUCT_QUADRATIC_RESIDUE_OBSTRUCTION_2026-12-10.md.

This sieve removes 252/270 master hits at parameter bound 100, but 18 survive both local tests; explicit examples show the normalized Brahmagupta factors are still nonsquares. Thus the universal claim that every master hit has a local residue obstruction at a prime dividing M is false. The five-prime screen on R/H,L/H using {3,5,7,11,17}, which covered all 894 hits through bound 250, is itself false: (139,32,296,65) passes all five tests at bound 300. A larger nine-prime screen {3,5,7,11,13,17,19,23,29} covers all 2,026 hits through bound 500, but remains bounded evidence only; see E1_PARAMETER_PRODUCT_QUADRATIC_RESIDUE_OBSTRUCTION_2026-12-10.md and e1_fixed_prime_screen.cpp. There is also an exact no-go for purely congruential strategies: for any modulus q=2^e q_odd, take K divisible by q_odd and (a,b,m,n)=(2^t K,1,2^t K,1) with t large. Then q_B=q_C=1, the master norm is 2(VU)^2≡0 mod q, and R/H,L/H≡1 mod q. This is a local-solubility witness, not a Master-Hit (the master norm is twice a square). Therefore any successful E1 obstruction must use the exact global Master-Hit square equation, not just finitely many congruences. The unresolved target remains to exclude d^2+(M/d)^2=N, equivalently show at least one of R/H,L/H is nonsquare on every integral Master-Hit.


### Three-orientation cross-gcd trident and product-only valuation allocation

For a primitive Euler brick, let
\[
q_A=\gcd(A,G),\quad q_B=\gcd(B,F),\quad q_C=\gcd(C,E).
\]
These three opposite-edge/face-diagonal gcds are pairwise coprime and supported only on primes \(1\bmod4\). If the space diagonal \(D\) is integral, then
\[
q_Aq_Bq_C\mid D.
\]
In the Peschmann master tuple, \(q_A\mid g\), while \(q_B,q_C\) are coprime to \(g\). The three polynomial E1 normalization gcds are \(gq_A,gq_B,gq_C\), and every pair has gcd exactly \(g\). See CROSS_GCD_TRIDENT_AND_ONE_PARTIAL_COORDINATE_2026-12-09.md. The third factor also avoids the \(d_{--}=\gcd(a-b,m_0-n)\) class:
\[
\gcd(q_A,d_{--})=1,\qquad q_A\mid d_{++}d_{+-}d_{-+}.
\]
A \(q_A\)-prime is therefore \(z\)-partial and either z-only, paired with a full \(x\), or paired with a full \(y\); it cannot divide both \(x\) and \(y\).

For the product-only coordinates \(x=E-B,y=F-C,z=D-G\),
\[
\gcd(x,A^2/x)=v,\quad \gcd(y,A^2/y)=u,\quad
\gcd(z,A^2/z)=q_A,
\]
where \(u,v,q_A\) are pairwise coprime. Thus for each \(p\mid A\), at most one of \(x,y,z\) can have an intermediate valuation between \(0\) and \(2v_p(A)\). This is a new refinement of the existing support split, not a contradiction.

### Six-gcd orthogonality and Beauville/Kummer bridge

Add \(u=\gcd(A,C)\), \(v=\gcd(A,B)\), and \(e=\gcd(B,C)\). The six atoms
\[
u,v,e,q_A,q_B,q_C
\]
are pairwise coprime and satisfy
\[
uvq_A\mid A,\quad veq_B\mid B,\quad ueq_C\mid C,\quad q_Aq_Bq_C\mid D.
\]
The external yachi Lean formalization at commit fa9f1abf44db835b54667120a3c545a7eb2c30e7 proves the six-atom Beauville product \(uveq_Aq_Bq_C\) is not \(2^k m^2\), and proves the three four-atom products
\[
uvq_Bq_C,\qquad ueq_Aq_B,\qquad veq_Aq_C
\]
are each not \(2^k m^2\). These are the pairwise products of three distinct Beauville character classes and are realized as three congruent numbers, with local exclusions for \(p\equiv3\bmod8\) and \(2p\) with \(p\equiv5\bmod8\). Source inspected, not rebuilt locally. The natural next step is to express these three classes in the rank-two Kummer variables and determine whether the Kummer parity table forces a forbidden equality or local square class.

The same external Lean project proves every edge has at least three distinct prime factors, every edge has at least two odd prime factors, and the odd edge has at least three distinct odd prime factors. The incidence products above show which three pairwise-coprime gcd atoms are already forced into each edge; combine the theorem with the residual edge quotients. The three character square classes multiply to the identity and are pairwise distinct/nontrivial, so they are the three nonzero elements of a two-dimensional \(\mathbb F_2\)-subspace. Their non-\(2^k\)-square products force at least two distinct gcd atoms to have nontrivial odd squarefree part.

## 2. Product-only normal form

```text
hypothetical primitive perfect cuboid
    -> Kantharr exhaustive normal form (external Lean source)
    -> either y^2 = xz branch (reported excluded by source)
       or product-only branch y^2 != xz
    -> R = (x^2+y^2)(x^2-z^2)(y^2-z^2) = kappa^2
    -> coupled square equations and no-bad-prime condition
    -> m1 / support split / h1,h0,s0 constraints
    -> corrected master-tuple crosswalk
    -> [OPEN: contradiction or descent]
```

The converse no-bad-prime condition is part of the external reduction and cannot be dropped when reconstructing a cuboid. The initial support split is valid; the later "all R factors are units" inference is false. See W-01/W-02.

## 3. Congruent-number elliptic curve route

```text
hypothetical positive cuboid
    -> three rational points on E_N: y^2 = x^3 - N^2 x
    -> compatibility surface in E_N^3
    -> rank >= 2 (Asiryan external theorem)
       -> rank exactly 2: primitive relation + Kummer parity branches
          -> all-odd O branch excluded
          -> selected T branches have local valuation allocation
          -> [OPEN: one/two-odd O, residual T, and global coupling]
       -> rank >= 3: [OPEN; not covered by primitive rank-two relation]
    -> fixed-N finiteness (Asiryan external theorem)
       -> finite set for each N
       -> [OPEN: show every fixed-N set empty or bound N globally]
```

The fixed-\(N\) theorem applies regardless of rank; the Kummer parity table is only a rank-exactly-two method. Do not conflate them.

## 4. Literature-derived branches and their exact logical scope

```text
Sharipov degree-12 polynomial
    -> Asiryan Q2 factorization normal form
    -> 54/76 nontrivial degree partitions excluded
    -> 22 necessary partitions remain
    -> [OPEN: PCP-compatible rational-root patterns]

fixed ratio edge/body diagonal = 448/1073
    -> genus-2 curve
    -> rank-one elliptic quotients + Mordell-Weil sieve + QC at 11
    -> [reported: only the four degenerate rational points]
    -> excludes that one ratio slice only

Ando integer Saunderson parameter r=2,...,500
    -> genus-5 fibre -> genus-2 Prym
    -> 2-Selmer rank-zero + Coleman bound
    -> [reported finite slice exclusion; full replay pending]
    -> no global conclusion

Weilun Da Gaussian criterion
    -> hypothetical cuboid iff N(t), N(t^2-1), N(t^2+1) are squares
    -> [OPEN: use gcd/split-prime arithmetic to make the three norms incompatible]

yachi divisor-form equivalence
    -> positive rationals r_i > 1
    -> x_i = r_i - r_i^{-1}
    -> x_1^2 + x_2^2 = x_3^2 and each x_i^2 + 4 is a rational square
    -> [OPEN: rational Pythagorean triple with three simultaneous conic-square conditions]

Plick's modulo-125 theorem
    -> one of seven segment lengths has v_5 >= 2
    -> among the other six: another v_5 >= 2, or at least two v_5 >= 1
    -> 5^4 divides the product of all seven lengths
    -> 5|D iff one of q_A,q_B,q_C contains 5; pairwise coprimality makes the orientation unique
    -> [OPEN: use the unique 5-adic orientation in the p^2q and E1 cases]
```

The first line is a factorization-shape theorem, not rational-root exclusion. The second and third are fixed-parameter claims. The Ando manuscript's generic-rank inference from finitely many specializations is not valid as written. The Gaussian criterion is an unreviewed preprint lead, not an independently checked theorem here.

## 5. Conditional abc/Vojta route

```text
product-only cuboid equations
    -> two primitive coprime abc triples
    -> abc (assumed) gives radical inequalities
       -> [OPEN: radical upper bounds]
    -> K3 double-cover construction
       -> general-type resolution (AG proof audit still needed)
       -> Vojta (assumed) gives non-density
          -> cuboid points lie in proper exceptional curves/points
          -> Riemann-Hurwitz limits possible low-genus lifts
          -> six split plane lines checked and cuboid-open excluded
          -> [OPEN: classify all exceptional low-genus curves]
          -> [OPEN: exclude isolated rational points]
```

Qualitative Vojta does not give an effective height bound or an empty exceptional set. No nonexistence conclusion follows yet.

## 5. Sharipov polynomial reformulation

```text
perfect cuboid
    <-> positive integer parameters and rational root of P_{a,b,u}(T)
    -> third degree-12 polynomial irreducibility / factor-pattern problem
    -> 54/76 patterns excluded by external result
    -> PCP-compatible 12-pattern subset identified
    -> 17-prime linear-root sieve gives necessary filter only
    -> [OPEN: eliminate all PCP-compatible patterns]
```

The first and second Sharipov conjectures concern separate polynomials and do not themselves close the third-polynomial rational-root criterion.

## 6. Bounded fibers and local computational results

Peschmann's 1,072 plus Cipollini's 968 fiber exclusions cover only the admissible \(\max(m,n)\le100\) list. The two local fibers (80,33), (94,93) are even narrower isolated exclusions in a separate fixed-fiber setup. These results are valuable test cases and method sources, but do not imply a global bound on \((m,n)\).

## 7. Common-hypotenuse / Gaussian-state route

The unrestricted common-hypotenuse construction is an equivalence with three possibly nonprimitive face triples. It is not a reduction to primitive triples without the three scaling factors. Its broad Gaussian-state framework overlaps existing AMRAL work, so do not re-derive that setup.

A specific new refinement now exists for the g=p²q slice:
```text
hypothetical cuboid with primitive body diagonal g=p^2 q
    -> AMRAL seven-state rational-slope model
    -> 22 open conjugation-orbits
    -> exact quadratic discriminants in eta=tan(beta)
    -> rational-square conditions in xi=tan(alpha)
    -> 7 orbits excluded (rank-zero quartic + 3-not-sum-of-two-squares)
    -> [OPEN: 15 remaining orbits]
```

The seven closures are proved in `AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md` and checked by `verify_p2q_discriminant_obstructions.py`. This is only a p²q factorization subcase; it neither proves all (p^2q) diagonals impossible nor excludes other body-diagonal factorizations. The immediate continuation is to analyze the 15 remaining discriminant classes, not to restart the already-closed 35-orbit census.


## Derived-triangle / Beauville bridge (2026-12-09)

The cross-gcd trident gives six pairwise-coprime atoms. The new crosswalk proves that the gcds of the three derived-triangle leg pairs are exactly the three four-atom Beauville character products. The external Gaussian quarter-character theorem then gives the square/twice-square identities for the corresponding shifted-sum products, with the even-edge branch determined by the 2-adic ordering of the two even edges. This bridge feeds the master-tuple E1 valuation comparison but presently implies no branch exclusion. See `DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md`.


### New congruent-parameter product square class (M-13)

For the three derived triangles
\[
(AD,BC,EF),\quad(BD,AC,EG),\quad(CD,AB,FG),
\]
let \(K_A,K_B,K_C\) be the gcds of their leg pairs. The cross-gcd theorem gives
\[
K_AK_BK_C=(uveq_Aq_Bq_C)^2.
\]
Asiryan's parameters are respectively \(AD/(EF+BC)\), \(BD/(EG+AC)\), and \(CD/(FG+AB)\). After dividing each triangle by its leg gcd, primitive Euclid parametrization shows that each parameter has square class equal to its numerator leg, except that an even numerator leg contributes an extra factor \(1/2\). The odd numerator \(AD/K_A\) contributes no factor 2; because \(v_2(B)
e v_2(C)\), exactly one of \(BD/K_B,CD/K_C\) is even. Therefore
\[
[t_1t_2t_3]=[ABCD^3/(2K_AK_BK_C)]=[ABCD/2]=[N].
\]
See CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md.

This rewrites every Kummer subset-product condition by complement. In particular, the all-three-odd O target forces \(N=1\), impossible because \(E_1\) has rank zero whereas a positive cuboid configuration generates rank at least two. In the all-three-odd T target, the product-\(t_i\) condition is automatic; only \(\prod(1-t_i)\) being a square remains. This is a structural simplification of the rank-two case analysis, not an exclusion of the T branch or rank-three configurations.


The remaining all-three-odd T-target condition has a useful physical/Euclid form. For the three derived triangles,
\[
\prod_i(1-t_i)=
\frac{8A^2B^2C^2}
{(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)}.
\]
It is square iff
\[
(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)=2s^2.
\]
If \((m_i,n_i)\) are the primitive Euclid parameters of the three derived triangles after dividing by \(K_i\), the same condition is
\[
\prod_i m_i(m_i+n_i)\ \text{is a square},
\]
because each \(H_i+U_i+V_i=2K_i m_i(m_i+n_i)\) and \(K_AK_BK_C\) is square. The cross-triangle gcd pattern among the six factors \(m_i,m_i+n_i\) is now the concrete open target; no cross-triangle coprimality is assumed. See CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md.


## E1 5-adic normalization signature (2026-12-09)

Known Euler-brick divisibility by 5 plus the pairwise-coprime six-atom trident forces exactly one of u,v,e,q_A,q_B,q_C to contain 5. Pulling this through h_A=gq_A, h_B=gq_B, h_C=gq_C, with q_A|g and q_B,q_C coprime to g, yields only supports 000, 010, 001, 111 and the exact valuation forms in E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md. This is a global necessary condition on the E1 normalization data; it eliminates no cuboid branch by itself.


### Residual all-odd T branch: physical denominator and Euclid-factor identity (M-15)

Write \(v_i=(1+t_i)/(1-t_i)\), \(W^2=\prod_i v_i\), and \(Z^2=1+W^2\). The all-odd T reduction already gives \(\prod_i(1-t_i)=4/Z^2\). The derived-triangle identity
\[
\prod_i(1-t_i)=\frac{8A^2B^2C^2}{P},\quad
P=(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)
\]
therefore yields
\[
P=2(ABCZ)^2.
\]
Since \(P/2\) is an integer, \(ABCZ\in\mathbb Z\); the reduced denominator of \(Z\) divides \(ABC\).

For primitive Euclid parameters \((m_i,n_i)\) on the three derived triangles, and \(K_0=uveq_Aq_Bq_C\),
\[
P=8K_0^2\prod_i m_i(m_i+n_i),
\quad
\prod_i m_i(m_i+n_i)=\left(\frac{ABCZ}{2K_0}\right)^2.
\]
Thus \(2K_0\mid ABCZ\). This is the same remaining T-target square condition in physical coordinates, not an independent descent. Cross-triangle prime support among the six Euclid factors remains open. Full proof: THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md.

### Rank-three scope correction

K-06 is withdrawn: the claim that the rank-two primitive-relation Kummer table covers generated rank three was false. K-07 records the actual scope. No rank-three reduction is established in this repository.


The Euclid-factor square yields an exact local parity condition. For every prime \(p\), if \(e_i(p)=v_p(m_i)+v_p(m_i+n_i)\), then \(e_1+e_2+e_3\) is even. Thus the three parity bits are 000, 110, 101, or 011. Since \(\gcd(m_i,m_i+n_i)=1\), a prime divides at most one factor within each triangle; for \(p=2\), all \(m_i+n_i\) are odd and \(\sum_i v_2(m_i)\) is even. This does not imply cross-triangle coprimality. See §6 of THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md.


## 8. Full-surface geometry and modular crosswalk (literature-derived)

The full box surface has a level-8 modular description over the Gaussian field (Freitag–Salvati Manni), a rank-64 geometric Picard lattice with discriminant −2^28 and explicit Galois/automorphism action (Stoll–Testa), and eleven genus-5 fibrations with lower-genus quotients. Its Euler-brick K3 quotient has fifteen elliptic fibrations. The symmetric-differential literature gives node-intersection constraints for low-genus curves; Stoll–Testa sharpen these to exceptional-divisor intersection at least 8 for non-conic rational curves and at least 4 for genus-one curves.

These results do not automatically apply to the repository's six-line auxiliary K3, product-only K3, or semi-perfect Kummer surfaces. The required connecting arrows are explicit rational maps/function-field inclusions and branch-divisor comparisons. The next geometric dependency is: identify our rational pencils and double covers among (or prove distinct from) the Stoll–Testa fibrations/quotients; then use the Picard lattice and exceptional-divisor bounds to constrain their arithmetic loci. See `DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md`.


## 9. New congruent-number / rational-cuboid interface

Paulsen–West (2022) gives a necessary condition involving a common congruent number for the three Heron angles of the derived cuboid and excludes the rank-one case. This may be a direct external counterpart of our common-area (N) and three Beauville character classes, but equality of the invariants has not been established. Required dependency chain: recover their formulas → express them in (t_1,t_2,t_3) → identify the square class → compare local Selmer conditions → determine whether rank-one exclusion follows from or strengthens our existing rank arguments.

Tou (2025) parameterizes rational cuboids (edges plus face diagonals only) using elliptic-curve methods. This belongs to the Euler-brick layer; the final body-diagonal condition is an additional lift/cover. Compare Tou's elliptic curve and exceptional parameters with Colman's quartic and the Peschmann master tuple before importing anything.

MacLeod's almost-cuboids and the Sawyer–Reiter/Sokolowsky–VanHooft–Volkert–Reiter perfect parallelepipeds change the metric geometry. They are technique sources and contrast models, not instances of the orthogonal cuboid surface. An orthogonality specialization map would be required for transfer.


The E1 normalization gives a sharp completion of M-19: h_A/g=q_A, h_B/g=q_B, h_C/g=q_C, with q_A|g and q_B,q_C coprime to g. Either q_B or q_C as an added selector kills the sole kernel [e q_B q_C] and raises the combined incidence rank to 6; q_A alone does not. This is the exact algebraic role of the two even-edge E1 orientations. See §7 of `ATOM_VISIBILITY_MATRIX_2026-12-09.md`.


For the M-19 residual class, the q-atom support gives 3|e q_B q_C iff 3|e. At 5, the unique-atom theorem gives odd residual valuation exactly for the e,q_B,q_C orientations; in the equal E1 signatures this distinguishes e from u,v. These are exact local fingerprints, not a signed-half-angle allocation theorem.


## 0.2 Repository-wide crosslink matrix

SECOND_GENERATION_CROSSLINK_MATRIX_2026-12-09.md is the expanded navigation layer linking the physical six-atom decomposition to the derived-triangle/Beauville character plane, product-only support and m_1 square theorem, master-tuple E1 gcd trident, Kummer-T prime allocation, fixed-N congruent-number fibers, p^2q orbit closures, Sharipov polynomial sieves, and auxiliary K3/Vojta geometry. It also pairs computational artifacts with their evidence targets and records where geometric models must not be conflated. Its main unresolved arrow is atom(p) -> half-angle index/sign -> Delta_i^±; the matrix does not assert this map.


## K4 graph interpretation of the incidence dependencies

The six atoms are edges of (K_4) on (A,B,C,D). The physical incidence map is the binary vertex-edge incidence matrix, with cut space as row space and cycle space as kernel. The three derived-triangle characters are cuts and hence add no row rank. The product-only partial-coordinate selector observes the star at (A), leaving the opposite triangle (BCD) as the unique invisible cycle; either (q_B) or (q_C) observes an edge of that triangle and completes the matrix. The graph explanation is exact, but it is support-level only. To reach the Kummer-T branch, a further weighted prime-state map must identify the unique nonunit (t_i) and the sign-selected (Delta_i^\pm). The graph note records this as an open bridge, not an established implication.


## Opposite-edge square-class quotient (M-20)

Pair the six K4 gcd atoms into the three opposite-edge pairs (u,q_B), (v,q_C), (e,q_A), and set X=[u q_B], Y=[v q_C], Z=[e q_A]. Then the derived-triangle classes are [K_A]=XY, [K_B]=YZ, [K_C]=XZ. The matrix H=[[1,1,0],[0,1,1],[1,0,1]] has rank 2 and kernel generated by (1,1,1). Thus the Beauville character plane sees the three opposite-pair classes only modulo a common square-class twist. This is a compression of the K4 edge data, not the same kernel as the K4 cycle space or the M-19 residual class. The next unresolved bridge is whether signed p-adic valuation gaps on opposite pairs, plus the common twist, determine the Kummer-T half-angle index and Delta sign. See OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md.


**M-20 refinement.** The lost common twist is exactly L=[uve q_Aq_Bq_C]=XYZ, whose square is K_AK_BK_C. Hence the three derived-triangle character classes together with L recover the opposite-edge pair classes: X=L[K_B], Y=L[K_C], Z=L[K_A]. The remaining missing map is now narrower: translate these recovered opposite-edge classes and their valuation gaps into the unique Kummer-T index/sign.


## Joint incidence–opposite-pair reconstruction (M-21)

The matrices from M-16/M-19 and M-20 can be stacked. With atom order (u,v,e,q_A,q_B,q_C), the physical K4 incidence M, product-only partial-coordinate selector P, and opposite-edge pairing O satisfy rank([M;P;O])=6 over F2. Indeed the first two rows of O suffice once M and P are present. By contrast rank([M;O])=4, and rank([M;P])=5 with residual kernel generated by the B-C-D triangle (e,q_B,q_C). The combined views therefore reconstruct every atom parity bit. See JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md and its exhaustive 64-state script.

This is a parity-level theorem only. It does not provide valuation magnitudes, the signed edge-gap to half-angle map, or an E1 contradiction. The next dependency is to lift each parity coordinate to exact p-adic valuation data, then substitute the formulas for t_i and explicitly handle cancellation in EF+BC, EG+AC, FG+AB.


## M-27 genus-five half-Kummer interface

`GENUS_FIVE_ELLIPTIC_HALF_KUMMER_SUM_MATRIX_2026-12-10.md` (M-27) depends on the genus-five coordinate/elliptic-half formulas in `GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md` and the standard split-cubic Kummer map. It reuses the pairwise-product quotient matrix from `OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md`. It is downstream of, but does not prove more than, M-25's atom-to-T-index support classification in `DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md`. The unresolved dependency is a valuation theorem connecting the six sum forms (B+E,B+G,B+D,E+G,E+D,G+D) to the six original gcd atoms and selected signed factors. No implication to G-01 is present.


## M-28 dependency: physical prime support to genus-five half-Kummer data

`M-25 -> M-27 -> M-28`: M-25 classifies the unique T-index from the physical atom; M-27 gives the six linear sum factors in the three elliptic halves; M-28 uses the exact sum–difference products to compute local parity vectors and the stacked rank-5 Kummer map. M-28's audit certifies identities and the F2 map only. Next dependency: add the fourth quotient `E_Sigma` and derive the simultaneous four-quotient local image. No arrow to G-01 is established.


## M-29 dependency: fourth quotient and complete sum-K4 face system

`M-26 -> M-27 -> M-29`, with the local valuation input from `M-28`: the imported Cipollini half `Q_Sigma` factors into pairwise products of `(E+G,E+D,G+D)`. This is the fourth triangular face of the sum K4. Its three rows are already in the span of the first three quotient maps, so the full `12×6` map has rank 5 and common-twist kernel. Next task: local Kummer-image compatibility at each prime, not further F2 rank growth. No implication to G-01 is established.


## M-30 dependency: sum-edge bit to two elliptic faces

`M-28 -> M-29 -> M-30`: the physical atom determines at most one odd sum-edge bit; the four quotient maps assign that bit to the two triangular faces containing the edge. This gives an exact two-face local Kummer support pattern. It does not determine whether the bit is nonzero for a given prime, nor does it imply local Selmer incompatibility or G-01.


## M-31 dual-graph packaging

`M-28 -> M-29 -> M-30 -> M-31`: the local sum parity selects a sum-K4 edge; its two incident faces are the nontrivial quotient halves; the dual K4 turns that pair into one dual edge. The physical support strata `v,e,q_A,q_B,q_C` and singleton `B` label the six dual edges bijectively when their bit is nonzero. M-31 adds no new arithmetic beyond the preceding claims.


## M-32 dependency: exact magnitude of the selected torsion valuation

`M-18 + K-02 + M-23–M-25 -> M-32`: M-18 supplies the odd endpoint-sum/gap parity in each physical support stratum; K-02 supplies the exact-one nonunit allocation in the all-odd rank-two T branch; M-23–M-25 identify the selected index. The odd-prime valuation-pair lemma then gives exact magnitude: endpoint gap on ordinary atoms, endpoint sum on diagonal atoms, and lone valuation on singleton A/B/C supports. The sign remains the sum-versus-difference choice. M-32 is a local refinement and has no arrow to global nonexistence claim G-01.


## Literature-derived branches (2026-12-10)

- M-04 ↔ Peschmann Lemma 4.13: same canonical \(g_0\) normalization; M-04 refines it by the coprime split \(\delta c\). Peschmann Proposition 4.21 adds two disjoint Gaussian gcd channels, but no formula yet maps them to physical K4 atoms.
- M-32 ↔ Peschmann Proposition 4.10: both require odd-prime valuation analysis of a sum of two terms, with cancellation when valuations tie. The identities differ; this is a methodological analogy, not a direct implication.
- M-28–M-32 ↔ Cipollini's four genus-five elliptic quotients: local support and valuation magnitude are complementary; the signed factor/half-Kummer bridge remains open.
- Solovyov's common-odd-leg divisor chart has no established arrow to the six-atom matrix. The map \(f_i\mapsto\) atom subset is an open problem; its 2-adic split is separate from odd-p M-32.
- Sato's projective cuboid surface and Cipollini's genus-five master-tuple fibre are different varieties. No rational correspondence is currently established.
- Yi Yu's prime-cofactor bound is abstract-only and unaudited; if proved, it may translate into weighted constraints on incident atom valuations of an edge. No dependency arrow is recorded until the primary proof is checked.

Full reading notes and source caveats: LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md.


## M-41 Gaussian signed-channel crosslink (2026-12-10)

The q_A torsion sign rho_1 is now identified with Peschmann's Gaussian gcd bundle: rho_1=+1 iff p divides G_-=gcd(am-bn,an-bm)=d_{++}d_{--}, and rho_1=-1 iff p divides G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+}. Peschmann 2604.28072 Theorem 2.1 already gives the disjoint product g_+g_-=g; M-41 resolves the four signed subchannels and links them to M-38. Since G_±²|f1, q_A primes have f1 valuation at least two and cannot be generic exponent-one blockers. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md.




## Final consolidated M-theorem architecture (2026-12-10)

The active registry contains seven families. The main coordinate chain is M-75 (physical atom and master normalization) → M-76 (derived-triangle congruent squareclasses) and M-78 (odd-prime torsion/genus-five fingerprint) → M-79 (Gaussian triangle network and E1 square-factor architecture). M-77 is the F2 observation/decoder layer over the same six atom bits. M-80 is an external unbuilt edge-prime theorem; M-81 is an unrelated conditional Picard-lattice check. Full transitive aliasing and the exact limits of every arrow are documented in [M_THEOREM_CONSOLIDATION_2026-12-10.md](../M_THEOREM_CONSOLIDATION_2026-12-10.md).

## Product-diagonal triangle: physical atoms to E1 common content

The note PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md proves, for a hypothetical primitive perfect cuboid,
\[
(EF)^2=(BC)^2+(AD)^2,\qquad \gcd(BC,AD,EF)=uvq_Bq_C=uvH,
\]
where H=gcd(R,L)=q_Bq_C is the M-79 E1 common content. Dividing by uvH gives a primitive Pythagorean triple. This makes precise a previously distributed distinction: ordinary-edge atoms u,v normalize the product triangle but are absent from H; diagonal atoms q_B,q_C occur in both normalizers. On either equal-valuation q_B/q_C stratum, M-54's lambda_p is the same primitive-triangle slope EF/BC and obeys lambda_p^2-1=delta_p^2. This is a cross-family corollary; it does not determine lambda or imply E1.


## 0.3 Three perfect matchings and the derived-triangle normalizer matrix

The six atoms are the six edges of the physical K4. The three derived triangles use the three perfect matchings \((e,q_A)\), \((u,q_B)\), \((v,q_C)\) as their leg pairs; their gcd normalizers are the complementary four-cycles \(K_A=uvq_Bq_C\), \(K_B=veq_Aq_C\), \(K_C=ueq_Aq_B\). Their pairwise gcds recover the omitted third matchings: \(\gcd(K_A,K_B)=vq_C\), \(\gcd(K_A,K_C)=uq_B\), \(\gcd(K_B,K_C)=eq_A\). At parity level the rows are \(k_A=b+c\), \(k_B=a+c\), \(k_C=a+b\), so they add zero rank to the physical incidence system. This gives a compact incidence bridge from M-76/M-77 to the dual genus-five Kummer K4 (M-31) and the E1 visibility layers (M-79/M-82); it is not an extra arithmetic obstruction. See THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.


## Three-triangle torsion star-code dependency

The star-code corollary `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md` has the exact dependency chain

`M-76 (three primitive matching triangles and common area) + M-78 (complete atom-to-t_i support/index map) + M-82 (q_B/q_C equality v_p(D)=v_p(q_i) on p|N) -> three-triangle star code`.

Its output is a six-position leg-incidence vector: exactly one leg in each primitive triangle is p-divisible, and the three positions form the star centered at B for t2, C for t3, or A/D for t1. The q_B/q_C input is essential; without M-82 their normalized-leg positions are not fixed by the earlier support theorem alone. This is a corollary, not a new obstruction.


## Valuation-leader star cross-family consequence

`VALUATION_LEADER_STAR_THEOREM_2026-12-10.md` composes the six-atom pairwise-coprime support theorem with the three matching-triangle normalizers. For odd p|N, support size is one or two and the positive valuations have a unique leader; subtracting the three matching minima leaves exactly the three K4 edges incident to that leader. This geometric implication is independent of the Kummer rank/target. Only the final label of the center by t1/t2/t3 depends on the all-odd rank-two T branch. The star vectors form the four vertex rows of the K4 cut code. This does not imply any global contradiction.

## Weighted star valuation decoder (M-83)

The dependency chain is

`six pairwise-coprime physical gcd atoms + three exact matching-triangle normalizers -> valuation-leader star (VALUATION_LEADER_STAR_THEOREM_2026-12-10.md) -> weighted profile`.

For an atom-supported prime with endpoint valuations r,s, the three positive star-leg valuations are (r+s, |r-s|, |r-s|); the sum occurs on the normalized leg corresponding to the supporting atom. Hence the weighted star itself recovers the physical atom and the unordered endpoint valuations. For singleton support it gives (r,r,r). Composing with M-32 in the all-odd rank-two T branch gives an independent torsion-magnitude check: gap for ordinary atoms, sum for diagonal atoms. This is M-83, a local reconstruction theorem, not a global obstruction. The sign still requires the Gaussian orientation character.

## Third-wave Gaussian/common-hypotenuse literature dependencies

The literature chain now has a clear three-part structure:

- Wongpradit–Sangwisut 2023: primitive Gaussian Pythagorean triples factor freely into prime-Gaussian-hypotenuse generators; Lemma 10 gives an exclusive local conjugate/direct composition selector.
- Korec 1992: simultaneous Gaussian allocations for the three body-diagonal triangles and a common quadratic compatibility equation; its Theorem 3.2 is exactly the face equation (B^2+C^2=G^2), not an additional cuboid constraint.
- AMRAL 2026: common-hypotenuse Gaussian enumeration, a 2-adic seven-state gate for (g=p^2q), and a 22-orbit unresolved frontier.

The repository adds the physical six-atom normalization, M-41/M-42 signed torsion/Gaussian channel, M-53 q_B/q_C E1 composition translation, and M-83 odd-prime weighted star decoder. The unbuilt bridge is a coupled six-triangle Gaussian generator matrix, followed by an exact translation of the AMRAL 2-adic state valuations to the three primitive (q_A,q_B,q_C) body triangles. Keep the odd-prime atom layer and 2-adic common-hypotenuse layer as separate blocks until a proof relates them. Full reading note: THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md.

## Genus-five 2-cover descent: method lead, not a current dependency

Hast (arXiv:2009.10313v4) constructs genus-five Kummer hyperplane sections from 2-coverings of genus-two curves and proves their Jacobians are isogenous to restrictions of scalars of elliptic Jacobians. Its explicit divisor pullback formulas offer a route to valuation-incidence matrices. Before applying it to the cuboid program, one must construct a suitable genus-two quotient and a rational map to the master fibre; the current Cipollini genus-five curve is not identified with Hast's covering curve. This remains a method lead, not an arrow in the active theorem dependency graph.

## M-84: geometric S4 action on the K4 atom module

The cuboid surface's four square-coordinate labels (A^2,B^2,C^2,-D^2) have six pair sums indexed by K4 edges. Those six edges are the physical atom labels (u,v,e,q_A,q_B,q_C). Stoll–Testa's geometric S4 action therefore induces a natural edge-permutation module. M-22 transports this action through its six-observation basis using (T_\sigma=MP_\sigma M^{-1}); M-83's star is the weighted decoration of the same K4 incidence geometry. This is a literature/representation crosslink, not an arithmetic symmetry on positive integer cuboids. Full note: S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md.

## Gaussian norm-one group prior art (Zanardo–Zannier 1991)

The primitive Gaussian Pythagorean group is the norm-one torus (N_{mathbb Q(i)/mathbb Q}(z)=1) under (z=a/c+ib/c). Zanardo–Zannier's general number-field theorem decomposes its free part through conjugate split prime ideals, with a class-group correction; over (mathbb Z[i]), the PID property removes that correction and leaves split-prime generators. The global unit torsion (\{\pm1,\pm i\}) is separate from the local conjugate-prime orientation character (\rho_i) in M-42. The individual-triangle group law is established prior art; the repository's new dependency is the simultaneous six-triangle shared-side coupling and its M-53/E1 and M-42 torsion translations. See THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md and LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md.


## 0.4 Fifth-factor weighted support → Gaussian splitting → physical B-star (M-92)

M-90's unique nonsquare weighted sum/difference product is
\[
(VE+UG)(VE-UG)=(V^2-U^2)B^2.
\]
For an odd prime p dividing either weighted form, p|B or p|V²−U². In the second case the primitive Euclid identity gives W²≡2U² (mod p), so p≡1,7 (mod 8). Thus p≡3,5 (mod 8) in either weighted form forces p|B, especially 5|B. Under the hypothetical perfect-cuboid setting, M-75's one-atom 5 law then puts the unique 5-atom among the three B-incident atoms v,e,q_B. M-88 identifies exactly this triple as the physical B-star genus-five cover. The exceptional p≡1 mod 8 part splits in Q(i), while p≡7 mod 8 is inert.

Logical chain: M-90 product identity + primitive Euclid triangle → M-92 Legendre support dichotomy → M-75 physical one-atom 5 localization → M-88 B-star genus-five support. M-91 says the fifth Kummer vector is affine-dependent on the four earlier quotient vectors, so M-92 adds support information, not a sixth independent Kummer rank. Do not infer that 5 actually divides either weighted form; do not identify this with the q_B composition bit; do not merge the v/e ordinary-edge cases with q_B common-content.
See WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md.


## 0.5 Omitted triple character → opposite K4 edges → fifth-factor quotient (M-93)

The six M-89 half-function characters omit exactly \(\chi_{UVW}\). Adding this character pairs \(\chi_U\leftrightarrow\chi_{VW}\), \(\chi_V\leftrightarrow\chi_{UW}\), and \(\chi_W\leftrightarrow\chi_{UV}\). M-88 identifies the pairs with opposite edges \(BE/GD\), \(BG/ED\), and \(BD/EG\) of the second K4. These are exactly the three pairs collapsed by M-91's fifth-factor map on the M-28 one-hot local states. The stabilizer of \(\chi_{UVW}\) in \(GL(3,2)\) is \(S_4\), with its natural six-edge permutation action. Thus the fifth-factor opposite-edge quotient is the quotient by the omitted triple-character involution on the six retained characters. M-46's four-quotient map still separates the seven admissible local states.

The physical atom K4 in M-84 and the genus-five second K4 in M-88 therefore carry isomorphic abstract S4 edge modules, but no equivariant arithmetic map between their edge labels has been constructed. Do not identify the two K4 bit-vectors or infer a map to Gaussian orientations. Full proof and audit: GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md.


## M-94 cross-program factorization

\[
\begin{array}{ccc}
\text{physical atoms }x & \xrightarrow{O} & \text{three opposite-edge classes }(X,Y,Z)\\
& & \downarrow H\\
& & (K_A,K_B,K_C)
\end{array}
\qquad
\begin{array}{ccc}
\text{genus-five sum edges }s & \xrightarrow{\Pi} & \text{three opposite-edge parities }(\eta_1,\eta_2,\eta_3)\\
& & \downarrow H\\
& & \text{fifth-factor Kummer output }\Phi(s)
\end{array}
\]
The same triangle-incidence matrix \(H\) occurs in both diagrams. The first compression is M-20/M-22; the second is M-91/M-93. The exact alignment of matching-class labels is M-94. The diagrams are parallel but their inputs are not identified: the open dotted bridge is a valuation-sensitive arithmetic map \(Ox\leftrightarrow\Pi s\), requiring the six sum/difference cancellation identities and the singleton-B case. M-94 adds no edge to the implication chain leading to E1 or nonexistence.


## M-95 legacy-to-modern arithmetic bridge

\[
s=\frac{B+iC}{D-A}
\quad\longrightarrow\quad
c_1=[s]=
\begin{cases}
[2eq_A],&v_2(B)<v_2(C),\\
[eq_A],&v_2(C)<v_2(B),
\end{cases}
\quad\longrightarrow\quad
Z=[eq_A].
\]
Here \(e=BC\) and \(q_A=AD\) denote the corresponding physical gcd atoms (more precisely \(e=\gcd(B,C)\), \(q_A=\gcd(A,G)=\gcd(A,D)\)). The 2-factor is the Gaussian unit correction \([i]=[2]\), selected by the parity orientation of the primitive triangle \((B/e,C/e,G/e)\). This connects the older \(Q(i)\)-twist coordinate to the physical K4 matching class \(Z\) in M-20. It is a necessary squareclass identity, not a link from the genus-17 Selmer set to the genus-five Kummer system.


## M-96 exceptional-prime support intersection

For \(p=3,5\):
\[
\operatorname{Supp}(c_1)\subseteq\{e,q_A\},\qquad
p\mid(VE\pm UG)\Longrightarrow p\mid B.
\]
For \(p=5\), M-75's unique-atom theorem puts the 5-divisor in \(\{v,e,q_B\}\). If the same \(p=3\) or \(5\) occurs in \(c_1\) and a weighted sum, the common atom must be \(e\): the alternative \(q_A\) would also force \(p\mid v\), contradicting pairwise coprimality. This is a support-level intersection, not a valuation equality.

## M-97: legacy twist coordinates are the physical matching coordinates

\[
(c_1,c_2,c_3)=(2^\epsilon Z,Y,X),\qquad
(X,Y,Z)=([uq_B],[vq_C],[eq_A]),\qquad
\epsilon=\mathbf1_{v_2(B)<v_2(C)}.
\]
This is the common squareclass input layer linking the legacy \(Q(i)\)-twist package to the physical K4 opposite-edge quotient. Applying the existing \(K_A=XY,K_B=YZ,K_C=XZ\) map gives the derived-triangle character formulas in M-97. No edge is added from this coordinate dictionary to the genus-17 Selmer set or the genus-five full-five descent: those covering constructions remain distinct.


## M-98: B-star transversal of the legacy twist matchings

\[
\begin{array}{c|c|c}
\text{legacy twist}&\text{physical opposite pair}&\text{B-star representative}\\
c_1&(e,q_A)&e\\
c_2&(v,q_C)&v\\
c_3&(u,q_B)&q_B
\end{array}
\]
For 5-adic support, M-92 and M-75 give the weighted-sum window \(\{v,e,q_B\}\), so each legacy twist pair meets it in exactly one atom. For 3, M-92 only forces divisibility of (B); the common twist channels are (c_1/e) and (c_2/v), with (c_3) excluded. This is the graph-theoretic reason the B-star is the natural shared support locus for the three twist coordinates.


## M-99 common K3 matching-character interface

\[
T=HO,\qquad \Phi=H\Pi,\qquad
\xi=(X,Y,Z)=(c_3,c_2,2^\epsilon c_1).
\]
M-94 supplies the common \(K_3\) incidence operator \(H\); M-97 supplies the legacy twist coordinate chart. The two precompressions \(O,\Pi\) and their arithmetic inputs remain distinct. The legacy genus-17 covers and genus-five master-fiber curve are not identified.


The legacy twist product is the common-twist normalizer:
\[
[c_1c_2c_3]=[2^\epsilon XYZ].
\]
The known \(2^\epsilon\) correction recovers the total matching product \(XYZ\), which selects the representative in the diagonal kernel of the pairwise-product map.


The matrix \(H\) is exactly the additive \(\mathbb F_2\) matrix of M-20's pairwise-product quotient \((X,Y,Z)\mapsto(XY,YZ,XZ)\), including its diagonal common-twist kernel. The common K3 interface is therefore the same operator as the opposite-edge squareclass quotient.


## M-100 quarter-character normal form

\[
([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3),\qquad
[W_AW_BW_C]=[2].
\]
This is the M-20 pairwise-product operator after the fixed middle-coordinate correction by 2. M-97 supplies the legacy twist chart; the quarter-character theorem supplies the orientation branch; the total twist product fixes the diagonal kernel.


## M-101 modular \(X(8)\) twist identification

\[
s=\frac{B+iC}{D-A}=\frac{A+D}{B-iC}=\xi,\qquad
(d_1,d_2,d_3)=(2c_1,c_3,c_2)=(2^{1+\epsilon}Z,X,Y).
\]
This composes the legacy Gaussian parameter with the source-inspected modular \(X(8)\) twists and M-97's physical opposite-edge dictionary. The base squareclasses coincide; the covering curves and Selmer groups remain unidentified.


## M-102 exceptional-prime support in the modular chart

M-92 localizes 3/5 weighted-sum divisors to \(B\). M-75 gives a unique 5-atom; M-101 translates the three matching windows into \(d_1,d_2,d_3\); M-100 sends a single twist support to the two \(W\)-products containing it. At 3, q-atoms are units and pairwise coprimality leaves only \(d_1/e,d_3/v\) as possible overlaps.


## M-103 E1 normalization signature refinement

For 5 dividing a weighted sum, M-92/M-75 restrict the unique atom to \(e,q_B,v\), yielding E1 support \(000/111,010,000/111\), respectively. At 3, \(q_A,q_B,q_C\) are units, so the three E1 normalizers always have equal valuation.


## M-104 information-content audit

Coordinate-redundant family: M-20/M-94/M-99/M-100 (same \(K_3\) pairwise-product operator), M-97/M-101 (legacy and modular twist charts), and M-91 (fifth Kummer block is affine-dependent and adds no rank).

Complementary arithmetic families: physical atom support (M-22/M-75), sparse sum-edge Kummer support (M-28/M-46), E1/Gaussian and Euclid-factor conditions (M-42–M-87), and weighted-sum prime support (M-90/M-92). Their conditional intersections are M-102/M-103. The unresolved edge is valuation/sign-level compatibility and global simultaneous realization.


## M-105 exact identification of E1 and physical K4 atoms

\[
q_A=\gcd(A,G)=\gcd(A,D),\quad
q_B=\gcd(B,F)=\gcd(B,D),\quad
q_C=\gcd(C,E)=\gcd(C,D).
\]
This is an exact gcd lemma applied to the three face/body Pythagorean identities. It validates the atom-level composition M-97 \(\to\) M-101 \(\to\) M-102/M-103.


## Integrated global-constraint dependency chain M-107–M-111

M-83's weighted valuation-leader star yields M-107: for every odd prime dividing (N=\operatorname{sf}(ABCD/2)), the total valuation across the six normalized matching-triangle legs is odd. Separately, external M-80 edge-prime bounds give M-108, the conditional incidence lower bound (\omega(N_{\rm odd})\ge4). M-109 classifies the equality case and forces a prime-power body diagonal. Korec 1992, Theorem 5.1 excludes that case, giving M-110: (\omega(N_{\rm odd})\ge5), still conditional on M-80. The dependency is therefore
[
M	ext{-}80+M	ext{-}83\Longrightarrow M	ext{-}108
\Longrightarrow M	ext{-}109
\xrightarrow{\text{Korec 5.1}}M	ext{-}110.
]
M-107 is a separate scalar consequence of M-83, not an extra edge in the prime-count argument.

M-111 comes from the primitive A-C face triangle and M-90's identity
[
(VE+UG)(VE-UG)=(V^2-U^2)B^2.
]
It forces the inert (7\bmod8) valuation parity of the exceptional fifth-half weighted pair to equal (1_{C>A}). This does not imply the prime divides (N) or a physical gcd atom and is not connected to M-108–M-110 without a new divisibility theorem.



## M-112 cubic divisibility refinement of the six-leg product

M-83's exact weighted star profile gives M-107's odd valuation parity, but retaining the actual exponents yields the stronger statement
\[
N_1^3N_2^5\mid\mathcal P,
\]
where \(N_1\) is supported on singleton vertices and \(N_2\) on two-vertex physical gcd atoms. The prime-local totals are \(3r\) and \(3r-s\ge5\), respectively. Thus M-112 strictly strengthens M-107 and implies \(N_{\rm odd}^3\mid\mathcal P\). This is still only a lower divisibility bound; it has no outgoing contradiction edge until an independent upper bound or exact formula for \(\mathcal P\) is found. See CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md.


## Four-star aggregate valuation decoder (M-114)

M-83's six normalized-leg valuations can be compressed into the four vertex-star products \(Q_X=\prod_{Y
e X}L_{XY}\). For every odd \(p\mid N_{\rm odd}\), their valuation vector is \((3r,r,r,r)\) for singleton support, or \((3r-s,r+s,r-s,r-s)\) for edge support \(\{X,Y\}\) with leader \(X\). The unique maximum and second level recover the support vertices, and the three levels recover \(r,s\). All four valuations are positive odd, so N_odd divides gcd(Q_A,Q_B,Q_C,Q_D). This is an injective compression on all admissible local states; it does not add a contradiction edge to the global nonexistence problem. See M-114 and its audit.


## E1 parameter-product gcd constraint

Under the master-square and E1-square hypotheses, let (S=\sqrt{f_1}). The complementary-difference identity gives
\[
S^2+(V_1V_2)^2=(W_1W_2)^2.
\]
Since (gcd(W_1W_2,V_1V_2)=q_Bq_C) and (V_1V_2=4abmn),
\[
\boxed{\gcd(S,abmn)=q_Bq_C.}
\]
This makes the E1 common-content atoms the exact, full prime-power intersection between the space-diagonal norm root and the four Euclid parameters. Combined with M-39/M-40's (gcd(S,U_1U_2)=gq_A), it gives the E1 root's two complementary gcd channels. It is a necessary condition and a useful prime-allocation filter; it does not contradict E1. Full proof and literature comparison: `E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md`.


## M-116: matching-hypotenuse square product

Compose the three exact matching-triangle normalizers with the six pairwise-coprime physical gcd atoms. The incidences give the positive integers \(x_E=E/(vq_C)\), \(x_F=F/(uq_B)\), \(x_G=G/(eq_A)\), and the three primitive matching hypotenuses factor as \(h_A=x_Ex_F\), \(h_B=x_Ex_G\), \(h_C=x_Fx_G\). Hence their product is \((x_Ex_Fx_G)^2\). This is an exact pairwise-factorization law and primewise even-total-valuation constraint, with no outgoing contradiction edge yet. It connects the physical six-atom layer to the matching-triangle layer and includes the E1 common content \(H=q_Bq_C\) in \(K_A\). It has no outgoing contradiction edge yet. Full proof: THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md.


## M-116 × M-83: coprime hypotenuse square root

Let \(Z=x_Ex_Fx_G=\sqrt{h_Ah_Bh_C}\) be the integer square root from M-117 and \(N=\operatorname{sf}(ABCD/2)\). M-83 puts every odd \(p\mid N\) on one normalized leg in each matching triangle; primitive hypotenuses are coprime to their legs. Since \(h_A=x_Ex_F\), \(h_B=x_Ex_G\), \(h_C=x_Fx_G\), such a prime divides none of the three \(x\)-factors. All three factors are odd, so \(\gcd(N,Z)=1\). This is a new cross-program necessary condition, not a contradiction. See THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md.

## 1.3 Six-hypotenuse cross-network squareclass (M-118)

M-116 gives the square product of the three primitive matching-derived hypotenuses, (h_Ah_Bh_C=Z^2). M-117 gives the three-body product (H_AH_BH_C=D^2T), where (T=gcd(H_A,H_B,H_C)=D/(q_Aq_Bq_C)). Therefore the product of all six primitive hypotenuses is ((DZ)^2T), and its squarefree class is exactly sf(T). M-116 also gives gcd(Z,D)=1, so the matching-network square root is coprime to the full body-diagonal hypotenuse system. This is a cross-network identity, not a contradiction.


## M-119 six-triangle diagonal-prime isolation

For every odd \(p\mid D\), M-116/M-83 imply \(p\nmid h_Ah_Bh_C\), while M-117 implies that \(p\) divides at least two of \(H_A,H_B,H_C\). It divides all three exactly when \(p\mid T=\gcd(H_A,H_B,H_C)\). The two-occupancy case is precisely diagonal support \(XD\) with the physical edge endpoint valuation larger than the body-diagonal valuation; the missing body coordinate is \(H_X\). Thus the six primitive hypotenuses have a sharp prime occupancy split: body-diagonal primes occur only in the body-derived block, with occupancy 2 or 3, and the 3-overlap is exactly \(T\). This is a synthesis corollary, not an obstruction. Full proof and E1 layer interpretation: SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md.


## M-120 E1 residual body-overlap exponent gap

Assume master-square and E1-square, so \(S=gD\). If \(p\mid T\) lies on diagonal atom \(XD\), write \(d=v_p(D)>x=v_p(X)>0\). Then \(v_p(T)=d-x\). The exact E1 gcd laws imply \(v_p(U_1U_2)=v_p(g)+x\) on the \(q_A\) stratum (because \(q_A\mid g\)); after dividing the gcd channel by \(g\), its exponent is \(x\). On the \(q_B/q_C\) strata, \(v_p(abmn)=x\). Thus the normalized gcd channels recover the absorbed endpoint exponent, not the residual triple-overlap exponent. No parity conclusion for \(d-x\) follows from these minima alone; higher-order square-factor valuations and Gaussian leading units remain necessary. Full proof: E1_RESIDUAL_BODY_OVERLAP_EXPONENT_GAP_THEOREM_2026-12-11.md.


## M-121: nine-triangle cubic hypotenuse law and diagonal-prime conservation

For a hypothetical primitive perfect cuboid, write the three face primitive hypotenuses as (E/v,F/u,G/e), the three body hypotenuses as (D/q_A,D/q_B,D/q_C), and the three matching hypotenuses as (h_A,h_B,h_C). M-116 gives h_Ah_Bh_C=Z^2 and the pairwise factors x_E,x_F,x_G; the face product is QZ and the body product is D^3/Q. Therefore the product of all nine primitive hypotenuses is (DZ)^3. More sharply, for every odd p|D, the matching block is p-unit. Singleton-D support contributes exponent d to each body hypotenuse and zero to the face block. On diagonal support XD, exactly one face hypotenuse has exponent min(x,d), the two non-X body hypotenuses each have exponent d, and the X-body hypotenuse has exponent max(d-x,0). The face and X-body exponents sum to d, so the nine-hypotenuse occupancy is exactly 3 or 4 and the total exponent is 3d. Full proof and prior-art boundary: NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md. This is a synthesis theorem, not an obstruction.


## M-122: E1 gcd channels as face/body hypotenuse intersections

Assume the master-square and E1-square conditions, with S=gD. The exact E1 gcd laws and physical face/body gcd identities give
\[\gcd(S,U_1U_2)/g=q_A=\gcd(D,G/e),\qquad \gcd(S,abmn)=q_Bq_C=\gcd(D,(F/u)(E/v)).\]
Individually, gcd(D,G/e)=q_A, gcd(D,F/u)=q_B, and gcd(D,E/v)=q_C. Their product is Q=q_Aq_Bq_C, so an odd prime p|D appears in the E1 gcd channels exactly when its physical support is a diagonal atom XD; singleton-D primes are invisible to both. For a prime p on q_X, the normalized E1 gcd channel and the corresponding face primitive hypotenuse both have valuation min(v_p(X),v_p(D)); the own body hypotenuse D/q_X has the complementary valuation max(v_p(D)-v_p(X),0). Thus the E1 gcd fingerprints are precisely the body-diagonal common contents of the face primitive hypotenuses, with the residual exponent allocated to the corresponding body hypotenuse. Full proof and correction provenance: NINE_TRIANGLE_E1_FACE_BODY_VALUATION_BRIDGE_2026-12-11.md and E1_RESIDUAL_BODY_OVERLAP_EXPONENT_GAP_THEOREM_2026-12-11.md.


## M-123: face/body hypotenuse gcd matrix

For Q=q_Aq_Bq_C and T=D/Q, let F_A=G/e, F_B=F/u, F_C=E/v and H_X=D/q_X. The exact matrix is
\[
(\gcd(F_X,H_Y))_{X,Y}=\begin{pmatrix}\gcd(q_A,T)&q_A&q_A\\q_B&\gcd(q_B,T)&q_B\\q_C&q_C&\gcd(q_C,T)\end{pmatrix}.
\]
The off-diagonal row-X entries are q_X; the diagonal entry measures the overlap of q_X with the residual triple-body content T. The product of all nine entries is Q^2 gcd(Q,T). Primewise, only the row of a diagonal-atom support XD can be nonunit; its off-diagonal valuation is min(v_p(X),v_p(D)), and its diagonal valuation is min(v_p(X),v_p(D)-v_p(X)) when D is valuation-leading, otherwise zero. Singleton-D primes give a unit matrix. Full proof: NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md.


## M-124: matching/face hypotenuse gcd matrix

Set x_E=E/(vq_C), x_F=F/(uq_B), x_G=G/(eq_A). Then h_A=x_Ex_F, h_B=x_Ex_G, h_C=x_Fx_G and F_A=q_Ax_G, F_B=q_Bx_F, F_C=q_Cx_E. The proof gives gcd(x_E,x_F,x_G)=1, so the three pairwise gcds r_EF,r_EG,r_FG are pairwise coprime. With R=r_EF r_EG r_FG=gcd(h_A,h_B,h_C), the matching/face matrix is [[R/r_EF,x_F,x_E],[x_G,R/r_EG,x_E],[x_G,x_F,R/r_FG]]. Its diagonal product is R² and full entry product is (ZR)². Together with M-123 and the all-unit matching/body block, this completes the three cross-network gcd blocks. Full proof: MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md.


## M-125: nine-triangle 36-pair gcd-energy identity

Let \(\mathfrak G_9\) be the product of the 36 pairwise gcds among the nine primitive face, body, and matching hypotenuses. The three within-network products are respectively \(R\), \(ZR\), and \(D^3/Q^2\). The face/body cross-block contributes \(Q^2\gcd(Q,T)\) by M-123; the matching/face cross-block contributes \((ZR)^2\) by M-124; and the matching/body block contributes 1 because \(\gcd(D,Z)=1\). Hence
\[
\mathfrak G_9=(DZ)^3R^4\gcd(Q,T),\qquad R=\gcd(h_A,h_B,h_C),\quad \gcd(R,\gcd(Q,T))=1.
\]
After dividing by the M-121 product of all nine hypotenuses, the squarefree kernel of the normalized pairwise-gcd product is exactly \(\operatorname{sf}(\gcd(Q,T))\). This is a structural aggregate of M-121/M-123/M-124, not an obstruction. Full proof and literature boundary: NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md.


## M-126: cross-network gcd-matrix determinants

Refining M-123, put \(\Delta_X=\gcd(q_X,T)\), \(\Delta=\gcd(Q,T)\), and \(\lambda_X=q_X/\Delta_X\). Then \(\det C_{FB}=\Delta\Phi(\lambda_A,\lambda_B,\lambda_C)\). Refining M-124, put \(R=r_{EF}r_{EG}r_{FG}\) and \(\epsilon_E=x_E/(r_{EF}r_{EG})\), \(\epsilon_F=x_F/(r_{EF}r_{FG})\), \(\epsilon_G=x_G/(r_{EG}r_{FG})\). Then \(\det C_{MF}=R^2\Phi(\epsilon_E,\epsilon_F,\epsilon_G)\), where \(\Phi(r,s,t)=1-rs-rt-st+2rst\). For positive integers \(\Phi\ge0\), with equality iff at least two inputs equal 1; for odd inputs it is divisible by 4. Hence the two cross-network matrices are positive-semidefinite? **No such claim is made**; only their determinants are nonnegative, with exact singularity criteria. Full proof: NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md.


## M-127: residual-core Smith form and determinant gap

The six M-126 residual coordinates are all \(1\bmod4\): each \(\lambda_X\) divides a physical \(q_X\), which divides the corresponding primitive face hypotenuse, and each \(\epsilon\)-coordinate divides primitive matching hypotenuses. Their prime factors are therefore all \(1\bmod4\). For each residual core, the gcd of its \(2\times2\) minors is \(\delta=\gcd(r-1,s-1,t-1)\), so its Smith form is \(\operatorname{diag}(1,\delta,\Phi/\delta)\), with \(\delta^2\mid\Phi\) and \(4\mid\delta\) when nonzero. The determinant cubic is exactly 0 if at least two residual coordinates equal 1, at least 32 if exactly one equals 1, and at least 944 if none equals 1. These are sharp bounds among abstract pairwise-coprime \(1\bmod4\) triples, not claims of cuboid realization. This strictly refines M-126 but does not eliminate a cuboid support stratum, prove E1, or force \(T\) square. Full proof and literature boundary: NINE_TRIANGLE_RESIDUAL_CORE_SMITH_FORM_AND_DETERMINANT_GAP_THEOREM_2026-12-11.md.


## M-133: modulo-8 restriction on matching/face overlap primes

`M-124` supplies the pairwise overlap factors \(r_{EF},r_{EG},r_{FG}\) and the residual coordinates \(\epsilon_E,\epsilon_F,\epsilon_G\). The physical face-diagonal identities then show that any prime dividing two of \(x_E,x_F,x_G\) makes both 2 and -2 quadratic residues, so it is 1 mod 8. `M-126` identifies the matching/face singular case with at least two epsilon coordinates equal to 1; M-133 therefore gives at least two corresponding \(x\)-coordinates congruent to 1 mod 8. This is a necessary local condition only; no contradiction or branch elimination is obtained.


## Cross-era M-142 / M-171: coprime ordinary-edge factors

M-142 gives v_p(Γ)=min(c,δ) on an odd prime of an ordinary atom, where c is the smaller endpoint valuation and δ is the endpoint gap; hence p|Γ forces unequal endpoints. M-171's correction B is supported on primes dividing an ordinary atom and its corresponding normalized face hypotenuse. Primitivity of that face triangle forces the two endpoint valuations to be equal. Therefore gcd(Γ,B)=1, with no E1 hypothesis. This separates the unequal-endpoint common-area content from the balanced ordinary-edge cross-energy correction. Full proof: NINE_AREA_CONTENT_BALANCED_CROSS_GCD_COPRIMALITY_2026-12-11.md.


## M-92 × M-111: exceptional fifth-half prime-channel decomposition

M-90 supplies (K_+K_-=(V^2-U^2)B^2). M-92 says every odd prime of (K_+K_-) either divides (B) or is (1,7\pmod8); hence (3,5\pmod8) divisors are B-supported, and a 5-divisor lies in the unique B-star atom (v,e,q_B) by M-75. M-111 adds
\[
\sum_{p\equiv7\ (8)}(v_p(K_+)+v_p(K_-))\equiv\mathbf1_{C>A}\pmod2.
\]
Thus the (7\pmod8) part is an orientation-sensitive inert-Gaussian channel, while (1\pmod8) is split with no parity fixed by these results. A 7-mod-8 prime may also divide B, and no atom or N-support assignment follows for it. This is a real local crosswalk, not a new M-number or obstruction. Full note: M92_M111_EXCEPTIONAL_FIFTH_HALF_PRIME_CHANNEL_CROSSWALK_2026-12-11.md.

## M-133 / M-140: five-fold gcd-energy residue

M-124 gives \(R=r_{EF}r_{EG}r_{FG}\); M-133 forces every prime factor of each overlap factor to be \(1\bmod8\), so \(R\equiv1\bmod8\). M-140 identifies \(\mathfrak G_5=R\), \(\mathfrak G_4=R^5\Delta\), and \(\mathfrak G_2/\mathfrak G_1=R^4\Delta\). Hence \(\mathfrak G_5\equiv1\bmod8\) and \(\mathfrak G_4\equiv\mathfrak G_2/\mathfrak G_1\equiv\Delta\bmod8\). This is an exact corollary only; it does not force \(R=1\), constrain \(\Delta\) beyond the displayed congruence, or imply E1/nonexistence. Full note: FIVE_FOLD_HYPOTENUSE_GCD_ENERGY_MOD8_CROSSWALK_2026-12-11.md.


## Cross-era: the eighteen-object aggregate is the same atom character as the area / three-fold-energy aggregate

M-172 gives \([\Pi_{18}]=[2P]\), since \(EFG=PZ\). M-159 independently gives \([\Pi_A\mathfrak G_3]=[2P]\). More strongly, M-139/M-140 imply
\[
\frac{\Pi_{18}}{\Pi_A\mathfrak G_3}
=\frac{\Pi_H}{\mathfrak G_3}
=\left(\frac{DZ}{R^4\Delta}\right)^2.
\]
Thus the two late aggregates are exactly rational-square equivalent; \(\Pi_{18}\) adds no independent squareclass bit beyond M-159. M-100/M-160 then identify their quotient by the quarter-character product with the total six-atom character \([P]\). This is only the all-six physical atom parity functional, not an identification with the genus-five Kummer all-six kernel (see M-165). Full audit: EIGHTEEN_TRIANGLE_PHYSICAL_ATOM_SQUARECLASS_REDUNDANCY_CROSSWALK_2026-12-11.md.


## Cross-theorem: six-leg product versus 81-entry area–hypotenuse cross-gcd energy

M-142/M-139/M-175 give \([\mathcal L_6]=[2N]\), while M-171 gives \([\mathscr C]=[D\Omega Z\mathcal B]\). Therefore \([\mathcal L_6/\mathscr C]=[2ND\Omega Z\mathcal B]\). On a balanced prime with atom valuation \(c\) and normalized face-hypotenuse valuation \(\alpha\), the local quotient parity is \(\alpha+\min(2c,\alpha)\), which is zero for \(\alpha\le2c\) and \(\alpha\bmod2\) for \(\alpha>2c\). This is a dependent cross-network identity; it adds no independent restriction. Full derivation: `SIX_LEG_81_CROSS_GCD_ENERGY_SQUARECLASS_CROSSWALK_2026-12-11.md`.


## Cross-theorem: M-111 inert fifth-half channel is disjoint from the M-133 face-overlap core

Let R=r_EF*r_EG*r_FG. M-133 gives p | R implies p = 1 mod 8. M-111 gives the orientation-sensitive parity that the total 7 mod 8 valuation in V^2-U^2 is odd exactly when C>A; M-90 transfers that parity to K_UV^+*K_UV^-, since their product differs by the square B^2. Therefore the squarefree 7 mod 8 support of the exceptional fifth-half pair is coprime to R, and is nontrivial iff C>A. This is a residue-class separation, not full coprimality of the exceptional factor with R: the 1 mod 8 part may overlap, and primes dividing B are not excluded. Full note: FIFTH_HALF_INERT_CHANNEL_FACE_OVERLAP_SEPARATION_2026-12-11.md.


## Cross-theorem: M-171/M-172/M-175 balanced-prime three-bit fingerprint

At a balanced ordinary-edge prime (p\mid v,x_E) (cyclically (u,x_F) or (e,x_G)), put (c=v_p(v)>0), \(\alpha=v_p(x_E)>0\). M-171's area and hypotenuse vectors give \(v_p(\Pi_{18})=7c+4\alpha\), hence parity (c). M-175's \([\mathcal L_6/\Pi_A]=[NPDZ]\) gives parity (c+\alpha). M-171's correction factor has exponent \(12\min(c,\alpha)+3\min(2c,\alpha)\), hence parity \(\min(2c,\alpha)\). The third bit is not a function of the first two: ((c,\alpha)=(1,1)) and ((1,3)) give ((1,0,1)) and ((1,0,0)). It detects odd \(\alpha\le2c\). M-154's local square-solubility result means this is not a one-prime contradiction. Full derivation and literature boundary: BALANCED_OVERLAP_THREE_NETWORK_VALUATION_FINGERPRINT_2026-12-11.md.

## M-178: E1 roots versus secondary Euclid factors

M-148 gives \(r_+r_-=gq_AT\); M-39/M-40 give \((r'-s')(r'+s')=A/q_A=U_1U_2/(gq_A)\). Their product cancels the master gcd and yields \(r_+r_-(r'-s')(r'+s')=TU_1U_2\). M-156 assigns balanced primes on the A-incident atoms \(v,x_E\) and \(u,x_F\) to one signed secondary factor; balanced \(e,x_G\) primes do not divide the secondary product. All three balanced atoms contribute their cube to \(W\). M-41/M-44 and M-87 give the q_A selectors \(\rho_1\) and \(\tau_p\); M-85/M-86 map these signs into the matching-triangle Euclid factors and show the square-product parity is automatic, but no global law between \(\rho_1\) and \(\tau_p\) is known.


## M-201 — Paper 1 quotient model audit

The Paper 1 companion-code Weierstrass model is the quadratic twist by \(d(s)=-s(1-s^2)\) of the actual quartic quotient Jacobian. At \(s=1/4\), actual rank is one and code-model rank is zero. See M-201 for the birational map and exact \(c_6\) comparison; the all-119-pair scan is in workflow run 49181687102.


## M-202 — generic rank of the actual \(E_A'\) family

The quotient Jacobian has the rational section \(P(s)=(-4,4V(s))\). Its \(s=1/4\) specialization is nontorsion by reductions of orders 8 and 10 modulo good primes 19 and 31, together with Mazur's torsion theorem. Thus the generic rank is at least one. Proof: M202_PESCHMANN_EAP_GENERIC_RANK_ONE_SECTION_AND_SCAN_CORRECTION_2026-12-13.md. The full 119-pair PARI audit is run 49182956598.
## Fixed ratio 11/61

The fixed-ratio problem is exactly equivalent to the primitive integer system
\(a^2+b^2=H^2\), \(M^2=3721a^2+121b^2\), \(N^2=121a^2+3721b^2\).
A local residue calculation forces \(399\mid ab\). This auxiliary fixed-ratio item has no dependency on the universal E1 line and is not closed: the simultaneous-square system remains open. See FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md.

## Fixed ratio 11/61

The fixed-ratio problem is exactly equivalent to the primitive integer system
\(a^2+b^2=H^2\), \(M^2=3721a^2+121b^2\), \(N^2=121a^2+3721b^2\).
A local residue calculation forces \(399\mid ab\). This auxiliary fixed-ratio item has no dependency on the universal E1 line and is not closed: the simultaneous-square system remains open. See FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md.

