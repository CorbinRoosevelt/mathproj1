## Cross-theorem scan — K3 quotient does not determine the cross-gcd determinant bit

**Question.** Does the early M-20/M-94/M-100 common-twist quotient determine the later M-126 normalized determinant parity?

**Answer.** No. Writing the three odd residual coordinates as \(1+2a,1+2b,1+2c\), one has \(\Phi/4\equiv ab+ac+bc\pmod2\). This quadratic bit toggles under the common-flip kernel of H3, so it cannot factor through the pairwise-sum quotient. Adjoining \(a+b+c\) restores rank three and recovers it, but no arithmetic theorem identifies that normalizer with the M-100 total Gaussian twist.

**Status.** Exact algebraic false-positive audit. Literature confirms established GCD-matrix determinant theory (Li 1990; Tan et al. 2010) but no exact cuboid crosswalk. No new M-number, E1 conclusion, or nonexistence result.

Source: [K3 common-twist / cross-gcd determinant-bit audit](../K3_COMMON_TWIST_VERSUS_CROSS_GCD_DETERMINANT_BIT_AUDIT_2026-12-11.md).

## Cross-theorem audit — eighteen-object product and area/hypotenuse ratio are the same character

**Question.** Are M-172's eighteen-object product and the earlier nine-area/nine-hypotenuse ratio genuinely different squareclass invariants?

**Answer.** No. With \(\Pi_A,\Pi_H\) the two nine-object products, the product and ratio differ by \(\Pi_H^2\), so
\[
[\Pi_A\Pi_H]=[\Pi_A/\Pi_H].
\]
M-116/M-139/M-142 evaluate both as \([2P]\), where \(P=uveq_Aq_Bq_C\) and \(EFG=PZ\). Thus the M-172 aggregate squareclass and the prior ratio crosswalk are the same global character. At odd \(p\mid N_{\rm odd}\), M-172's minimum-endpoint parity is the atom parity in \(P\); M-173's quotient parity is the complementary maximum-endpoint parity because the two endpoint valuations sum to an odd number. These are dual readouts, not independent bits.

**Proof/evidence.** Exact algebraic identity; no computation or external theorem needed. Targeted literature searches found adjacent cuboid constraints (Leech 1981, Roberts 2010, Plick 2017) but no exact nine-object product formula. No novelty claim is made for the tautological squareclass equivalence; no E1 or nonexistence consequence.

Primary note: [Eighteen-product / area-ratio redundancy audit](../EIGHTEEN_PRODUCT_AREA_RATIO_SQUARECLASS_REDUNDANCY_AUDIT_2026-12-11.md).

## M-173 — six-leg / eighteen-triangle valuation-leader quotient

**Question.** Does the quotient of the six normalized matching-leg product by the eighteen primitive triangle area/hypotenuse product recover the valuation leader from the early weighted-star theorem?

**Answer.** Yes. With L6 the six-leg product, Pi18 the product of all nine primitive areas and nine primitive hypotenuses, P=uveq_Aq_Bq_C, and N=sf(ABCD/2), the exact squareclass is
\[
\boxed{[L6/Pi18]=[NP].}
\]
For every odd p|N_odd, the quotient valuation parity is the parity of the unique largest physical endpoint valuation. On singleton support, p∤P and the singleton valuation is odd. On a two-coordinate atom with endpoint valuations r,s, v_p(P)=min(r,s), r+s is odd, and 1+min(r,s)≡max(r,s) mod 2. Thus the quotient recovers the M-83 leader parity primewise.

**Proof/evidence.** M-161 gives [L6/Pi_H]=[2NDZ]; M-142 gives Pi_A=2DEFGW²; M-139 gives EFG=PZ. Dividing yields [L6/Pi18]=[NP]. The primewise interpretation follows from M-75's exhaustive singleton/atom support classification and the parity condition p|N. Independent direct check: M-107 gives v_p(L6)=3t or 3M-m, while M-172 gives v_p(Pi18)=6t or 6M+m; subtraction has parity t or M, respectively. Complete hand proof; no computation or formalization claimed.

**Literature assessment.** Targeted searches and inspection of Leech (1981), Roberts (2010), Plick (2017), Colman (1992), and recent AMRAL common-hypotenuse work found adjacent cuboid, Gaussian, congruence, and search methods but no equivalent six-leg/eighteen-triangle quotient or valuation-leader parity law. Candidate-new synthesis relative to inspected sources only; no absolute priority claim or exhaustive bibliographic search.

**Limit.** The quotient records only leader parity, not the leader vertex; primes outside N_odd remain uncontrolled. It does not force the quotient to be a square/nonsquare globally, prove E1, construct a perfect cuboid, or prove nonexistence.

Primary note: [M-173](../SIX_LEG_EIGHTEEN_TRIANGLE_VALUATION_LEADER_QUOTIENT_THEOREM_2026-12-11.md).


## M-172 — eighteen-triangle aggregate squareclass and valuation law

**Question.** Do the different nine-area and nine-hypotenuse valuation profiles become one uniform law when the two nine-object products are multiplied?

**Answer.** Yes. If `Pi_A` is the product of the nine primitive triangle areas and `Pi_H` the product of the nine primitive hypotenuses, then
\[
\boxed{\Pi_A\Pi_H=2EFGZ(D^2ZW)^2.}
\]
For every odd `p|N_odd`, the combined valuation is `6t` on singleton physical support of valuation `t`, and `6 max(r,s)+min(r,s)` on any two-coordinate physical atom with endpoint valuations `r,s`. Hence its parity on an atom is the parity of the smaller endpoint valuation; singleton support contributes even valuation. The key cancellation on diagonal atom `XD` is `(6a-2d)+3d=6a+d` if `a>d`, and `(a+3d)+3d=a+6d` if `d>a`.

**Proof/evidence.** Exact hand proof from M-121/M-139 (hypotenuse product), M-142 (area product), M-163 (hypotenuse support/valuation on `N_odd`), and M-167 (area valuation by support type). The exact global identity is obtained by multiplying `Pi_A=2DEFG W²` and `Pi_H=(DZ)³`. Targeted literature search found adjacent results of Roberts (2010), Plick (2017), Korec (1992), Leech (1981), and the 2026 AMRAL common-hypotenuse programme, but no equivalent normalized eighteen-triangle aggregate. Candidate-new synthesis relative to inspected sources only; not an absolute priority claim. No E1, construction, or nonexistence result.

**Dependencies.** M-75, M-107, M-112, M-121, M-139, M-142, M-163, M-167.

Primary note: [M-172](../EIGHTEEN_TRIANGLE_AGGREGATE_VALUATION_AND_SQUARECLASS_THEOREM_2026-12-11.md).


## M-171 — corrected nine-triangle area–hypotenuse cross-gcd energy

**Question.** What is the missing contribution to M-143's 81-entry area–hypotenuse gcd product when an odd prime divides an ordinary atom and its corresponding normalized face hypotenuse?

**Answer.** Let \(\mathcal B=\prod_p p^{12\min(c_p,\alpha_p)+3\min(2c_p,\alpha_p)}\), where the product is over primes simultaneously dividing \((v,x_E)\), \((u,x_F)\), or \((e,x_G)\), and \(c_p,\alpha_p\) are their respective valuations. Then
\[
\boxed{\mathscr C=D^9\Omega^9\Delta^4Z^3R^4\mathcal B,\qquad
\operatorname{sf}(\mathscr C)=\operatorname{sf}(D\Omega Z\mathcal B).}
\]
At such a prime the area valuation vector is \((0,c,c,c,c,c+\alpha,0,0,2c)\); exactly three hypotenuses have valuation \(\alpha\), giving the cross-energy exponent \(12\min(c,\alpha)+3\alpha+3\min(2c,\alpha)\). The old M-143 formula is the special case \(\mathcal B=1\). The corresponding individual row/column corrections to M-144 are listed in M-171 §6.

**Evidence/status.** Complete primewise hand proof in [M-171](../CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md). M-153 supplies an Euler-brick example with \(c=\alpha=1\), for which the omitted exponent is 15; it is not a perfect cuboid. M-154 proves the simultaneous square conditions are locally soluble at such a prime, so the global balanced-prime exclusion remains open. Targeted inspection of Roberts (2010), Plick (2017), Colman (1992), and Leech (1981) found no equivalent cross-energy correction. Candidate-new relative to inspected sources only; no absolute priority claim. No E1 proof or cuboid nonexistence result.


## M-163 — exact support overlap of the six-leg and nine-hypotenuse networks

**Question.** Which primes in the early physical squarefree support (N_{\rm odd}) survive in the later nine-hypotenuse network?

**Answer.** Exactly the body-diagonal primes:
\[
\boxed{\gcd(N_{\rm odd},\prod\mathcal H_9)=\operatorname{rad}(D),\qquad
\gcd(N_{\rm odd},\mathcal L_6)=N_{\rm odd}.}
\]
For (p\mid N_{\rm odd}), the nine-hypotenuse occupancy is zero if (p\nmid D), and three or four if (p\mid D); the product valuation in the latter case is (3v_p(D)).

**Proof.** If (p\mid N_{\rm odd}) and (p\nmid D), then (p\nmid Z) by M-116/M-119 and (p\nmid q_X) because (q_X\mid D). Each face hypotenuse is (q_Xx_\bullet), each body hypotenuse divides (D), and each matching hypotenuse divides (Z); all nine are (p)-units. If (p\mid D), then (p\mid N_{\rm odd}) because (D) is odd, and M-139 gives (prod\mathcal H_9=(DZ)^3), with (p\nmid Z), so the product valuation is (3v_p(D)) and occupancy is three or four. This proves the gcd identity. M-107 gives the six-leg gcd identity.

**Literature/evidence.** Targeted search and inspection of Leech (1981), Korec (1992), and Peschmann's master-tuple/E1 work found adjacent component results but no equivalent normalized-six-leg/nine-hypotenuse support intersection. Candidate-new cross-family packaging only; not an absolute priority claim.

**Limit.** Conditional on a hypothetical primitive perfect cuboid; no existence or nonexistence conclusion. Full note: [M-163](../SIX_LEG_NINE_HYPOTENUSE_SUPPORT_INTERSECTION_THEOREM_2026-12-11.md).

## M-160 — quarter-character / nine-network squareclass synchronization

**Question.** Is M-100's fixed quarter-character product class \([W_AW_BW_C]=[2]\) the same squareclass as M-159's weighted nine-area / three-fold hypotenuse product \([P\Pi_{\mathcal A}\mathfrak G_3]=[2]\)?

**Answer.** Yes. Their quotient has exact class
\[
\boxed{\left[\frac{\Pi_{\mathcal A}\mathfrak G_3}{W_AW_BW_C}\right]=[P],\quad P=uveq_Aq_Bq_C.}
\]
The external yachi Lean theorem `IsPerfectCuboid.gcd_prod_ne_two_pow_mul_sq` proves this P is not \(2^k m^2\), so its odd squarefree part is greater than 1. Therefore the ratio has exactly the nontrivial odd Beauville squareclass.

**Evidence/literature.** The ratio identity is a direct hand composition of M-100 and M-159. The external yachi/lean-playground `BeauvilleLambda.lean` and `BeauvilleCharacters.lean` sources supply the non-'2^k-square theorem; source-inspected, not rebuilt here. Targeted searches and inspection of Colman (1994), Dragan (2014), and Plick (2017) found no equivalent cross-branch ratio. Candidate-new relative to inspected sources only.

**Limit.** This is a squareclass synchronization, not an independent obstruction. It does not prove E1, exclude any support stratum, or prove nonexistence. Full note: [M-160](../QUARTER_CHARACTER_NINE_NETWORK_SQUARECLASS_SYNCHRONIZATION_2026-12-11.md).

## M-159 — six-atom area / three-fold hypotenuse square product

**Question.** Does the product of all nine primitive triangle areas, multiplied by the three-fold gcd energy of the nine primitive hypotenuses, have a squareclass controlled only by the six physical gcd atoms?

**Answer.** Yes. Put P=uveQ, Z=EFG/P, and use M-140/M-142 notation W,R,Delta. Then
\[
\boxed{P\left(\prod_{U\in\mathcal A_9}U\right)\mathfrak G_3(\mathcal H_9)=2(DEFGWR^4\Delta)^2.}
\]
Hence the squarefree kernel is exactly 2, or equivalently \([\Pi_{\mathcal A}\mathfrak G_3]=[2P]\) in \(\mathbb Q^*/\mathbb Q^{*2}\). The proof is the exact cancellation of M-142's \(2DEFGW^2\), M-140's \(DZ R^8\Delta^2\), and M-139's \(PZ=EFG\).

**Literature/evidence.** Targeted searches and inspection of Dragan (2014), Plick (2017), Colman (1994), and AMRAL common-hypotenuse work found adjacent Pythagorean, Gaussian, and segment-divisibility results but no equivalent combined nine-area / three-fold hypotenuse gcd-energy identity. Candidate-new relative to inspected corpus only. Exact hand derivation by substitution; no computation or formalization claimed.

**Limit.** Direct cross-theorem corollary, not an independent obstruction. It does not force P square, prove E1, eliminate any support stratum, or prove nonexistence. No absolute priority claim. Full note: [M-159](../SIX_ATOM_AREA_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-11.md).

## M-158 — failure of the nine-area cubic-LCM analogue

**Question.** Does M-139's identity Σ_{K∈H9}v_p(K)=3 max v_p(K) extend to the nine primitive triangle areas?

**Answer.** No, not as a universal primewise law. On a D-leading diagonal atom AD, with a=v_p(A)>0 and d=v_p(D)>a, the exact M-142 area valuation vector is (a,a,0,0,0,0,a+d,d-a,d-a). Its sum is a+3d and its maximum is a+d, so the defect from 3 times the maximum is exactly 2a. In contrast, M-139's hypotenuse vector is (a,0,0,d-a,d,d,0,0,0), whose sum is 3d=3 max.

**Replacement law.** M-142 gives ∏_{U∈A9}U=2DEFG W^2 and, after removing common area content Γ, the squareclass sf(2DEFG/Γ). This is the correct global area-side product invariant.

**Literature/evidence.** Targeted searches of perfect-cuboid, rational-cuboid, and Pythagorean-area literature found no equivalent nine-area cubic-LCM statement or exact contrast. Classical triangle-area and cuboid equations are prior art. Candidate-new relative to inspected sources only. Exact hand derivation from M-139 and M-142; no computation claimed.

**Limit.** The local failure applies if a D-leading diagonal prime occurs; it does not establish that every hypothetical cuboid has one. It is not a perfect-cuboid example, E1 proof, or nonexistence result. Full note: [M-158](../NINE_AREA_CUBIC_LCM_FALSE_POSITIVE_AND_SQUARECLASS_LAW_2026-12-11.md).

## M-157 — valuation-leader star / nine-hypotenuse decoder

**Question.** For an odd prime p|D, does the valuation-leader star in the three primitive matching triangles determine its full valuation profile among the nine primitive face/body/matching hypotenuses?

**Answer.** Yes, once the physical support label is retained. Singleton-D support gives a D-centered star and exactly H_A,H_B,H_C at exponent d=v_p(D). For support XD with x=v_p(X), the weighted star has values x+d, |x-d|, |x-d| on the three edges incident to the larger endpoint; the atom-edge value and repeated gap recover {x,d}, and the center orients them. The nine-hypotenuse profile is v_p(F_X)=min(x,d), v_p(H_X)=max(d-x,0), v_p(H_Y)=v_p(H_Z)=d, all others zero. Hence occupancy is 3 for X-leading and 4 for D-leading. A D-star alone does not imply occupancy 4: singleton-D is the counterexample to that tempting shortcut.

**Evidence/status.** Exact hand proof from M-83 weighted valuation-leader star, M-121 diagonal-prime conservation, M-139 full nine-hypotenuse valuation trichotomy, and the six-atom support theorem. Targeted literature check of Korec (1992), Colman (1992), Plick (2017), AMRAL body-diagonal factorization, and standard perfect-cuboid equations found no equivalent cross-network statement. Candidate-new relative to inspected sources only; no exhaustive priority claim. No E1 proof or nonexistence result.

Full note: [M-157](../VALUATION_LEADER_STAR_NINE_HYPOTENUSE_DECODER_THEOREM_2026-12-11.md).

## M-156 — balanced-prime secondary Euclid sign transfer

**Statement.** For a hypothetical primitive perfect cuboid and an odd balanced prime p|U₂W₁, p∤U₁V₁V₂, put u=v_p(U₂), h=gq_A. M-39/M-40 give the primitive Pythagorean triple (s/h,t/h,U₁U₂/h)=(r′²+s′²,2r′s′,r′²−s′²). Then p∤h and exactly one of r′−s′, r′+s′ has valuation u. Its sign is selected by M-154: η=+1 iff p^u||r′−s′ iff v_p(s−t)=2u; η=−1 iff p^u||r′+s′ iff v_p(s+t)=2u; η=δε for the two local Gaussian signs.

**Evidence/status.** Complete hand proof from M-39/M-40 and M-154. Candidate-new only as a cuboid-specific sign-transfer statement; classical primitive Pythagorean parametrization and factor identities are prior art. In the E1 case, M-148 places balanced one-coordinate primes outside g away from both E1 roots, so this secondary Euclid pair is a distinct channel. No congruence p≡1 mod 4 is claimed: p divides a leg, not the hypotenuse, of the primitive triple.

**Limit.** Does not exclude balanced primes, prove E1, or repair M-143/M-144's proof-audit gap. Full proof: [M-156](../BALANCED_PRIME_SECONDARY_EUCLID_SIGN_TRANSFER_THEOREM_2026-12-11.md).

## M-155 — area/triple-incidence parity closure

**Statement.** In the ordered M-146 product-only branch,
\[
\left[\frac{\mathscr J(h_1)}{\mathscr E_{\mathcal A}(h_1)}\right]
=[\gcd(h_1,\Gamma)\gcd(h_{1,z},\Delta_A)]
=[\gcd(h_{1,x},g_v)\gcd(h_{1,y},g_u)\gcd(h_{1,z},\Delta_A)].
\]
The first equality is M-149/M-150 squareclass cancellation; the second is M-149's exact common-area gcd identity. M-151 independently yields the same quotient after reducing its ninth-power correction factors modulo squares. Under E1, M-152 says sf(J(h1)) is supported on h1,z and lies in r_-.

**Answer/status.** The residual class is exactly the product of ordinary-edge common-area content and D-leading diagonal overlap. The current theorem chain does not force it to be trivial, and does not establish that it can be nontrivial for an actual perfect cuboid. Targeted literature inspection found no equivalent statement or square-forcing theorem. This is a cross-theorem corollary, not an independent obstruction or E1 proof. Full note: [M-155](../AREA_TRIPLE_INCIDENCE_PARITY_CLOSURE_2026-12-11.md).

## M-154 — balanced ordinary-edge simultaneous-square local compatibility

**Statement.** For odd p|U₂W₁ with p∤U₁V₁V₂, write u=v_p(U₂)>0 and w=v_p(W₁)>0, X=U₁V₂, Y=V₁U₂, Z=W₁U₂. Then X²+Y² and X²+Z² are both squares in Z_p automatically. If t²=X²+Y² and s²=X²+Z² in integers, unique signs ε,δ,η satisfy v_p(t−εX)=2u, v_p(s−δX)=2(u+w), and v_p(s−ηt)=2u, with η=δε.

**Proof/evidence.** Hensel's lemma at 1 proves local solubility; factorization of the three differences of squares proves the exact root congruences. Hand proof; no computation or formalization claimed.

**Literature assessment.** Peschmann arXiv:2604.09328 gives the simultaneous-square reduction and Gaussian norm framework; arXiv:2605.00573 Proposition 4.10 gives the p-adic valuation dichotomy for f₁. Neither inspected source states this balanced-physical-atom compatibility lemma or excludes the overlap. Candidate-new cuboid-specific synthesis only; the Hensel argument is standard.

**Limit.** Answers M-153 negatively at the single-prime local level: the two square conditions do not exclude the balanced prime. It does not prove a global perfect cuboid, eliminate balanced primes globally, establish E1, or repair M-143/M-144. Full proof: [M-154](../BALANCED_ORDINARY_EDGE_SIMULTANEOUS_SQUARE_LOCAL_COMPATIBILITY_THEOREM_2026-12-11.md).

## M-153 — balanced ordinary-edge Z-support audit

**Question.** Does the perfect-space-diagonal square condition exclude primes simultaneously dividing an ordinary physical atom and its normalized face hypotenuse, e.g. p|v and p|x_E=E/(v q_C)?

**Answer obtained.** No exclusion is presently established. The master-tuple Euler brick from (a,b)=(9,8), (m,n)=(11,6) has (A,B,C)=(85,720,132), (E,F,G)=(725,157,732), v=5, q_C=1, x_E=145, and gcd(v,x_E)=5. Its space diagonal is not integral, so it does not settle the perfect-cuboid-specific question. Peschmann's Master-Hit paper and Roberts' constraints paper do not state the missing disjointness theorem.

**Audit finding.** M-49's unequal ordinary-edge valuation classification is for p|g. M-143 §3.4 applies it to arbitrary p|u,v,e on Z-support without supplying the additional f1-square argument. M-149/M-150 explicitly retain equal-endpoint ordinary-edge cases. Thus M-143's final identity is not refuted, but its proof step is not established by the cited support theorem. Treat it as proof-audit pending.

Full audit and exact arithmetic: [M-153](../M153_BALANCED_ORDINARY_EDGE_Z_SUPPORT_AUDIT_2026-12-11.md).

## M-152 — L-root support of the triple-incidence squareclass

**Statement.** In the ordered M-146 product-only branch, conditional on E1, `sf(J(h1)) | h1,z = gcd(q_A,d_{++}) = gcd(h1,r_-)`, and `gcd(sf(J(h1)),r_+)=1`. Here `J` is M-150's 81-term product of capped gcds between the nine primitive areas and nine primitive hypotenuses.

**Proof.** M-150 gives `[J(h1)]=[h1,z gcd(h1,z,Omega_A) gcd(h1,z,Delta_A)]`, so its squarefree kernel divides `h1,z`. M-147 identifies `h1,z=gcd(q_A,d_{++})`; M-148 gives `gcd(h1,z,r_-)=h1,z` and `gcd(h1,z,r_+)=1`.

**Literature.** Targeted searches for area–hypotenuse triple-incidence squareclasses and signed Gaussian/E1 root allocation did not locate this statement. Peschmann (2026), Colman (1992), and the AMRAL body-diagonal work supply adjacent Gaussian or common-hypotenuse structure, not this 81-term support identity. Candidate-new relative to inspected corpus only.

**Limit.** Exact corollary, not independent obstruction; no E1 proof or cuboid exclusion. Full proof: [M-152](../TRIPLE_INCIDENCE_L_ROOT_SQUARECLASS_SUPPORT_THEOREM_2026-12-11.md).

## M-151 — exact area/triple-incidence compatibility

**Statement.** In the ordered M-146 product-only branch, for every n|h1,
\[
\mathscr J(n)n_x^{18}n_y^{18}\gcd(n_x,g_v)^9\gcd(n_y,g_u)^9
=\mathscr E_{\mathcal A}(n)^3\gcd(n_x,x_E)^{18}\gcd(n_y,x_F)^{18}\gcd(n_z,\Delta_A)^5,
\]
where \(\mathscr E_{\mathcal A}\) is the M-149 nine-area energy and \(\mathscr J\) is the M-150 81-term triple-incidence energy. Equivalently the ratio is the product of the two ordinary-edge rational correction factors to the ninth power, times \(\gcd(n_z,\Delta_A)^5\).

**Proof/evidence.** Immediate exact substitution of the complete hand-proved M-149 and M-150 formulas. No independent computation or Lean formalization is claimed.

**Literature assessment.** Targeted searches for perfect-cuboid triple gcds and primitive triangle area/hypotenuse incidence did not locate the compatibility identity. Inspected adjacent sources: Peschmann (2026), Dragan (2014), Plick (2017), Colman (1992), and AMRAL's body-diagonal/common-hypotenuse work. Candidate-new relative to inspected corpus only; no absolute priority claim.

**Limit.** Exact cross-theorem identity, not an independent obstruction. Does not prove E1, eliminate the ordered product-only branch, force T square, or prove nonexistence. Full proof: [M-151](../PRODUCT_ONLY_AREA_TRIPLE_ENERGY_COMPATIBILITY_THEOREM_2026-12-11.md).

## M-150 — product-only content / area / hypotenuse triple-incidence energy

**Statement.** In the ordered M-146 product-only branch, for n|h1, define \(\mathscr J(n)=\prod_{U\in\mathcal A_9,K\in\mathcal H_9}\gcd(n,U,K)\). Then
\[
\mathscr J(n)=\gcd(n_x,x_E)^{18}\gcd(n_y,x_F)^{18}n_z^9\gcd(n_z,\Omega_A)^9\gcd(n_z,\Delta_A)^{11}.
\]
Consequently \([\mathscr J(h_1)]=[h_{1,z}\gcd(h_{1,z},\Omega_A)\gcd(h_{1,z},\Delta_A)]\) in \(\mathbb Q^*/\mathbb Q^{*2}\).

**Status/evidence.** Complete hand proof by the three one-coordinate support cases. Ordinary-edge unequal endpoint valuations give no hypotenuse contribution; equal endpoints give three hypotenuses meeting six area positions, producing exponent 18. On diagonal support the two strict orientations give respectively \(9k+9\min(k,\Omega_A)\) and \(9k+11\min(k,\Delta_A)\). The local-profile regression passed 891,760 ordinary-edge and 176,960 diagonal cases through bound 80. This is a transcription regression, not an independent proof or cuboid search; no Lean formalization claimed.

**Literature assessment.** Targeted searches and inspection of Peschmann (2026), Dragan (2014), Roberts (2010), and Colman (1992) found adjacent Euclid/Gaussian/prime-support methods but no equivalent 81-term three-way gcd energy. Candidate-new relative to inspected sources only; no absolute priority claim or exhaustive MathSciNet/zbMATH, dissertation, or multilingual search.

**Limit.** Necessary identity in the ordered M-146 product-only branch. It does not prove E1, eliminate the branch, force T square, or prove perfect-cuboid nonexistence. Full proof: [M-150](../PRODUCT_ONLY_CONTENT_AREA_HYPOTENUSE_TRIPLE_INCIDENCE_THEOREM_2026-12-11.md).

## M-149 — product-only nine-area content energy

**Statement.** For a hypothetical primitive positive perfect cuboid in the ordered M-146 product-only/master-tuple branch, let h1=h1,x h1,y h1,z be its one-coordinate content, let A_9 be the nine primitive face/body/matching triangle areas, and let n|h1 with n_x=gcd(n,h_{1,x}), n_y=gcd(n,h_{1,y}), and n_z=gcd(n,h_{1,z}). Then
\[
\prod_{U\in\mathcal A_9}\gcd(n,U)=n_x^6n_y^6n_z^3\gcd(n_x,g_v)^3\gcd(n_y,g_u)^3\gcd(n_z,\Omega_A)^3\gcd(n_z,\Delta_A)^2.
\]
Here g_v=gcd(v,AB/v^2), g_u=gcd(u,AC/u^2), Omega_A=gcd(q_A,A/q_A), and Delta_A=gcd(q_A,T). In particular the h1 energy is h1,x^6 h1,y^6 h1,z^3 gcd(h1,Gamma)^3 gcd(h_{1,z},Omega_A)^3 gcd(h_{1,z},Delta_A)^2, with Gamma the common gcd of all nine primitive areas. Taking squareclasses gives [E_A(h1)]=[h_{1,z} gcd(h1,Gamma) gcd(h_{1,z},Omega_A)]. Conditional on E1, M-148 splits h1 into its r_- root part, r_+ root part, and root-invisible part; the same formula applies separately to all three.

**Status/evidence.** Complete hand proof by the three exhaustive one-coordinate support cases and the two strict diagonal valuation orientations. Exact local-profile regression passed 360,560 ordinary-edge and 176,960 diagonal cases through endpoint-valuation bound 80. This is a transcription regression, not an independent proof or cuboid search. No Lean formalization claimed.

**Literature assessment.** Targeted inspection of Peschmann arXiv:2605.00573 §§2, 4.5–4.6, Dragan (2014), Plick (2017), and Colman (1992) did not locate the exact divisor-level nine-area energy or its E1-root refinement. Candidate-new relative to the inspected corpus only; no absolute priority claim or exhaustive MathSciNet/zbMATH, dissertation, or multilingual search.

**Limit.** Necessary invariant in the ordered M-146 product-only/master-tuple branch. It does not eliminate a support stratum, prove E1, force T square, or prove perfect-cuboid nonexistence. Full proof: [M-149](../PRODUCT_ONLY_NINE_AREA_CONTENT_ENERGY_THEOREM_2026-12-11.md).

## M-148 — full one-coordinate-content E1 root allocation

**Statement.** For a hypothetical primitive perfect cuboid in the product-only/master-tuple normalization satisfying E1, with h1 the product-only one-coordinate content and r± the coprime roots R/(qBqC)=r+² and L/(qBqC)=r-²,
\[
\gcd(h_1,r_-)=\gcd(h_1,d_{++}),\qquad
\gcd(h_1,r_+)=\gcd(h_1,d_{+-}d_{-+}),
\]
so \(\gcd(h_1,r_+r_-)=\gcd(h_1,g)\). The d-- channel contains no h1 prime. The coordinate-resolved formulas are given in M-148, equation (6).

**Status/evidence.** Complete hand proof by primewise support. It uses the product-only one-coordinate support decomposition, qA|g, the four signed d-channel factorization, Peschmann's G± square divisibilities, and the exact identity r+r-=gqAT. No computation, independent CAS verification, or Lean formalization is claimed.

**Literature assessment.** Peschmann arXiv:2605.00573, Remark 4.20 and Proposition 4.21, supplies the signed Gaussian gcd square divisibilities and disjointness; Kantharr's PerfectCuboidResearch Lean source supplies the product-only local valuation mechanism. The inspected sources treat these ingredients separately and do not state the full h1-to-E1-root gcd formulas. Targeted exact-form searches found no match. Candidate-new relative to the inspected corpus only; no absolute priority claim or exhaustive bibliographic search.

**Limit.** Necessary condition for a hypothetical primitive perfect cuboid in the stated product-only branch, conditional on E1. It does not prove E1, eliminate a support stratum, or prove nonexistence. Full proof: [M-148](../PRODUCT_ONLY_FULL_H1_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md).

## M-147 — product-only one-coordinate content and E1 root allocation

**Statement.** In the M-146 product-only branch, with \(q_A=\gcd(A,G)=\gcd(z,D+G)\) and \(d_{++}=\gcd(a+b,m+n)\), the exact local valuation table gives
\[
\boxed{h_{1,z}=\gcd(q_A,d_{++})=:q_A^{++}.}
\]
Under the E1 square condition, write \(R/(q_Bq_C)=r_+^2\), \(L/(q_Bq_C)=r_-^2\), with coprime roots. If \(q_A^{+-}=\gcd(q_A,d_{+-})\) and \(q_A^{-+}=\gcd(q_A,d_{-+})\), then
\[
q_A=q_A^{++}q_A^{+-}q_A^{-+},\qquad
q_A^{++}\mid r_-,\qquad q_A^{+-}q_A^{-+}\mid r_+.
\]
Since the roots are coprime, \(\gcd(q_A,r_-)=q_A^{++}=h_{1,z}\) and \(\gcd(q_A,r_+)=q_A^{+-}q_A^{-+}\). Combining with M-141 gives the complete three-atom overlap \(\gcd(Q,r_+r_-)=q_A\Delta_B\Delta_C\), where \(Q=q_Aq_Bq_C\) and \(\Delta_X=\gcd(q_X,T)\), together with the root-by-root formulas \(\gcd(Q,r_+)=q_A^{+-}q_A^{-+}d_{B,+}d_{C,+}\) and \(\gcd(Q,r_-)=q_A^{++}d_{B,-}d_{C,-}\), where \(d_{X,\pm}=\gcd(q_X,r_\pm)\). Hence \(z_{++}=q_A^{++}r_{++}^2\). The one-coordinate product-only content is exactly the physical q_A component on d_{++}, and that component is allocated to the L-side E1 root.

**Status/evidence.** Complete hand proof. For p|d_{++}, the strict-gap rows give q_A-valuation zero and h_{1,z}-valuation zero. In the equal-gap rows, the three cases beta<c, beta>c, beta=c give respectively v_p(q_A)=beta, e, c, exactly v_p(h_{1,z}). The E1 root allocation follows from q_A|g, q_A⊥d_{--}, the signed-channel identities G_-=d_{++}d_{--}, G_+=d_{+-}d_{-+}, Peschmann's G_-²|L and G_+²|R, and gcd(q_A,q_Bq_C)=1. The companion script passed 6,420 local valuation profiles; it checks the transcription of the local table, not cuboid realizability or the imported table itself.

**Literature assessment.** Peschmann arXiv:2605.00573 §4.5 supplies the E1 normalization and the disjoint Gaussian gcd square-extraction channels; Kantharr's PerfectCuboidResearch Lean source supplies the product-only normal form and local valuation cases. The inspected sources treat these components separately and did not state h_{1,z}=gcd(q_A,d_{++}) or its exact allocation to the L-side E1 root. Targeted searches for the exact cross-program identities did not locate a match. Candidate-new relative to the inspected corpus only; no exhaustive priority search.

**Limit.** This is a necessary condition in the product-only branch under the corrected M-146 crosswalk. It does not eliminate that branch, prove E1, or prove perfect-cuboid nonexistence. The external Lean project was source-inspected, not independently built here. See [M-147](../PRODUCT_ONLY_QA_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md).

## Verification update (2026-12-11)

M-80's external Lean theorem now has a successful CI core build at its theorem-introducing commit. M-108/M-109/M-110/M-113/M-115 are no longer conditional on an unbuilt input; see [the complete M-claim verification audit](../M_CLAIMS_VERIFICATION_AUDIT_2026-12-11.md). M-81 remains conditional on the unverified Sato geometric input.

## M-146 — product-only signed-channel square transfer theorem

**Statement.** In the product-only normal form, for the signed gcd factor d_{++}=gcd(a+b,m_0+n), write N_{++} for the full d_{++}-supported part of any positive integer N and h_{1,z}=gcd(h_1,z). Then for every p|d_{++}, v_p(z)=v_p(h_{1,z})+2v_p(r) and v_p(gcd(z,d_{++}))=v_p(h_{1,z})+v_p(gcd(r,d_{++})). Equivalently z_{++}=h_{1,z}r_{++}^2 and gcd(z,d_{++})=h_{1,z}gcd(r,d_{++}). Consequently gcd(z,g_-)gcd(s,g_-)=gcd(h_1,z)d_{++}, and in particular gcd(r,d_{++})^2 gcd(h_1,z)|z.

**Status/evidence.** Hand proof from the corrected product-only/master-tuple local valuation table. The companion regression passed 2,385 exact exponent cases; this is a transcription check, not an independent proof of the source table or a Lean build.

**Literature assessment.** Peschmann's master-tuple paper supplies the signed Gaussian gcd channels, and Kantharr's Lean source supplies the product-only normal form and local two-coordinate valuation lemmas. Targeted inspection did not locate either exact cross-program identity, z_{++}=h_{1,z}r_{++}^2 or gcd(z,d_{++})=h_{1,z}gcd(r,d_{++}). Candidate-new relative to the inspected corpus only; no exhaustive priority search.

**Limit.** Necessary condition in the product-only branch only. It does not eliminate a support stratum, prove E1, or prove cuboid nonexistence. See [M-146](../PRODUCT_ONLY_SIGNED_CHANNEL_SQUARE_TRANSFER_THEOREM_2026-12-11.md).

## M-145 — E1-root-resolved nine-triangle incidence theorem

**Statement.** Under the hypothetical primitive-perfect-cuboid and E1 hypotheses, let d_{X,±}=gcd(q_X,r_±), X=B,C, for the coprime Brahmagupta square roots R_E/H=r_+² and L_E/H=r_-². The four d-factors are pairwise coprime and d_{X,+}d_{X,-}=Delta_X. Their product Delta_B Delta_C is measured by both normalized row energies R(F_BC)/(q_Bq_C)^3 and R(M_A)/((q_A T)^3 Omega_B^3 Omega_C^3); the H_B,H_C columns recover Delta_B² and Delta_C² separately. Every M-128 resonance prime's full q_X-primary part lies on one E1 root.

**Status/evidence.** Hand-proved composition of M-141 and M-144, with proof-audit dependency pending in M-144's Z-support case (M-153). Candidate-new root-resolved incidence interface relative to targeted primary-source inspection only; no exhaustive priority search.

**Limit.** It does not prove E1, force a Smith matrix to be nonsingular, or prove cuboid nonexistence. See [M-145](../E1_ROOT_RESOLVED_NINE_TRIANGLE_INCIDENCE_THEOREM_2026-12-11.md).

## M-144 — row/column factorization of the nine-triangle area–hypotenuse gcd array

**Statement.** For the nine primitive areas \(\mathcal A_9=(\mathcal F_{AB},\mathcal F_{AC},\mathcal F_{BC},\mathcal B_A,\mathcal B_B,\mathcal B_C,\mathcal M_A,\mathcal M_B,\mathcal M_C)\) and hypotenuses \(\mathcal H_9=(F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C)\), put \(\Omega_X=\gcd(q_X,X/q_X)\), \(\Delta_X=\gcd(q_X,T)\), and let \(r_{EF},r_{EG},r_{FG}\) be the pairwise-coprime gcds of \(x_E,x_F,x_G\). Then the nine row products \(\prod_{K\in\mathcal H_9}\gcd(U,K)\) and nine column products \(\prod_{U\in\mathcal A_9}\gcd(U,K)\) have the exact factorizations displayed in M-144, equations (1)–(2). In particular, multiplying either family recovers \(D^9\Omega^9\Delta^4Z^3R^4\).

**Evidence/status.** Proof-audit pending (M-153) in the matching-square-root support case: the all-six-atoms-p-units assertion is not established for p|Z outside g. The balanced ordinary-edge overlap is realized by an Euler brick; the additional perfect-space-diagonal exclusion is open. The other displayed support calculations and bounded local audit remain recorded, but do not close this case. The committed local audit was replayed exactly: 1,600 unequal diagonal profiles, 1,260 matching-support triples, and 40 singleton-D profiles passed for all nine row and nine column formulas. This is bounded algebraic regression, not a cuboid search or proof of realizability; no Lean or independent CAS proof is claimed.

**Literature assessment.** Targeted web inspection of Dragan (2014), Plick (2017), and AMRAL's 2026 body-diagonal/common-hypotenuse work did not locate the individual incident-gcd row/column factorizations. Candidate-new cuboid-specific refinement relative to this inspected corpus only; no absolute priority claim or exhaustive MathSciNet/zbMATH, dissertation, or multilingual search.

**Limits.** Structural necessary theorem only. It does not eliminate a support stratum, prove E1, force \(T\) square, or prove nonexistence. Full proof: [M-144](../NINE_TRIANGLE_CROSS_GCD_ROW_COLUMN_FACTORIZATION_THEOREM_2026-12-11.md).

## M-143 — nine-triangle area–hypotenuse cross-gcd energy theorem

**Statement.** For the nine primitive face/body/matching triangle areas A_i and hypotenuses H_j of a hypothetical primitive positive perfect cuboid, define Q=q_Aq_Bq_C, T=D/Q, Z=EFG/(uveQ), R=gcd(h_A,h_B,h_C), Delta=gcd(Q,T), and Omega=product_X gcd(q_X,X/q_X). Then
Product_{i,j=1..9} gcd(A_i,H_j) = D^9 * Omega^9 * Delta^4 * Z^3 * R^4; Omega=gcd(Q,ABC/Q), gcd(Omega,Delta)=1, and gcd(Omega*Delta,Z*R)=1. Consequently sf(C)=sf(D*Omega*Z).

**Evidence/status.** Proof-audit pending (M-153). The singleton-D and diagonal-support valuation calculations are retained, but the Z-support case assumes all physical atoms are p-units. M-49's cited unequal-valuation classification is only for p|g; M-149/M-150 retain equal-endpoint ordinary-atom primes outside g. An exact Euler brick realizes p|v and p|x_E. The perfect-space-diagonal exclusion remains open, so the global identity is not disproved but its current proof is incomplete. On singleton-D support the exponent is 9v_p(D). On diagonal support XD, with a=v_p(X), d=v_p(D), the exponent is 9d+9min(d,a-d) if a>d, and 9d+4min(a,d-a) if d>a. On Z-support, with alpha,beta,gamma the valuations of x_E,x_F,x_G and at least one zero, it is 3v_p(Z)+4v_p(R). The companion audit's local formulas were independently reproduced in-session: 1,600 unequal diagonal pairs, 1,260 matching-support triples, and 40 singleton-D profiles passed. This is a bounded algebraic regression, not a cuboid search or formal proof.

**Literature assessment.** Targeted inspection of Dragan (2014), Plick (2017), AMRAL FTR–AREA R01, and AMRAL PC–GSC-35 did not locate this exact 81-term area–hypotenuse gcd product. GSC-35's paired signed-diagonal gcd masks are adjacent prime-support machinery, but concern two Euclid-source legs rather than the nine-area/nine-hypotenuse cross-network. Candidate-new synthesis relative to the inspected corpus; no absolute priority claim and broader MathSciNet/zbMATH, dissertation, and multilingual searches remain outstanding.

**Limits.** This is a structural necessary identity. It does not prove E1, eliminate a cuboid stratum, or prove nonexistence. The universal E1 obstruction remains the sole primary research target. Full proof: [M-143](../NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md).

## M-142 — nine-triangle area content and reduced-product theorem

**Statement.** For a hypothetical primitive positive perfect cuboid, let \(\mathcal A_1,\ldots,\mathcal A_9\) be the areas of the three primitive face, three primitive body-diagonal, and three primitive matching-derived triangles. Define
\[
\Gamma=\frac12\gcd(u,AC/u^2)\gcd(v,AB/v^2)\gcd(e,BC/e^2),
\quad P=uveq_Aq_Bq_C,\quad W=\frac{A^3B^3C^3D}{32P^3}.
\]
Then
\[
\gcd(\mathcal A_1,\ldots,\mathcal A_9)=\Gamma,\quad
\Gamma^4\mid W,\quad \Gamma\mid2DEFG,
\]
and
\[
\prod_{j=1}^9\frac{\mathcal A_j}{\Gamma}
=\frac{2DEFG}{\Gamma}\left(\frac{W}{\Gamma^4}\right)^2.
\]

**Evidence/status.** Complete hand proof in scope. Odd-prime valuations are classified by the six pairwise-coprime physical gcd atoms; an ordinary-edge atom with endpoint valuations \(r,s\) contributes \(\min(\min(r,s),|r-s|)\), while singleton and diagonal-atom support contribute no common area factor. The 2-adic contribution is handled separately using the primitive face/body triangle parity conditions. The product identity follows by multiplying the nine explicit area formulas and using \(K_AK_BK_C=P^2\). No computation or Lean formalization is claimed.

**Literature assessment.** Candidate-new cross-network theorem relative to the inspected corpus. Directly inspected Dragan (2014), which treats face triangles and a three-triangle common-hypotenuse arrangement, and Plick (2017), which gives a seven-segment divisibility theorem; neither states the nine-primitive-area gcd or reduced-product identity. The repository already contains the three matching normalizers/common area and the nine-hypotenuse network; M-142 is the exact area-side extension. No absolute priority claim is made.

**Limits.** This is a strict necessary condition, not a contradiction, E1 proof, or perfect-cuboid nonexistence result. The universal E1 obstruction remains the sole primary research target. Full proof: [NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md](../NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md).

## M-141 — E1 square-root allocation of face/body overlap and Smith resonance

**Statement.** Let \(R/H=r_+^2\), \(L/H=r_-^2\), \(H=q_Bq_C\), \(\gcd(r_+,r_-)=1\), and \(\Delta_X=\gcd(q_X,T)\). For every hypothetical primitive perfect cuboid,
\[
\gcd(q_B,r_+r_-)=\Delta_B,\qquad
\gcd(q_C,r_+r_-)=\Delta_C.
\]
Hence \(\gcd(H,r_+r_-)=\Delta_B\Delta_C\), and each \(\Delta_X\) splits as the product of two coprime factors \(\gcd(q_X,r_+)\gcd(q_X,r_-)\). Combining with M-140 gives \(\Delta=\Delta_A\gcd(H,r_+r_-)\), so the q_B/q_C portion of the 2-, 3-, and 4-fold nine-hypotenuse gcd energies is exactly the divisor visible in the E1 roots. If \(J=\gcd(H,\delta_{FB},\delta_{MF})\), then \(J\mid r_+r_-\); for every \(p\mid J\) on \(q_X\), the full \(p^{v_p(q_X)}\) lies in exactly one of \(r_+,r_-\), because \(v_p(D)\ge2v_p(q_X)\) and \(v_p(r_+r_-)=v_p(D)-v_p(q_X)\).

**Evidence/status.** Exact hand proof. The identity \(S/H=r_+r_-\) follows from M-44's coprime Brahmagupta square split. For \(p\mid q_Bq_C\), \(p\nmid gq_{\text{other}}\), so \(v_p(S/H)=v_p(D)-v_p(q_X)=v_p(T)\); taking gcds with \(q_X\) proves the atomwise formula. M-128 gives the stronger \(D\)-leading inequality on resonance primes. M-54 supplies the local side selector. No computation or Lean formalization is claimed.

**Literature assessment.** Direct inspection of Peschmann, arXiv:2604.28072, Theorem 2.2/Corollary 2.3, found the polynomial factorization \(f_1=RL\) and separate Gaussian-gcd square divisibilities; Peschmann, arXiv:2605.00573, Lemma 4.13/Conjecture 4.14, gives the canonical primitive sum-of-two-squares decomposition and E1 formulation. Neither source states the physical \(q_B,q_C\)-to-\(T\) gcd of the two Brahmagupta square roots or the Smith-resonance root allocation. Cipollini, arXiv:2609.14526, supplies the complete master-tuple reduction and a direct genus-five curve, but not these atomwise identities. Candidate-new cuboid-specific synthesis relative to these inspected sources, not an absolute priority certificate.

**Limit.** Necessary condition for a hypothetical perfect cuboid. It does not prove E1, force either Smith matrix to be nonsingular, force \(T\) square, or prove nonexistence. Full proof: [M-141](../E1_SMITH_RESONANCE_SQUARE_ROOT_ALLOCATION_THEOREM_2026-12-11.md).

## M-140 — complete higher gcd-energy spectrum of the nine primitive hypotenuses

**Statement.** For the nine indexed primitive face/body/matching hypotenuses, define \(\mathfrak G_k=\prod_{|I|=k}\gcd(H_i:i\in I)\), \(R=\gcd(h_A,h_B,h_C)\), and \(\Delta=\gcd(Q,T)\). Then
\[
(\mathfrak G_1,\ldots,\mathfrak G_9)
=\bigl((DZ)^3,(DZ)^3R^4\Delta,DZ R^8\Delta^2,R^5\Delta,R,1,1,1,1\bigr).
\]
Consequently \(\mathfrak G_3/(DZ)=(R^4\Delta)^2\), \(\mathfrak G_4/(R\Delta)=R^4\), \(\mathfrak G_5=R\), and every six-position subfamily has gcd 1.

**Evidence/status.** Exact hand proof. For p|D, the positive valuation profile is either (d,d,d) or (x,d-x,d,d), with \(v_p(\Delta)=\min(x,d-x)\) in the latter case. For p|Z, the positive profile is either (z,z,z) or (a,a,b,b,a+b), with \(v_p(R)=a\) and \(v_p(Z)=a+b\) in the latter case. Summing the minima over all k-subsets gives the nine formulas. No computation or Lean formalization is claimed.

**Literature assessment.** Targeted inspection of Peschmann's master-tuple/E1 paper, Korec, Colman, Roberts/Plick references, and AMRAL's common-hypotenuse work did not locate the exact nine-position k-subset gcd-energy spectrum or its R/Delta exponents. Candidate-new synthesis relative to this inspected corpus; not an absolute priority certificate and not an exhaustive bibliographic search.

**Limit.** Structural theorem conditional only on a hypothetical primitive perfect cuboid. It does not eliminate a stratum, prove E1, or prove nonexistence. Full proof: [M-140](../NINE_TRIANGLE_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md).

## M-139 — nine-triangle valuation trichotomy and cube-LCM law

**Statement.** For the nine primitive face/body/matching hypotenuses (mathcal H_9) of a hypothetical primitive perfect cuboid, every prime divisor has occupancy exactly 3, 4, or 5. A prime (pmid D) occupies 3 or 4 entries according to the diagonal-atom valuation comparison. A prime (pmid Z=x_Ex_Fx_G) occupies 3 entries if it divides exactly one x-coordinate and 5 entries if it divides exactly two. In every case,
[
sum_{Kinmathcal H_9}v_p(K)=3max_{Kinmathcal H_9}v_p(K).
]
Equivalently, (operatorname{lcm}(mathcal H_9)=DZ) and (prod_{Kinmathcal H_9}K=operatorname{lcm}(mathcal H_9)^3=(DZ)^3).

**Evidence/status.** Exact hand proof. The D-side is M-121's diagonal-prime law. The new Z-side uses M-124's (gcd(x_E,x_F,x_G)=1): if the p-valuations are ((alpha,eta,gamma)), at least one is zero; the face valuations are ((gamma,eta,alpha)), and the matching valuations are ((alpha+eta,alpha+gamma,eta+gamma)). The one-coordinate and two-coordinate cases give occupancy 3 and 5, respectively, with total valuation three times the maximum. Combining the two coprime regimes proves the cube-LCM identity.

**Literature assessment.** Targeted primary-source checks of Plick (2017), Roberts (2010), Korec (1992), Colman (1994), and the AMRAL 2026 common-hypotenuse papers did not locate the nine-entry normalized valuation trichotomy or cube-LCM law. Candidate-new synthesis relative to the inspected corpus; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual priority search.

**Limit.** Structural necessary condition only. It does not eliminate a cuboid stratum, prove E1, or prove nonexistence. No computation or Lean formalization is claimed. Full proof: [M-139](../NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md).

## M-138 — universal two-adic synchronization of the diagonal gcd atoms

**Statement.** For every hypothetical primitive perfect cuboid, with A odd and B,C even and b=v_2(B), c=v_2(C), there is a single \(\sigma\in\{1,5\}\) such that
\[
(q_A,q_B,q_C)\equiv(\sigma,\sigma\chi(c),\sigma\chi(b))\pmod8,
\quad
\chi(k)=\begin{cases}5,&k=2,\\1,&k\ge3.\end{cases}
\]
Consequently \(q_Bq_C\equiv5\pmod8\) iff \(\min(b,c)=2\), and otherwise \(q_Bq_C\equiv1\pmod8\). The E1 square condition then forces both normalized Brahmagupta factors to have this same residue modulo 8.

**Evidence/status.** Exact hand proof: M-133 makes all pairwise face-overlap factors 1 mod 8; M-135 supplies the full residual-coordinate dichotomy; the three primitive face triangles transport these residues to q_A,q_B,q_C. The result recovers M-137 on the singular stratum and removes its singularity hypothesis. Primary-source checks inspected Korec (1992), Roberts (2010), Plick (2017), and AMRAL (2026); no exact simultaneous atom synchronization was located. Candidate novel cuboid-specific synthesis relative to the inspected corpus, not an absolute priority certificate.

**Limit.** A strict necessary condition only. It does not eliminate a cuboid stratum, prove E1, force T square, or prove nonexistence. See [M-138](../UNIVERSAL_TWO_ADIC_DIAGONAL_ATOM_SYNCHRONIZATION_THEOREM_2026-12-11.md).

## M-137 — singular matching/face core diagonal-atom residues modulo 8

**Statement.** For every hypothetical primitive perfect cuboid with singular matching/face gcd matrix, \(q_A\equiv1\pmod8\); \(q_C\equiv5\pmod8\) iff \(v_2(B)=2\), and \(q_B\equiv5\pmod8\) iff \(v_2(C)=2\). Hence \(q_B,q_C\) are never both 5 modulo 8.

**Evidence/status.** Exact hand proof by composing M-133's overlap-factor congruences and M-134's singular residual-coordinate classification with the three primitive face-triangle hypotenuse residues. Primary-source checks read Roberts (2010) and Plick (2017); neither states this atom-level allocation. Candidate novel synthesis relative to the inspected corpus, not an absolute priority certificate.

**Limit.** Restricted to the singular matching/face stratum. It does not eliminate that stratum, prove E1, or prove perfect-cuboid nonexistence.

## M-136 — two-adic strengthening of all-odd T-branch determinant energy

**Statement.** In the all-odd rank-two Kummer-T branch with q_B,q_C>1, δ₂≥3, and nonsingular C_MF, det(C_FB)det(C_MF) ≥ 30,720 Δ_A R² if λ_A=1, and ≥706,560 Δ_A R² if λ_A>1.

**Evidence/status.** Exact hand proof combining M-135's two-adic residual-coordinate dichotomy, M-132's determinant identity, and the pairwise coprimality of all six residual coordinates. The refined four-index minimum in the λ_A=1 one-unit case is 120 rather than 84, since the only smaller candidate {1,3,4,6} gives non-coprime residual values 5 and 25. Candidate novel branch-specific synthesis after targeted literature review; not an absolute priority certificate.

**Limit.** Assumes nonsingular C_MF and δ₂≥3. Does not eliminate the singular case or the all-odd T-branch, and does not prove E1 or cuboid nonexistence.

## M-135 — complete two-adic residual-coordinate dichotomy

**Statement.** For every hypothetical primitive perfect cuboid, if δ₂=|v₂(B)-v₂(C)|, then εE≡εF (mod 8) and εEεG≡5 (mod 8) for δ₂=2, while εEεG≡1 (mod 8) for δ₂≥3. Thus the only residual triples modulo 8 are (1,1,5) or (5,5,1) at gap 2, and (1,1,1) or (5,5,5) at gap at least 3. The (5,5,1) and (5,5,5) alternatives are automatically nonsingular for the matching/face gcd matrix.

**Evidence/status.** Complete hand proof in `COMPLETE_TWO_ADIC_RESIDUAL_COORDINATE_DICHOTOMY_THEOREM_2026-12-11.md`, combining M-127, M-133, and the common 2-adic type of the two matching hypotenuses. Targeted review inspected Roberts (2010), Plick (2017), and AMRAL R26; no exact full residual-coordinate dichotomy was located. Candidate novel cuboid-specific synthesis only; not an absolute priority certificate.

**Limit.** This is a strict necessary condition, not an elimination. The singular alternatives and the nonsingular (1,1,1)/(1,1,5) residual strata remain possible.

## M-134 — singular matching/face core two-adic rigidity

**Statement.** For a hypothetical primitive perfect cuboid, put δ₂=|v₂(B)-v₂(C)|. If the M-124 matching/face gcd matrix is singular, then δ₂=2 implies εE=εF=1 and εG≡5 (mod 8), while δ₂≥3 implies εE≡εF≡εG≡1 (mod 8). In the δ₂=2 case, εG>1 and has a prime divisor 5 (mod 8).

**Evidence/status.** Complete hand proof in `SINGULAR_MATCHING_FACE_CORE_TWO_ADIC_RIGIDITY_THEOREM_2026-12-11.md`. It composes M-126, M-127, M-133, and the primitive matching-triangle Euclid parametrization. Targeted literature review inspected Roberts (2010), Plick (2017), and AMRAL R26; no exact matching Smith-singularity/two-adic classification was found. Candidate novel synthesis only; not an absolute priority certificate.

**Limit.** The theorem localizes the singular core but does not rule out either two-adic case, eliminate the all-odd T branch, prove E1, or prove perfect-cuboid nonexistence.

## M-132 — all-odd T-branch strengthened cross-core determinant energy

Under the all-odd rank-two Kummer-T branch with q_B,q_C>1, M-131 forces C_FB nonsingular and J=1. If C_MF is nonsingular, then det(C_FB)det(C_MF) ≥ 21504 Δ_A R²; if additionally λ_A>1, the lower bound improves to 88320 Δ_A R². The proof sharpens M-130's four-index minimization using pairwise coprimality, excluding the formal index set {1,3,4,6} because the corresponding residual values 5 and 25 share a factor. The no-unit case uses the fact that residual coordinates have all prime factors 1 mod 4, giving minimal eligible pair/triple 5,13 and 5,13,17. Candidate novel branch-specific sharpening; no cuboid realizability of abstract extremal data is asserted. The C_MF-singular case is not eliminated. See [M-132](../ALL_ODD_T_BRANCH_STRENGTHENED_CROSS_CORE_DETERMINANT_ENERGY_2026-12-11.md).

## Recent component theorem M-131 — all-odd T-branch face/body Smith anti-resonance

M-131 composes the M-25 unique-nonunit Kummer-T valuation theorem and the M-82 qB/qC endpoint equality with the M-123/M-126 face/body Smith coordinates. It proves gcd(q_Bq_C,T)=1, hence Δ_B=Δ_C=1 and λ_B=q_B, λ_C=q_C; therefore gcd(q_Bq_C,δ_FB)=1 and the M-128 resonance divisor J is 1. This is exact in the all-odd rank-two T-branch and does not require E1 itself. It does not eliminate that branch. Candidate novelty is provisional and limited to this cross-system implication. See the full proof and literature boundary in [M-131](../ALL_ODD_T_BRANCH_FACE_BODY_SMITH_ANTIRESONANCE_THEOREM_2026-12-11.md).

## Recent component theorem M-130 — dual Smith cross-core determinant-energy theorem

M-130 combines M-126–M-129 with cross-triple pairwise coprimality and the primitive-hypotenuse restriction that none of the six residual coordinates has a prime factor congruent to \(3\pmod4\). If both cross-network matrices are nonsingular, then \(\Phi_{FB}\Phi_{MF}\ge c_JJ^4\), where \(c_J=6144,18432,46080\) for \(J\equiv0,1,2\pmod3\), respectively. The determinant product inherits the scale factors \(\Delta R^2\), with \(J\mid\Delta\). The result is exact and hand-proved but conditional on nonsingularity; it is not a branch elimination. Candidate novelty is provisional. See [the full proof and literature boundary](../DUAL_SMITH_CROSS_CORE_DETERMINANT_ENERGY_THEOREM_2026-12-11.md).

## Recent component theorem M-129 — resonance-amplified Smith determinant gap

M-129 is a hand-proved quantitative refinement of M-127/M-128. The full odd divisor \(J=\gcd(q_Bq_C,\delta_{FB},\delta_{MF})\) forces all six residual coordinates into \(1\bmod4J\); pairwise coprimality gives sharp abstract determinant-cubic lower bounds \(32J^2\) (exactly one coordinate is 1) and \(768J^3+176J^2\) (none is 1), with zero in the singular case. These are sharp among abstract pairwise-coprime triples in that progression, not asserted cuboid realizations. The result does not force resonance, nonsingularity, E1, or nonexistence. Its novelty is a provisional cuboid-specific quantitative synthesis; see [the full proof and literature boundary](../RESONANCE_AMPLIFIED_SMITH_DETERMINANT_GAP_THEOREM_2026-12-11.md).


This ledger separates mathematical truth claims from their evidence provenance. "Proved in scope" never means the full perfect-cuboid problem is solved.

## Active consolidated M-theorem families (2026-12-10)

The active machine-readable registry now contains **7 overarching M-theorem families, M-75–M-81**, down from 54 original component claims. The two intermediate family layers (12 and then 8 families) are archived as well. Original M-01–M-54 records are preserved verbatim in `archive/M_CLAIMS_PRECONSOLIDATION_2026-12-10.json`; intermediate snapshots are `archive/M_THEOREM_FAMILIES_PRESECOND_CONSOLIDATION_2026-12-10.json` and `archive/M_THEOREM_FAMILIES_PRETHIRD_CONSOLIDATION_2026-12-10.json`. The full transitive map and proof-scope analysis are in [M_THEOREM_CONSOLIDATION_2026-12-10.md](../M_THEOREM_CONSOLIDATION_2026-12-10.md).

| Active ID | Overarching theorem family | Prior family ID | Original component IDs |
|---|---|---|---|
| M-75 | Physical atom / master-tuple support and normalization | M-67 | M-01–M-09, M-14, M-18, M-43 |
| M-76 | Derived-triangle congruent-number and squareclass theorem | M-68 | M-10, M-12, M-13, M-15, M-17, M-20 |
| M-77 | F2 incidence and minimal six-observation decoder | M-69 | M-16, M-19, M-21, M-22 |
| M-78 | Unified odd-prime torsion / genus-five Kummer fingerprint | M-70 | M-23–M-32, M-34–M-38, M-46 |
| M-79 | Gaussian triangle network and E1 square-factor architecture | M-71, M-72 | M-39–M-42, M-44–M-45, M-47–M-54 |
| M-80 | External edge prime-factor lower bound (CI build verified) | M-73 | M-11 |
| M-81 | Gaussian Picard lattice / orbifold-volume consistency check | M-74 | M-33 |

The detailed M-01–M-54 entries later in this ledger are retained as historical component-level statements. Cite M-75–M-81 for current overarching claims and use the old IDs to identify exact sublemmas and audits.

### Cross-family corollary: Kummer–E1 parity synchronization

The q_B common-content prime stratum is simultaneously the BD edge of the genus-five sum-K4 and the conjugate Gaussian composition channel Z_B; q_C is the ED edge and direct composition channel Z_C. In each case the Kummer edge bit equals v_p(H) mod 2, where H=q_Bq_C. If R/H and L/H are squares, both v_p(R) and v_p(L) have that same parity. Without the square condition, the two residual exponents give the exact defect bits. This is a corollary inside M-78/M-79, not a new active claim family or an obstruction. See `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`.

### Literature novelty status (2026-12-10)

See [NOVELTY_ASSESSMENT_M75_M81_2026-12-10.md](../NOVELTY_ASSESSMENT_M75_M81_2026-12-10.md) for the family-by-family prior-art map and primary-source comparisons. The active claims now carry machine-readable literature_assessment fields and expanded source_ids.

**Bottom line:** the master tuple, common congruent-number bridge, Cipollini genus-five curve/four quotients/Kummer halves, Peschmann E1 norm and signed Gaussian channels, Gaussian Pythagorean composition selector, and global cuboid-surface Picard geometry are all prior art. Candidate new interfaces are (i) the physical six-atom support crosswalk to master/E1 normalization (M-75/M-79), (ii) the branch-specific atom/gcd/quarter-character refinement of the congruent-number setup (M-76), (iii) the physical atom-to-Cipollini six-sum genus-five local fingerprint (M-78), and (iv) the cuboid-specific six-observation F2 decoder (M-77). These are provisional novelty candidates, not priority claims. M-80 is imported external Lean prior art; M-81 is conditional and not a new arithmetic connection.

## Global problem and major reductions

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| G-01 | No perfect cuboid exists | Open problem | Not proved | Every candidate branch must be excluded |
| G-02 | Every primitive Euler brick has a standard master tuple | External theorem (Peschmann, arXiv:2604.28072, Thm. 2.4) | Strong global parametrization result | We have not independently re-proved the theorem |
| G-03 | Every perfect cuboid satisfies the master square condition and the additional space-diagonal square condition | Algebraic consequence of master tuple parametrization | Accepted as the reduction in Peschmann's papers | Check exact hypotheses when transporting |
| G-04 | E1: on every Master-Hit satisfying the master square condition, the primitive pair for the additional space-diagonal square condition never has square sum | Conjecture (Peschmann, arXiv:2605.00573, Conj. 4.14) | Unproved; central direct target | Universal proof would exclude all perfect cuboids via G-02 |
| G-05 | Peschmann and Cipollini eliminate all 2,040 admissible fibers with \(\max(m,n)\le100\) | External bounded-fiber papers | Reported theorem claims | Not global; Cipollini p-adic tail argument has not been independently audited |
| G-06 | Kantharr's three-parameter product-only reduction is exhaustive | External Lean source-level audit | Strong candidate reduction | Not built/replayed locally; no-bad-prime converse must be retained |
| G-07 | Product-only residual equations and valuation conditions hold | Hand derivations in repo | Necessary conditions in the stated normal form | No contradiction; use corrected support split |
| G-08 | Every fixed squarefree invariant \(N\) has finitely many cuboid similarity classes | External theorem (Asiryan, arXiv:2609.38650) | Reported unconditional theorem | Does not give a uniform bound over \(N\) or prove emptiness |
| G-09 | The three cuboid-associated points generate rank at least two | External theorem (Asiryan, arXiv:2610.10643) | Reported unconditional necessary condition | Does not eliminate rank-two or rank-three cases |
| M-04 | E1 common gcd factors as \\(g_0=\gcd(U_1,U_2)\gcd(W_1,V_2)\\), with coprime factors; primes in the second factor are \\(1\\bmod4\\) | Hand proof + exact 1,442,000-case regression | Proved elementary master-tuple identity | No E1 contradiction yet; combine with four signed gcd factors and product-only support |
| M-05 | (5\mid D) iff one of the three edge/opposite-face-diagonal E1 cross-gcds is divisible by 5 | Hand proof modulo 5 | Proved support-location lemma | No E1 exclusion; combine with Plick's modulo-125 distribution and the (p=5) cases |
| M-06 | The three opposite-edge/face-diagonal gcds (q_A,q_B,q_C) are pairwise coprime, supported on primes (1\bmod4); in a master tuple (q_A\mid g), (q_B,q_C\perp g), and the three E1 normalization gcds have pairwise gcd (g) | Hand proof + exact 120-brick census | Proved structural trident in scope | Does not prove E1; formalization and global use remain open |
| M-07 | The complementary gcds of product-only (x,y,z) are pairwise coprime (v,u,q_A); at most one coordinate has an intermediate (p)-adic valuation for each (p\mid A) | Hand proof from divisor factorizations | Proved one-partial-coordinate principle | Propagate through the existing (h_0,h_1,r,s) support split |
| M-08 | (q_A) is coprime to (d_{--}), hence supported only on (d_{++},d_{+-},d_{-+}); its prime has (z) as the unique possible partial coordinate | Hand proof from signed gcds and (gcd(x,y,z)=1) | Proved support refinement | Not yet used to eliminate an E1 or product-only case |
| M-09 | The six gcd atoms (u,v,e,q_A,q_B,q_C) are pairwise coprime and form the edge/space-diagonal incidence pattern (uvq_A\mid A, veq_B\mid B, ueq_C\mid C, q_Aq_Bq_C\mid D) | Hand proof + exact 120-brick census | Proved structural partition in scope | Push the six disjoint squarefree supports into the E1 and Kummer arguments |
| M-10 | yachi's Lean project proves the six-gcd Beauville product and three four-factor products are non-\(2^k\)-squares; the three character classes are the three nonzero elements of a two-dimensional \(\mathbb F_2\)-subspace and force at least two distinct gcd atoms to have nontrivial odd squarefree part | External formalization source inspected, not rebuilt | Borrowed theorem lead | Map the three square classes into the local rank-two Kummer table |
| M-11 | Every edge has at least three distinct prime factors and two odd prime factors; the odd edge has at least three distinct odd prime factors | External formalization source inspected, not rebuilt | Borrowed theorem lead | Cross-check assumptions and combine with the six-atom edge incidence |
| M-12 | The three gcds of the derived-triangle leg pairs factor as (K_A,K_B,K_C)=(uvq_Bq_C, veq_Aq_C, ueq_Aq_B); the Gaussian quarter-character square/twice-square branch is allocated by the 2-adic ordering of the two even edges | Exact prime-valuation proof; quarter-character input from yachi Lean source inspected | Structural crosswalk; no cuboid branch eliminated | Pull the three shifted-sum products W_i into master-tuple coordinates and compare prime valuations with the E1 normalization gcds |
| M-14 | Exactly one of the six pairwise-coprime gcd atoms u,v,e,q_A,q_B,q_C contains 5; the three E1 normalization gcds (gq_A,gq_B,gq_C) consequently have only 5-adic support patterns 000, 010, 001, 111, with exact valuation forms | Exact mod-5 proof, master-tuple gcd identities, and 120-brick census regression | New cross-program synthesis; edge/face 5-selection is known prior art; no cuboid branch eliminated | Propagate the four signatures into the signed gcd factors and the open p^2q diagonal orbits |
| M-13 | Asiryan's three positive half-angle parameters satisfy [t_1 t_2 t_3]=[ABCD/2]=[N] for every hypothetical primitive perfect cuboid | Hand proof from the three derived primitive Pythagorean triangles, pairwise-coprime six-gcd factorization, and 2-adic edge-valuation separation | New explicit cross-literature square-class identity in the inspected corpus; simplifies rank-two Kummer bookkeeping | All-three-odd O-target forces N=1 and is ruled out by rank zero of E_1; all-three-odd T-target's product condition is automatic. Remaining Kummer branches and rank three are open |



## Branch-specific mathematical claims

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| P-01 | Product-only valuation synthesis forces the normalized \(m_1\) and related quantities to be squares | Hand proof + bounded exact regression | Proved as a necessary condition in the stated branch | No branch elimination |
| P-02 | Initial support-split lemma gives \(\gcd(h,s)=h_1\) and \(\gcd(s,m)=h_1\) | Hand proof | Proved locally under the stated normal form | Do not extend to false claim \(h_1=1\) |
| P-03 | Corrected \(h_1,h_0,s_0\) normalization and downstream gcd/LCM refinements | Hand proof in correction note | Current accepted normalization | The older unnormalized quotient claims are withdrawn |
| P-04 | Master-tuple gcd split with \(g,d,e\), and crossed Pythagorean triples | Hand proof + exact integer regression | Exact algebraic reformulation | Not a contradiction; check all parameter coprimality assumptions |
| K-01 | All-odd rank-two Kummer-O branch is impossible | Hand proof in dedicated note | Branch exclusion under stated rank-two relation and positive-coordinate hypotheses | Does not cover T-target or other parity patterns |
| K-02 | All-odd rank-two Kummer-T forces exactly one \(p\)-adic nonzero \(t_i\) for each \(p\mid N\) | Hand proof in full-N note | Local prime allocation theorem | Does not eliminate the branch globally |
| K-03 | Two-odd T branch has exactly-one allocation, with index in odd set | Hand proof in all-parity audit | Local necessary condition | No global contradiction |
| K-04 | One-odd T selected valuation is positive, with two local patterns | Hand proof in all-parity audit | Local necessary condition | No global contradiction |
| K-05 | One-/two-odd O branches have residual local alternatives | Hand audit | Not eliminated | Need global denominator/support coupling |
| K-06 | Withdrawn: generated rank-three configurations are covered by the primitive rank-two Kummer table | Withdrawn false assertion | Superseded by K-07 | The primitive-relation analysis only treats generated rank two |

## Conditional geometry and conjectural assumptions

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| V-01 | The constructed double-cover resolution is general type | Algebraic-geometric derivation plus SymPy checks | Candidate proof; needs independent AG review | Resolution, SNC branch, canonical class |
| V-02 | Assuming Vojta, rational points on that surface are not Zariski dense | Conditional consequence | Conditional | Does not identify exceptional curves |
| V-03 | Only rational base curves with 0/2/4 odd branch points or elliptic base curves with 0 odd branch points can lift to genus 0/1 | Riemann–Hurwitz derivation | Exact curve-genus filter | Does not classify all such curves |
| V-04 | The six explicitly split plane lines exhaust all low-genus curves on the K3 base | Not established | The computation classifies only split lines in the tested six-line arrangement; it is not a classification of all curves | Other rational/elliptic curves remain |
| A-01 | The two abc triples produce radical inequalities | Conditional hand derivation | Conditional inequalities proved in note | Radical upper bounds are missing |
| A-02 | abc/Vojta imply perfect-cuboid nonexistence | False / not established | No such implication obtained | Must handle exceptional curves and isolated points |

## Intermediate polynomial route

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| S-01 | Sharipov's first polynomial irreducibility conjecture | External Lean theorem | Reported formally proved | External repository; cite exact theorem |
| S-02 | Second degree-10 polynomial irreducibility | External preprint theorem | Reported proof via rank-one Chabauty | Not independently replayed here |
| S-03 | Third degree-12 polynomial has 54/76 nontrivial factor patterns excluded | External preprint result | Reported partial theorem | 22 patterns remain |
| S-04 | Fixed 17-prime sieve excludes all PCP rational roots | False | Finite-prime sieve is only necessary; counterexample construction shows any fixed finite prime set can be evaded by a noninteger rational root | Need height/global arithmetic input |

## Isolated computations and proof artifacts

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| C-01 | Fibers (80,33) and (94,93) are excluded | Proof notes + Magma/Sage transcripts | Two isolated fiber claims; not global | Current snapshot lacks the full original artifact tree; see computation audit |
| C-02 | Exploratory full-2-Selmer script computes the true global Selmer group | Not established | Provisional prototype only | Local Kummer bases need independent Magma/Sage/hand verification |
| C-03 | 10,000 random master tuples verify the gcd bridge | Bounded regression | Consistency evidence only | Hand proof is primary; regression is not proof |
| C-04 | Product-only finite scans prove universal valuation laws | False | Scans are diagnostic only | Universal statements require written prime-adic proof |

## Withdrawn, superseded, or non-independent claims

| ID | Claim / text | Disposition |
|---|---|---|
| W-01 | Product-only one-coordinate primes make all three \(R\)-factors units; hence \(h_1=1\) | Withdrawn; explicit counterexample in correction note |
| W-02 | Old \(\gcd(s,m)=1\), old \(t=(r^2+k)/s^2\), old \(Q=th^2\), old LCM/primitive \(U,V,W\) conclusions | Withdrawn in old form; use corrected \(h_1,h_0,s_0\) note only |
| W-03 | Kummer coordinate \(X_i=-Nt_i\) and derived parity table in old parity audit | Withdrawn; use corrected positive-coordinate map |
| W-04 | Three-nonzero local valuation possibility in early all-odd T analysis | Superseded by exact-one theorem in §76 / full-N note |
| W-05 | Coordinatewise squareclass identities as an independent extra descent | Withdrawn as independent conditions; they restate curve equations |
| W-06 | Sato manuscript's claimed genus-\(\le1\) classification as established literature | Not adopted; provenance and proof remain unverified |
| W-07 | AMRAL/PITC packages as compiled formal proofs | Not accepted; source disclaimers say uncompiled/unreviewed portions |
| W-08 | Current local Lean project proves cuboid theorems | False; it is a starter project with only elementary examples |

## Common-hypotenuse / p²q orbit frontier

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| H-01 | In the AMRAL seven-state (p^2q) body-diagonal model, seven of the 22 listed open conjugation-orbits are excluded by rational discriminant obstructions | Hand proof, including 2-isogeny descent; exact SymPy identity and finite-field checks | Proved in the stated rational-slope model; 15 orbits remain | Depends on the stated seven-state parametrization and rational parameters t,s strictly between 0 and 1; does not exclude other body-diagonal factorizations or solve the cuboid problem |

## How to update this ledger

Every new result must get a stable ID, a scope, an evidence class, exact dependencies, and an explicit list of cases not covered. When a claim is corrected, do not erase the old record: mark it withdrawn/superseded and point to the replacement. Update `research/claims.json` in the same change.


## Literature sweep claims and external leads

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| L-01 | Asiryan's third-polynomial analysis excludes 54 of 76 nontrivial complete-factorization degree partitions | External partial theorem (arXiv:2611.10012) | Useful local \(2\)-adic factor-shape theorem | 22 partitions remain; does not exclude rational roots or prove full irreducibility |
| L-02 | No cuboid has edge/body-diagonal ratio \(448:1073\) | External fixed-slice claim (AMRAL 2026-11-08) | Genus-two/MW-sieve/QC method lead | Producing programme's proof; reviewer did not independently recompute p-adic function series or subdivision; only one ratio |
| L-03 | No cuboid has \(g\le10^{12}\) or odd edge \(\le10^9\) | External bounded search (AMRAL) | Recomputed finite search; useful Gaussian-prime search architecture | Inside Matson's older odd-edge bound \(2.5\times10^{13}\); no global conclusion |
| L-04 | No cuboid has integer Saunderson parameter \(r=2,\ldots,500\) | External bounded claim (Ando repository) | Potentially valuable genus-five-to-genus-two Prym/Coleman method | Full Magma run not reproduced. Generic-rank argument from finitely many specializations is invalid as written; finite-list certificates need separate audit |
| L-05 | Gaussian-rational criterion using \(N(t),N(t^2-1),N(t^2+1)\) | External preprint criterion (Weilun Da) | High-value coordinate crosswalk target | PDF/scripts not independently audited; compare against E1 and product-only Gaussian variables |
| L-06 | yachi Lean library formalizes quarter-triangle Kummer reduction, 91 fiber exclusions and strong prime-support lemmas | External formalization, source inspected | Strong method and arithmetic library | Not built locally; finite fibers only; rank two/three remain |
| L-07 | Prime-cofactor edge bound \(p\le m^2\) | AI-assisted unreviewed preprint (Yi Yu) | Low-confidence lead | Likely weaker than yachi's at-least-three-distinct-prime-factors theorem; exact scope comparison pending |
| L-08 | Plick's modulo-125 theorem forces a 25-divisible segment and, among the other six, either another 25-divisible segment or two 5-divisible segments; hence (5^4mid abcdefg) | Peer-reviewed theorem (INTEGERS 17 (2017), A3) | Proved for every perfect cuboid | Translate the complete residue alternatives into E1/product-only/(p^2q) coordinates |
| L-09 | Perfect cuboid iff positive rationals (r_i>1) satisfy the divisor-form equation; equivalently (x_1^2+x_2^2=x_3^2) with each (x_i^2+4) square | External Lean equivalence (source inspected) | Exact alternative global model | Not built locally; equivalent formulation only, no obstruction |
| L-10 | Exhaustive modulo-125 residue census: 53 square residues, 2,113 admissible edge-square triples, and complete 5-adic patterns for three E1 pairs | Exact finite computation | Reproducible local census; verifies Plick alternatives | Only modulo 125; no global conclusion |
| L-11 | Ando's claimed (15\mid Q) obstruction has a root-mod-5 versus exact-root logical gap | Proof gap identified by direct audit | Do not rely on Theorem C as written | A corrected valuation argument may still exist, but is not supplied |
| L-12 | Ando's generic-rank/no-sections proof uses finitely many good specializations to infer generic rank zero, contradicting Silverman's specialization direction and its own §4.2 warning | Proof gap / internal contradiction identified | Do not rely on Theorem B as written | Finite (r=2,ldots,500) Theorem A may stand on individual certificates; not reproduced |
| L-13 | Solovyov AX-136694's proof that its denominator (Z) is always negative uses an invalid inequality; the single-root formula is not established as written | Direct algebra audit | Do not rely on the selected-root invariant formula without repair | The original quadratic equation remains valid; a separate full-equation sign argument would be needed |
| L-14 | Solovyov's claimed reduction to (Y^2=X^3-X) actually gives (Y^2=X^3-u^2X) with (u=x_1x_2>1) | Direct algebra audit | Do not rely on Theorem 4's fixed-curve contradiction as written | A different branch-exclusion argument may exist; not supplied |


| K-07 | The current primitive-relation Kummer analysis covers generated rank-two configurations only; generated rank-three configurations require a separate argument | Scope limitation, hand-audited | Correct statement of method scope | A separate rank-three method is not yet available |

| M-16 | Over \\(\\mathbb F_2\\), the three derived-triangle gcd-character rows are exactly the three physical edge-incidence rows added to the space-diagonal row; the edge/diagonal matrix has rank 3 and stacking the character rows leaves rank 3 | Exact binary-matrix row identities and Gaussian elimination from M-09/M-12 | Proved linear-algebra crosswalk; no new independent arithmetic obstruction | Beauville non-square and quarter-character inputs remain additional arithmetic; no global E1 obstruction |\n| M-15 | In the all-three-odd T branch, the residual square condition is equivalent to an explicit physical diagonal-sum identity and the denominator bound ABC·Z ∈ Z; the Euclid-factor product has an explicit square root and an even triangle-wise valuation parity law at every prime | Hand proof from M-12/M-13 and the all-odd T hyperbola | Equivalent form of the existing Kummer condition, not an independent obstruction | Cross-triangle gcds remain unknown; no branch is eliminated |
| M-17 | In the all-three-odd Kummer-T branch, the exact denominator identity plus M-15's Euclid-factor square gives \\([N]=[m_1(m_1-n_1)m_2(m_2-n_2)n_3(m_3+n_3)]\\) after labeling the unique even-numerator triangle 3 | Exact substitution and multiplication of the two established square identities | Proved equivalent squareclass reformulation | Not an independent obstruction; atom-to-signed-factor incidence and cross-triangle gcd constraints remain open |
| M-18 | The six atoms are exactly the six pairwise gcds of A,B,C,D; if p lies in lambda=gcd(L_r,L_s), then v_p(ABCD)=2v_p(lambda)+|v_p(L_r)-v_p(L_s)|, so p|N iff the valuation gap is odd; primes in no atom divide at most one length | Six gcd identities, pairwise coprimality, and right-triangle gcd lemma | Proved physical support criterion for odd-prime N support | Does not identify the half-angle index or signed Delta factor; p=2 excluded |

| M-19 | Adding the product-only selector raises the F2 incidence rank to 5 with residual kernel [e q_B q_C]; either even-edge E1 selector q_B or q_C raises it to 6, while q_A does not | Exact 6-column matrices, row-space identities, kernel calculation, and h_i/g=q_i master-tuple identities | Proved linear-algebra synthesis of physical, product-only, and E1 gcd-support data | Selectors record support/square-class information, not actual half-angle valuations; no signed-Delta obstruction or E1 contradiction follows |

| M-20 | With opposite-edge pair classes X=[u q_B], Y=[v q_C], Z=[e q_A], the derived-triangle classes are XY,YZ,XZ; the map has rank 2 and diagonal kernel <(1,1,1)>. The physical six-atom class L=XYZ fixes the common twist and recovers X=L[K_B], Y=L[K_C], Z=L[K_A] | Direct substitution and exact 3x3 F2 matrix calculation | Proved structural square-class compression and recovery identity in scope; new repository-level synthesis, not an absolute novelty claim | The recovered opposite-edge data are not yet mapped to the Kummer-T half-angle index/sign; no cuboid branch eliminated |


| M-21 | The joint stack of physical incidence M, product-only selector P, and opposite-edge pairing O has rank 6 over F2 (trivial kernel); M+O alone has rank 4, while M+P leaves the B-C-D triangle kernel. The first two rows of O already complete rank six when added to M+P. | Exact Gaussian elimination over F2 and exhaustive 64-vector injectivity audit | Proved finite-dimensional support-parity reconstruction; no cuboid obstruction | Does not recover valuation magnitudes, Kummer-T index/sign, or prove E1; novelty outside repository unverified |


| M-22 | The six observations (physical A,B,C incidence; product-only u and v selectors; opposite-edge parity u+q_B) determine all six atom parities. Explicit inverse: u=U, v=V, q_B=X+U, q_A=a+U+V, e=b+V+X+U, q_C=c+b+V+X. Six observations are dimension-minimal. | Explicit inverse and exact F2 audit over all 64 vectors | Proved finite-dimensional reconstruction in scope; no absolute novelty claim | Does not lift parity to full valuations or identify Kummer-T index/sign; no cuboid obstruction |

| M-23 | Rationalized torsion identities; a nonunit t_i forces p to divide its physical endpoint pair (A,D), (B,D), or (C,D) | Hand proof from Pythagorean identities | Proved for all integer cuboid data; index interpretation is branch-limited | Sum/difference valuation split still needed to identify index/sign from atom data |



## M-25 — diagonal atom completion

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| M-24 | For odd primes dividing N in u,v,e, the larger-valuation endpoint selects the unique nonunit torsion coordinate (A→t1, B→t2, C→t3), with exact valuation magnitude equal to the endpoint gap | Hand proof from the odd-prime sum/difference valuation-pair lemma and cyclic symmetry | Proved for ordinary-edge atoms in the all-odd rank-two Kummer-T branch | Sign of v_p(t_i), and hence the signed Delta_i factor, depends on which sum/difference factor carries the high valuation |
| M-25 | For odd \(p\mid N\) in the all-odd rank-two T branch, \(q_A,q_B,q_C\) force the unique nonunit \(t_1,t_2,t_3\), respectively; a D-only prime is impossible. Together with M-23/M-24 this completes support-to-index classification for all six atoms and singleton A,B,C. | Hand proof from product-difference identities and K-02 exact-one allocation | Proved in stated branch and prime-support scope | Sign of \(v_p(t_i)\) still depends on sum/difference valuation; no global obstruction |


**M-25 corollary.** Every odd prime \(p\mid N\) in the all-odd rank-two T branch divides at least one of \(A,B,C\); equivalently \(N_{\rm odd}\mid\operatorname{rad}(ABC)\). The D-only support is impossible by the product-difference identities and K-02.


**M-25 edge-factor corollary.** Let \(N_i\) be the product of odd primes \(p\mid N\) whose unique nonunit is \(t_i\). Then \(N_{\rm odd}=N_1N_2N_3\), the \(N_i\) are pairwise coprime, and \(N_1\mid A,\ N_2\mid B,\ N_3\mid C\). This follows from the complete support-to-index table in DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md.


## M-26 — master-tuple/genus-five coordinate crosswalk

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| M-26 | Cipollini's genus-five coordinates are exactly \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\); M-25's prime partition translates to \(N_1\mid U_1U/g,\ N_2\mid V_1U/g,\ N_3\mid U_1V/g\). | Direct algebraic substitution in the standard master tuple | Proved coordinate identity in the master-tuple domain | Does not pull back atom divisors to the four elliptic halves; no new global obstruction |


| M-27 | The three pairwise elliptic half-points have explicit Kummer images given by pairwise products of three linear-form classes; in physical coordinates these form a second K4 on six pair sums | Exact factorization + symbolic audit | New repository cross-coordinate identity; not a cuboid obstruction | Relate valuations of the six sums to the physical gcd atoms and M-25's selected T-index |


## M-28 — local valuation fingerprints of the genus-five half-Kummer sum graph

**Status:** hand proof in stated scope. For odd `p|N` in the all-odd rank-two Kummer-T branch, the six sum valuations `(B+E,B+G,B+D,E+G,E+D,G+D)` have the atom-stratum parity patterns in `GENUS_FIVE_SUM_KUMMER_LOCAL_FINGERPRINTS_2026-12-10.md`. The stacked map from the six sum square classes to the three pairwise elliptic-half Kummer vectors has rank 5 and common-twist kernel `(1,1,1,1,1,1)`. This is not a global cuboid obstruction. The fourth quotient `E_Sigma` and simultaneous local image remain open.


## M-29 — fourth genus-five elliptic quotient

**Status:** hand proof in scope, using Cipollini's explicit half-point formula. The fourth quotient Kummer image is the pairwise-product vector of `(E+G,E+D,G+D)`, completing the fourth face of the sum K4. The full four-quotient `12×6` F2 map has rank 5 and kernel generated by `(1,1,1,1,1,1)`; the fourth quotient's rows lie in the span of the first nine. This is an incidence completion, not a cuboid obstruction.


## M-30 — two-face local Kummer support

**Status:** exact corollary of M-28 and M-29. For an odd prime in the all-odd rank-two T branch, if the single potentially odd sum-edge bit is nonzero, exactly the two elliptic quotient faces containing that edge have nontrivial Kummer vectors, each with two nonzero coordinates. Physical supports map as `v→BE`, `e→BG`, `q_A→GD`, `q_B→BD`, `q_C→ED`, singleton `B→EG`. The bit can vanish; this is not a local Selmer contradiction.


## M-31 — physical support to dual genus-five K4

**Status:** exact combinatorial reformulation of M-28 through M-30. The four quotient halves are vertices of a dual K4; a nonzero local sum-edge bit selects one dual edge. The five physical atom strata `v,e,q_A,q_B,q_C` and singleton-B support bijectively label its six edges. The bit may vanish, and M-31 adds no new arithmetic or obstruction.


## M-32 — exact torsion-valuation magnitudes

**Status:** hand proof in scope. For odd p|N in the all-odd rank-two Kummer-T branch, the unique nonunit t_i has exact magnitude equal to the endpoint valuation gap on ordinary-edge atoms u,v,e; the endpoint valuation sum on diagonal atoms q_A,q_B,q_C; and the lone valuation on singleton A,B,C supports. D-only support is impossible. The sign remains dependent on which sum/difference factor has the high valuation. See `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md`. This is a local magnitude theorem, not a global obstruction.


## M-33 — Gaussian Picard lattice and orbifold-volume consistency

**Status:** conditional consistency check, not an independently proved ball-uniformization theorem.

Stover's standard Gaussian Hermitian form
\[
H_s=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}
\]
is integrally equivalent to Sato's
\[
H_0=\operatorname{diag}(1,1,-1)
\]
through
\[
P=\begin{pmatrix}0&1&1\\1&-1&-1\\1&0&-1\end{pmatrix},
\qquad \det P=1,\qquad P^*H_sP=H_0.
\]
Thus the base Gaussian Picard lattices are conjugate over \(\mathrm{GL}_3(\mathbb Z[i])\). Stover 2011, §5.3, gives orbifold Euler–Poincaré characteristic \(1/32\) for this maximal Gaussian Picard group. If Sato's reported level-four index \([\Gamma_1:\Lambda]=1536\) is correct, then
\[
\chi_{\mathrm{orb}}(\mathbb B^2/\Lambda)
=1536\cdot\frac1{32}=48,
\]
exactly matching Sato's reported orbifold Euler number.

This is an independent volume consistency check on the reported lattice index and ball quotient. The exact matrix and covering-degree identities are checked by picard_lattice_volume_crosscheck.py. It does not prove the index, the uniformization, or Sato's genus-at-most-one classification. See LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md; sources SRC-STOVER11, SRC-KNS89, and SRC-SATO.


## M-34 — Unified physical-atom / torsion-weight / genus-five face fingerprint

**Status:** exact synthesis of existing local theorems in the odd-prime all-odd rank-two Kummer-T branch; no global obstruction.

The combined table in `UNIFIED_PRIME_LOCAL_FINGERPRINT_2026-12-10.md` places, on one row for each allowed physical prime-support stratum, (i) the unique nonunit torsion parameter, (ii) its exact valuation magnitude from M-32, (iii) the only potentially odd edge among the six genus-five sums `BE,BG,BD,EG,ED,GD`, and (iv) the two elliptic quotient faces affected if that parity bit is nonzero.

For the six support strata capable of a nonzero sum-edge bit, ordered `(v,e,q_A,q_B,q_C,singleton-B)`, the map to sum edges ordered `(BE,BG,BD,EG,ED,GD)` is a permutation matrix. The face-edge incidence matrix has rank 3, and each sum edge belongs to exactly two quotient faces. The full four-face Kummer matrix has rank 5 and common all-six-edge twist kernel. The companion `unified_prime_fingerprint_audit.py` checks the matrix ranks, all six one-edge states, and all 64 parity vectors.

The synthesis highlights that the torsion index and magnitude can be fully determined even when the half-Kummer parity vector is zero (the (u), singleton-(A), and singleton-(C) strata). A nonzero half-Kummer image is therefore additional information, not a restatement of torsion allocation. The selected torsion sign and the relevant sum/difference factor remain unresolved. See M-23–M-25, M-28–M-32, and M-34's detailed note.


## M-35 — signed torsion residue character

**Status:** exact local valuation-sign theorem in the odd-prime all-odd rank-two Kummer-T branch. For the selected index i, put (X_i,Y_i,H_i)=(EF,BC,AD),(EG,AC,BD),(FG,AB,CD), m_i=v_p(X_i)=v_p(Y_i), and alpha_i=v_p(H_i)>m_i. The normalized residue rho_i=overline((X_i/p^{m_i})/(Y_i/p^{m_i})) lies in {+1,-1}; rho_i=+1 gives v_p(t_i)=+(alpha_i-m_i), while rho_i=-1 gives v_p(t_i)=-(alpha_i-m_i). Each rho_i factors into two local orientations of the associated hypotenuse/leg pairs. This identifies the missing sign bit, but does not derive it from the atom label or the existing F2 Kummer matrices. The companion script checks the valuation lemma on local integer models, not global cuboids. See TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md (M-35).


## M-36 — coupled 5-adic sign flexibility in the q_A stratum

**Status:** exact local theorem. At p=5 take A=25, B=1, C=32. Then E^2=626, F^2=1649, G^2=1025=25·41, D^2=1650=25·66; all four have roots in Q_5 by Hensel's lemma because their unit parts are quadratic residues modulo 5. The valuations are v_5(A)=2, v_5(D)=v_5(G)=1, and B,C,E,F are units, giving the unique q_A atom. Choosing the E-root branch E≡+1 or −1 mod 5 while F≡2 mod 5 reverses rho_1=overline(EF/BC), so v_5(t_1)=+3 or −3. Meanwhile v_5(t_2)=v_5(t_3)=0. Thus the full four-square local system, the q_A support, the unique-nonunit T-index condition, and the Plick 5^4 valuation budget do not select the sign. This is a Q_5-local countermodel only; no global positive-integer cuboid is produced. See Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md (M-36).


## M-37 — master-tuple 5-adic sign involution (2026-12-10)

On the M-36 q_A local fiber, write x=a/b. The exact involution x↦−1/x preserves U_1/V_1=(x²−1)/(2x) and reverses W_1/V_1=(x²+1)/(2x). Thus A/B and all squared master/E1 conditions are preserved, while rho_1=(W_1/V_1)(W_2/V_2) changes sign. For A/B=25 and A/C=25/32, the two x-roots are 25±√626; choosing √626≡1 (mod 5) gives opposite residues, while the second pair can be held on its + branch. Both signs therefore occur on the same Q_5-local master-parameter fiber with M and f_1 square. This is a local theorem only: positivity, integer coprimality, exact gcd normalization, and the global E1 blocker data are not established. See `MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md`.


## M-38 — signed-gcd character and E1 blocker compatibility (2026-12-10)

For odd p|q_A, q_A|g=d_{++}d_{--}d_{+-}d_{-+}, with the four factors pairwise coprime, so p lies in exactly one channel. Modulo p, W_1/V_1 is −1 on a+b and +1 on a−b; W_2/V_2 is −1 on m+n and +1 on m−n. Hence rho_1 has channel signs d_{++}: +1, d_{--}: +1, d_{+-}: −1, d_{-+}: −1. For a perfect cuboid the product-only gcd condition excludes d_{--}, but both signs remain among the other channels. Exact positive Master-Hit examples (13,2,32,13) and (72,23,94,39) realize opposite signs with q_A=5 and identical h valuation (2,1,1); both f_1 factorizations have exponent-one primes coprime to all 29 Peschmann canonical expressions. Neither example has f_1 square. See `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md` and its audit script.


## M-39 — nested master/E1 Gaussian-square condition (2026-12-10)

The exact identity is f1−M=(U1U2)^2, where M=T² and f1=S². Thus a hypothetical perfect cuboid gives S²=T²+K² with K=U1U2 odd. For h=gcd(T,K), (T/h,K/h,S/h) is a primitive Pythagorean triple, so K/h=r²−s², T/h=2rs, S/h=r²+s². Equivalently (T+iK)/h=i(r−is)². Independently, the normalized master Gaussian integer (V1U2+iU1V2)/d is a Gaussian square up to a unit, and the E1 normalized Gaussian integer (W1U2+iU1V2)/g0 must also be one if f1 is square. Their shared imaginary coordinate couples the two parameterizations by the exact factor d/g0. This is a necessary-condition reduction only; no incompatibility is proved. See `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md`.


## M-40 — three primitive cuboid triangles and exact gcd gluing (2026-12-10)

The M-39 normalizations are exactly physical triangle gcds: with (g=gcd(U_1,U_2)), (e=gcd(B,C)), (q_C=gcd(E,C)), and (q_A=gcd(A,G)), one has (d=ge), (g_0=gq_C), and (h=gcd(T,U_1U_2)=gq_A). Thus the three normalized Gaussian integers are ((B+iC)/e), ((E+iC)/q_C), and ((G+iA)/q_A), representing the three cuboid right triangles. Their shared sides give the exact three-parameter-pair gluing equations in the M-40 note. This is a precise coordinate bridge, not a new obstruction: the side-gluing system has not been shown insoluble.


## M-41 — Gaussian gcd channels are complementary signed-master bundles (2026-12-10)

**Status:** exact hand proof in the standard primitive opposite-parity master-tuple domain. With the four pairwise-coprime signed gcd factors, Peschmann's Gaussian gcds satisfy G_+=gcd(am+bn,an+bm)=d_{+-}d_{-+} and G_-=gcd(am-bn,an-bm)=d_{++}d_{--}. For p|q_A, M-38's residue rho_1 is −1 exactly when p|G_+ and +1 exactly when p|G_-. Peschmann Remark 4.20 gives G_+²|f1 and G_-²|f1, so q_A primes have f1 valuation at least two and cannot be exponent-one or outside-parameter blockers. Peschmann's arXiv:2604.28072 Theorem 2.1 already proves the g_+g_-=g disjoint decomposition, and Corollary 2.3 proves the square divisibility; M-41's repository-specific addition is the explicit four d-channel factorization and the M-38 rho_1 identification. Peschmann's later arXiv:2605.00573 Proposition 4.21 independently records disjointness. The result does not constrain the symmetric Gaussian-prime part or prove E1. See GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md and gaussian_gcd_signed_channel_audit.py.


## M-42 — Gaussian channel is the missing torsion-sign coordinate

For odd primes p|q_A in the all-odd rank-two Kummer-T branch, the signed torsion bit is exactly 1_{p|G_+}, where G_+=d_{+-}d_{-+}; the opposite sign is detected by G_-=d_{++}d_{--}. Equivalently, it is the sum of the two normalized hypotenuse/leg orientation bits. The M-36/M-37 local involution reverses this sign while preserving the complete existing support, valuation-magnitude, and half-Kummer parity data over Q_5. Evidence: exact M-35/M-41 identities and the M-36/M-37 local countermodel. Scope is local q_A/all-odd rank-two T only; no global cuboid obstruction or integer lift is proved. See GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md.


## M-43 — crossed triangle split-prime support on q_A and q_C

For a hypothetical perfect cuboid, M-40's crossed hypotenuse equations imply q_A|r^2+s^2 and q_C|R^2+S^2 for coprime primitive Pythagorean parameter pairs. Thus every odd prime dividing q_A or q_C is 1 mod 4. For p|q_A, E/C and B/C are roots of -1 modulo p; E/B is their relative orientation and contributes to the M-35/M-42 torsion sign. This is a hand proof in the three-triangle gluing scope, not a global sign obstruction. No analogous e split-prime conclusion follows. See CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md.


## M-44 — exact coprime Brahmagupta factor split of E1

With R=(am+bn)^2+(an+bm)^2 and L=(am-bn)^2+(an-bm)^2, one has f1=RL and gcd(R,L)=q_Bq_C. Thus E1 is equivalent to R/(q_Bq_C) and L/(q_Bq_C) each being squares. Peschmann's G_+^2|R and G_-^2|L, combined with M-41/M-42, place q_A primes on the R-side for negative torsion sign and the L-side for positive sign. Hand proof plus exact bounded audit (543,169 tuples); no contradiction claimed. See BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md.


## E1 coprime-parameter descent

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| M-45 | E1 is equivalent to (H(r^2+s^2)=W_1W_2, Hrs=2abmn) for positive coprime opposite-parity (r,s); the even parameter has valuation (1+v_2(abmn)). | Hand proof in the standard primitive opposite-parity master-tuple domain | Exact reformulation and 2-adic necessary condition | Does not show the system has no solutions on the Master-Hit quartic; elementary local descent stops after removal of (H=q_Bq_C). |


## Sparse local Kummer image and common-twist recovery

| ID | Claim | Evidence class | Current assessment | Dependencies / gap |
|---|---|---|---|---|
| M-46 | The four-quotient genus-five Kummer map, although rank 5 with common all-one kernel on F2^6, is injective on the M-28 seven-state local image of Hamming weight at most one. Thus its observations reconstruct the six local sum-edge parities in the odd-prime all-odd rank-two T branch. | Hand proof from M-28/M-29 plus exhaustive F2 audit | Exact sparse-image reconstruction theorem; nonzero output also identifies the support edge through M-34 | Zero output leaves physical-support ambiguity; no signed channel, Selmer contradiction, or global obstruction. See LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md |


## M-47 — signed local-to-global Kummer/Gaussian/E1 fingerprint (2026-12-10)

For odd p|q_A in the all-odd rank-two Kummer-T branch, M-25/M-32 fix t_1 and |v_p(t_1)|=v_p(A)+v_p(D); M-28/M-46 recover the admissible second-K4 sum-parity vector, while M-35/M-41/M-42 supply the independent signed Gaussian bit. M-44 then places p in exactly one normalized E1 factor: rho_1=-1 selects R_0=R/(q_Bq_C) through G_+, and rho_1=+1 selects L_0=L/(q_Bq_C) through G_-. The new residual-exponent condition is v_p(R)-2v_p(G_+) even on the negative-sign side, or v_p(L)-2v_p(G_-) even on the positive-sign side. This is a local necessary condition for E1 (locally sufficient at that prime), not a global obstruction. Analogous Gaussian channels for other physical atoms remain open. See SIGNED_LOCAL_TO_GLOBAL_FINGERPRINT_KUMMER_GAUSSIAN_E1_2026-12-10.md.

**M-48 audit:** bounded regression passed for 23,104 admissible parameter quadruples and 6,542 common-content prime incidences; see support_stratified_e1_common_content_audit.py. This is corroborative only.

M-48 also completes the split-prime support of the diagonal trident: every odd prime in q_A,q_B,q_C is 1 mod 4, although q_B/q_C primes lie in neither G_+ nor G_-.

## M-49 — full physical-atom to E1 support stratification (2026-12-10)

M-49 extends the signed rho_1/G_± channel from q_A to every odd prime in g=gcd(U_1,U_2). Such primes are in exactly one signed d-channel, have t_1 as their unique nonunit, and the sign selects the exclusive R_0 or L_0 factor. The six physical atoms split into three E1 roles: q_A and the g-internal parts of u,v are exclusive-side primes; q_B/q_C are common H=gcd(R,L) primes; e and the g-external parts of u,v are absent from R,L. The bounded regression passed on 23,104 master-pair tuples. See FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md.

## M-50 — six physical atoms / six Gaussian triangle network (2026-12-10)

The six physical gcd atoms are exactly the six leg-gcd normalizers of the three face and three body-diagonal Pythagorean triangles. Each normalized Gaussian integer is primitive with square norm. In master coordinates, the two odd-edge face triangles are the Euclid squares, the B,C,G face triangle is the master square, and the three body-diagonal representations have coordinate gcds gq_A,gq_B,gq_C but all represent the same E1 norm g²D². The q_B body-triangle representation omitted from the earlier M-40 display is now explicit. This is a structural reformulation, not a new obstruction. See SIX_ATOM_SIX_GAUSSIAN_TRIANGLE_NETWORK_2026-12-10.md.


## M-51 — q_B/q_C residual Gaussian orientation factorization (2026-12-10)

On the equal-valuation q_B and q_C strata, the residual Brahmagupta leading-unit selector factors exactly as \(\lambda_p=\rho_2\theta_B(K/T)\) or \(\lambda_p=\rho_3\theta_C(K/T)\), where \(\theta_B=F/B\) and \(\theta_C=E/C\) are normalized body-triangle Gaussian coordinate ratios. The face triangle \((B,C,G)\) supplies the \(G/C\) or \(G/B\) orientation factor inside \(\rho_2,\rho_3\). This isolates the still-unproved body/master compatibility factor; it does not establish a side selector or obstruction. See `QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md`.


## M-52 — 13-adic q_B orientation countermodel (2026-12-10)

Exact \(\mathbb Z_{13}\)-solutions on both q_B and q_C support strata lift to the local Euclid/master parametrization; all six normalized Gaussian integers are squares up to units in \(\mathbb Z_{13}[i]\). In each case the corresponding torsion sign is 1 while the residual factor is 6 mod 13. Thus even the local six-Gaussian-square package does not force the proposed first-order identity. These are not global integer cuboids. See `QB_LOCAL_13ADIC_ORIENTATION_COUNTERMODEL_2026-12-10.md`.


## M-53 — exact translation of the Gaussian composition selector (2026-12-10)

The prime-power extension of Wongpradit–Sangwisut Lemma 10, applied to the two Brahmagupta Gaussian factors \(P_++iQ_+\) and \(P_-+iQ_-\), gives exactly one of
\[
p^h\mid U_1W_2,\ V_1U_2
\quad\text{or}\quad
p^h\mid W_1U_2,\ U_1V_2,
\qquad h=v_p(q_Bq_C).
\]
The corresponding Gaussian products are
\[
Z_B=(P_++iQ_+)(P_--iQ_-)=U_1W_2+iV_1U_2,
\]
\[
Z_C=(P_++iQ_+)(P_-+iQ_-)=W_1U_2+iU_1V_2.
\]
Every q_B prime selects the conjugate product Z_B; every q_C prime selects the direct product Z_C, to its full common-content exponent. The prime-power extension is proved directly from the two sum-of-squares identities; the published lemma is the h=2 instance. This is an exact literature-to-master-coordinate translation, but it does not select R versus L or determine the residual lambda_p. M-52's lambda_13=6 model satisfies the q_B composition branch. See E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md.


## M-54 — residual E1 selector is the product-diagonal ratio (2026-12-10)

On either equal-valuation support stratum q_B or q_C, the M-51 torsion/body/master factorization simplifies to the same physical ratio
\[
\lambda_p=\overline{(EF/p^h)/(BC/p^h)}.
\]
The six cuboid equations give the exact additional Pythagorean identity
\[
(EF)^2=(BC)^2+(AD)^2.
\]
Since p^h divides D, BC, and EF on either stratum, this yields
\[
\lambda_p^2-1=\delta_p^2\quad (\bmod p),\qquad
\delta_p=\overline{(AD/p^h)/(BC/p^h)}.
\]
Thus lambda_p squared minus one is a quadratic residue. M-52's lambda_13=6 passes (6^2-1=9 mod 13), so this is a real compatibility restriction but not a side selector or obstruction. See E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md.

The q_A/q_B/q_C diagonal-atom trichotomy is recorded in `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`: q_A is exclusive and sign-selected (GD edge); q_B/q_C are common-content and composition-selected (BD/ED edges). Do not infer the q_A sign from its Kummer edge parity.

### Cross-family corollary: product-diagonal primitive triangle

PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md proves in the hypothetical primitive perfect-cuboid domain that (EF)^2=(BC)^2+(AD)^2 and gcd(BC,AD,EF)=uvq_Bq_C=uvH, with H=q_Bq_C the E1 common content. The primitive normalized triple gives a geometric interpretation of the M-54 q_B/q_C residual ratio. This is a hand-proved corollary inside M-75/M-79, not a new active theorem family or a global obstruction. The integer-D hypothesis is essential.


## M-82 — automatic q_B/q_C E1 residual parity (component corollary of M-79)

For every odd prime p dividing H=q_Bq_C, the two normalized E1 Brahmagupta factors satisfy
\[
\{v_p(R/H),v_p(L/H)\}=\{0,2(v_p(D)-v_p(q_i))\},
\]
where q_i is q_B or q_C according to the support stratum. If the master coordinates X=W_1W_2 and Y=V_1V_2 have unequal p-valuations, both residual valuations are zero; on the equal-valuation stratum, this follows from (EF-BC)(EF+BC)=(AD)^2 and p-adic odd-prime valuation. Thus both residual exponents are always even. The q_B/q_C common-content primes cannot be odd-exponent E1 blockers. Their residual side remains undetermined, but the local square-parity test is automatic. This is a component corollary inside active family M-79, not an eighth overarching family and not a global E1 obstruction. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.

The same M-82 note also proves that in the all-odd rank-two T branch, the unique torsion index determines which leg of the primitive product/congruent-number triangle carries p: t_1 corresponds to AD/K_A, while t_2 or t_3 corresponds to BC/K_A. The primitive hypotenuse EF/K_A is p-adic unit. This is a support crosswalk, not a Selmer contradiction.


### Three-matching normalizer matrix crosslink

THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md organizes the three already-known derived-triangle gcd normalizers as the complementary four-cycles of the physical K4. Their pairwise gcds are the three omitted perfect matchings; at parity level their rows are \(b+c,a+c,a+b\), hence rank two and redundant over physical incidence. The first normalizer \(K_A=uvq_Bq_C\) is the M-82 triangle; this does not extend M-82's E1 valuation formula to \(K_B,K_C\). This is a structural crosslink inside M-76/M-77/M-79, not a new obstruction.

### M-83 — weighted valuation-leader star reconstruction

For every odd prime p|N in a hypothetical primitive perfect cuboid, the three normalized legs incident to the valuation-leading vertex have valuations (r+s, |r-s|, |r-s|) when p is supported on a physical gcd atom with endpoint valuations r,s; the sum occurs on the leg corresponding to that atom. For singleton support they are (r,r,r). Thus the weighted star alone identifies the supporting atom and recovers both positive endpoint valuations. In the all-odd rank-two Kummer-T branch, M-32 supplies the independent check that |v_p(t_i)| is the gap on ordinary atoms and the sum on diagonal atoms. The sign remains a separate Gaussian orientation datum. This is a local reconstruction result, not a global obstruction. See WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md and weighted_valuation_star_audit.py.

### M-84 — S4 action on the K4 atom module in M-22 coordinates

The four square-coordinate labels on the cuboid surface, (A^2,B^2,C^2,-D^2), sum to zero. Their six pair-sum forms are indexed by the six K4 edges and are exactly the face-diagonal squares up to sign. This matches the six physical gcd-atom labels. Stoll–Testa's geometric S4 permutation of the four square labels therefore induces the natural edge permutation on the atom module. Transporting that action through M-22's observation matrix gives (T_\sigma=MP_\sigma M^{-1}) over F2. Projection onto the first three star-incidence observations is S4-equivariant, so they form an invariant quotient block. The action is geometric and need not preserve positive-real or integral cuboids; no global obstruction follows. See S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md and s4_atom_representation_audit.py.


### M-85 — cross-triangle Euclid-factor compensation

CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md proves that, for every odd p|N in the all-odd rank-two Kummer-T branch, if i is the unique nonunit t-index and C_j=m_j(m_j+n_j) are the three matching-triangle Euclid factors, then v_p(C_i) mod 2 is 1 exactly when v_p(t_i)<0, while the two other C-factor parities sum to the same bit. A negative selected valuation therefore puts p to odd valuation in exactly two C_j factors; a positive selected valuation puts it in zero or two. On q_A, M-42 turns this into 1_{p|G_+}=v_p(C_2C_3) mod 2. This is a cross-triangle global compatibility law, not an obstruction; the q_B/q_C composition bit remains distinct.


### M-86 — weighted-star to Euclid-factor incidence

For odd p|N in the all-odd rank-two Kummer-T branch, M-83 gives exactly one p-divisible leg in each matching triangle, and M-25 identifies the unique selected t_i triangle. M-86 resolves the p-divisible leg into its exact Euclid factor: on triangles 1,2, selected t_i has p in m_i-n_i for positive valuation and m_i+n_i for negative valuation; a unit t_j has p in n_j for residue +1 and m_j for residue -1. On triangle 3, selected t_3 has p in n_3 or m_3 according to positive/negative valuation; a unit t_3 has p in m_3-n_3 or m_3+n_3 according to residue +1/-1. Thus the full local leg-to-factor incidence is known. This is a local compatibility dictionary, not global simultaneous realizability. See WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md and weighted_star_euclid_factor_incidence_audit.py.


### M-87 — q_A Gaussian common half-angle twist

For odd p|q_A∩N in the all-odd rank-two T branch, let epsilon_EB=E/B and epsilon_FC=F/C as p-adic unit signs, and let r_2,r_3 be the residues of the two unit half-angle parameters t_2,t_3. The local sign law gives r_2 r_3=rho_1=epsilon_EB epsilon_FC. Hence there is a unique common twist tau_p with r_2=tau_p epsilon_EB and r_3=tau_p epsilon_FC. In F2 this is the rank-two map (g_2,g_3,tau)->(g_2+tau,g_3+tau), with common-flip kernel <111>. M-86 then identifies the exact Euclid factors in triangles 2 and 3. The signed Gaussian channel fixes the product, while tau_p determines which triangle is the compensator. No cross-prime law for tau_p is known. See QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md and qa_gaussian_common_half_angle_twist_audit.py.


### M-88 — B-star genus-five/K4 crosswalk and repeated three-bit operator

The genus-five point induced by a positive perfect cuboid is the common scaling \(U/A\) of the B-star triangles \((A,B,E),(B,C,G),(B,F,D)\), with gcd atoms \(v,e,q_B\). The three genus-five square roots are the corresponding normalized Gaussian hypotenuses multiplied by their atom normalizers and the common scale. The six elliptic-half linear forms form a second K4 on \(\{B,E,G,D\}\). The half-Kummer pairwise-product matrix is exactly the linear part of the affine Gaussian torsion-orientation matrix O2; both have rank two and common-flip kernel, but their arithmetic inputs are not identified. This is a cross-branch structural theorem/corollary inside the existing genus-five, six-atom, and Gaussian families, not a new overarching theorem family or a global obstruction. See GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md and its audit.


### M-89 — genus-five infinity divisor/character Hadamard matrix

On the smooth genus-five curve \(y_i^2=\tau^2+d_i^2\) with distinct nonzero \(d_i^2\), the six Kummer half-functions \(L_i=\tau+y_i\) and \(S_{ij}=y_i+y_j\) have divisors supported at the eight rational infinity points. Their orders are \(-\epsilon_i\) and \(-\epsilon_i\epsilon_j\), respectively. Thus their divisor vectors are the six weight-one/weight-two characters of the deck group \((\mathbb Z/2)^3\), i.e. six columns of the 8-by-8 Hadamard table. The omitted weight-three character defines the triple-product genus-two quotient, whose Jacobian supplies the final two elliptic factors in the five-factor decomposition. The displayed divisors are principal and give no new arithmetic obstruction. See GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md and its audit.


### M-90 — explicit half on the complementary fifth elliptic factor

The triple-product genus-two quotient has a complementary elliptic quotient \(\mathcal E_B\). The genus-five point induces \(P_B=(\tau^{-2},y_Uy_Vy_W/\tau^3)\), whose three split-cubic Kummer factors are squares. Applying the generic split-cubic halving formula gives an explicit rational half \(Q_B\). Its Kummer coordinates are pairwise products of the weighted sums \(r_U+r_V,r_U+r_W,r_V+r_W\), and the corresponding physical weighted sums satisfy two square-product difference identities and one exceptional \((V^2-U^2)B^2\) product. This gives a correlated five-point/five-half package, not a definition or proof of the paper's full-five descent. See GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md and its audit.


**M-90 local corollary.** For odd p dividing V^2-U^2, gcd(U,V)=1 and W^2=U^2+V^2 imply W^2≡2U^2 (mod p), so (2/p)=1 and p≡1 or 7 (mod 8). The 1 mod 8 channel splits in Q(i); the 7 mod 8 channel is inert in Q(i). This is a parameter-prime restriction, not a claim that p|N.


### M-91 — affine fifth-factor Kummer gluing and persistence of the common twist

For \(R_{ij}=y_i/(d_i\tau)+y_j/(d_j\tau)\), the exact squareclass identity
\[
[R_{ij}]=\left[\frac{d_i+d_j}{2d_id_j\tau}\right]+[L_i]+[L_j]+[S_{ij}]
\]
expresses the weighted fifth-factor inputs in terms of the six unweighted Kummer functions plus fixed classes. Substituting into the E_B half's Kummer vector yields an affine formula in the first three pairwise quotient vectors and the \(\Sigma\)-quotient vector, with offset depending only on \(U,V,W\). The stacked 15-by-6 five-factor matrix still has rank 5 and common all-six kernel. Thus the fifth factor supplies an explicit gluing relation but does not remove M-29's common twist. See FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md and its exhaustive audit.


**M-91 local-image corollary.** Composing the fifth-factor linear map with M-28's zero-or-one-hot six-edge local image gives a rank-two map: BE and GD have the same fifth-factor shift 011; BG and ED give 101; BD and EG give 110. It is the quotient of the six sum-K4 edges by opposite-edge pairing. M-46's four-quotient map remains injective on the seven local states, so the fifth factor is a coarser fingerprint, not extra local discrimination.


## M-94 — shared K3 incidence operator across the physical and genus-five K4s

The physical opposite-edge compression \(O\) and the genus-five opposite-edge compression \(\Pi\) are followed by the **same** matrix
\[
H=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix},
\]
the unoriented vertex-edge incidence matrix of a triangle. The exact identities are \(T=HO\) for the three derived-triangle gcd characters and \(\Phi=H\Pi\) for the fifth elliptic quotient's Kummer linear map. After the explicit matching-class alignment, \(K_A,K_B,K_C\) correspond to the three fifth-factor output coordinates. Both compressed maps have the same diagonal common-twist kernel. This is an exact repository-level matrix crosslink, not an arithmetic identification of the two inputs. The missing bridge is a valuation-sensitive theorem relating atom parities to the six genus-five sum-form parities. See [M-94](../PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md) and its exhaustive 64-input audit script.


## M-95 — exact legacy Gaussian twist class from one physical opposite-edge pair

For the older coordinate \(s=(B+iC)/(D-A)\), the twist class \(c_1=[s]\) is exactly \([2eq_A]\) when \(v_2(B)<v_2(C)\), and \([eq_A]\) when \(v_2(C)<v_2(B)\), with \(e=\gcd(B,C)\) and \(q_A=\gcd(A,G)=\gcd(A,D)\). Thus \(c_1\) is the physical opposite-edge class \(Z=[eq_A]\), corrected by a factor of 2 according to the 2-adic orientation. This sharpens docs/20's support-only containment. The hand proof and 1,702-case exact Pythagorean-pair audit are in [M-95](../LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md).


## M-96 — unique common 3/5 support channel

For \(p=3\) or \(5\), if \(p\) occurs in the legacy Gaussian twist \(c_1=[s]\) and divides a fifth-factor weighted sum \(VE\pm UG\), then its physical atom must be \(e=\gcd(B,C)\). M-95 restricts \(c_1\) to \(\{e,q_A\}\); M-92 restricts a 3/5 divisor of the weighted sum to the B-star atoms \(\{v,e,q_B\}\); the intersection is exactly \(\{e\}\). For 5, M-75's unique-atom theorem gives the six-state table in [M-96](../LEGACY_TWIST_FIFTH_FACTOR_3_5_SUPPORT_INTERSECTION_2026-12-10.md). This is support localization only; divisibility of the weighted sums is not automatic.


## M-97 — full legacy Gaussian twist triple equals the physical matching triple

With \(X=[uq_B]\), \(Y=[vq_C]\), \(Z=[eq_A]\), the legacy \(Q(i)\)-twist classes of \(s=(B+iC)/(D-A)\) satisfy
\[
(c_1,c_2,c_3)=(2^\epsilon Z,Y,X),\qquad
\epsilon=1\iff v_2(B)<v_2(C).
\]
M-95 proves \(c_1\). For \(c_2,c_3\), the identities \(s^2+1=2(E^2+AD-iBC)/(B-iC)^2\) and \(s^2-1=2(F^2+AD+iBC)/(B-iC)^2\), together with the primitive Gaussian norm-square and atom-valuation arguments, give \(c_2=Y\), \(c_3=X\). The full derivation and symbolic polynomial audit are in [M-97](../LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md). This identifies squareclass input coordinates only; it does not identify the legacy and modern covering curves or Selmer conditions.


## M-98 — the B-star is a transversal of the three legacy twist matchings

M-97 gives twist support windows \(\{e,q_A\}\), \(\{v,q_C\}\), and \(\{u,q_B\}\). For \(p=5\), M-92 and M-75 confine weighted-sum support to the B-star \(\{v,e,q_B\}\); the three intersections are \(\{e\},\{v\},\{q_B\}\), one selected atom per opposite-edge matching. At \(p=3\), M-92 only forces \(3\mid B\); the possible shared twist channels are \(c_1/e\) and \(c_2/v\), while \(c_3\) is excluded by pairwise coprimality. This is a support transversal, not a valuation equality; see [M-98](../LEGACY_TWIST_BSTAR_OPPOSITE_MATCHING_TRANSVERSAL_2026-12-10.md).

## M-99 — legacy twist coordinates are a third chart on the common K3 interface

M-94 gives \(T=HO\) and \(\Phi=H\Pi\) through the same \(K_3\) incidence matrix \(H\) and three-coordinate matching-character space \(\xi=(X,Y,Z)\). M-97 gives \(\xi=(c_3,c_2,2^\epsilon c_1)\). Thus the old \(Q(i)\)-twist triple is a third coordinate chart on the same squareclass interface, with a global \([2]^\epsilon\) squareclass factor whose valuation-parity effect is confined to \(p=2\). This does not identify \(O\eta\) with \(\Pi\eta'\), nor the legacy genus-17 covers with the genus-five master-fiber curve. See [M-99](../LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md).


The product also satisfies \([c_1c_2c_3]=[2^\epsilon XYZ]\). Since the pairwise-product quotient has diagonal kernel, \(XYZ\) is its common-twist normalizer; the legacy twist product recovers it after the known 2-adic correction.


The M-94 matrix \(H\) is literally the additive matrix of M-20's pairwise-product map \((X,Y,Z)\mapsto(XY,YZ,XZ)\), with the same diagonal kernel. Thus the common interface is the exact M-20 quotient operator, not merely an analogous \(K_3\) pattern.


## M-100 — quarter-character products in legacy twist coordinates

The derived-triangle quarter-character identities and M-97's full twist dictionary simplify to
\[
([W_A],[W_B],[W_C])=(c_2c_3,\;2c_1c_2,\;c_1c_3),
\qquad [W_AW_BW_C]=[2].
\]
The branch-dependent \(2^\epsilon\) in \(K_B,K_C\) cancels the branch-dependent square/twice-square rule, leaving a fixed factor of 2 in the middle coordinate. After dividing that coordinate by 2, this is exactly the M-20 \(K_3\) pairwise-product map; the total twist product fixes its common-twist kernel. See [M-100](../LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md).


## M-101 — the legacy Gaussian parameter is the modular \(X(8)\) parameter

The identity
\[
\frac{B+iC}{D-A}=\frac{A+D}{B-iC}
\]
follows from \((D-A)(D+A)=B^2+C^2\). Thus the legacy parameter \(s\) is exactly the modular parameter \(\xi\) in the inspected \(X(8)\) crosswalk. The twist classes satisfy
\[
(d_1,d_2,d_3)=(2c_1,c_3,c_2)
=(2^{1+\epsilon}Z,X,Y).
\]
This identifies the three modular twist squareclasses with the three physical opposite-edge matchings, not just with an analogous pattern. It does not identify the covering curves or Selmer groups. See [M-101](../LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md).


## M-102 — exceptional-prime support in modular \(X(8)\) coordinates

M-101 gives modular twist windows \(d_1\sim\{e,q_A\}\), \(d_2\sim\{u,q_B\}\), \(d_3\sim\{v,q_C\}\). If \(5\) divides a fifth-factor weighted sum, M-92 forces \(5\mid B\), and M-75 places the unique 5-atom in \(\{e,q_B,v\}\). It therefore selects \(d_1,d_2,d_3\), respectively; M-100 then gives the two-of-three \(W\)-support table. At 3, a common weighted-sum/twist divisor can only occur through \(d_1/e\) or \(d_3/v\); \(d_2/u\) is excluded. See [M-102](../LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md).


## M-103 — E1 signatures in the modular exceptional-prime channels

If 5 divides a fifth-factor weighted sum, M-92/M-75 restrict its unique atom to \(e,q_B,v\). The E1 normalization support is \(000/111\) for \(e\) or \(v\), and \(010\) for \(q_B\); hence only \(000,010,111\) remain. At 3, all three E1 normalization gcds \(h_i=gq_i\) have equal valuation because \(3\nmid q_Aq_Bq_C\). See [M-103](../LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md).


## M-104 — independence audit of the cross-program connections

The \(K_3\) pairwise-product matrix in M-20/M-94/M-99/M-100 is one repeated operator, not four independent tests. M-101 is an exact coordinate identification, and M-91's fifth Kummer block adds no rank. However, physical atom support, sparse genus-five Kummer support, E1/Gaussian local conditions, Euclid-factor placement, and weighted-sum prime support constrain different quantities. Their intersections yield genuine conditional pruning in M-102/M-103, but no global contradiction. The next target is valuation/sign-level compatibility in the three B-star 5-atoms \(v,e,q_B\). See [M-104](../INDEPENDENCE_AUDIT_AND_NEXT_ARITHMETIC_TARGET_2026-12-10.md).


## M-105 — E1 cross-gcds equal the physical K4 body-diagonal atoms

For any \(z^2=x^2+y^2\), \(\gcd(x,y)=\gcd(x,z)\). Applying this to
\[
D^2=A^2+G^2=B^2+F^2=C^2+E^2
\]
gives
\[
\gcd(A,G)=\gcd(A,D),\quad
\gcd(B,F)=\gcd(B,D),\quad
\gcd(C,E)=\gcd(C,D).
\]
Thus the E1 \(q_A,q_B,q_C\) and physical K4 \(q_A,q_B,q_C\) are exactly the same integers. This validates the shared atom labels in M-97–M-103. See [M-105](../E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md).


### M-106 — global E1 prime-allocation constraint

**Status:** hand proof in scope (synthesis of established component theorems). **Scope:** primitive opposite-parity master-tuple E1 factorization; signed q_A refinement only in the all-odd rank-two Kummer-T branch. **Statement:** with H=q_Bq_C, gcd(R,L)=H and E1 is equivalent to R/H and L/H being coprime squares. At every p|H, the two residual valuations are even (indeed their unordered pair is {0, 2(v_p(D)-v_p(q_i))}); q_A primes in the stated T branch are allocated to R or L by the Gaussian torsion sign. **Limit:** no contradiction; the remaining global quartic/Gaussian gluing is open. See GLOBAL_E1_PRIME_ALLOCATION_CONSTRAINT_2026-12-10.md.


### M-107 — odd total valuation of the six matching-triangle legs

For every odd prime p dividing N=sf(ABCD/2), the product of the six matching-triangle normalized legs has odd p-adic valuation. In singleton support the total is 3r; on a two-vertex atom support with endpoint valuations r>s it is (r+s)+2(r-s)=3r-s, which is odd because r+s is odd. Consequently gcd(N_odd, product of the six normalized legs)=N_odd. This is a scalar weighted corollary of M-83, not a nonexistence obstruction; primes outside N and p=2 are uncontrolled. See ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md and its bounded audit.

### M-108 — conditional four-prime lower bound for the odd area class

Using M-80's externally CI-build-verified edge-prime theorem, every hypothetical primitive perfect cuboid satisfies omega(N_odd)>=4. M-80 supplies at least seven odd-prime incidences across A,B,C; primitivity lets each prime account for at most two, giving at least four distinct odd primes. M-83 transports those same primes through the three matching-triangle valuation stars. The incidence bound is sharp as an abstract support count. The external Lean input is build-verified; this is not a nonexistence theorem. See FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md and its audit.

### M-109 — four-prime equality rigidity

Suppose omega(N_odd)=4 (using the verified M-80 input). Then exactly one of the four primes is supported on a single one of A,B,C, and it must also divide D; the other three primes each divide exactly two of A,B,C. Hence D=p_D^d, exactly one diagonal gcd atom q_X=gcd(X,D)>1, and p_D=1 mod 4. Up to swapping the even edges, the three pair-support primes have patterns {AB,AC,BC}, {AB,AC,AC}, or {AB,AB,AC}. This is a hand-proved classification of the equality case, not an independent proof of the four-prime lower bound. See FOUR_PRIME_EQUALITY_RIGIDITY_2026-12-10.md and its exhaustive support audit.

### M-110 — conditional five-prime lower bound for the odd area class

Using the verified M-80 edge-prime lower bounds and Korec 1992 Theorem 5.1, every hypothetical primitive perfect cuboid satisfies omega(N_odd)>=5. M-108 gives the four-prime lower bound; M-109 shows equality would force the body diagonal to be a prime power; Korec excludes prime-power body diagonals. Korec is prior art; M-80 is externally CI-build verified. This is a hand-proved cross-source global constraint, not a nonexistence proof. See FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md.

### M-111 — orientation-sensitive inert-prime parity in the fifth elliptic half

For each normalized primitive face triangle, the odd prime divisors of the signed odd-leg-square minus even-leg-square are all 1 or 7 mod 8. The parity of the total 7-mod-8 exponent in the absolute value is 1 exactly when the odd leg is shorter. On the A-C face, the M-90 exceptional weighted pair (K_{UV}^{±}=VE±UG) inherits
\[
\sum_{p\equiv7\ (8)}\big(v_p(K_{UV}^+)+v_p(K_{UV}^-)\big)
\equiv 1_{\{C>A\}}\pmod2.
\]
This is an exact branch-independent necessary condition for a hypothetical primitive perfect cuboid, coupled to the fifth elliptic-half coordinate. It does not imply the inert prime divides N or any physical gcd atom and is not a contradiction. See EXCEPTIONAL_WEIGHTED_SUM_INERT_PRIME_CONSTRAINT_2026-12-10.md and exceptional_weighted_sum_inert_prime_audit.py.


### M-112 — cubic divisibility of the six normalized matching-triangle legs

Let \(N_1\) be the product of odd primes of \(N_{\rm odd}\) supported on a singleton vertex among \(A,B,C,D\), and let \(N_2\) be the product of those supported on a physical two-vertex gcd atom. If \(\mathcal P\) is the product of the six normalized legs in the three matching-derived primitive triangles, then
\[
\boxed{N_1^3N_2^5\mid\mathcal P.}
\]
For singleton support with valuation \(r\), the six-leg product valuation is exactly \(3r\) (with \(r\) odd). For two-vertex support with endpoint valuations \(r>s>0\), it is exactly \(3r-s\ge5\) (with \(r+s\) odd). Thus \(N_{\rm odd}^3\mid\mathcal P\), and the residual quotient has even valuation at every prime of \(N_{\rm odd}\), with at least two extra powers at every prime of \(N_2\). This strengthens M-107's parity-only conclusion, but supplies no upper bound for \(\mathcal P\) and no nonexistence result. See [M-112](../CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md) and its bounded audit.


## M-113 — five-prime star concentration

**Statement.** Assuming M-80 and Korec 1992, Theorem 5.1 (the hypotheses of M-110), at least one of the four pairwise-coprime leader factors \(N_A,N_B,N_C,N_D\) contains at least two distinct primes. For that vertex \(X\), and any two distinct other vertices \(Y,Z\),
\[
\gcd(N_{\rm odd},L_{XY},L_{XZ})=N_X,
\]
while \(N_X\) is coprime to every normalized leg on the complementary triangle.

**Evidence/status:** hand-proof composition. The only imported arithmetic input is the now-verified M-110; the concentration step is pigeonhole, and the exact gcd identities are the proved global star-divisor theorem. This is a synthesis, not an independent nonexistence result or an absolute novelty claim.

See [FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md](../FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md).


## M-114 — four-star product valuation constraint and decoder

For each odd prime \(p\mid N_{\rm odd}\), define \(Q_X=\prod_{Y\ne X}L_{XY}\), the product of the three normalized matching-triangle legs incident to vertex \(X\). If the prime has singleton support at \(X\) with valuation \(r\), then
\[
(v_p(Q_X),v_p(Q_Y),v_p(Q_Z),v_p(Q_W))=(3r,r,r,r).
\]
If its physical support is an edge \(\{X,Y\}\), with \(X\) the valuation leader and endpoint valuations \(r>s>0\), then the four levels are
\[
(3r-s,\ r+s,\ r-s,\ r-s)
\]
in the order \(X,Y,Z,W\). Hence the unique maximum identifies the leader; the second level identifies the other endpoint; and the levels \(h=r+s\), \(g=r-s\) recover \(r=(h+g)/2\), \(s=(h-g)/2\). This compresses the six-leg M-83 weighted star into four aggregate integer products without losing any admissible local support/valuation state. In particular, every one of the four valuations is positive odd, so the squarefree area class satisfies \(N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D)\). It is an exact necessary condition, not an obstruction. The hand proof is in [FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md](../FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md); the bounded audit checks 800 admissible states through endpoint valuation 16.


## M-115 — five-prime common core of the four vertex-star products

Assuming M-80 and Korec 1992, Theorem 5.1 (the hypotheses of M-110), every hypothetical primitive perfect cuboid satisfies
\[
\omega_{\rm odd}\!\left(\gcd(Q_A,Q_B,Q_C,Q_D)\right)\ge5,
\qquad
N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D).
\]
Here \(Q_X\) is the product of the three normalized matching-triangle legs incident to vertex \(X\). M-110 supplies \(\omega(N_{\rm odd})\ge5\), while M-114 proves the branch-independent common divisibility. Hence the same five-or-more odd primes divide all four star products simultaneously. The result transports the existing five-prime bound; it does not improve that bound or prove nonexistence. Its only external dependencies are exactly those already stated for M-110.

**Evidence/status:** hand-proof synthesis of M-110 and M-114; no independent literature-priority claim.

See [FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md](../FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md).


## Global-constraint literature status (2026-12-10)

See [GLOBAL_CONSTRAINTS_LITERATURE_AUDIT_2026-12-10.md](../GLOBAL_CONSTRAINTS_LITERATURE_AUDIT_2026-12-10.md). In brief: Korec's body-diagonal prime-power/product-of-two-primes theorem and Plick's modulo-125 (5^4) seven-segment theorem are known prior art; Peschmann's master-tuple/E1/Gaussian architecture is prior art. M-83's exact physical K4 weighted-star formula has no exact match in the reviewed sources, but M-107, M-112, and M-114 are derived consequences of it, while M-113 and M-115 are conditional pigeonhole/transport compositions. M-111's primitive-triangle residue parity is elementary prior arithmetic; its fifth-half coordinate placement is the candidate synthesis. Novelty is not certified by absence of a match in a bounded search.


M-109's equality-case classification is now included in the literature audit: its combinatorial support-pattern classification is a repository result conditional on M-80, while Korec 1992 Theorem 5.1 is prior art for excluding the resulting prime-power diagonal. See `GLOBAL_CONSTRAINTS_LITERATURE_AUDIT_2026-12-10.md`.


## Research-tool literature audit (2026-12-10)

The broad method-level prior-art map is in [RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md](../RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md). Key distinctions: Peschmann's master-tuple/E1/Gaussian gcd architecture is prior art; Gaussian prime orientations and free-abelian Pythagorean-triple groups are known for individual triangles; elliptic/Kummer/descent and fixed-fiber sieves are established tools. The candidate cuboid-specific contributions are the exact physical six-atom dictionary, F2 visibility matrices, six-triangle shared-side Gaussian gluing, and physical-atom to torsion/Kummer/E1 coordinate maps. Do not advertise the underlying general methods as new.


## G-08 — E1 parameter-product gcd law

For every hypothetical primitive perfect cuboid in the standard master-tuple normalization, if (S^2=f_1), then
\[
\boxed{\gcd(S,abmn)=q_Bq_C.}
\]
Evidence: hand proof from the complementary Pythagorean identity (S^2+(V_1V_2)^2=(W_1W_2)^2) and the exact cross-gcd (q_Bq_C=gcd(W_1W_2,V_1V_2)). This is a strict necessary condition and an exact prime-allocation refinement of M-44/M-45. It does not prove E1 or exclude any unrestricted class of master tuples by itself. Literature comparison: Peschmann arXiv:2605.00573, Lemma 4.13/Conjecture 4.14, and Cipollini arXiv:2609.14526 were inspected; no exact parameter-product gcd statement was located. Novelty is provisional and scoped to the reviewed sources. Full proof: `E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md`.


## M-116 — pairwise factorization of the three primitive matching hypotenuses

For a hypothetical primitive perfect cuboid, let
\[
K_A=uvq_Bq_C,\quad K_B=veq_Aq_C,\quad K_C=ueq_Aq_B,
\]
and \(h_A=EF/K_A\), \(h_B=EG/K_B\), \(h_C=FG/K_C\). The stronger exact factorization is
\[
x_E=E/(vq_C),\quad x_F=F/(uq_B),\quad x_G=G/(eq_A),
\qquad \boxed{h_A=x_Ex_F,\ h_B=x_Ex_G,\ h_C=x_Fx_G.}
\]
All three \(x\)-factors are positive integers. Hence \(h_Ah_Bh_C=(x_Ex_Fx_G)^2=(EFG/(uveq_Aq_Bq_C))^2\), so every prime has even total valuation across the three primitive matching hypotenuses. This couples all three matching triangles; it does not imply each hypotenuse is square or prove nonexistence. Literature search did not locate this exact factorization in the inspected corpus; novelty remains provisional. Composing with M-83 also gives \(\gcd(N,Z)=1\), where \(N=\operatorname{sf}(ABCD/2)\) and \(Z=x_Ex_Fx_G=\sqrt{h_Ah_Bh_C}\): every odd \(p\mid N\) is on a normalized leg, not a primitive hypotenuse, and all \(x_E,x_F,x_G\) are odd. Full proof: [THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md](../THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md).


## M-121 — nine-triangle cubic hypotenuse law and diagonal-prime conservation

For every hypothetical primitive perfect cuboid, the product of the nine primitive hypotenuses from its three face, three body-diagonal, and three matching-derived Pythagorean triangles is exactly (DZ)^3, where Z=x_Ex_Fx_G is the M-116 matching square root and gcd(D,Z)=1. For each odd p|D, the matching hypotenuses are p-units. Singleton-D support contributes p-exponent d to each body hypotenuse and none to the face hypotenuses. On diagonal atom XD, exactly one face hypotenuse contributes min(v_p(X),d), the X-body hypotenuse contributes max(d-v_p(X),0), and the other two body hypotenuses each contribute d. Thus the face and X-body contributions sum to d, the total across all nine is 3d, and p divides exactly three or four of the nine hypotenuses. Evidence: complete hand proof in NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md. This is a proved synthesis theorem and a candidate novel cross-network formulation relative to the targeted inspected corpus; it is not an independent obstruction, E1 proof, or nonexistence result. Absolute priority remains unverified.


## M-122 — E1 gcd channels as face/body hypotenuse intersections

Assume a hypothetical primitive perfect cuboid satisfies both the master-square and E1-square conditions, so S=gD. Then the normalized exclusive E1 gcd channel is exactly gcd(S,U1U2)/g=q_A=gcd(D,G/e), while the common parameter-product channel is gcd(S,abmn)=q_Bq_C=gcd(D,(F/u)(E/v)); individually gcd(D,G/e)=q_A, gcd(D,F/u)=q_B, and gcd(D,E/v)=q_C. For every odd p|q_X, the corresponding normalized E1 channel and face primitive hypotenuse have valuation min(v_p(X),v_p(D)); the own body hypotenuse D/q_X has the complementary valuation max(v_p(D)-v_p(X),0). Evidence: exact integer gcd proof in NINE_TRIANGLE_E1_FACE_BODY_VALUATION_BRIDGE_2026-12-11.md. This is a candidate novel cross-network identification relative to the inspected literature, not a proof of E1 or nonexistence. The note also records the correction to M-120: q_A divides the master gcd g, so the raw q_A channel carries an additional v_p(g) term.


## M-123 — face/body hypotenuse gcd matrix

For every hypothetical primitive perfect cuboid, put Q=q_Aq_Bq_C and T=D/Q, and define F_A=G/e, F_B=F/u, F_C=E/v and H_X=D/q_X. Then
\[
(\gcd(F_X,H_Y))_{X,Y}=\begin{pmatrix}\gcd(q_A,T)&q_A&q_A\\q_B&\gcd(q_B,T)&q_B\\q_C&q_C&\gcd(q_C,T)\end{pmatrix}.
\]
The off-diagonal entries in row X equal q_X; the diagonal entry is gcd(q_X,T). Therefore the product of all nine entries is Q² gcd(Q,T). The p-adic matrix has a single nonunit row precisely for diagonal-atom support XD, identifies X and the valuation-leading endpoint, and is entirely a unit matrix for singleton-D support. In addition, gcd(F_AF_BF_C,H_AH_BH_C)=Q, and the two aggregate products divided by Q are coprime. Evidence: exact valuation proof in NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md. The theorem does not require E1; the E1 interpretation is an optional link through M-122. Candidate novelty is the cross-network matrix and decoder relative to the inspected corpus; no absolute priority or nonexistence claim.


## M-124 — matching/face hypotenuse gcd matrix

Let x_E=E/(vq_C), x_F=F/(uq_B), x_G=G/(eq_A), r_EF=gcd(x_E,x_F), r_EG=gcd(x_E,x_G), r_FG=gcd(x_F,x_G). Then gcd(x_E,x_F,x_G)=1 and the three r-factors are pairwise coprime. With rows h_A,h_B,h_C and columns F_A,F_B,F_C, the exact gcd matrix is [[r_EG r_FG,x_F,x_E],[x_G,r_EF r_FG,x_E],[x_G,x_F,r_EF r_EG]]. Put R=r_EF r_EG r_FG; then R=gcd(h_A,h_B,h_C), the diagonal entries are R/r_EF,R/r_EG,R/r_FG, their product is R², and the product of all nine entries is (ZR)². Together with M-123 and gcd(h_X,H_Y)=1, this completes all 27 mixed gcds across the three triangle networks. Proof: MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md. Candidate novelty is the exact matrix/overlap decomposition relative to targeted literature review; not a nonexistence theorem.


## M-125 — nine-triangle 36-pair gcd-energy identity

For the nine primitive face, body, and matching-derived hypotenuses of a hypothetical primitive perfect cuboid, let \(\mathfrak G_9\) be the product of all 36 unordered pairwise gcds. Then
\[
\mathfrak G_9=(DZ)^3R^4\gcd(Q,T),
\]
where \(Q=q_Aq_Bq_C\), \(T=D/Q\), \(Z=x_Ex_Fx_G\), and \(R=\gcd(h_A,h_B,h_C)\). Since M-121 gives the product of all nine hypotenuses as \((DZ)^3\), the normalized 36-pair overlap product is \(R^4\gcd(Q,T)\), with coprime factors; its squarefree kernel is exactly \(\operatorname{sf}(\gcd(Q,T))\). Evidence: complete hand proof by partitioning the 36 pairs into the three within-network and three cross-network blocks, using M-123 and M-124. This is a candidate novel aggregate synthesis relative to the inspected primary sources, not an independent obstruction, E1 proof, or nonexistence result. Absolute priority remains unverified. Full note: [NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md](../NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md).


## M-126 — cross-network gcd-matrix determinant factorizations

For the M-123 face/body gcd matrix, define \(\Delta_X=\gcd(q_X,T)\), \(\Delta=\gcd(Q,T)\), and \(\lambda_X=q_X/\Delta_X\). Its determinant is \(\Delta\Phi(\lambda_A,\lambda_B,\lambda_C)\). For the M-124 matching/face gcd matrix, define \(R=r_{EF}r_{EG}r_{FG}\) and the pairwise-coprime residuals \(\epsilon_E=x_E/(r_{EF}r_{EG})\), \(\epsilon_F=x_F/(r_{EF}r_{FG})\), \(\epsilon_G=x_G/(r_{EG}r_{FG})\). Its determinant is \(R^2\Phi(\epsilon_E,\epsilon_F,\epsilon_G)\), with \(\Phi(r,s,t)=1-rs-rt-st+2rst\). The cubic is nonnegative for positive integer inputs and vanishes iff at least two inputs are 1; on odd inputs it is divisible by 4. For pairwise-coprime odd triples it is either 0, at least 8 if exactly one input is 1, or at least 140 if none is 1. Thus both determinants are nonnegative even multiples of their respective scale factors, and the exact singularity criteria are as recorded in the theorem note. Evidence: direct determinant expansions plus the elementary cubic lemma. Candidate novelty is the simultaneous exact cuboid cross-network determinant factorization; generic gcd-matrix determinant theory is prior art. Targeted literature review only; no absolute priority claim. No nonexistence consequence. Full proof: [NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md](../NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md).


### M-133 — pairwise face-diagonal overlap primes are 1 modulo 8

**Status:** hand-proved, conditional only on a hypothetical primitive perfect cuboid with integral body diagonal. If a prime divides any pairwise gcd of the normalized face-diagonal quotients \(x_E,x_F,x_G\), then it divides two physical face diagonals but not the third. The face-diagonal identities force \((2/p)=(-2/p)=1\), hence \(p\equiv1\pmod8\). Therefore \(r_{EF},r_{EG},r_{FG}\equiv1\pmod8\). In particular, \(\epsilon_E=1\) forces \(x_E\equiv1\pmod8\), cyclically. For the M-132 singular core, at least two \(x\)-coordinates are 1 mod 8. This does not prove singularity impossible.

Source: `PAIRWISE_FACE_DIAGONAL_OVERLAP_PRIMES_MOD_8_THEOREM_2026-12-11.md`.

### M-162 — quarter-character / matching-leg / nine-hypotenuse squareclass bridge

**Status:** hand-proved exact cross-theorem identity for every hypothetical primitive positive perfect cuboid. Let P=uveq_Aq_Bq_C, N=sf(ABCD/2), Wcal=W_AW_BW_C, L6 be the six normalized matching-leg product, G3(H9) the three-fold gcd energy of the nine primitive hypotenuses, and H9prod their product. Then
\[
\left[\frac{Wcal\,L6}{G3(H9)\,H9prod}\right]=[N].
\]
The proof combines M-142 and M-161 to obtain [Pi_A L6/H9prod]=[NP], then uses M-160 to cancel P and Pi_A. This links the early quarter-character/K4 coordinate to the late matching-leg/nine-hypotenuse incidence coordinate. It is a derived necessary identity, not an independent obstruction or nonexistence result.

Source: QUARTER_CHARACTER_MATCHING_LEG_NINE_HYPOTENUSE_N_SQUARECLASS_BRIDGE_2026-12-11.md.


### M-174 — two-adic quarter-character / eighteen-network crosswalk

**Status:** hand-proved exact cross-theorem identity for every hypothetical primitive positive perfect cuboid. With b=v2(B), c=v2(C), m=min(b,c), M=max(b,c), and epsilon=1_{b<c}, the M-173 quotient satisfies v2(L6/Pi18)=M-1 mod 2. M-100 gives v2(W_C)=epsilon+m mod 2 (and v2(W_B)=1+epsilon+m). Hence the individual quarter-character coordinate plus the eighteen-network quotient recovers both even-edge valuation parities once the ordering is known. The total quarter-character product [W_AW_BW_C]=[2] alone does not determine M parity. This is a real coordinate-level connection and a false positive if inferred from the total product alone. It is not an obstruction or E1 proof.

Source: TWO_ADIC_QUARTER_CHARACTER_EIGHTEEN_NETWORK_CROSSWALK_2026-12-11.md.


## Cross-theorem scan — is the nine-area common content visible in the nine-hypotenuse network?

**Question.** Can a prime dividing M-142's gcd \(\Gamma\) of all nine primitive triangle areas also divide any of the nine primitive hypotenuses in M-121/M-139?

**Answer.** No:
\[
\gcd\!\left(\Gamma,\prod_{H\in\mathcal H_9}H\right)=\gcd(\Gamma,DZ)=1.
\]
For an odd \(p\mid\Gamma\) on (say) \(v=\gcd(A,B)\), M-142 gives \(v_p(\Gamma)=\min(\min(v_p(A),v_p(B)),|v_p(A)-v_p(B)|)>0\), so the endpoint valuations are unequal. Then \(v_p(E)=\min(v_p(A),v_p(B))=v_p(v)\), while \(F,G,D\) and all diagonal atoms are p-units; hence \(x_E=E/(vq_C),x_F,x_G\) and all nine hypotenuses are p-units. The prime 2 is absent from every primitive Pythagorean hypotenuse. M-171's balanced overlap primes instead have equal endpoint valuations, so \(p\nmid\Gamma\); in particular \(\gcd(\Gamma,\mathcal B)=1\).

**Literature.** Targeted searches and inspection of Roberts (2010), Leech (1981), and AMRAL common-body-diagonal work found adjacent prime-support results but no equivalent common-content versus nine-hypotenuse statement. Negative search result only; not an exhaustive priority search. The proof is an exact synthesis of M-75/M-142 and M-116/M-121/M-139/M-171.

**Disposition.** Exact hand-proved cross-network separation; no new M-number, E1 conclusion, or cuboid nonexistence result. Full note: [NINE_AREA_COMMON_CONTENT_HYPOTENUSE_BLINDNESS_CROSSWALK](../NINE_AREA_COMMON_CONTENT_HYPOTENUSE_BLINDNESS_CROSSWALK_2026-12-11.md).

## Cross-theorem scan — M-175 quotient is dependent on M-173 and M-139

**Question.** Does the six-leg/nine-area quotient in M-175 add an independent global squareclass to M-173's six-leg/eighteen-object quotient?

**Answer.** No. Writing \(\Pi_{18}=\Pi_A\Pi_H\), M-173 gives \([L_6/\Pi_{18}]=[NP]\), while M-139 gives \(\Pi_H=(DZ)^3\), hence \([\Pi_H]=[DZ]\). Therefore
\[
[L_6/\Pi_A]=[L_6/\Pi_{18}][\Pi_H]=[NPDZ],
\]
which is exactly M-175. The apparent second independent character is a false positive.

There is nevertheless a real local decoder. For odd \(p\mid N_{\rm odd}\), put \(\ell=v_p(L_6/\Pi_{18})\bmod2\), \(h=v_p(\Pi_H)\bmod2=v_p(D)\bmod2\), and \(\omega=v_p(L_6/\Pi_A)\bmod2\). Then \(\omega=\ell+h\). On a diagonal atom \(XD\), the endpoint valuations \(x=v_p(X)\) and \(d=v_p(D)\) have odd sum; \(\ell\) is the larger endpoint's parity and \(\omega=1\) exactly when \(x>d\). Thus
\[
d\equiv\ell+\omega,\qquad x\equiv1+\ell+\omega\pmod2.
\]
The paired quotient bits recover both labelled endpoint valuation parities. Off \(N_{\rm odd}\), their difference records \(v_p(Z)\bmod2\).

**Literature.** Targeted searches and inspection of Leech (1981), Roberts (2010), Plick (2017), Colman (1994), Peschmann (2026), and the AMRAL common-hypotenuse programme found adjacent cuboid/Gaussian/prime-support results but no equivalent paired quotient decoder. This is not an independent novelty claim: the global relation is forced by existing product identities, and the local decoder is its primewise interpretation. Search was not exhaustive.

**Disposition.** Exact hand-proved dependency/consistency audit; no new M-number, E1 result, or cuboid obstruction. Full note: [SIX_LEG_AREA_HYPOTENUSE_QUOTIENT_DEPENDENCY_AUDIT_2026-12-11.md](../SIX_LEG_AREA_HYPOTENUSE_QUOTIENT_DEPENDENCY_AUDIT_2026-12-11.md).

## M-177 refinement — secondary Euclid factor and area normalizer

At a balanced prime, M-171's nine-area and nine-hypotenuse valuation vectors give \(v_p(\Pi_{18})=7c+4\alpha\). Comparing with M-172's exact product identity \(v_p(\Pi_{18})=c+4\alpha+2v_p(W)\) forces \(v_p(W)=3c\). M-156 says the sign-selected secondary Euclid factor has valuation exactly \(c\), so its valuation parity agrees with both \(W\) and \(\Pi_{18}\). This is not equality of p-adic unit squareclasses. It refines M-177 and does not create a new independent obstruction.

Primary note: [M-177 balanced-prime / eighteen-triangle visibility crosswalk](../BALANCED_PRIME_EIGHTEEN_TRIANGLE_VISIBILITY_CROSSWALK_2026-12-11.md).
