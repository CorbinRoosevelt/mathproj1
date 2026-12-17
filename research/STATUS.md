# FINAL STATUS — 5/13 CASE PROVED IMPOSSIBLE

The exceptional fixed-ratio 5/13 case is closed. A hypothetical solution would yield a rational point on \(G_3:v^2=tQ(t)R(t)\) with \(0<t<1024\). Its genus-two quotient \(H\) has only four rational points, all at \(X=-20736,0,16900,\infty\), by two elliptic quotient maps to the rank-zero curve \(E_H:y^2=x(x-25)(x+144)\). The required interval forces \(X>16900\), contradiction.

Full proof: [FIXED_RATIO_5_13_IMPOSSIBILITY.md](../FIXED_RATIO_5_13_IMPOSSIBILITY.md). Exact audit: [5_13_H2_rankzero_and_G3_points.py](scripts/5_13_H2_rankzero_and_G3_points.py). The full genus-nine cover has exact Jacobian rank 9, as recorded in [the quotient rank note](5_13_GENUS5_QUOTIENT_RANK_FLOOR.md).

The remainder of this file is a chronological research log; older statements that the 5/13 case remained open are superseded by this proof.

## Fixed ratio 5/13 — paired factorization and local support (2026-12-16)

The exact system remains
\[
U^2+V^2=k^2,\quad x^2=169U^2+25V^2,\quad y^2=25U^2+169V^2,
\]
with \(\gcd(U,V)=1\) and opposite parity. Paired factorization leaves the three squarefree branches \((1,1),(1,5),(5,1)\), while a finite residue sieve through \(p\le500\) proves \(11,134,893\mid UV\). The coprime Gaussian parametrization \(R+iS=\varepsilon(9\pm4i)(m+in)^2\), with \(k=m^2+n^2\), now gives the stronger exact restriction \(72\mid AB\), where \(A=m^2-n^2\), \(B=2mn\). Thus either \(A=9a,B=8b\) or \(A=a,B=72b\), and the resulting square products have factor gcd supported on \(5,13\). Retaining both squarefree equations produces smooth genus-one coverings with common Jacobian \(E_0:y^2=x(x+65^2)(x+97^2)\), whose rational torsion has order 8 and whose rank is proved exactly 1 by a 2-isogeny descent plus an explicit non-torsion point. A finite exact sieve modulo 32 and 97² eliminates four of the nine coprime squarefree pairs \((d,e)\), leaving five pairs for each case/sign; those five also pass all prime moduli \(p\le500\) and the recorded higher prime powers. The original paired-factor branch \((1,1)\) is eliminated modulo 25. The asymmetric branches force one new squarefree part to contain \(5\), leaving four full-cover pairs: \((1,65),(5,13),(13,5),(65,1)\). Each of the four remaining coverings has an explicit rational boundary point; since \(E_0\) has rank one, each has infinitely many rational points. The remaining obstruction must use the original positivity, primitive-factor, and divisibility conditions, not rational-point nonexistence on the bare coverings. The \(5/13\) case remains open. Details: [factorization audit](../FIXED_RATIO_5_13_FACTOR_AUDIT.md), [Gaussian product audit](../FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md), [squarefree-cover local sieve](scripts/5_13_squarefree_cover_local_sieve.py), [shared-Jacobian audit](scripts/5_13_shared_jacobian_audit.py), [exact 2-isogeny rank proof](scripts/5_13_E0_isogeny_descent.py), [central ledger](../FIXED_RATIO_LEDGER.md).


**Correction (2026-12-17):** the later genus-five/Stoll block previously labelled 5/13 was based on the 61/11 curve and is not part of this 5/13 problem. The correct 5/13 full-cover maps and genus-five quotient are documented in research/5_13_FULL_COVER_E0_AND_GENUS5.md; see the audit correction at the end of this status file.
## Fixed ratio 4/5 — impossibility proved (2026-12-16)

The exact two-factor analysis leaves six squarefree pairs modulo \(16\). A modulo-\(3\) comparison eliminates \((1,1)\); primitivity of \(a^2+b^2=H^2\) eliminates all three branches with \(3\mid d\). The only remaining pairs are \((1,5)\) and \((5,1)\), each forcing exactly one of \(a,b\) divisible by \(5\) and \(5\nmid H\). Both yield two primitive Pythagorean triples with common hypotenuse, hence a rational \(p>1\) on \(q^2=25p^4+14p^2+25\). A hand-checked 2-isogeny descent on \(y^2=x(x-64)(x+36)\) proves rank zero and classifies all rational points, none permitting \(p>1\). Therefore no perfect cuboid has edge/body-diagonal ratio \(4/5\). Full proof and arithmetic audit: [4/5 factorization and elliptic descent](../FIXED_RATIO_4_5_FACTOR_AUDIT.md), [fixed-ratio ledger](../FIXED_RATIO_LEDGER.md).

## Fixed ratio 3/5 — exclusion proof audited and repaired (2026-12-16)

The exceptional ratio \(3/5\) is excluded. The proof reduces a hypothetical cuboid to
\[
a^2+b^2=H^2,\quad M^2=25a^2+9b^2,\quad N^2=9a^2+25b^2,\quad \gcd(a,b)=1.
\]
The two factorizations produce squarefree parameters \(e,e'\in\{1,5\}\). The modulo-8 and coprimality arguments leave exactly two branches, \((e,e')=(5,1)\) and \((1,5)\); both yield a pair of squares whose difference is \(15h^2\), hence a rational point with positive square \(X=t^2\) on \(E:Y^2=X(X+9)(X+25)\). A hand-checked 2-isogeny descent gives rank zero. In the dual descent, the positive class \(2\) is explicitly excluded modulo \(3\); the real-locus argument alone is not used to discard it. Reduction at \(7,11\) classifies the eight rational points, none with positive square \(x\)-coordinate. Full proof and audit: [3/5 proof](../FIXED_RATIO_3_5_IMPOSSIBILITY.md), [ledger](../FIXED_RATIO_LEDGER.md).

## 11/61 fixed-ratio rank update

The three quotient Jacobians (E_{ab},E_{MN},E_H) all have explicit non-torsion rational points. Exact 2-isogeny images prove r(E_ab)=2 and r(E_MN)=1; the local prime-square sieve bounds 1<=r(E_H)<=3. Thus
\[
7\leq\operatorname{rank}\operatorname{Jac}(C)(\mathbb Q)\leq9.
\]
The exact rank of E_H remains undetermined. Its 32 local survivors split into four cosets of the known eight-element image subgroup, reducing the exact rank decision to three representative quartics (d=5,22,110). No primitive integer points were found on those three representatives for U,V<=10000, and all three pass the completed higher prime-power tests listed in the journal; both are finite evidence only. Ordinary Chabauty is ruled out by the lower bound. These are not full Selmer computations for E_H; its exact rank and the simultaneous lifting obstruction remain unresolved. Details and script are in the [11/61 research journal](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md) and [companion note](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md).

## 11/61 fixed-ratio research update

The persistent [11/61 research journal](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md) now records an audited smooth genus-5 model, five explicit smooth genus-one quotients, their three distinct elliptic Jacobians, non-torsion points on all three distinct quotient Jacobians, the isogeny decomposition
\[
\operatorname{Jac}(C)\sim_{\mathbb Q}E_{ab}^{2}\times E_H\times E_{MN}^{2},
\]
and the five omitted-coordinate square conditions required for lifting quotient points. The Jacobian rank is now bounded between 7 and 9. The fixed-ratio case remains open: the exact rank of E_H and common-lift compatibility have not been determined.

## 11/61 fixed-ratio research journal

The persistent session-to-session research log and standing mathematical audit protocol are now in [`research/FIXED_RATIO_11_61_RESEARCH_JOURNAL.md`](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md). Every future 11/61 session should read that journal, the [fixed-ratio ledger](../FIXED_RATIO_LEDGER.md), and the [exact reduction note](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md) before continuing. The journal explicitly distinguishes proved results from exploratory curve geometry and records the next concrete task.

## Fixed ratio 11/61 — exact reduction; nonexistence open (2026-12-16)

The fixed ratio \(11/61\) is exactly equivalent to the positive primitive integer system
\[
a^2+b^2=H^2,\quad M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2,\quad \gcd(a,b)=1.
\]
The reduction is reversible: a solution gives edges \((11H,60a,60b)\) and body diagonal \(61H\). A direct local calculation at \(3,7,19\) proves \(399\mid ab\). Neither the system nor its remaining cases have been eliminated. This is an auxiliary fixed-ratio result, not a solution of the unrestricted perfect-cuboid problem. Full derivation: [fixed ratio 11/61](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md).


## M-214 — fixed 7/25 ratio: elliptic-curve candidate (2026-12-14)

The \(7/25\) rational-diagonal problem reduces to linked points on
\(E:Y^2=X(X-49)(X+625)\). The uploaded Magma V2.30-1 transcript reports a
certified full Mordell–Weil group of rank one. Exact rational checks of the
height-index bound and remaining finite point-pair search are recorded in
scripts/m214_fixed_7_25_exact_audit.py; the Magma script is
scripts/m214_fixed_7_25_magma_certificate.m.

**Evidence status:** not independently verified until the reported full-MW
Magma computation is replayed. This is a fixed-ratio auxiliary result only;
the universal E1 priority and unrestricted perfect-cuboid problem are unchanged.

## M-212 — fixed 2/3 ratio exclusion (2026-12-13)

The ratio 4/6 reduces to 2/3. If a/d=2/3 then a=2k,d=3k, and the opposite face diagonal satisfies f²=5k², impossible by the parity of its 5-adic valuation. Full elementary proof: [M-212](../M212_FIXED_2_3_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md). This is a fixed-ratio result only.

## Audit correction — 4/5 proof withdrawn (2026-12-16)

The former M-211 argument does not prove the (4/5) exclusion. Its initial claim that (-1) is a nonsquare modulo (5) is false, so (5
mid k) and the subsequent quartic reduction are not established. The elliptic descent only addresses the quartic conditional on that missing reduction. The fixed ratio (4/5) is open pending repair. See the [annotated former proof](../M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md) and [research journal Entry 21](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md).

## M-204 — new two-rotation function-field fibration (2026-12-13)

An auxiliary E1 line now has an exact no-section theorem. Fixing one Pythagorean rotation and allowing the second to vary gives a genus-five curve \(C_r\), with a genus-two quotient \(D_r\) mapping to a rank-zero Legendre elliptic surface. Exact torsion-preimage analysis gives
\(D_r(\mathbb Q(r))=\{(0,\pm z/h),(\pm1,0),(\pm h/z,0)\}\), all degenerate. Thus there is no nondegenerate \(\mathbb Q(r)\)-section. The five elliptic quotient calculation gives generic Jacobian ranks 1 over \(\mathbb Q(r)\) and 4 over \(\overline{\mathbb Q}(r)\).

This is not a uniform specialization theorem: isolated rational points on fibers remain possible, and the universal E1 obstruction is still open. Prior-art boundary: one elliptic quotient is the AMRAL R4 E_f family; D_r has not been identified with the AMRAL R6/R7 genus-two quotient. The new next target is to control rank jumps/specializations of the rank-zero elliptic quotient. Full proof and finite-field audit: [two-rotation note](../TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md), [audit script](../scripts/two_rotation_finite_field_audit.py).



## Peschmann program — final audit disposition (2026-12-13)

See [Peschmann program final closeout](../PESCHMANN_PROGRAM_FINAL_CLOSEOUT_2026-12-13.md). Paper 1's (E_A') companion rank scan is on the wrong quadratic twist; M-201/M-202 correct the model and prove generic rank at least one for the actual quotient. Paper 2's universal blocker/E1 remain conjectures. Paper 3 plus Cipollini cover all 2,040 admissible master-tuple fibres with max(m,n)<=100, subject to the explicitly un-audited all-order p-adic tail derivation in Cipollini's companion package. This is bounded coverage only. No Peschmann result transfers automatically to the fixed (s=4) genus-five (T_4) problem; the unbounded master-fibre tail remains open.

## Literature scan — master-tuple tail (2026-12-12)

The three-coupled-Pythagorean restart is subsumed by Peschmann's complete two-Euclid-pair master-tuple parametrization; M-191 is only a useful gcd crosswalk. Peschmann claims 1,072 fibres with max(m,n)≤100; Cipollini claims the remaining 968, but an external machine review identifies the deferred all-order p-adic tail bound as a load-bearing audit target for 52 fibres. Yi Yu's new prime-cofactor edge bound and Shuma Sato's Bombieri–Lang/low-genus curve classification are AI-assisted and unaudited here. The unbounded master-fibre tail remains the actual arithmetic frontier.

Literature note: [master-tuple tail scan](../LITERATURE_SCAN_MASTER_TUPLE_TAIL_2026-12-12.md).

## M-191 — three odd-edge Euclid-product gcd trident

For the three primitive odd-edge triangles, write their Euclid pairs as ((r,s),(p,q),(m,n)). M-188 gives (rs=gb/d_b), (pq=gc/d_c), (mn=gk/d_k), where ((b,c,k)) is primitive Pythagorean and hence pairwise coprime. Therefore
\[
\gcd(rs,pq)=\gcd(rs,mn)=\gcd(pq,mn)=g,
\]
and (rs/g,pq/g,mn/g) are pairwise coprime. A prime outside (g) occurs in at most one product; a prime dividing (g) selects one coordinate in each Euclid pair, with any excess valuation confined to at most one product. This is an exact organizational corollary, not a new obstruction.

Proof: [M-191](../THREE_ODD_EDGE_EUCLID_PRODUCT_GCD_TRIDENT_2026-12-12.md).

## M-187 — exceptional common-prime Jacobi condition

Global Hilbert reciprocity, now including M-186's common-prime leading-unit factors, initially appears to force
\[
\prod_{p\mid Q,\ p\mid R,\ v_p(Q)<v_p(N)}
\left(\frac{H/W_1}{p}\right)^{v_p(Q)}=1.
\]
But in that exceptional case E1 itself forces vₚ(Q) even, so every correction factor is 1 termwise. The full Hilbert product therefore cancels to the known mod-8 identity on all strata. The bounded exceptional examples have vₚ(Q)=1 and already fail the local valuation test.

Proof: [M-187](E1_EXCEPTIONAL_COMMON_PRIME_JACOBI_PRODUCT_CONDITION_2026-12-11.md).

## M-186 — common-prime Hilbert symbol from E1 leading units

For every odd common prime p|NQ, M-186 computes the rational-prime Hilbert product for γ=α/((1+√2)H) and θ=W₂−V₂√2. Writing s=vₚ(Q), e=vₚ(N), the contribution is 1 when p|R and s<e; in every other orientation/case it is (H/W₁|p)^s. The tie s=e uses E1's even valuation of R and cancellation of the two leading terms. This supplies the odd common-prime factors omitted in M-184, M-187 shows that the exceptional case has even s by E1, so the full product cancels to the known mod-8 identity globally.

Proof: [M-186](E1_COMMON_PRIME_HILBERT_SYMBOL_LEADING_UNIT_FORMULA_2026-12-11.md).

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

## M-184 — dyadic Hilbert reciprocity cancellation on the coprime stratum

Assume E1 and gcd(N,Q)=1, with N=V₂²−U₂² and Q=a⁴+b⁴. Hilbert reciprocity for γ=(V₁+W₁√2)/((1+√2)H) and θ=W₂−V₂√2 gives
\[
1=(2/W₂)(-N/H)(HW₁/Q).
\]
Quadratic reciprocity reduces this to (2/W₁)(2/W₂)(−2/H)=1, which is already forced by E1's W₁W₂/H≡1 mod8 and H≡1 mod4. Thus this particular global Hilbert product adds no obstruction on the coprime stratum. The common-prime leading-unit terms remain unresolved.

Proof: [M-184](E1_DYADIC_HILBERT_RECIPROCITY_COPRIME_STRATUM_CANCELLATION_2026-12-11.md).

## M-183 — all-prime local square conditions for the E1 roots

M-183 extends M-181 from p≡7 mod8 to every odd p|N=V₂²−U₂². Such primes are 1 or 7 mod8 and avoid H. If p∤Q=a⁴+b⁴, both normalized roots are p-units and E1 requires both Legendre symbols +1. If p|Q, then p≡1 mod8, exactly one root is divisible, and the other is congruent to 2W₁W₂/H; E1 requires this unit root to be a residue and the divisible root to satisfy the full p-adic square criterion.

Exact bounds 100/150/200: 270/462/698 Master-Hits; all-prime local test eliminates 266/454/683, leaving 4/8/15. For each prime ideal \(\mathfrak p=(p,\sqrt2-W_2/V_2)\) dividing \(\theta=W_2-V_2\sqrt2\) at which \(\alpha=V_1+W_1\sqrt2\) is a unit, E1 also gives \((\alpha/\mathfrak p)=(\epsilon H/\mathfrak p)\), where \(\epsilon=1+\sqrt2\). Multiplication yields a Jacobi-symbol identity over the non-common part of \((\theta)\); common prime ideals require the leading-unit refinement. The finite sieve is necessary but not sufficient.

Proof: [M-183](E1_ALL_PRIME_ROOT_LOCAL_SQUARE_OBSTRUCTION_2026-12-11.md); reproducible audit: [e1_all_prime_root_square_sieve.py](e1_all_prime_root_square_sieve.py).

## M-182 — inert-prime fifth-Kummer affine parity crosswalk

For a hypothetical E1 cuboid and p≡7 mod8 dividing V₂²−U₂², the fifth Kummer vector has valuation parity (e,e,0) exactly when κ=σ (the M-180 K+ selector), and zero otherwise. This is exactly the M-91 affine prediction from the old four-quotient sum-edge state. It closes the valuation-parity crosswalk but gives no obstruction; the unresolved bridge is at the local unit-character level, between K+ and M-181's Q(√2) root-residue condition.

Proof: [M-182](../E1_INERT_PRIME_FIFTH_KUMMER_AFFINE_PARITY_CROSSWALK_2026-12-11.md).

## M-181 — inert-prime local square obstruction for the E1 roots

Added [E1_INERT_PRIME_LOCAL_ROOT_RESIDUE_OBSTRUCTION_2026-12-11.md](../E1_INERT_PRIME_LOCAL_ROOT_RESIDUE_OBSTRUCTION_2026-12-11.md) and the reproducible audit script [e1_inert_prime_local_square_sieve.py](../e1_inert_prime_local_square_sieve.py). For every p≡7 (mod 8) dividing N=V₂²−U₂², the proof shows p∤H R L. Hence E1 forces both (R/H|p)=(L/H|p)=1, and in particular (a⁴+b⁴|p)=1. At parameter bounds 100 and 150, respectively, 250/264 and 424/452 Master-Hits with inert support fail the full two-root residue test; 14 and 28 pass locally. These inert primes are disjoint from M-128's Smith resonance divisor J and all four M-145 root-labelled atom overlaps because J and those overlaps are supported in H. Under E1, M-178 also forces p∤T and p∤D; M-117 then puts them in an empty body-Gaussian activation stratum. This is an adaptive local sieve and a number-field reciprocity lead, not a proof: the survivors show the p≡7 tests alone are insufficient.

## M-180 — exceptional sum/difference routing into the fifth-half weighted Kummer pair

Added [SINGLETON_B_TO_FIFTH_HALF_WEIGHTED_SIGN_ROUTING_THEOREM_2026-12-11.md](../SINGLETON_B_TO_FIFTH_HALF_WEIGHTED_SIGN_ROUTING_THEOREM_2026-12-11.md). For every odd p|U²−V² with p∤EG, write U≡κV and E≡−σG; exactly one of K±=VE±UG is divisible, K+ iff κ=σ, and v_p(K_sel)=2v_p(B)+v_p(U²−V²). A separate primitive-edge argument proves p∤EG automatically for every p≡7 (mod 8) dividing U²−V². Combining M-111 therefore yields Σ_{p≡7}v_p(K_sel(p)) ≡ 1_{C>A} (mod 2): every inert prime is assigned to one weighted factor, not merely to their product. This sharpens M-111/M-179, but the K± factors are not the E1 roots; no E1 obstruction follows.

## Derived-normalizer squareclass plane / B-star S3 cross-era scan

Added [NORMALIZER_SQUARECLASS_PLANE_S3_MODULE_CROSSWALK_2026-12-11.md](../NORMALIZER_SQUARECLASS_PLANE_S3_MODULE_CROSSWALK_2026-12-11.md). The M-76/M-77 normalizers form a rank-two squareclass plane whose three nonzero vectors are the three perfect-matching classes; M-84/M-168's B-stabilizer S3 permutes these labels faithfully, giving the natural isomorphism S3 ≅ GL2(F2). This is an exact representation on formal labels, not an arithmetic action on positive integral cuboids. The three congruent-number representatives carry a branch-dependent factor-2 quarter-character twist, so the naïve equivariant lift is a false positive. Targeted literature search found the geometric S4 and genus-five ingredients but no exact cuboid normalizer-plane statement; no E1 or nonexistence result.

## Main-branch scan — area/hypotenuse gcd-spectrum asymmetry

Added [MAIN_BRANCH_AREA_HYPOTENUSE_GCD_SPECTRUM_ASYMMETRY_AUDIT_2026-12-11.md](../MAIN_BRANCH_AREA_HYPOTENUSE_GCD_SPECTRUM_ASYMMETRY_AUDIT_2026-12-11.md). The apparent parallel between M-140's two-invariant hypotenuse subset-gcd spectrum and the nine-area spectrum is false as a compression claim: the area threshold-count formula needs the full local valuation profile, and two unequal ordinary-atom profiles with the same (v_p(\Gamma)=1) have pair-energy exponents 39 and 69. This is already implicit in the area-spectrum theorem's Sections 2/5/7; the scan records the cross-era question and duplicate disposition, with no new M-number or E1/nonexistence claim.

## M-176 — balanced-prime cross-energy detects an E1-root-blind prime

Added [BALANCED_PRIME_CROSS_ENERGY_E1_ROOT_BLINDNESS_CROSSWALK_2026-12-11.md](../BALANCED_PRIME_CROSS_ENERGY_E1_ROOT_BLINDNESS_CROSSWALK_2026-12-11.md). Combining M-164 with M-171, the 81-entry correction exponent is beta_p=12 min(c,alpha)+3 min(2c,alpha), odd iff alpha is odd and alpha<=2c. The same prime is absent from both E1 Brahmagupta roots and has even six-leg valuation, while exactly one secondary Euclid factor receives valuation c. This is a conditional prime-local visibility crosswalk, not a global existence/exclusion theorem or E1 proof.

## X(8) diagonal quotient cohomology and B-star novelty audit

The updated note [X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md](../X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md) now also computes the residual (G_0)-eigenspace dimensions: (4,4,4,16) on the middle Künneth invariant piece and (2,2,2,8) on its algebraic ((1,1))-part. The 14-dimensional transcendental complement has the same character dimensions. This is a refined representation ledger only; no identification with E1 signed Gaussian channels or valuation parity has been proved. B-star fibers are known rank-three-quadric genus-five fibrations of Stoll–Testa; the candidate novelty is the explicit equivariant packaging, not the fibration itself.

## X(8) diagonal quotient cohomology and B-star novelty audit

Added [X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md](../X8_DIAGONAL_QUOTIENT_COHOMOLOGY_AND_FIBRATION_NOVELTY_AUDIT_2026-12-11.md). The diagonal (G_0=(mathbb Z/2)^3)-invariant Künneth calculation gives (H^2(\bar S)=mathbb Q_ell(-1)^{oplus2}oplus\bigoplus_chi V_chi^{otimes2}), dimensions (2+12+16=30). The Hodge ledger is 2 outer classes + 14 algebraic classes in the tensor invariants + 48 exceptional curves = Picard rank 64, with a 14-dimensional transcendental complement. Also corrected the four-star novelty claim: the B-star curve fibers are among the six rank-three-quadric genus-five fibrations already constructed by Stoll–Testa; the potentially new synthesis is only the explicit stabilizer transport/four-label equivariant package, not a new fibration. No E1 obstruction.

## Recent low-genus / ball-quotient preprint alert (unverified)

A December 10, 2026 preprint by Shuma Sato, *Curves of Genus at Most One on the Perfect Cuboid Surface* (https://hexagonmath.org/2612.00964v1), claims (i) an explicit level-4 Gaussian Picard modular lattice of index 1536 uniformizing the cuboid surface with orbifold boundary, and (ii) a classification of all geometric-genus-at-most-one curves as the 32 known conics and 60 known genus-one curves. If correct, this resolves Stoll–Testa Question 7.5 and gives conditional finiteness of nondegenerate K-points under Bombieri–Lang when i and sqrt(2) are absent from K. It does **not** prove there is no rational perfect cuboid: the stated consequence is finiteness, not emptiness.

Caution: the preprint's hosting metadata labels the text “Primarily AI-generated” and says no part has been checked and understood by a human; its v1 has not been independently validated here. Treat the lattice identification, genus-one classification, and conditional corollary as claims to audit, not established results. Its explicit group chain is potentially useful for the S4/Picard representation question: [paper PDF](https://hexagonmath.org/pdf/2612.00964v1).

## X(8) product quotient / B-star cover comparison

Added and extended [X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md](../X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md). Horie–Yamauchi identify the cuboid surface through the diagonal quotient of X(8)×X(8), and their modular-form decomposition shows all simple factors of J(X(8)) are CM. The displayed master-fiber and X(8) sign covers differ by a branch-involution invariant. More strongly, for any primitive positive Pythagorean triple (U,V,W), all three pair-character elliptic quotients of C_{U,V,W} have rational non-integral j-invariants: an odd prime divides one coordinate of every pair, and the j numerator is a unit at that prime. Hence the genus-five master Jacobian is not isogenous over C to J(X(8)). This is a full-Jacobian exclusion only; selected-factor correspondences and the X(8)×X(8) product-quotient route remain open. No E1/perfect-cuboid obstruction.



Added [X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md](../X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md). Horie–Yamauchi identify the cuboid surface over Q(i) as a quotient of X(8)×X(8), with X(8) a fixed genus-five modular curve, and determine the rank-64 Picard Galois module. The displayed master-fiber and X(8) sign covers are not equivariantly isomorphic: the master fiber has a base involution swapping all three inertia pairs, while no Möbius involution of the displayed X(8) base swaps {0,∞}, {±1}, and {±i} pairwise. More strongly, the (3,4,5) master fiber has an elliptic quotient with non-CM j-invariant 13027640977/21609, whereas the simple isogeny factors of J(X(8)) are CM; hence the two genus-five Jacobians are not isogenous over C. The correct surface-level target remains the diagonal quotient of H1(X(8))⊗H1(X(8)), not the rank-40 moving family local system. No E1 or perfect-cuboid obstruction.



Added [X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md](../X8_PRODUCT_QUOTIENT_AND_BSTAR_COVER_COMPARISON_2026-12-11.md). Horie–Yamauchi already identify the cuboid surface over Q(i) as a quotient of X(8)×X(8), with X(8) a fixed genus-five modular curve, and determine the rank-64 Picard Galois module. I compared its displayed (Z/2)^3 sign-cover model with the master-fiber curve: the latter has a base involution swapping all three inertia pairs, while no Möbius involution of the displayed X(8) base swaps {0,∞}, {±1}, and {±i} pairwise. Thus these displayed covers are not equivariantly isomorphic, though abstract curve isomorphism or a different deck subgroup is not ruled out. The correct Picard/Jacobian target is the diagonal quotient of H1(X(8))⊗H1(X(8)), not an identification of the rank-40 moving family local system with Pic(S). No E1 or perfect-cuboid obstruction.

## E1 roots / signed Gaussian / face-body hypotenuse crosswalk

Added [E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md](../E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md). Beyond the primewise valuation identities, M-41/M-44 imply that the normalized roots r_+/G_+ and r_-/G_- are positive coprime integers with product exactly D/(q_Bq_C). At qA-primes the selected normalized root carries v_p(D)=v_p(F_A)+v_p(H_A); at qB/qC-primes the selected root carries v_p(H_X). This is a global coprime factorization and geometric crosswalk, but it does not force either factor to be square or yield an obstruction.

## E1 roots / signed Gaussian / face-body hypotenuse crosswalk

Added [E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md](../E1_ROOTS_SIGNED_GAUSSIAN_FACE_BODY_HYPOTENUSE_CROSSWALK_2026-12-11.md). This combines M-41/M-44 signed Gaussian extraction with M-122 face/body valuations and M-141/M-147 root allocation. For p|qA, the selected Gaussian gcd carries v_p(g), and stripping it from the selected E1 root leaves exactly v_p(D)=v_p(F_A)+v_p(H_A). For p|qB or qC, the selected root itself has valuation v_p(H_X), while the primitive face hypotenuse has valuation v_p(F_X)=v_p(q_X). This is an exact primewise geometric crosswalk, not an E1 obstruction or nonexistence result.

## E1 three-atom signed root-excess formula

Added [E1_THREE_ATOM_SIGNED_ROOT_EXCESS_FORMULA_2026-12-11.md](../E1_THREE_ATOM_SIGNED_ROOT_EXCESS_FORMULA_2026-12-11.md). The signed-channel formulas close the qA accounting gap: for p|qA, exactly one of d++, d+-, d-+ contains p (d-- is excluded), and that channel carries the full v_p(g). M-147 selects r- for d++ and r+ for d+-/d-+. Since r+r-=gq_AT, the selected root has valuation v_p(g)+v_p(qA)+v_p(T), so its excess beyond qA is exactly v_p(g)+v_p(T). For p|qB or qC, M-141 gives excess max(v_p(T)-v_p(qX),0)=v_p(T/gcd(qX,T)). This is the exact three-atom root-excess law. It does not force a contradiction, prove E1, or prove nonexistence.

## E1-root excess / residual body-content crosswalk

Added [E1_ROOT_EXCESS_RESIDUAL_BODY_CONTENT_CROSSWALK_2026-12-11.md](../E1_ROOT_EXCESS_RESIDUAL_BODY_CONTENT_CROSSWALK_2026-12-11.md). For (pmid q_Bq_C), M-141 gives (v_p(r_+r_-)=d-x), with the full exponent on exactly one root, while (v_p(Delta_X)=min(x,d-x)). Hence (v_p(T/Delta)=max(d-2x,0)=max(v_p(r_{\epsilon})-v_p(q_X),0)): the six-vs-nine residual is precisely the positive E1-root excess beyond the physical atom. For (q_A), M-147 allocates the full atom among signed channels but (gcd(q_A,r_+r_-)=q_A), and the total root valuation includes the (g)-factor; no exact excess formula follows yet. Targeted literature search found no matching residual-root-excess identity. This is an exact two-atom bridge and a precise qA proof gap, not an E1 or nonexistence result.

## Six-hypotenuse / 36-pair gcd-energy residual crosswalk

Added [SIX_HYPOTENUSE_36_PAIR_GCD_RESIDUAL_CROSSWALK_2026-12-11.md](../SIX_HYPOTENUSE_36_PAIR_GCD_RESIDUAL_CROSSWALK_2026-12-11.md). Scanning from the early physical-atom support architecture (M-75–M-79) through M-117–M-125 exposed a missing comparison between M-118's six-hypotenuse product \(\mathcal H_6=(DZ)^2T\) and M-125's 36-pair gcd energy \(\mathfrak G_9=(DZ)^3R^4\Delta\), with \(\Delta=\gcd(Q,T)\). The exact quotient is \(\mathfrak G_9/((DZ)\mathcal H_6)=R^4/(T/\Delta)\), so its squareclass is \([T/\Delta]\). Primewise this retains singleton-D content with exponent \(d\), and on a D-leading diagonal atom \(XD\) it retains exactly \(\max(d-2x,0)\). Thus the new threshold is \(d>2x\), sharper than M-119's triple-occupancy threshold \(d>x\). This is a real exact crosswalk, not an independent obstruction; no new M-number, E1 result, or nonexistence conclusion. Targeted literature search found adjacent body-diagonal/Gaussian work but no equivalent normalized six-versus-nine hypotenuse gcd-energy quotient.## Eighteen-object product / three-fold hypotenuse-energy exact redundancy

Added [EIGHTEEN_PRODUCT_THREEFOLD_HYPOTENUSE_ENERGY_EXACT_REDUNDANCY_2026-12-11.md](../EIGHTEEN_PRODUCT_THREEFOLD_HYPOTENUSE_ENERGY_EXACT_REDUNDANCY_2026-12-11.md). The cross-theorem scan found the exact identity \(\Pi_{18}/(\Pi_A\mathfrak G_3)=(DZ/(R^4\Delta))^2\): M-139 gives the nine-hypotenuse product \((DZ)^3\), and M-140 gives the three-fold gcd energy \(DZ R^8\Delta^2\). Consequently M-172's 18-object aggregate and M-159's area-product/threefold-energy identity are equivalent presentations after this square transfer. The pattern is real but redundant, not a new M-claim or obstruction. Targeted literature search found adjacent cuboid/Pythagorean-triangle work but no matching gcd-energy identity; the answer is the direct derivation from M-139/M-140. No E1 or nonexistence conclusion.

## Singleton-B character: arbitrary parity survives all one-prime master/E1 tests

Added [SINGLETON_B_ARBITRARY_LOCAL_PARITY_MASTER_E1_2026-12-11.md](../SINGLETON_B_ARBITRARY_LOCAL_PARITY_MASTER_E1_2026-12-11.md). At the fixed prime 113, for every valuation pair `r,s >= 1`, a Hensel construction gives a local singleton-B solution with `v_113(B)=r`, `v_113(E+G)=s`, the master-hit square equation, the E1 square equation, and both normalized Brahmagupta factors individually square. Hence the exceptional character can have either parity at arbitrary depth even under the full local perfect-cuboid equations. This rules out a one-prime valuation/local-square proof of global vanishing; it does not give a global integer solution. Literature checked: Peschmann's quartic/Kummer and 1,072-fiber results, Cipollini's 2,040-fiber bounded elimination, and Peschmann's exponent-one blocker paper; none states this local flexibility construction or a uniform singleton-B parity law.

## Singleton-B exceptional character: global product descent stalls

Added [SINGLETON_B_EXCEPTIONAL_CHARACTER_GLOBAL_PRODUCT_DESCENT_2026-12-11.md](../SINGLETON_B_EXCEPTIONAL_CHARACTER_GLOBAL_PRODUCT_DESCENT_2026-12-11.md). For the squarefree product `Delta_B` of singleton-B primes with odd `v_p(E+G)`, proved `Delta_B | rad(gcd(B,A^2-C^2))` and `(2/Delta_B)=1`; each such prime is `±1 mod 8` by the body-diagonal equation. This assembles the local restriction into a global support condition, but the Jacobi-symbol product is automatic and does not force `Delta_B=1`. Literature check found no uniform singleton-B parity theorem; existing genus-five correlated Kummer/height work is bounded-fiber. The remaining step must couple the signed factors to the master parameters and quartic, not repeat local congruences.

## Singleton-B character: master-tuple translation and local no-go

Added [SINGLETON_B_MASTER_TUPLE_CROSS_GCD_LOCAL_NO_GO_2026-12-11.md](../SINGLETON_B_MASTER_TUPLE_CROSS_GCD_LOCAL_NO_GO_2026-12-11.md). For an odd singleton-B prime in the master tuple, the exact conditions are `p|2ab`, `p∤U1UV`, and `p` divides exactly one of `U±V`; moreover `eta_B=v_p(U±V) mod 2` for that selected sign. The two master-square radicands are locally squares automatically when `(2/p)=1` (equivalently `p ≡ ±1 mod 8`), so they do not force eta_B even. This is a rigorous local no-go for the proposed one-prime master-equation route, not a global realization or exclusion. The remaining global target is parity/control of the four cross-gcds `gcd(a,U±V)`, `gcd(b,U±V)` under the common genus-five rational-point constraints. Targeted literature search found bounded-fiber correlated Kummer/height methods, but no uniform parity theorem for these cross-gcds.

## M-77/M-78 cross-theorem transfer: exact but non-isomorphic

Added [M77_M78_SPARSE_KUMMER_TRANSFER_CROSSWALK_2026-12-11.md](../M77_M78_SPARSE_KUMMER_TRANSFER_CROSSWALK_2026-12-11.md). In the all-odd rank-two Kummer-T branch, the M-28 six-edge parity vector is exactly `(v,e,q_B,eta_B,q_C,q_A)`: five physical gcd atoms map to five distinct sum-K4 edges, the `u` atom is invisible, and singleton-B contributes the exceptional `EG` bit. The augmented transfer has rank six and kernel precisely the `u` coordinate. This answers the apparent shared-K4 pattern: there is a sparse arithmetic coordinate transfer, but not an isomorphism of the two six-coordinate spaces or an S4 graph identification. Literature supplies the general incidence/Kummer frameworks but no exact cuboid-specific transfer; the result is a hand-derived recombination of existing M-22/M-28 tables, not a new obstruction or absolute-priority claim.

## Singleton-B odd-character p-adic family: one-prime exclusion fails

Added [SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md](../SINGLETON_B_ODD_CHARACTER_PADIC_FAMILY_NO_GO_2026-12-11.md). For every p ≡ ±1 (mod 8), (A,B,C)=(2,p,2(1+p)) gives four radicands E²,F²,G²,D² whose residues are 4,4,8,8, all nonzero squares mod p. Hensel gives all four roots in Q_p. With E ≡ 2 and G ≡ −2, p divides only B among A,B,C,D and v_p(E+G)=v_p(A²−C²)=1. Thus singleton-B eta_B=1 is locally compatible even with the body-diagonal square. No global integral realization or Selmer conclusion is claimed; the remaining problem is genuinely global.

## Singleton-B correlated-halves character: exact detection, no global exclusion

Added [SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md](../SINGLETON_B_CORRELATED_HALVES_GLOBAL_CHARACTER_AUDIT_2026-12-11.md). The physical identity (E+G)(E-G)=(A-C)(A+C) refines eta_B: if p|E+G in singleton-B support, then E-G is a p-unit and v_p(E+G)=v_p(A-C)+v_p(A+C), with at most one A±C factor divisible by odd p. The four quotient halves map eta_B=1 to the unique two-face Kummer signature on Q_UV and Q_Sigma. M-46 shows this state is distinguishable on the sparse local image. This does not force the state to vanish: the incidence matrix admits it, and a global simultaneous Selmer/height relation is still missing. Literature supports fiberwise correlated Kummer/height methods, not a uniform parity theorem for this character.

## Cross-theorem scan: M-175 does not repair the M-166 atom-to-Kummer gap

Added [M175_M166_AUGMENTED_ATOM_TO_KUMMER_NO_GO_AUDIT_2026-12-11.md](../M175_M166_AUGMENTED_ATOM_TO_KUMMER_NO_GO_AUDIT_2026-12-11.md). The tempting idea was that M-175's quotient parity supplies the extra coordinate missing from M-166's atom-only map. It does not. On singleton-B support, the six physical atom parities are all zero and the M-175 quotient parity is 1, but the six Kummer sum parities still contain the independent local bit eta_B=v_p(E+G) mod 2. The two eta_B alternatives therefore have identical augmented inputs and different outputs. This proves a stronger local-table no-go for any decoder using only those seven bits, not merely a linear one. It does not assert global realizability of eta_B=1 or rule out a global Kummer/height constraint. Targeted literature search found the genus-five correlated-Kummer framework and Gaussian cuboid parametrizations, but no published bridge controlling this specific singleton-B character. No new M-number, E1 result, or nonexistence conclusion.

## Nine-area higher gcd-energy spectrum — full local-profile answer

Added [NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md](../NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md). For every k=1,...,9, the subset-gcd energy of the nine primitive areas has exact prime exponent \(\sum_{t\ge1}\binom{N_p(t)}k\). The exhaustive local profiles include the separate two-adic stratum; singleton edge and singleton D; unequal ordinary atom; matching-square-root support with \(\min(v_p(x_E),v_p(x_F),v_p(x_G))=0\); balanced ordinary atom including M-171 overlap; and diagonal atom XD. Thus a complete area-side spectrum exists when the full local valuation profile is retained. It is not determined by the common content \(\Gamma\) alone; the earlier (2,1)/(4,1) example remains a valid counterexample to that compression. Unlike M-140, this is not a two-global-invariant compression. No E1 or nonexistence consequence. Targeted literature search found general gcd-matrix methods but no exact nine-area cuboid spectrum; novelty remains candidate-only.

## Nine-area higher gcd-energy spectrum — full local-profile answer

Added [NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md](../NINE_TRIANGLE_AREA_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md). For each k=1,...,9, the subset-gcd energy of the nine primitive areas has exact prime exponent \(\sum_{t\ge1}\binom{N_p(t)}k\), with threshold counts obtained from five exhaustive physical-support valuation profiles: singleton edge, singleton D, unequal ordinary atom, balanced ordinary atom (including M-171 overlap parameter), and diagonal atom XD. Thus a complete area-side spectrum exists when the full local valuation profile is retained. It is not determined by \(\Gamma\) alone; the earlier (2,1)/(4,1) example remains a valid counterexample to that compression. This is a local-profile theorem, not a two-global-invariant formula like M-140, and gives no E1 or nonexistence result. Literature scan found general gcd-matrix methods but no exact nine-area cuboid spectrum; novelty remains candidate-only.

## Nine-area higher gcd-energy duality — content-only pattern rejected

The M-140 higher gcd-energy spectrum has no direct area-side analogue controlled only by M-142's common content \(\Gamma\). On an unbalanced ordinary atom with endpoint valuations \((r,s)=(2,1)\) and \((4,1)\), the nine-area local valuation vectors have the same \(v_p(\Gamma)=1\), but pairwise gcd-energy exponents 39 and 69 (and area-product exponents 13 and 25). Thus \(\Gamma\) loses information needed even for the second area energy level. This is a local-profile counterexample to the compressed duality, not a claim that either profile is globally realized by a perfect cuboid. A richer area spectrum may exist if it retains endpoint data and handles M-171 balanced primes. Targeted literature search found general gcd-matrix determinant/SNF work and adjacent cuboid constraints, but no exact nine-area subset-gcd spectrum. No new M-number or E1/nonexistence consequence. Full audit: [NINE_AREA_HIGHER_GCD_ENERGY_DUALITY_AUDIT_2026-12-11.md](../NINE_AREA_HIGHER_GCD_ENERGY_DUALITY_AUDIT_2026-12-11.md).

## Area-side three-block comparison — balanced-prime apparent defect cancels

The area analogue of the nine-hypotenuse three-block law is exact. M-142's face/body/matching area products are respectively (A^2B^2C^2/(8u^2v^2e^2)), (ABCEFG/(8Q^2)), and ((ABCD)^3/(8P^4)). Compared with M-139's hypotenuse blocks (QZ,D^3/Q,Z^2), the quotient squareclasses are ([2QZ]), ([2ABCEFGDQ]), and ([2ABCD]). Their product is ([2P]), the aggregate area/hypotenuse ratio already implicit in M-159/M-160. At a balanced prime (pmid v,x_E), the block quotient parities are (alpha,c+alpha,0); the normalized-face exponent (alpha) cancels between face and body blocks, leaving the atom parity (c). Thus the block-local defect is real but not a new global character. Full proof and targeted literature boundary: [THREE_BLOCK_AREA_HYPOTENUSE_RATIO_CROSSWALK_2026-12-11.md](../THREE_BLOCK_AREA_HYPOTENUSE_RATIO_CROSSWALK_2026-12-11.md).

## Main-branch scan — the nine hypotenuses split into three exact product blocks

Scanning the earlier matching-hypotenuse square law (M-116), body-hypotenuse gcd lattice (M-117), and the later nine-hypotenuse cube law (M-139) isolates the complementary face-block product:
\[
F_AF_BF_C=QZ,\qquad H_AH_BH_C=D^2T,\qquad h_Ah_Bh_C=Z^2,
\]
where (Q=q_Aq_Bq_C), (T=D/Q), and (Z=x_Ex_Fx_G). The three products multiply to ((DZ)^3), and (gcd(Q,Z)=1). This is a real, exact missing row in the three-block crosswalk, but it follows immediately from the existing definitions and M-116/M-117/M-139; it is not an independent theorem, E1 obstruction, or nonexistence result. Targeted literature search found adjacent Gaussian/cuboid and prime-support work but no exact three-block statement; priority is not exhaustive. Full proof and scope: [NINE_TRIANGLE_THREE_BLOCK_HYPOTENUSE_PRODUCT_CROSSWALK_2026-12-11.md](../NINE_TRIANGLE_THREE_BLOCK_HYPOTENUSE_PRODUCT_CROSSWALK_2026-12-11.md).

## Main-branch scan — M-87 twist globally factors into two supports

The local M-87 sign is no longer unconstrained across primes. The two normalized ratios \(ED/(EG+AC)\) and \(FD/(FG+AB)\), after dividing each numerator/denominator pair by its global gcd, yield four difference/sum integers. Their common difference gcd \(C_+\) contains exactly the M-87 primes with \(\tau_p=+1\); their common sum gcd \(C_-\) contains exactly those with \(\tau_p=-1\). The two selector gcds are coprime away from 2. This is a proved global support partition derived from the shared-side ratios. It is not a single quadratic character, does not identify the M-91 twist, and proves no E1/nonexistence result. Full proof: [M87_GLOBAL_TWIST_TWO_FACTOR_SELECTOR_2026-12-11.md](../M87_GLOBAL_TWIST_TWO_FACTOR_SELECTOR_2026-12-11.md).

## Main-branch scan — M-87 local twist versus the early K3 gauge

The apparent recurrence of a one-bit common twist across M-20/M-91/M-94 and M-87 is partly real: adding M-42's torsion product to M-87's two orientation/residue equations gives the exact (K_3) pairwise-sum map on ((g_2,g_3,	au_p)), with diagonal kernel. But this does **not** identify the local (	au_p) with the genus-five global all-six Kummer twist. M-94 explicitly separates the arithmetic inputs; the two maps only share the compressed incidence operator. Targeted literature search found adjacent master-tuple/genus-five/Kummer and Gaussian-cuboid work, but no exact crosswalk. This is a coordinate completion and a recorded non-identification, not an E1 or nonexistence result. Full note: [M87_K3_COMMON_TWIST_COMPLETION_CROSSWALK_2026-12-11.md](../M87_K3_COMMON_TWIST_COMPLETION_CROSSWALK_2026-12-11.md).

## Main-branch scan — balanced correction versus secondary Euclid factor

M-156 sends a balanced prime of atom valuation c into exactly one secondary Euclid factor r'±s', with valuation c selected by a sign. M-171's 81-entry correction has exponent 12 min(c,alpha)+3 min(2c,alpha), hence squareclass parity min(2c,alpha) mod 2, where alpha is the normalized face-hypotenuse valuation. These are not the same datum: two primitive Euclid profiles with fixed c=1 and alpha=1 versus alpha=4 give odd versus even correction exponent, while M-154's balanced local hypotheses hold in both. This disproves the proposed formal/local deduction, but not a possible extra relation on the global perfect-cuboid locus. Targeted literature search found adjacent master-tuple, Gaussian-cuboid, and body-diagonal work but no equivalent three-channel identity. Full audit: [BALANCED_CORRECTION_SECONDARY_EUCLID_FALSE_POSITIVE_AUDIT_2026-12-11.md](../BALANCED_CORRECTION_SECONDARY_EUCLID_FALSE_POSITIVE_AUDIT_2026-12-11.md).

## Main-branch scan — K3 common twist versus cross-gcd determinant bit

The early M-20/M-94/M-100 pairwise-sum operator and the later M-126 determinant cubic share a three-coordinate shape, but the arithmetic invariant is not a function of the common-twist quotient alone. For odd residual coordinates \(r=1+2a,s=1+2b,t=1+2c\), \(\Phi(r,s,t)/4\equiv ab+ac+bc\pmod2\); this bit changes under \((a,b,c)\mapsto(a+1,b+1,c+1)\), while H3 is unchanged. A common-sum normalizer restores the lost bit, but no repository theorem identifies it with the M-97/M-100 Gaussian total-twist normalizer. Literature confirms standard GCD-matrix determinant theory but no exact cuboid arithmetic crosswalk. This is a recorded false-positive boundary, not a new M-claim, E1 result, or obstruction. Full audit: [K3_COMMON_TWIST_VERSUS_CROSS_GCD_DETERMINANT_BIT_AUDIT_2026-12-11.md](../K3_COMMON_TWIST_VERSUS_CROSS_GCD_DETERMINANT_BIT_AUDIT_2026-12-11.md).

## Main-branch scan — balanced-prime eighteen-triangle gap was already closed

The apparent gap in M-172's support domain is a false positive as a novelty claim. The exact balanced-prime formula \(v_p(\Pi_{18})=7c+4\alpha\) (and the \(\alpha=0\) case \(7c\)) is already proved in §4 of CROSS_GCD_ENERGY_EIGHTEEN_NETWORK_SQUARECLASS_CROSSWALK_2026-12-11.md. The area vector is M-171's, and exactly three hypotenuses contribute \(\alpha\) each. M-172 remains correct on \(N_{\rm odd}\); balanced primes lie outside that domain. The fresh scan found no additional result to add. Audit: [BALANCED_EIGHTEEN_TRIANGLE_GAP_FALSE_POSITIVE_AUDIT_2026-12-11.md](../BALANCED_EIGHTEEN_TRIANGLE_GAP_FALSE_POSITIVE_AUDIT_2026-12-11.md).

## Cross-theorem scan — balanced primes omitted by the M-172 support domain

M-172's formula \(6\max(r,s)+\min(r,s)\) is asserted only for primes in \(N_{\rm odd}\). A balanced ordinary-atom prime has endpoint valuations \((c,c)\), so it is outside \(N_{\rm odd}\). M-153/M-171 show that such a prime may also divide the corresponding normalized face hypotenuse \(x_E\) (cyclically \(x_F,x_G\)). If \(\alpha=v_p(x_E)>0\), M-171's area vector sums to \(7c+\alpha\), and exactly three hypotenuses contribute \(3\alpha\). Therefore the exact eighteen-object valuation is \(7c+4\alpha\). If \(\alpha=0\), it is \(7c\). This is a real, exact extension of the local bookkeeping and a false-positive rejection of any unchanged extension of M-172 to all atom primes. It does not contradict M-172 or imply global occurrence in a perfect cuboid. Full proof and targeted literature boundary: [BALANCED_SUPPORT_EXTENSION_EIGHTEEN_TRIANGLE_VALUATION_CROSSWALK_2026-12-11.md](../BALANCED_SUPPORT_EXTENSION_EIGHTEEN_TRIANGLE_VALUATION_CROSSWALK_2026-12-11.md).

## M-174 parity redundancy attempt — false positive

A proposed simplification of M-174 was incorrect: a primitive Pythagorean triple's even leg is divisible by 4, but its 2-adic valuation is not necessarily even. The triples (3,4,5) and (7,24,25) give valuations 2 and 3. Hence M-m≥2 but M≡m is not forced by primitivity. M-100's individual quarter-character bit and M-173's eighteen-network quotient bit cannot be collapsed using this argument; their global compatibility in an actual perfect cuboid remains open. M-174's formulas stand. Full audit: [M174_PARITY_REDUNDANCY_AUDIT_2026-12-11.md](../M174_PARITY_REDUNDANCY_AUDIT_2026-12-11.md).

## Cross-theorem audit — eighteen-object product / area-to-hypotenuse ratio redundancy

The apparent two squareclass invariants are identical:
\[
[\Pi_A\Pi_H]=[\Pi_A/\Pi_H]=[2P],\qquad P=uveq_Aq_Bq_C.
\]
The expressions differ by the square \(\Pi_H^2\); M-116/M-139/M-142 evaluate the common class. Primewise, M-172's minimum-endpoint parity and the ratio's atom character are the same bit. M-173's maximum-endpoint parity is complementary on \(N_{\rm odd}\), because endpoint valuations sum to an odd number; it is not an independent second bit. This is a genuine consistency identity but a false positive as a new invariant or obstruction. No E1 or nonexistence conclusion. Full audit: EIGHTEEN_PRODUCT_AREA_RATIO_SQUARECLASS_REDUNDANCY_AUDIT_2026-12-11.md.

## M-173 — six-leg / eighteen-triangle valuation-leader quotient

**Status: proved in scope; candidate-new cross-network synthesis relative to targeted literature inspection only.** M-161 gives the six-leg/nine-hypotenuse quotient squareclass [2NDZ], and M-142 gives the nine-area product 2DEFGW². Using EFG=PZ yields the exact identity [L6/Pi18]=[NP], where P is the product of the six physical gcd atoms and Pi18 is the product of all eighteen primitive triangle areas and hypotenuses. Primewise, for every odd p|N_odd, the quotient valuation parity is the parity of the unique largest endpoint valuation: on singleton support this is the odd singleton valuation; on a two-vertex atom it is 1+min(r,s)=max(r,s) mod 2 because r+s is odd. Thus the quotient recovers M-83's valuation-leader parity. It does not identify the leader vertex by itself, control primes outside N_odd, prove E1, or prove nonexistence. Targeted literature inspection found adjacent cuboid/Gaussian/congruence work but no equivalent six-leg/eighteen-triangle quotient or leader-parity law. Full proof: `SIX_LEG_EIGHTEEN_TRIANGLE_VALUATION_LEADER_QUOTIENT_THEOREM_2026-12-11.md`.

## M-172 — eighteen-triangle aggregate valuation and squareclass law

**Status: proved in scope; candidate-new synthesis only relative to targeted literature search.** For the nine primitive triangle areas product `Pi_A` and nine primitive hypotenuses product `Pi_H`, M-142 and M-121 give `Pi_A Pi_H=2EFGZ(D²ZW)²`. For each odd `p|N_odd`, the valuation is `6t` on singleton support and `6 max(r,s)+min(r,s)` on a two-coordinate atom with endpoint valuations `r,s`. The diagonal-atom orientations compensate exactly between the area and hypotenuse networks. The aggregate squareclass parity on a two-coordinate atom is the smaller endpoint valuation parity. This is a necessary identity for a hypothetical primitive perfect cuboid; it does not show the factor `2EFGZ` is square and does not prove E1 or nonexistence. Targeted literature search found only adjacent seven-segment, Gaussian-cuboid, and Pythagorean-triangle results, not this eighteen-triangle identity. Full proof and scope: `EIGHTEEN_TRIANGLE_AGGREGATE_VALUATION_AND_SQUARECLASS_THEOREM_2026-12-11.md`.

## Cross-theorem audit — pairwise distinct orientation congruent-number classes

The M-76 normalizer classes are the pairwise products of the three external Beauville classes: [K_A]=[mu_2 mu_3], [K_B]=[mu_1 mu_3], [K_C]=[mu_1 mu_2]. The source-inspected yachi Lean theorems prove the mu_i are pairwise distinct, so each K_i is nontrivial; M-76's product identity makes the three K_i the three nonzero elements of the rank-two normalizer plane. M-100 gives the branch-free transfer ([W_A]=[K_A]), with exactly one of (W_B,W_C) acquiring the extra factor (2), according as (v_2(B)>v_2(C)) or (v_2(C)>v_2(B)). Since ([2]) lies outside the normalizer plane (the odd parts of (K_B,K_C) are nontrivial), the three orientation congruent-number classes ([W_A],[W_B],[W_C]) are themselves nontrivial and pairwise distinct; their product is ([2]). Each (W_i) is congruent by the external CongruentCharacters result. This is an explicit repository crosswalk of a corollary already implicit in the external yachi Lean source, not a novelty claim or cuboid obstruction; the external project was source-inspected, not rebuilt here. Full derivation and literature boundary: THREE_CONGRUENT_CLASS_PAIRWISE_DISTINCTNESS_CROSSWALK_2026-12-11.md.

## Cross-theorem audit — nine-area / nine-hypotenuse product ratio

The quotient of the product of all nine primitive triangle areas by the product of all nine primitive triangle hypotenuses is exactly (2P(W/(DZ))^2), where (P=uveq_Aq_Bq_C), (Z=EFG/P), and (W=A^3B^3C^3D/(32P^3)). Hence its rational squareclass is ([2P]): the global area/hypotenuse product quotient remembers the six physical gcd atoms, with a fixed factor 2. This is a real identity but a false positive as a new theorem: it follows immediately from M-116, M-139, and M-142, and is already implicit in M-140/M-159. Targeted literature search found no exact nine-object quotient, but no novelty claim is justified. No E1 or nonexistence consequence. Full derivation and literature boundary: NINE_AREA_NINE_HYPOTENUSE_PRODUCT_RATIO_CROSSWALK_2026-12-11.md.

## M-169 — weighted K4 star versus nine-hypotenuse threefold law

The early M-83 weight-three star is a support statement, not the weighted valuation-sum law behind M-139. For a two-endpoint atom, M-83's three positive matching-leg valuations are (r+s, |r-s|, |r-s|), whose sum is strictly less than three times their maximum; M-92's scalar exponent 3r-s is likewise a different quantity. M-139's exact factor three instead comes from threefold coordinate incidence on the Z-side (each x_E/x_F/x_G exponent occurs in one face and two matching hypotenuses) and the D-side split (x,d-x,d,d) or (d,d,d). M-158 confirms the mechanism is network-specific: a D-leading diagonal prime gives the nine-area valuation defect 2v_p(X). Targeted searches of Korec, Roberts, Plick, Colman, and AMRAL found adjacent cuboid constraints but no equivalent nine-hypotenuse/weighted-star crosswalk. This is an exact explanatory cross-theorem deduction, not an obstruction or E1 result. Full note: THREEFOLD_HYPOTENUSE_LAW_VERSUS_WEIGHTED_STAR_CROSSWALK_2026-12-11.md.

## M-167 — nine-area / physical-support complement

The nine primitive area product contains every prime of the physical odd squarefree support: gcd(N_odd, product(A_9))=N_odd. Combining this with M-163, the nine-hypotenuse product contains exactly the D-supported subset, while the nine-area product contains the whole support. The primewise area-product valuation is 6a on singleton-edge support; 6 max(r,s)+min(r,s) on an ordinary edge atom (the N_odd condition forces unequal endpoint valuations); 3d on singleton-D; and 6a-2d / a+3d on diagonal atom XD for a>d / d>a. This is an exact hand-proved cross-network support theorem, not an obstruction. The balanced ordinary-edge primes in M-153/M-154/M-164 have even physical valuation and are correctly outside N_odd. Full proof: NINE_AREA_PHYSICAL_SUPPORT_COMPLEMENT_THEOREM_2026-12-11.md.

## Cross-theorem audit — M-75 / M-80 / M-110 six-atom odd-prime budget

The M-80 edge factor-count theorem, pulled back through M-75's six pairwise-coprime gcd atoms, proves that at least four distinct odd primes occur among those atoms. The incidence bound is sharp as a formal count profile, not known to be cuboid-realizable. Since M-110 gives at least five odd primes in the full squarefree support, exactly four atom primes force at least one additional singleton-support prime; no singleton conclusion follows when there are at least five atom primes. Literature found the edge-factor input in yachi's Lean source but no direct six-atom corollary. Full proof and scope: SIX_ATOM_ODD_PRIME_BUDGET_CROSS_THEOREM_2026-12-11.md.

## M-166 — atom-to-sum Kummer map: primewise linear decoder ruled out

The attempted map from six physical atom parities to six second-K4 sum parities cannot be a uniform F2-linear map on the full M-28 local table. In the singleton-B stratum all six atom parities vanish, while the sum vector can be (0,0,0,eta_B,0,0) with eta_B unresolved. A linear map sends zero to zero. Ordinary-edge and diagonal-edge rows additionally require endpoint-minimum valuation bits not encoded by atom parity. This is an exact local-data no-go, not a proof that eta_B=1 is globally realized on a perfect cuboid, and not a no-go for richer global maps. The four-quotient Kummer map goes from six sum classes to Kummer outputs and has the all-six common-twist kernel; M-100/M-160 do not identify that twist with the six-atom product. Targeted literature search found no published atom-to-sum homomorphism. Next viable step: constrain eta_B and the endpoint-minimum bits globally, then impose the simultaneous Kummer image. Full note: ATOM_TO_SUM_KUMMER_MAP_NO_GO_2026-12-11.md.

## M-165 — repeated common-twist operator: true F2 pattern, false arithmetic identification

The early M-20/M-100 quarter-character map and the later M-78 genus-five Kummer map reuse the same pairwise-sum operator H3. The M-78 six-coordinate K4 map has rank five and all-six diagonal kernel; restricting that kernel to one face gives H3's all-three kernel. This is a genuine linear-algebra pattern. It does **not** identify the arithmetic inputs: M-100's three Gaussian twist classes, M-78's six second-K4 sum-form classes, and M-77's six physical atom parities are different coordinate systems. M-77's decoder is rank six/injective and cannot recover the M-78 kernel; M-160's nontrivial atom product is not shown to equal that kernel. Targeted literature search found adjacent cuboid Gaussian/Kummer work but no published arithmetic identification. The pattern is therefore a false positive if interpreted as a common arithmetic twist. Next question: construct (or rule out) an explicit squareclass map from physical atom/legacy twist coordinates to the six second-K4 sum forms. No E1 or nonexistence conclusion. Full note: K3_K4_COMMON_TWIST_CROSSWALK_2026-12-11.md.

## M-163 — six-leg / nine-hypotenuse support intersection

The early M-107 six-leg theorem makes every odd prime of (N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2))) visible in the six normalized matching legs. The later M-116/M-119 coprimality (\gcd(N_{\rm odd},Z)=1), together with M-139's nine-hypotenuse product ((DZ)^3), shows that such a prime occurs in the nine-hypotenuse family exactly when it divides (D). Thus
\[
\gcd(N_{\rm odd},\prod\mathcal H_9)=\operatorname{rad}(D),\qquad
\gcd(N_{\rm odd},\mathcal L_6)=N_{\rm odd}.
\]
For (p\mid N_{\rm odd}\), the nine-hypotenuse product valuation is (0) if (p\nmid D), and (3v_p(D)) if (p\mid D). This is a support-interface theorem, not an existence or nonexistence result. Literature search found adjacent cuboid constraints but no equivalent two-network support identity; candidate novelty is provisional. Full note: [M-163](../SIX_LEG_NINE_HYPOTENUSE_SUPPORT_INTERSECTION_THEOREM_2026-12-11.md).

## M-162 — congruent-number product versus six-leg / nine-hypotenuse quotient

M-76 proves [t1t2t3]=[N], while M-161 proves [L6/prod(H9)]=[2NDZ]. Their quotient is [2DZ]. Since D and Z are odd, v2(2DZ)=1, so this is always a nontrivial squareclass: the two products are never squareclass-equal. The odd part [DZ] is not shown constant. Targeted literature search found the congruent-number and cuboid product frameworks separately, but no exact comparison. Exact hand-proved cross-family identity only; no E1 or nonexistence conclusion. Full note: [M-162](../CONGRUENT_PRODUCT_SIX_LEG_NINE_HYPOTENUSE_SQUARECLASS_SEPARATION_2026-12-11.md).

## M-160 — quarter-character / nine-network squareclass synchronization

The early M-100 and late M-159 theorems both have fixed squareclass 2. Dividing their identities gives [Pi_A G_3/(W_AW_BW_C)]=[P], where P=uveq_Aq_Bq_C is the six-atom product, Pi_A is the nine primitive area product, and G_3 is the three-fold gcd energy of the nine primitive hypotenuses. The external yachi/lean-playground theorem `IsPerfectCuboid.gcd_prod_ne_two_pow_mul_sq` proves P is never 2^k times a square, so the odd squarefree part of this ratio is nontrivial. The ratio identity is an exact hand-proved synthesis; the nontriviality input is source-inspected external Lean, not rebuilt here. Candidate-new relative to inspected sources only; no E1 or nonexistence conclusion. Full note: [M-160](../QUARTER_CHARACTER_NINE_NETWORK_SQUARECLASS_SYNCHRONIZATION_2026-12-11.md).

## M-159 — six-atom area / three-fold hypotenuse square law

The cross-main-branch question is whether the nine primitive triangle-area product and the three-fold gcd energy of the nine primitive hypotenuses have a joint squareclass controlled by the physical K4 gcd atoms. Yes: with P=uveQ, M-142 gives Pi_A=2DEFG W^2, M-140 gives G_3=DZ R^8 Delta^2, and M-139 gives PZ=EFG. Therefore P Pi_A G_3=2(DEFG W R^4 Delta)^2 exactly, so its squarefree kernel is 2. This is a direct hand-proved synthesis, no computation needed. Targeted literature checks of Dragan (2014), Plick (2017), Colman (1994), and AMRAL common-hypotenuse work found adjacent components but no equivalent combined identity; candidate-new relative to inspected sources only. It does not prove P square, E1, or cuboid nonexistence. Full note: [M-159](../SIX_ATOM_AREA_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-11.md).

## M-158 — nine-area cubic-LCM analogy: false positive; squareclass law instead

The cross-main-branch question was whether M-139's Σv_p(hypotenuse)=3 max v_p(hypotenuse) law extends to the nine primitive areas. It does not locally on a D-leading diagonal atom AD: for a=v_p(A)>0 and d=v_p(D)>a, M-142's exact area vector is (a,a,0,0,0,0,a+d,d-a,d-a), giving total valuation a+3d and maximum a+d, a defect 2a from the proposed 3-max law. The corresponding M-139 hypotenuse vector still has total 3d and maximum d. The proper global area law is M-142: product of the nine areas is 2DEFG W^2, and after dividing common content Γ the residual squareclass is sf(2DEFG/Γ). Targeted literature search found no equivalent nine-area cubic-LCM law or exact cross-network contrast. Candidate-new synthesis relative to inspected sources only. Conditional local statement: it does not prove that a D-leading prime must occur in every hypothetical cuboid, nor prove nonexistence. Full note: [M-158](../NINE_AREA_CUBIC_LCM_FALSE_POSITIVE_AND_SQUARECLASS_LAW_2026-12-11.md).

## M-157 — valuation-leader star to nine-hypotenuse decoder

For each odd prime p|D, the M-83 weighted star and the physical six-atom support label determine the complete nine-primitive-hypotenuse valuation vector. Singleton-D support gives a D-star but only the three body hypotenuses; a diagonal atom XD gives an X-star and three occupied hypotenuses when v_p(X)>v_p(D), or a D-star and four occupied hypotenuses when v_p(D)>v_p(X). The weighted star values (x+d,|x-d|,|x-d|) recover the unordered endpoint valuations, and the star center orients them. This is the missing explicit cross-network decoder linking the early K4 matching-leg theorem to M-121/M-139. Exact hand proof by composition; targeted literature check found adjacent body-diagonal/Gaussian and modular segment-divisibility results but no equivalent decoder. Candidate-new relative to inspected sources only. No E1 proof or cuboid exclusion. Full proof: [M-157](../VALUATION_LEADER_STAR_NINE_HYPOTENUSE_DECODER_THEOREM_2026-12-11.md).

## M-156 — balanced-prime sign transfer to the secondary Euclid pair

The M-153/M-154 balanced prime p|U₂W₁, p∤U₁V₁V₂ (physical v,x_E) is assigned to exactly one secondary Euclid factor. M-39/M-40 give (r′−s′)(r′+s′)=A/q_A; M-154's sign η=δε selects the factor. Swapping the two primitive Euclid pairs gives the symmetric u,x_F result with its own swapped sign η*. The balanced e,x_G atom is not in this secondary pair because p∤A/q_A. All balanced primes remain invisible to both E1 roots, while M-142 gives their 3c contribution to W. This does not exclude balanced primes or prove E1. Full proof: [M-156](../BALANCED_PRIME_SECONDARY_EUCLID_SIGN_TRANSFER_THEOREM_2026-12-11.md).

## M-155 — area/triple-incidence parity closure

The M-149 and M-150 squareclasses have common factors h1,z and gcd(h1,z,Omega_A). Their quotient is exactly [gcd(h1,Gamma) gcd(h1,z,Delta_A)]. M-149 identifies gcd(h1,Gamma)=gcd(h1,x,g_v)gcd(h1,y,g_u); M-151 independently recovers the same quotient from its exact energy-compatibility formula. Conditional on E1, M-152 puts the 81-term energy squareclass entirely in the L-root. The residual product is therefore an exact ordinary-edge/diagonal parity character; no theorem presently forces it to be square, and no genuine perfect-cuboid example shows it non-square. Targeted literature search found no equivalent result. Full note: [M-155](../AREA_TRIPLE_INCIDENCE_PARITY_CLOSURE_2026-12-11.md).

## M-154 — balanced ordinary-edge simultaneous-square local compatibility

M-153's question has a precise local answer: for an odd prime p|U_2W_1 with p∤U_1V_1V_2, put u=v_p(U_2), w=v_p(W_1), X=U_1V_2, Y=V_1U_2, Z=W_1U_2. Both X²+Y² and X²+Z² are automatically squares in Z_p, by Hensel at the unit 1. If their global integer roots t,s exist, then v_p(t−εX)=2u, v_p(s−δX)=2(u+w), and v_p(s−δεt)=2u for unique signs. Thus no local valuation contradiction at the balanced prime can repair M-143/M-144; a repair must couple this prime to global Gaussian/root/blocker information. Hand proof; no computation claimed. Full proof: [M-154](../BALANCED_ORDINARY_EDGE_SIMULTANEOUS_SQUARE_LOCAL_COMPATIBILITY_THEOREM_2026-12-11.md).

## M-153 — balanced ordinary-edge primes on Z-support: proof audit and open question

A main-branch cross-check found that M-143 §3.4 uses the unequal-valuation support classification for arbitrary primes on u,v,e, although M-49's displayed derivation is for p|g only. M-149/M-150 retain equal-endpoint ordinary-edge primes outside g. An exact Euler brick (85,720,132), from master pairs (9,8),(11,6), has v=gcd(A,B)=5 and x_E=E/v=145, so gcd(v,x_E)=5; its space diagonal is not integral. This proves the overlap is possible for Euler bricks, not for perfect cuboids. The targeted literature search found no theorem that the extra f1-square condition excludes it. M-153's original proof-gap diagnosis was repaired by M-171: the universal 81-gcd identity now includes the balanced correction factor B, M-144 includes the row/column corrections, and M-145 includes the induced row normalizers. The remaining open issue is global occurrence/constraint of balanced primes, not a missing cross-energy proof. Full audit: [M-153](../M153_BALANCED_ORDINARY_EDGE_Z_SUPPORT_AUDIT_2026-12-11.md).

## M-152 — triple-incidence squareclass confined to the L-root

M-152 combines M-147, M-148, and M-150: for a hypothetical cuboid in the ordered M-146 branch satisfying E1, `sf(J(h1)) | h1,z = gcd(q_A,d_{++}) = gcd(h1,r_-)`, and `sf(J(h1))` is coprime to `r_+`. Thus every odd-exponent prime in the 81-term area–hypotenuse triple-incidence energy lies in the `d_{++}` signed Gaussian channel and the L-root; ordinary-edge and R-root contributions are invisible to this squareclass. Exact hand proof by combining the three stated formulas. Candidate-new relative to inspected sources only. This is a corollary, not an independent obstruction, E1 proof, or cuboid exclusion. Full proof: [M-152](../TRIPLE_INCIDENCE_L_ROOT_SQUARECLASS_SUPPORT_THEOREM_2026-12-11.md).

## M-151 — area/triple-incidence energy compatibility

M-151 eliminates the common factors in M-149 and M-150 and proves
\[
\mathscr J(n)n_x^{18}n_y^{18}\gcd(n_x,g_v)^9\gcd(n_y,g_u)^9
=\mathscr E_{\mathcal A}(n)^3\gcd(n_x,x_E)^{18}\gcd(n_y,x_F)^{18}\gcd(n_z,\Delta_A)^5.
\]
Thus the diagonal residual correction is exactly the fifth power of the D-leading overlap, while two ordinary-edge corrections measure the excess normalized face-hypotenuse contents. The tempting simpler formula without those ordinary-edge factors is not established. Direct hand proof by substitution of M-149/M-150; no separate computation. Candidate-new relative to inspected sources only. This is a compatibility identity, not an E1 proof or cuboid exclusion. Full proof: [M-151](../PRODUCT_ONLY_AREA_TRIPLE_ENERGY_COMPATIBILITY_THEOREM_2026-12-11.md).

## M-150 — product-only content / area / hypotenuse triple-incidence energy

For every divisor n|h1 in the ordered M-146 product-only branch, M-150 proves the exact 81-term identity
\[
\prod_{U\in\mathcal A_9,K\in\mathcal H_9}\gcd(n,U,K)
=\gcd(n_x,x_E)^{18}\gcd(n_y,x_F)^{18}n_z^9\gcd(n_z,\Omega_A)^9\gcd(n_z,\Delta_A)^{11}.
\]
Its squareclass is [h1,z gcd(h1,z,Omega_A) gcd(h1,z,Delta_A)]; in contrast to M-149's area-only squareclass, both diagonal overlap channels survive. The 9/11 exponents distinguish A-leading and D-leading diagonal support. Hand proof; local-profile regression passed 891,760 ordinary-edge and 176,960 diagonal cases through bound 80. Candidate-new relative to inspected sources only. This is a necessary identity, not an E1 proof or cuboid exclusion. Full proof: [M-150](../PRODUCT_ONLY_CONTENT_AREA_HYPOTENUSE_TRIPLE_INCIDENCE_THEOREM_2026-12-11.md).

## M-149 — product-only content energy across the nine primitive areas

For every divisor n|h1 in the ordered M-146 product-only branch, M-149 proves the exact nine-area incidence-energy formula E_A(n)=n_x^6 n_y^6 n_z^3 gcd(n_x,g_v)^3 gcd(n_y,g_u)^3 gcd(n_z,Omega_A)^3 gcd(n_z,Delta_A)^2. The ordinary-edge factors h1,x and h1,y contribute the common-area correction; h1,z lies on q_A and distinguishes A-leading from D-leading diagonal support by exponents 3 and 2. Its squareclass is [h_{1,z} gcd(h1,Gamma) gcd(h_{1,z},Omega_A)]. Under E1, M-148 resolves h1 into the two coprime Brahmagupta roots and the root-invisible part, and M-149 applies the energy formula separately to each. Complete hand proof; companion exact local-profile regression passed 537,520 cases through bound 80. Candidate-new relative to inspected sources only. This is a branch-scoped necessary invariant, not an E1 proof or cuboid exclusion. The universal E1 obstruction remains the sole primary priority. Full proof: [M-149](../PRODUCT_ONLY_NINE_AREA_CONTENT_ENERGY_THEOREM_2026-12-11.md).

## M-148 — full one-coordinate-content E1 root allocation

M-148 proves the exact full one-coordinate-content allocation: gcd(h1,r-)=gcd(h1,d++) and gcd(h1,r+)=gcd(h1,d+- d-+); the x-, y-, and z-only pieces have separate signed-channel root placements, and the h1 part outside g is invisible to both E1 roots. It is conditional on the E1 square case and is not an E1 proof. The coordinate refinement assigns h1,x to d++/d-+, h1,y to d++/d+-, and h1,z entirely to d++; d-- receives no one-coordinate content. This composes the corrected product-only support split with the signed Gaussian square channels. Hand proof; no computation or formalization claimed. Candidate-new relative to inspected sources only. The universal E1 obstruction remains the sole primary priority. Full proof: [M-148](../PRODUCT_ONLY_FULL_H1_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md).

## M-147 — product-only one-coordinate content and E1 root allocation

In the M-146 product-only branch, the exact local valuation cases identify the one-coordinate content of z=D-G with the d_{++}-part of the physical atom q_A=gcd(A,G):
\[
h_{1,z}=\gcd(q_A,d_{++})=:q_A^{++}.
\]
Under the E1 square condition, the signed Gaussian gcd channels then place q_A^{++} wholly in the L-side coprime E1 root r_-, while the remaining q_A components on d_{+-}d_{-+} lie wholly in the R-side root r_+:
\[
q_A=q_A^{++}q_A^{+-}q_A^{-+},\qquad
q_A^{++}\mid r_-,\qquad q_A^{+-}q_A^{-+}\mid r_+.
\]
Because the roots are coprime, gcd(q_A,r_-)=h_{1,z} and gcd(q_A,r_+)=q_A^{+-}q_A^{-+}. Combining this with M-141 gives the full three-atom overlap gcd(Q,r_+r_-)=q_A Delta_B Delta_C and exact root-by-root factorizations of gcd(Q,r_+) and gcd(Q,r_-). Also z_{++}=q_A^{++}r_{++}^2. This is a three-way exact prime-power bridge between product-only support, the physical q_A atom, and E1 Gaussian root allocation. Hand proof by the complete local valuation split; the companion audit passed 6,420 exact profiles. Candidate-new relative to the inspected Peschmann/Kantharr corpus only. It is confined to the product-only branch and does not prove E1 or cuboid nonexistence. Full proof: [M-147](../PRODUCT_ONLY_QA_E1_ROOT_ALLOCATION_THEOREM_2026-12-11.md).

## M-claim verification audit (2026-12-11)

All 66 active M-claims were reviewed by status. M-80's external Lean theorem is now CI-build verified; M-108, M-109, M-110, M-113, and M-115 have been upgraded from conditional to hand-proof-in-scope. M-81's local matrix/volume arithmetic is checked, but its external Sato index/uniformization/classification remains unverified. Full disposition: [M-claim verification audit](../M_CLAIMS_VERIFICATION_AUDIT_2026-12-11.md). M-146 and M-147 were added after that 66-claim audit snapshot and are not included in its count.

## M-146 — product-only signed-channel square transfer theorem

In the product-only branch, let d_{++}=gcd(a+b,m_0+n), h_{1,z}=gcd(h_1,z), and write N_{++} for the full d_{++}-supported part of any positive integer N. The corrected local valuation table gives the exact identities z_{++}=h_{1,z}r_{++}^2 and gcd(z,d_{++})=h_{1,z}gcd(r,d_{++}), hence gcd(r,d_{++})^2 gcd(h_1,z) divides z. Since d_{--} is coprime to z,s, this also gives gcd(z,g_-)gcd(s,g_-)=h_{1,z}d_{++}. This links the one-coordinate support split to one signed Gaussian gcd channel. Hand proof by the complete local case split; companion regression passed 2,385 exact exponent cases. Candidate-new relative to inspected sources only. It is a necessary condition in the product-only branch, not a branch elimination, E1 proof, or nonexistence result. The universal master-tuple E1 obstruction remains the sole primary priority. Full proof: [M-146](../PRODUCT_ONLY_SIGNED_CHANNEL_SQUARE_TRANSFER_THEOREM_2026-12-11.md).

## M-145 — corrected E1-root incidence margins

The two row measurements recover \(\Delta_B\Delta_C\) after dividing by the balanced-prime normalizers \(\mathcal B_{BC}\) and \(\mathcal B_{M_A}\) defined in the theorem note. The body-hypotenuse column measurements remain unchanged. The former M-153 dependency is repaired by M-171. Hand proof in scope; no E1 conclusion.


## M-144 — corrected row/column cross-energy

The universal row and column identities include the balanced-prime correction vectors specified in the theorem note §2A, derived from M-171 §6. The no-overlap formulas are only the baseline. Hand proof in scope; no E1 conclusion.


## M-143 — superseded baseline cross-energy

The original formula without \(\mathcal B\) is valid only when \(\mathcal B=1\). M-171 is the universal corrected identity. The M-153 proof gap is repaired by the balanced-prime correction; the old Z-support exclusion argument is not valid and is no longer used.


## M-142 — nine-triangle area content and reduced-product theorem

For a hypothetical primitive positive perfect cuboid, let \(\mathcal A_1,\ldots,\mathcal A_9\) be the areas of the three primitive face, three primitive body-diagonal, and three primitive matching-derived Pythagorean triangles. With
\[
g_u=\gcd(u,AC/u^2),\quad g_v=\gcd(v,AB/v^2),\quad
g_e=\gcd(e,BC/e^2),\quad \Gamma=g_ug_vg_e/2,
\]
the exact common gcd of all nine areas is \(\Gamma\). Writing \(P=uveq_Aq_Bq_C\) and \(W=A^3B^3C^3D/(32P^3)\), one has \(\Gamma^4\mid W\), \(\Gamma\mid2DEFG\), and
\[
\prod_{j=1}^9(\mathcal A_j/\Gamma)
=\frac{2DEFG}{\Gamma}(W/\Gamma^4)^2.
\]
The proof is primewise: ordinary-edge support gives the residual overlap \(\min(h,|r-s|)\), diagonal/singleton support gives zero common area content, and the 2-adic valuation is \(\min(v_2(e),|v_2(B)-v_2(C)|)-1\). This is a complete hand proof and a candidate-new synthesis relative to the inspected literature. It complements the nine-hypotenuse gcd-energy spectrum by measuring common content on the area side. It does not eliminate a cuboid stratum, prove E1, or prove nonexistence. **The universal E1 obstruction remains the sole primary research priority.** Full proof: [M-142](../NINE_TRIANGLE_AREA_CONTENT_AND_REDUCED_PRODUCT_THEOREM_2026-12-11.md).

## M-141 — E1 square-root allocation of face/body overlap and Smith resonance

For a hypothetical primitive perfect cuboid, write \(R/H=r_+^2\), \(L/H=r_-^2\), \(H=q_Bq_C\), with \(\gcd(r_+,r_-)=1\), and \(\Delta_X=\gcd(q_X,T)\), \(T=D/(q_Aq_Bq_C)\). Then
\[
\gcd(q_B,r_+r_-)=\Delta_B,\qquad
\gcd(q_C,r_+r_-)=\Delta_C,
\]
so the q_B/q_C part \(\Delta_B\Delta_C\) of the nine-hypotenuse diagonal overlap is split coprimely between the two E1 square roots. For the M-128 resonance divisor \(J\), every \(p\mid J\) on \(q_X\) has \(v_p(D)\ge2v_p(q_X)\); hence the full \(p\)-power of \(q_X\) lies in exactly one of \(r_+,r_-\), with the side selected by the M-54 local orientation. M-140's energy spectrum rewrites with its diagonal overlap as \(\Delta=\Delta_A\gcd(H,r_+r_-)\), so the q_B/q_C part of the 2-, 3-, and 4-fold energies is exactly the common-content divisor visible in the E1 roots. Exact hand proof; targeted primary-source inspection of Peschmann's Theorem 2.2/Corollary 2.3 in arXiv:2604.28072, Lemma 4.13/Conjecture E1 in arXiv:2605.00573, and Cipollini's master-tuple reduction in arXiv:2609.14526 did not locate this atomwise square-root/Smith allocation. Candidate-new synthesis only. This is a supporting cross-network result; the single primary target remains the universal E1 obstruction. It does not prove E1 or nonexistence. Full proof: [M-141](../E1_SMITH_RESONANCE_SQUARE_ROOT_ALLOCATION_THEOREM_2026-12-11.md).

## M-140 — complete higher gcd-energy spectrum of the nine primitive hypotenuses

For the nine indexed primitive face/body/matching hypotenuses, let \(\mathfrak G_k\) be the product of the gcds over all \(k\)-subsets of positions, \(R=\gcd(h_A,h_B,h_C)\), and \(\Delta=\gcd(Q,T)\). The exact spectrum is
\[
(\mathfrak G_1,\ldots,\mathfrak G_9)
=\bigl((DZ)^3,(DZ)^3R^4\Delta,DZ R^8\Delta^2,R^5\Delta,R,1,1,1,1\bigr).
\]
In particular \(\mathfrak G_3/(DZ)=(R^4\Delta)^2\), every six hypotenuses have gcd 1, and the four-/five-fold gcd energies isolate the two coprime content channels. Exact hand proof by primewise composition of M-121/M-139 and M-123/M-124. Targeted primary-source review of Peschmann, Korec, Colman, Roberts/Plick, and AMRAL did not locate this all-level spectrum; candidate-new synthesis only, not an absolute priority certificate. It does not prove E1 or cuboid nonexistence. Full proof: [M-140](../NINE_TRIANGLE_HIGHER_GCD_ENERGY_SPECTRUM_THEOREM_2026-12-11.md).

## M-139 — nine-triangle valuation trichotomy and cube-LCM law

For every hypothetical primitive perfect cuboid, the nine primitive face/body/matching hypotenuses have a complete primewise support classification. A prime dividing (D) occupies exactly 3 or 4 entries, with the diagonal-atom valuation rule of M-121. A prime dividing (Z=x_Ex_Fx_G) occupies exactly 3 or 5 entries: because (gcd(x_E,x_F,x_G)=1), it divides exactly one or two x-coordinates, and the face/matching valuation vector is forced. In every case the sum of the nine valuations is three times their maximum. Consequently
[
operatorname{lcm}(mathcal H_9)=DZ,qquad
prod_{Kinmathcal H_9}K=operatorname{lcm}(mathcal H_9)^3.
]
M-121 already gave the product and D-prime allocation; M-139 completes the previously unclassified Z-prime allocation using M-124. Exact hand proof; candidate-new synthesis relative to targeted primary-source checks of Plick, Roberts, Korec, Colman, and AMRAL, not an absolute priority certificate. This is a strict structural theorem, not an E1 proof or cuboid nonexistence result. Full proof: [M-139](../NINE_TRIANGLE_VALUATION_TRICHOTOMY_AND_CUBE_LCM_THEOREM_2026-12-11.md).

## M-138 — universal two-adic synchronization of the diagonal gcd atoms

For every hypothetical primitive perfect cuboid, there is one σ∈{1,5} such that
\[
(q_A,q_B,q_C)\equiv(\sigma,\sigma\chi(v_2(C)),\sigma\chi(v_2(B)))\pmod8,
\]
where \(\chi(k)=5\) for \(k=2\) and \(1\) for \(k\ge3\). Thus all three diagonal atoms have the same residue unless one even edge has valuation exactly 2; in that case the atom opposite that edge is the unique one with the opposite residue. In particular, the E1 common content \(H=q_Bq_C\) is always 5 mod 8 iff \(\min(v_2(B),v_2(C))=2\), and otherwise 1 mod 8. The proof composes M-133/M-135 with all three primitive face triangles, recovers M-137 on the singular stratum, and gives a new E1 residue refinement. Exact hand proof; candidate novel synthesis relative to primary-source checks of Korec (1992), Roberts (2010), Plick (2017), and AMRAL (2026), not an absolute priority certificate. It does not prove E1 or cuboid nonexistence. Full proof: [M-138](../UNIVERSAL_TWO_ADIC_DIAGONAL_ATOM_SYNCHRONIZATION_THEOREM_2026-12-11.md).

## M-137 — singular matching/face core diagonal-atom residues modulo 8

In every hypothetical primitive perfect cuboid whose matching/face gcd matrix is singular, \(q_A\equiv1\pmod8\), \(q_C\equiv5\pmod8\) exactly when \(v_2(B)=2\), and \(q_B\equiv5\pmod8\) exactly when \(v_2(C)=2\). Thus the two latter atoms are never both 5 mod 8. This is the atom-level pullback of M-133/M-134 through the three primitive face triangles; it is a universal necessary condition, not an elimination. Exact hand proof; candidate novel synthesis after primary-source checks of Roberts (2010) and Plick (2017), not an absolute priority certificate. Full proof: [M-137](../SINGULAR_MATCHING_FACE_CORE_DIAGONAL_ATOM_MOD8_THEOREM_2026-12-11.md).

## M-136 — two-adic strengthening of all-odd T-branch determinant energy

In the all-odd rank-two Kummer-T branch with q_B,q_C>1, δ₂≥3, and nonsingular C_MF, the determinant product satisfies det(C_FB)det(C_MF) ≥ 30,720 Δ_A R² if λ_A=1, and ≥706,560 Δ_A R² if λ_A>1. This improves M-132's respective constants 21,504 and 88,320. The proof combines M-135's residual mod-8 dichotomy with six-coordinate coprimality; in the λ_A=1 one-unit case the four nonunit coordinates require two even progression indices, raising the minimum index product from 84 to 120. Exact hand proof; no cuboid nonexistence or E1 conclusion. Full proof: [M-136](../TWO_ADIC_STRENGTHENING_ALL_ODD_T_DETERMINANT_ENERGY_2026-12-11.md).

## M-135 — complete two-adic residual-coordinate dichotomy

For every hypothetical primitive perfect cuboid, the normalized matching/face residual coordinates satisfy εE≡εF (mod 8), with εEεG≡5 (mod 8) when δ₂=|v₂(B)-v₂(C)|=2 and εEεG≡1 (mod 8) when δ₂≥3. Since each ε-coordinate is 1 or 5 mod 8, the only triples are (1,1,5)/(5,5,1) at gap 2 and (1,1,1)/(5,5,5) at gap at least 3. The (5,5,1) and (5,5,5) strata are automatically nonsingular for the matching/face gcd matrix. This extends M-134 from the singular case to the full cuboid class. Exact hand proof; candidate novel synthesis relative to targeted literature review, not an elimination or nonexistence result. Full proof: [M-135](../COMPLETE_TWO_ADIC_RESIDUAL_COORDINATE_DICHOTOMY_THEOREM_2026-12-11.md).

## M-134 — singular matching/face core two-adic rigidity

For every hypothetical primitive perfect cuboid, let δ₂=|v₂(B)-v₂(C)| and let εE,εF,εG be the M-124 matching/face residual coordinates. If the matching/face gcd matrix is singular, then: (i) δ₂=2 forces εE=εF=1 and εG≡5 mod 8; (ii) δ₂≥3 forces εE≡εF≡εG≡1 mod 8. In the first case εG>1 and has a prime factor 5 mod 8. The proof combines M-126's singularity criterion, M-133's 1 mod 8 overlap factors, and the mod-8 hypotenuse classes of the two matching triangles sharing the even-edge valuation gap. This is a hand-proved cross-network necessary condition, not an elimination; both singular alternatives remain open. Literature search checked Roberts (2010), Plick (2017), and AMRAL R26; the exact Smith-singularity/two-adic classification was not located, so novelty is provisional relative to the inspected corpus. Full proof: [M-134](../SINGULAR_MATCHING_FACE_CORE_TWO_ADIC_RIGIDITY_THEOREM_2026-12-11.md).

## M-132 — strengthened cross-core determinant energy in the all-odd T-branch

Assume the all-odd rank-two Kummer-T branch and q_B,q_C>1. M-131 makes Δ_B=Δ_C=1 and J=1, so C_FB is automatically nonsingular. If C_MF is singular, at least two ε-coordinates equal 1. If it is nonsingular, M-132 proves det(C_FB)det(C_MF) ≥ 21504 Δ_A R²; when λ_A>1 the stronger lower bound is 88320 Δ_A R². The improvement over M-130 excludes the formal four-index minimum 72 because its residual values 5 and 25 are not coprime; the actual pairwise-coprime index minimum is 84. The 88320 case uses the stronger fact that all residual prime factors are 1 mod 4. This is an exact branch-conditional determinant-energy theorem, not an elimination: the matching/face singular case remains open. Full proof: [M-132](../ALL_ODD_T_BRANCH_STRENGTHENED_CROSS_CORE_DETERMINANT_ENERGY_2026-12-11.md).

## M-131 — all-odd T-branch face/body Smith anti-resonance

In the all-odd rank-two Kummer-T branch, every prime p|H=q_Bq_C also divides N=sf(ABCD/2). The M-25 unique-nonunit theorem and M-82 qB/qC refinement force v_p(D)=v_p(q_X), so gcd(H,T)=1, Δ_B=Δ_C=1, and λ_B=q_B, λ_C=q_C. Consequently gcd(H,δ_FB)=1 and the M-128 resonance divisor J=gcd(H,δ_FB,δ_MF) equals 1. The result needs no E1-square assumption and makes the face/body Smith matrix nonsingular whenever q_B,q_C>1. It is a branch-specific compatibility theorem, not an elimination of the all-odd T branch or a proof of cuboid nonexistence. Candidate novelty is provisional after primary-source checks of Peschmann and Cipollini. Full proof: [ALL_ODD_T_BRANCH_FACE_BODY_SMITH_ANTIRESONANCE_THEOREM_2026-12-11.md](../ALL_ODD_T_BRANCH_FACE_BODY_SMITH_ANTIRESONANCE_THEOREM_2026-12-11.md).

## M-130 — dual Smith cross-core determinant-energy theorem

Assuming both M-126 cross-network gcd matrices are nonsingular, the joint six-coordinate coprimality and the fact that every residual coordinate has only prime factors \(1\bmod4\) give \(\Phi_{FB}\Phi_{MF}\ge6144J^4,18432J^4,46080J^4\) according as \(J\equiv0,1,2\pmod3\). Hence the determinant product is at least \(c_J\Delta R^2J^4\ge c_JR^2J^5\), with the same three constants. This is a hand-proved joint determinant-energy theorem, conditional on nonsingularity; it does not force nonsingularity, E1, or cuboid nonexistence. Novelty is provisional relative to the inspected Peschmann, Korec, Colman, and Wongpradit–Sangwisut sources. Full proof: [DUAL_SMITH_CROSS_CORE_DETERMINANT_ENERGY_THEOREM_2026-12-11.md](../DUAL_SMITH_CROSS_CORE_DETERMINANT_ENERGY_THEOREM_2026-12-11.md).

## M-129 — resonance-amplified Smith determinant gap

If \(J=\gcd(q_Bq_C,\delta_{FB},\delta_{MF})>1\), then \(J\) is odd and all six M-127 residual coordinates are \(1\bmod4J\). Pairwise coprimality sharpens each residual-core determinant cubic: it is zero if at least two coordinates equal 1, at least \(32J^2\) if exactly one equals 1, and at least \(768J^3+176J^2\) if none equals 1. These bounds are sharp in the abstract progression class; cuboid realization is not asserted. The face/body and matching/face determinants inherit the bounds with their natural scale factors. This is a hand-proved quantitative refinement of M-127/M-128, not an obstruction: it does not force \(J>1\), nonsingularity, E1, or cuboid nonexistence. Candidate novelty is provisional relative to the inspected Peschmann, Korec, Colman, and Wongpradit–Sangwisut literature. Full proof and literature boundary: [RESONANCE_AMPLIFIED_SMITH_DETERMINANT_GAP_THEOREM_2026-12-11.md](../RESONANCE_AMPLIFIED_SMITH_DETERMINANT_GAP_THEOREM_2026-12-11.md).


# Research status — canonical snapshot

## M-171 — corrected cross-network energy

The M-153/M-154 balanced ordinary-edge overlap has now been incorporated rather than assumed away. For each prime shared by \((v,x_E)\), \((u,x_F)\), or \((e,x_G)\), with valuations \(c,\alpha\), the nine-area valuation vector is \((0,c,c,c,c,c+\alpha,0,0,2c)\), and exactly three hypotenuses have valuation \(\alpha\). This contributes \(12\min(c,\alpha)+3\alpha+3\min(2c,\alpha)\) to the 81-entry cross-gcd product. Thus the corrected universal formula is \(\mathscr C=D^9\Omega^9\Delta^4Z^3R^4\mathcal B\), with \(\mathcal B=\prod p^{12\min(c_p,\alpha_p)+3\min(2c_p,\alpha_p)}\). M-143's earlier formula is its \(\mathcal B=1\) special case; M-144's row/column factors now include the corrections in M-171 §6. The squareclass correction is nontrivial exactly at balanced primes with odd \(\alpha_p\le2c_p\). The hand proof and targeted negative literature search are recorded in [M-171](../CORRECTED_NINE_TRIANGLE_AREA_HYPOTENUSE_CROSS_GCD_ENERGY_THEOREM_2026-12-11.md). This repairs the aggregate identity; it does not decide whether such primes occur globally on a hypothetical perfect cuboid, and does not prove E1 or nonexistence.


## M-127 — residual-core Smith form and determinant-gap theorem

The M-126 face/body and matching/face residual cores have exact Smith forms \(\operatorname{diag}(1,\delta,\Phi/\delta)\), where \(\delta\) is the gcd of the three residual-coordinate differences. The six residual coordinates are all \(1\bmod4\), because their prime factors divide primitive Pythagorean hypotenuses; hence \(\delta\) is a multiple of 4 and \(\delta^2\mid\Phi\). This sharpens the M-126 determinant gap: each normalized determinant is zero, at least 32 if exactly one residual coordinate is 1, and at least 944 if none is 1. The abstract lower bounds are attained by \((1,5,9)\) and \((5,9,13)\); cuboid realization of those triples is not claimed. This is a hand-proved strict refinement of M-126 and a candidate novel cuboid-specific Smith-form synthesis relative to the inspected literature, not a support elimination, E1 proof, or nonexistence result. Full proof and prior-art boundary: [NINE_TRIANGLE_RESIDUAL_CORE_SMITH_FORM_AND_DETERMINANT_GAP_THEOREM_2026-12-11.md](../NINE_TRIANGLE_RESIDUAL_CORE_SMITH_FORM_AND_DETERMINANT_GAP_THEOREM_2026-12-11.md).



## M-126 — cross-network gcd-matrix determinant theorem

The M-123 face/body matrix and M-124 matching/face matrix have exact determinant factorizations through the same cubic \(\Phi(r,s,t)=1-rs-rt-st+2rst\). For \(\Delta_X=\gcd(q_X,T)\), \(\Delta=\gcd(Q,T)\), and \(\lambda_X=q_X/\Delta_X\),
\[
\det C_{FB}=\Delta\Phi(\lambda_A,\lambda_B,\lambda_C).
\]
For \(r_{EF}=\gcd(x_E,x_F)\), etc., \(R=r_{EF}r_{EG}r_{FG}\), and residuals \(\epsilon_E=x_E/(r_{EF}r_{EG})\), \(\epsilon_F=x_F/(r_{EF}r_{FG})\), \(\epsilon_G=x_G/(r_{EG}r_{FG})\),
\[
\det C_{MF}=R^2\Phi(\epsilon_E,\epsilon_F,\epsilon_G).
\]
All six residual parameters in the two triples are positive odd integers; each triple is pairwise coprime. The cubic is nonnegative, divisible by 4 on odd inputs, and vanishes exactly when at least two inputs equal 1. Thus the face/body matrix is singular exactly when at least two \(q_X\mid T\); the matching/face matrix is singular exactly when at least two residual \(\epsilon\)-coordinates equal 1. Both determinants are nonnegative and divisible by their respective scale factor times 4; each normalized determinant is either zero or at least 8, and is at least 140 if none of its three residual coordinates is 1. This is a hand-proved determinant refinement of M-123/M-124 and complements the M-125 all-36-pair gcd energy. General gcd-matrix determinant theory is prior art; novelty is only the exact simultaneous cuboid cross-network factorizations, provisional relative to inspected literature. No E1 or nonexistence result follows. Full proof and literature boundary: [NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md](../NINE_TRIANGLE_CROSS_GCD_MATRIX_DETERMINANT_THEOREM_2026-12-11.md).


## M-125 — nine-triangle 36-pair gcd-energy identity (2026-12-11)

For the nine primitive hypotenuses from the three face, three body, and three matching-derived Pythagorean networks, let \(\mathfrak G_9\) be the product of their 36 unordered pairwise gcds. The exact identity is
\[
\mathfrak G_9=(DZ)^3R^4\gcd(Q,T),
\]
where \(Q=q_Aq_Bq_C\), \(T=D/Q\), \(Z=x_Ex_Fx_G\), and \(R=\gcd(h_A,h_B,h_C)=\gcd(x_E,x_F)\gcd(x_E,x_G)\gcd(x_F,x_G)\). Equivalently, after dividing by the product \((DZ)^3\) of all nine hypotenuses, the normalized pairwise-gcd product is a fourth power times \(\gcd(Q,T)\); its squarefree kernel is exactly \(\operatorname{sf}(\gcd(Q,T))\). The proof partitions the 36 pairs into the three within-network blocks and the three cross-network blocks, using M-123 and M-124; the matching/body block contributes 1. This is a new candidate aggregate cross-network invariant relative to the primary sources inspected, but is a synthesis of established component gcd matrices, not an independent obstruction. It does not prove E1, force \(T\) square, or rule out a cuboid. Full proof and literature boundary: [NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md](../NINE_TRIANGLE_36_PAIR_GCD_ENERGY_THEOREM_2026-12-11.md).

## Matching/face cross-network gcd theorem (M-124, 2026-12-11)

Added MATCHING_FACE_HYPOTENUSE_GCD_MATRIX_2026-12-11.md. Write x_E=E/(vq_C), x_F=F/(uq_B), x_G=G/(eq_A), so the primitive matching hypotenuses are x_Ex_F, x_Ex_G, x_Fx_G and the primitive face hypotenuses are q_Ax_G, q_Bx_F, q_Cx_E. The proof shows gcd(x_E,x_F,x_G)=1; hence r_EF=gcd(x_E,x_F), r_EG=gcd(x_E,x_G), r_FG=gcd(x_F,x_G) are pairwise coprime. Writing R=r_EF r_EG r_FG, one has the intrinsic identity R=gcd(h_A,h_B,h_C). The exact matching-row/face-column gcd matrix is [[R/r_EF,x_F,x_E],[x_G,R/r_EG,x_E],[x_G,x_F,R/r_FG]]. Its diagonal product is R^2 and its full nine-entry product is (ZR)^2. Combined with M-123 and M-116/M-117, this completes all three cross-network 3x3 gcd blocks among face, body, and matching hypotenuses. Candidate novel exact synthesis relative to targeted literature review; no nonexistence consequence.


## Latest face/body gcd-matrix theorem (M-123, 2026-12-11)

Added NINE_FACE_BODY_HYPOTENUSE_GCD_MATRIX_2026-12-11.md. For primitive face hypotenuses F_X and primitive body hypotenuses H_Y, the exact 3x3 matrix is [[gcd(q_A,T),q_A,q_A],[q_B,gcd(q_B,T),q_B],[q_C,q_C,gcd(q_C,T)]], where Q=q_Aq_Bq_C and T=D/Q. Thus every off-diagonal cross-gcd in row X is q_X, while the diagonal entry is gcd(q_X,T). The matrix product is Q^2 gcd(Q,T). Its p-adic row identifies singleton-D support versus diagonal-atom support, identifies the edge endpoint X, and distinguishes whether D or X is valuation-leading. It also yields the aggregate identity gcd(F_AF_BF_C,H_AH_BH_C)=Q, so after removing Q the total face-hypotenuse product and total body-hypotenuse product are coprime. This theorem requires only a hypothetical primitive perfect cuboid, not E1. It is a candidate novel cross-network gcd synthesis relative to targeted literature checks, not a nonexistence result.


## Latest E1/face/body cross-network theorem (M-122, 2026-12-11)

Added NINE_TRIANGLE_E1_FACE_BODY_VALUATION_BRIDGE_2026-12-11.md. Under the master-square and E1-square conditions, the normalized exclusive E1 gcd channel gcd(S,U1U2)/g is exactly q_A=gcd(D,G/e), while the common parameter-product channel gcd(S,abmn) is exactly q_Bq_C=gcd(D,(F/u)(E/v)). Primewise on q_X, the E1 channel and corresponding face primitive hypotenuse both carry min(v_p(X),v_p(D)); the own body hypotenuse carries the complementary max(v_p(D)-v_p(X),0). This is an exact geometric interpretation of the E1 gcd channels, not an E1 proof or nonexistence result. The theorem also corrects the q_A master-gcd oversight in the earlier M-120 draft.


## Latest nine-triangle synthesis (M-121, 2026-12-11)

Added NINE_TRIANGLE_CUBIC_HYPOTENUSE_LAW_2026-12-11.md. Across the three primitive face, three body-diagonal, and three matching-derived triangles, the product of all nine primitive hypotenuses is exactly (DZ)^3, where Z is the M-116 matching square root and gcd(D,Z)=1. Primewise, every odd p|D is absent from the matching block; on singleton-D support it occurs in all three body hypotenuses, while on a diagonal atom XD it occurs in exactly one face hypotenuse and two or three body hypotenuses. The face valuation min(v_p(X),v_p(D)) exactly complements the X-body valuation max(v_p(D)-v_p(X),0), giving total exponent 3v_p(D). This is a proved synthesis/valuation theorem, not a nonexistence result; the novelty assessment is provisional relative to a targeted literature review.

## Latest E1/body-diagonal continuation (2026-12-11)

Added `E1_BODY_COMMON_CONTENT_VALUATION_INTERFACE_2026-12-11.md`, an exact boundary note connecting the E1 common content H=q_Bq_C and root gcd channels to M-117's residual body-hypotenuse gcd T=D/(q_Aq_Bq_C). It records the primewise formula for v_p(T): singleton-D support contributes v_p(D); diagonal support XD contributes max(v_p(D)-v_p(X),0); all other support types contribute zero. It also makes explicit that the current E1 square-factor and gcd identities do not determine the parity of these valuation gaps. The next genuine target is simultaneous three-body Gaussian gluing at primes where D is the valuation-leading endpoint. This is a research boundary/crosswalk, not a new obstruction: no claim that T is square, E1 is proved, or perfect cuboid nonexistence follows.

## Latest cross-model theorem: four-star/Gaussian activation (M-117)

Added M-117, an exact branch-independent theorem mapping the four vertex-star prime valuations to the active subset of the three primitive Gaussian body-triangle representations. The star decoder recovers the physical support and valuation leader; the active mask is empty for singleton A/B/C and ordinary-edge support, full for singleton D, and on diagonal edge XD consists of the two non-X body triangles plus alpha_X precisely when D is the leader. It also determines the exact total Gaussian exponent 2v_p(D/q_X), while leaving the conjugate orientation bit unresolved. On diagonal atoms, the two guaranteed active body orientations are exactly those appearing in the existing signed torsion-character formulas. Literature search found no exact statement of this cross-model activation dictionary; standard Gaussian UFD and individual Pythagorean-triangle ingredients are prior art. This is a repository-level candidate novelty, not an external priority certificate and not a nonexistence result. Full proof: FOUR_STAR_GAUSSIAN_ACTIVATION_THEOREM_2026-12-10.md.


## Sweeping research-tool literature crosswalk (2026-12-10)

A broad tool-family literature sweep has been integrated. The general methods in the repository—Gaussian UFD/orientation, one-triangle Pythagorean group laws, 2-descent/Kummer covers, Mordell–Weil sieves, Chabauty, p-adic heights, F2 linear algebra, symmetry representations, polynomial root sieves, and certified computation—are established. Direct cuboid prior art includes Peschmann/Cipollini master-tuple and fiber methods, Stoll–Testa and Freitag–Salvati Manni global surface geometry, Sharipov/Asiryan polynomial reductions, and the Gaussian common-hypotenuse search compared in the new report. Candidate repository-specific work is in exact physical-atom dictionaries and six-triangle compatibility maps, not in the underlying generic methods. See [RESEARCH_TOOL_LITERATURE_REUSE_CROSSWALK_2026-12-10.md](../RESEARCH_TOOL_LITERATURE_REUSE_CROSSWALK_2026-12-10.md), the [research-tool atlas](../RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md), and the [implementation supplement](../RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md). This is not an exhaustive priority search.


## Repository-wide research-tool literature atlas (2026-12-10)

Completed a broad prior-art map of the repository's method families, beyond the global constraints. The master tuple/E1 and Gaussian gcd architecture, individual Pythagorean-triple prime orientations, elliptic/Kummer/descent methods, genus-three/genus-five curves, global cuboid (X(8))/K3 geometry, Sharipov polynomial reductions, finite-fiber sieves, and Lean formalization all have substantial external antecedents. The main candidate repository-specific work is in the exact six-physical-atom coordinate dictionaries, F2 visibility decoders, coupled six-triangle Gaussian gluing, and atom-to-torsion/Kummer/E1 cross-model maps. See [RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md](../RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md). This is a bounded search and not a novelty certificate.


## Global-constraint literature audit (2026-12-10)

Completed a targeted primary-source review of the active global constraints M-75, M-80, M-83, and M-106–M-115. Korec (1992) and Plick (2017) are explicit prior art for the body-diagonal prime-power exclusion and seven-segment 5-adic budget, respectively; Peschmann (2026) is prior art for the master-tuple/E1 norm and Gaussian gcd architecture. The normalized-leg K4 valuation-star statements have no exact match in the sources reviewed, but M-107/M-112/M-114 are derived from M-83 and M-113/M-115 are short compositions, not independent discoveries. See [GLOBAL_CONSTRAINTS_LITERATURE_AUDIT_2026-12-10.md](../GLOBAL_CONSTRAINTS_LITERATURE_AUDIT_2026-12-10.md). The audit is not an exhaustive proof of novelty.


## Latest common-core constraint (2026-12-10)

M-115: at least five distinct odd primes divide all four vertex-star products \(Q_A,Q_B,Q_C,Q_D\) simultaneously:
\[
N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D),\qquad \omega(N_{\rm odd})\ge5.
\]
This composes M-110's five-prime lower bound with M-114's branch-independent four-star divisibility. It is a new global transport of the existing prime bound to four aggregate triangle-leg products, not a stronger lower bound on \(\omega(N_{\rm odd})\) and not a nonexistence result. See [FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md](../FIVE_PRIME_COMMON_CORE_FOUR_STAR_CONSTRAINT_2026-12-10.md).

## Latest E1 continuation (2026-12-10)

The M-45 product-and-sum form gives the exact necessary local conditions \(N\equiv1\pmod8\) and \((N/p)=1\) for every odd \(p\mid M\), where \(N=W_1W_2/(q_Bq_C)\), \(M=2abmn/(q_Bq_C)\). The universal claim that some \(p\mid M\) must violate these conditions is false. A five-prime normalized-factor screen \(\{3,5,7,11,17\}\) was also disproved by a Master-Hit at parameter bound 300. A nine-prime screen \(\{3,5,7,11,13,17,19,23,29\}\) covers all 2,026 Master-Hits through parameter bound 500, but this remains finite evidence only.

A hand construction shows that no fixed finite set of congruence conditions can alone prove the E1 obstruction: for any modulus \(q\), suitable \(K,t\) and \((a,b,m,n)=(2^tK,1,2^tK,1)\) give \(q_B=q_C=1\), master norm \(2(VU)^2\equiv0\pmod q\), and \(R_0,L_0\equiv1\pmod q\), although the master norm is not an integer square. Thus the missing lemma must exploit the exact integral Master-Hit equation, not merely local residue conditions. Full analysis and audits: E1_PARAMETER_PRODUCT_QUADRATIC_RESIDUE_OBSTRUCTION_2026-12-10.md, e1_fixed_prime_screen.cpp, and e1_parameter_product_quadratic_residue_audit.py.

**Snapshot branch:** `main`  
**Indexed snapshot commit:** recorded in `research/repository_index.json` (the index excludes itself).
**Status:** the perfect-cuboid problem remains open. No repository result proves unrestricted nonexistence.

This file is the current status authority. The chronological `RESEARCH_HANDOFF_2026-12-09.md`, older strategy memos, and research notes are supporting records; where their "next task" statements conflict, use this page and `RESEARCH_PROTOCOL.md`.

## Latest global constraint (2026-12-10)

Added M-113, the five-prime star-concentration synthesis. Conditional on M-110 (hence on the external M-80 edge-prime theorem and Korec 1992, Theorem 5.1), at least one of the four valuation-leader factors \(N_X\) contains at least two distinct odd primes. The global star-divisor identities then identify that exact factor as \(\gcd(N_{\rm odd},L_{XY},L_{XZ})=N_X\) for every pair of distinct edges incident to \(X\), while it is coprime to all three normalized legs on the complementary triangle. This is a conditional pigeonhole corollary and cross-coordinate synthesis, not a nonexistence theorem or a claim of literature priority. See [FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md](../FIVE_PRIME_STAR_CONCENTRATION_2026-12-10.md).

## Latest global valuation decoder (2026-12-10)

Added M-114, the four-star product valuation constraint. For each odd prime \(p\mid N_{\rm odd}\), form the four products \(Q_X\) of the three normalized matching-triangle legs incident to each vertex. Their four valuations are exactly \((3r,r,r,r)\) for singleton support at the leader \(X\), or \((3r-s,r+s,r-s,r-s)\) for an atom-supported prime with leader \(X\) and other endpoint \(Y\). Thus the largest coordinate identifies the leader, the second level identifies the physical atom endpoint, and the valuation levels recover both endpoint valuations. This is a four-coordinate compression of M-83 that retains the full local state. Every one of the four valuations is positive odd, yielding the simultaneous global divisibility \(N_{\rm odd}\mid\gcd(Q_A,Q_B,Q_C,Q_D)\). It is a necessary condition, not a contradiction. The universal proof is in [FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md](../FOUR_STAR_PRODUCT_VALUATION_CONSTRAINT_2026-12-10.md); the audit passes all 800 admissible local valuation states through endpoint valuation 16.

## M-theorem consolidation (2026-12-10)

The active M-claim database has been reduced from 54 original component claims to 7 overarching theorem families, M-75–M-81. This is lossless consolidation: old IDs M-01–M-54 are assigned exactly once through two archived intermediate family layers; all original and intermediate registries are preserved in dated archive JSON files. No supporting note or audit script was deleted or renamed. Read [M_THEOREM_CONSOLIDATION_2026-12-10.md](../M_THEOREM_CONSOLIDATION_2026-12-10.md) for the unified prime-local architecture, theorem statements, scopes, non-results, and next questions.

**Central structural chain:** physical atom/master-tuple support → torsion index/magnitude/sign and sparse genus-five Kummer state → Gaussian triangle network and signed channels → E1 common content and residual square conditions. The F2 results form one observation/decoder system; the Gaussian triangle network glues physical and master coordinates. This consolidation does not prove E1 or solve the perfect-cuboid problem. The q_A channel selection is understood, while q_B/q_C residual square orientation remains open.

## Crossed visibility synthesis (2026-12-10)

Added `CROSSED_VISIBILITY_PRIME_SUPPORT_KUMMER_E1_2026-12-10.md`, a full prime-stratum table composing the physical six-atom decoder, the sparse genus-five sum-K4 Kummer map, the master-g split, and the E1/Gaussian exclusive/common/invisible layers. It makes explicit that Kummer visibility and E1 visibility are different: singleton B can be Kummer-visible but E1-invisible, while singleton A and the master-internal part of u are E1-exclusive with zero sum-Kummer parity. The atom v splits into master-internal t1-primes and master-external t2-primes even though both have the same potential BE Kummer edge. This is a cross-coordinate synthesis, not a new obstruction. The simultaneous three-Gaussian-representation compatibility and the qB/qC residual selector remain open.

## Kummer–E1 common-content parity synchronization (2026-12-10)

A new exact cross-family corollary composes M-28/M-30–M-31 with M-44/M-48/M-53. On q_B support, the genus-five BD edge bit equals v_p(q_B)=v_p(H) mod 2; on q_C support, the ED edge bit equals v_p(q_C)=v_p(H) mod 2. If the E1 square condition R/H and L/H are both squares, then v_p(R),v_p(L) have exactly that same parity. Without the square condition, v_p(R/H) and v_p(L/H) are the two explicit defect bits. The result links Kummer visibility, common E1 content, and the conjugate/direct Gaussian composition choice without resolving the residual unit selector. It is a corollary inside M-78/M-79, not a new obstruction. See `KUMMER_E1_COMMON_CONTENT_PARITY_SYNCHRONIZATION_2026-12-10.md`.
## Literature and novelty audit (2026-12-10)

A primary-source literature comparison has been added in NOVELTY_ASSESSMENT_M75_M81_2026-12-10.md. It distinguishes known ingredients from candidate-new cross-coordinate connections. Important prior art: Paulsen–West and Asiryan for the congruent-number/derived-triangle route; Peschmann for master tuples, f1/E1, Gaussian gcd channels; Cipollini for the genus-five master-fibre curve, four elliptic quotients, correlated halves and Kummer parity; Wongpradit–Sangwisut for Gaussian Pythagorean composition; Stoll–Testa and Horie–Yamauchi for global cuboid-surface/Picard geometry. The physical atom-to-master/E1 and atom-to-Cipollini local Kummer maps remain candidate novelty, not established priority. The literature search was targeted, not exhaustive.

## Latest literature and organization update (2026-12-09)

Added a stable architecture/preservation protocol (`RESEARCH_ARCHITECTURE.md`) without moving existing files. Added a literature supplement on Paulsen–West's three-Heron-angle congruent-number condition, Tou's elliptic parameterization of rational cuboids, and adjacent parallelepiped work by MacLeod, Sawyer–Reiter, and Sokolowsky et al. Five source records were added. Key next bridge: identify whether the Paulsen–West common congruent number equals our N and translate their rank-one exclusion into the three Beauville character classes. Keep rational cuboids, perfect cuboids, semi-perfect variants, and parallelepipeds separate.

## Latest literature-driven geometry update (2026-12-09)

A new bibliography-mining pass added the Stoll–Testa Picard/Galois/K3/fibration results, the Bruin–Thomas–Várilly-Alvarado and García-Fritz–Urzúa low-genus curve bounds, the level-8 modular interpretation, and the Bremner/Colman/Narumiya–Shiga antecedents. See `DEEP_LITERATURE_CONNECTIONS_MODULAR_PICARD_K3_2026-12-09.md`. The most actionable new geometric target is to compare our branch-count covers and rational pencils against Stoll–Testa's 11 genus-5 fibrations, 15 elliptic fibrations on the Euler-brick K3 quotient, and exceptional-divisor intersection bounds. The new sources are literature records, not new theorem claims.

## Latest literature integration (2026-12-10)

Added a primary-source crosswalk for the Beauville/X(8)/Gaussian-character keywords. Read the Stoll–Testa accepted manuscript (including §4's explicit X(8) quotient), Freitag–Salvati Manni's theta-function paper, Beauville's product-quotient note, the full Bruin–Thomas–Várilly-Alvarado and García-Fritz–Urzúa symmetric-differential papers, and Ramsden–Sharipov's 2-/3-descent manuscript. Inspected the relevant yachi Lean files at commit fa9f1abf44db835b54667120a3c545a7eb2c30e7; not locally rebuilt. Integrated these into research/sources.json (now 109 records), the expanded bibliography, the literature archive matrix, README, and file catalog. Detailed synthesis: LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md.

The central exact connection is that Stoll–Testa's global cuboid surface is a quotient of X(8)×X(8) over Q(i), while the yachi Gaussian identities give three twist square classes 2ξ, ξ²−1, ξ²+1. The repository's derived-triangle gcds are uvq_Bq_C, veq_Aq_C, ueq_Aq_B in the six physical atom coordinates; their F2 character matrix has rank two and sum zero. This is a two-dimensional projection of the six-atom vector, not a replacement for the M-22 six-observation decoder. Cipollini's genus-five master-tuple fibre remains a distinct curve; no map to X(8) is known.

Followed the Picard-modular references to Uludağ (2004), Holzapfel–Petkova (2013), and Bakker–Tsimerman (2018); read their primary manuscripts. Sato's index-24 subgroup ΓP is the same Gaussian Picard subgroup as Holzapfel–Petkova's Uludağ subgroup Γ'. Its level-four subgroup Λ has quotient (Z/2)^6, matching the cuboid surface's sign deck group, and the full quotient gives the same exact extension by (Z/2)^6 and S4 as Stoll–Testa's automorphism group. Important discrepancy: Holzapfel 2004 §7 instead calls Γ/Γ(2) the binary octahedral group 2O, nonisomorphic to Z/2×S4. Sato explicitly flags the older description; the 2013 Holzapfel–Petkova computation agrees with Sato's 19-involution element-order distribution. Exact reduction-kernel conventions remain an audit item. Also read Kobayashi–Nakamura–Sakai (1989) and Stover (2011): an explicit integral Hermitian-form change of basis identifies Stover's Gaussian Picard lattice with Sato's base lattice, and Stover's χ=1/32 combined with Sato's reported index 1536 gives χ=48, matching Sato's orbifold Euler number. This conditional consistency check is recorded as M-33; it does not prove Sato's index or uniformization. The computational companion aomussi/perfect-cuboid-curves was source-inspected but not run. Detailed audit and the six-dimensional sign-character/atom-map question are in LITERATURE_CROSSLINK_BEAUVILLE_X8_GAUSSIAN_CHARACTERS_2026-12-10.md. The subgroup bridge is exact under the shared Gaussian Picard group identification; Sato's full uniformization and curve classification remain unverified.

Corrected a previous Sato manuscript audit: 92 curves lie on the singular surface (32 conics + 60 genus-one curves); adding 48 exceptional curves on the resolution gives 140. The PDF has a bibliography. The manuscript remains unverified because it is explicitly AI-generated without human understanding and has not been peer-reviewed or independently audited.

## Executive summary

There are several independent reductions, but none currently closes the global problem.

1. **Master-tuple route — strongest direct global obstruction target.** Peschmann's Theorem 2.4 is reported to parametrize every primitive Euler brick by a standard master tuple. The perfect-cuboid condition adds a second square condition. Peschmann's E1 assertion says that on every Master-Hit (i.e. when the master square condition already holds), the primitive sum of two squares for the additional space-diagonal condition can never be a square; it is explicitly a conjecture, not a theorem. Proving E1 for all master tuples would exclude every perfect cuboid. Our new gcd split makes the two square conditions more transparent but has not proved E1.
2. **Product-only route — strongest independent explicit normal form.** The Kantharr Lean project gives an exhaustive three-parameter reduction, including exclusion of the \(y^2=xz\) branch and a residual square-radicand family. Our local valuation synthesis and corrected support split constrain that family. The external Lean project has been source-inspected, not independently built in this repository.
3. **Congruent-number route — powerful global finiteness and rank constraints.** Asiryan proves rank at least two for the three points attached to a cuboid and finiteness for every fixed squarefree invariant \(N\). This does not bound \(N\), prove any fixed-\(N\) fiber empty, or settle rank three by the rank-two Kummer method.
4. **Conditional abc/Vojta route.** The user-authorized conjectures yield conditional inequalities and a Vojta non-density reduction to curves on a K3-related double cover. The exceptional curves are not classified, so this is not a finiteness or nonexistence proof.
5. **Sharipov polynomial route.** The first two intermediate irreducibility conjectures have substantial proofs; the third remains open with many factorization patterns excluded. This is complementary, not yet a complete cuboid exclusion.
6. **Common-hypotenuse (p^2q) slice — new bounded refinement.** The AMRAL seven-state reduction lists 22 open conjugation-orbits for body diagonal g=p^2q. A new exact discriminant argument in `AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md` closes seven, leaving 15. This is a genuine subcase reduction, not a proof that all p^2q diagonals are impossible.
7. **Cross-gcd trident — new structural synthesis.** The three opposite-edge/face-diagonal gcds (q_A,q_B,q_C) are pairwise coprime and supported on primes (1\bmod4). In the master tuple, (q_A\mid g) while (q_B,q_C\perp g), so the three E1 normalization gcds have pairwise gcd exactly (g). The same result gives a one-partial-coordinate rule for (x,y,z): at each prime of the odd edge, at most one product-only coordinate can have an intermediate valuation. The six gcd atoms (u,v,e,q_A,q_B,q_C) are in fact pairwise coprime and form a four-length incidence pattern. yachi's current Lean project further proves three distinct Beauville/congruent-number square classes built from four-atom subsets of these six, and proves every edge has at least three distinct prime factors, every edge has at least two odd prime factors, and the odd edge has at least three distinct odd prime factors. Their three square classes are the three nonzero elements of a two-dimensional F2-subspace of Q*/Q*², and force at least two of the six gcd atoms to have nontrivial odd squarefree part. These external Lean results were source-inspected but not rebuilt in this run. This is a structural refinement, not an E1 proof. The companion note `DERIVED_TRIANGLE_GCD_BEAUVILLE_CROSSWALK_2026-12-09.md` proves that the gcds of the three derived-triangle leg pairs are exactly the three four-atom Beauville character products. Combining this with yachi's Gaussian quarter-character theorem gives a precise 2-adic orientation rule: the odd-edge product is square, and among the two even-edge products the one attached to the larger 2-adic edge valuation is twice a square (if the valuations tie, all three are squares). This is a structural crosswalk, not a branch elimination; the external Lean source was inspected but not rebuilt.

8. **Congruent-parameter product class — new explicit crosswalk.** For the three Asiryan half-angle parameters, the exact square class is \([t_1t_2t_3]=[N]\), where \(N=\operatorname{sf}(ABCD/2)\). The proof combines the three derived Pythagorean triangles, the square product \(K_AK_BK_C=(uveq_Aq_Bq_C)^2\), and the unequal 2-adic valuations of the even edges. This makes the all-three-odd O-target Kummer product condition force \(N=1\) (then ruled out by rank zero of \(E_1\)), while the all-three-odd T-target product condition is automatic. It is a new explicit synthesis relative to the inspected Asiryan/yachi/Peschmann sources, not a global cuboid obstruction. See `CONGRUENT_PARAMETER_PRODUCT_CLASS_IDENTITY_2026-12-09.md` (claim M-13).

## Literature update — 2026-12-09

The new sweep is indexed in `LITERATURE_SWEEP_2026-12-09.md` and `research/sources.json` (87 unique source records; 60 machine-readable claims). Most important additions: Asiryan's Q2 factorization normal form for the degree-12 polynomial (54/76 patterns excluded, 22 remain); Weilun Da's Gaussian norm criterion (unreviewed preprint); AMRAL's closed 448:1073 rational slice and bounded (g\le10^{12}) search; Daiki Ando's Prym/Chabauty fixed-parameter method (finite (r=2..500) claim separate; generic-rank/no-sections and (15\mid Q) arguments have identified proof gaps); the yachi quarter-triangle Kummer formalization; Plick's peer-reviewed modulo-125 theorem forcing (5^4\mid abcdefg); and yachi's exact divisor-form equivalence, reducing the problem to a rational Pythagorean triple with (x_i^2+4) square for each entry. I also audited Solovyov's common-odd-leg divisor manuscript: its variables coincide with product-only x,y,z, but its denominator-sign inequality is reversed and its claimed fixed elliptic-curve reduction actually gives a variable curve E_u with u>1; neither the single-root formula nor the complete-splitting exclusion is established as written. The source registry corrects the third-polynomial identifier to arXiv:2611.10012. A further master-tuple synthesis is now recorded in `E1_GCD_5_ADIC_SIGNATURE_2026-12-09.md`: the known 5-divisible-edge theorem and the six-atom trident force the three E1 normalization gcds to have only 000, 010, 001, or 111 as their 5-adic support. The edge/face placement of 5 is prior art (including AMRAL B46); the E1 gcd valuation signature is a provisional new cross-program consequence, not a nonexistence proof. These leads are now represented in the claim ledger; none changes the global open status.

## Repository-wide connection atlas — 2026-12-09

`REPOSITORY_CONNECTION_ATLAS_2026-12-09.md` maps the 119-file snapshot across the six gcd atoms, master-tuple E1 normalizations, product-only valuations, derived-triangle Beauville characters, half-angle square class, Sharipov polynomial, full box surface/theta model, and conditional K3/Vojta route. It also records a direct F2 incidence-matrix calculation: the three derived-triangle character rows are the physical edge rows added to the space-diagonal row, so they add no new row-space dimension; the remaining Beauville and quarter-character information is genuinely extra arithmetic. The atlas lists new, explicitly unproved research questions and a prioritized programme. It is a synthesis, not a new global obstruction.

## Second-pass database connection — torsion-T / six atoms / Euclid factors

`TORSION_T_ATOM_EUCLID_CROSSWALK_2026-12-09.md` connects the exact-one prime allocation in the all-odd and two-odd Kummer-T branches to the six physical gcd atoms, the signed half-angle pair factors, and M-15's cross-triangle Euclid-factor square. It derives the complementary-factor identity registered as M-17. It also proves the exact physical criterion M-18: the six atoms are all six pairwise gcds of A,B,C,D, and an odd prime in an atom enters N exactly when the two corresponding length valuations differ in parity. These are cross-coordinate identities, not a global obstruction. The atom-to-half-angle-index/signed-factor incidence map remains open.

## Recommended priority

**Primary target: prove or refute E1 for all admissible Master-Hits in the complete master-tuple parametrization.** This is selected because it is a single arithmetic assertion whose truth would rule out every primitive Euler brick that could underlie a perfect cuboid. The first work item is to combine the new exact split (g_0=\delta c), (c=\gcd(a^2+b^2,mn)) (all (c)-primes are (1\bmod4)), with the four signed gcd factors, the new three-orientation cross-gcd trident, and the one-partial-coordinate rule. The three polynomial E1 normalization gcds are (gq_A,gq_B,gq_C), with pairwise gcd exactly (g), (q_A\mid g), and (q_B,q_C\perp g). Moreover, q_A is coprime to d_{--}=gcd(a-b,m_0-n), so q_A is supported only on d_{++}, d_{+-}, d_{-+}; each q_A-prime has z as its unique possible partial coordinate. For (p=5), Plick's result and pairwise coprimality imply that if (5\mid D), exactly one orientation contains 5. Then test whether the crossed-Pythagorean system forces an impossible primitive parametrization. In parallel, map the three yachi Beauville/congruent-number classes (uvq_Bq_C), (ueq_Aq_B), (veq_Aq_C) into the local rank-two Kummer table; they are pairwise distinct and each is non-(2^k)-square. Also compare the three shifted-sum products W_A,W_B,W_C from the Gaussian quarter-character theorem against the master-tuple four signed gcd factors, using the exact derived-triangle gcd crosswalk. The result is not assumed true.

**Parallel independent target: continue the product-only normal form.** Use the corrected normalization in `PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md`; never resurrect the withdrawn \(h_1=1\), \(\gcd(s,m)=1\), or old quotient claims. Integrate its \(h_1,h_0,s_0\) factors with the master-tuple gcd split.

**Supporting tracks only:**
- rank-two Kummer: local necessary conditions; O branches and rank-three remain open;
- Vojta: classify low-odd-branch-intersection curves, without assuming effectiveness of the exceptional set;
- Sharipov degree-12 polynomial: only PCP-compatible rational-root patterns matter;
- fixed-fiber computations: retain the two isolated fiber results and do not restart the completed \(m,n\le100\) census;
- common-hypotenuse/Gaussian-state: active only on the 15 remaining (p^2q) discriminant classes; cross-check the (5)-adic alternatives, but do not re-derive the external seven-state setup;
- divisor-form model: test the exact rational Pythagorean triple (x_1^2+x_2^2=x_3^2) with all (x_i^2+4) square for local or height obstructions.

On the congruent-number side, use M-13 before doing any new rank-two case split: replace every subset product condition on \(t_i\) by its complementary-subset condition using \([t_1t_2t_3]=[N]\). The all-three-odd T-target branch has only the \(\prod(1-t_i)\)-square condition left; equivalently, \((EF+AD+BC)(EG+BD+AC)(FG+CD+AB)=2s^2\), or the product of the three Euclid factors \(m_i(m_i+n_i)\) is square. The all-three-odd O-target branch is independently seen to force \(N=1\).

## What is actually established, by evidence class

| Item | Status | Scope / limitation |
|---|---|---|
| Peschmann master-tuple parametrization | External theorem reported in paper | Every primitive Euler brick; independent proof audit not completed here |
| Peschmann E1 | Conjecture | Would exclude perfect cuboids if universal; not proved |
| Peschmann + Cipollini bounded fibers | External papers report 2,040 exclusions | Only admissible fibers with \(\max(m,n)\le100\) |
| Kantharr product-only reduction | External Lean source inspected | Exhaustive reduction claimed by source; not built locally |
| Product-only valuation synthesis | Hand-derived necessary condition plus bounded regression | Does not eliminate residual branch |
| Corrected product-only support split | Hand-derived local theorem plus regression | Supersedes invalid earlier continuation |
| Asiryan rank \(\ge2\) | External theorem reported in paper | Necessary condition, not exclusion |
| Asiryan fixed-\(N\) finiteness | External theorem reported in paper | Each fixed \(N\); no global bound on \(N\) |
| Rank-two Kummer O/T results | Branch-specific hand derivations | Local necessary conditions and one branch exclusion; rank three untouched |
| abc applications | Conditional derivations | Radical upper bounds still missing |
| Vojta double-cover application | Conditional geometric reduction | Low-genus exceptional curves remain |
| Two isolated fibers (80,33), (94,93) | Proof notes and computational transcripts in repo | No global exhaustion; evidence tree is incomplete |
| Sharipov third-polynomial sieve | Exact finite computation | Necessary filter only; no global root exclusion |
| AMRAL (p^2q) seven-state frontier | New hand proof + exact SymPy checks | Seven of 22 open orbits closed; 15 remain; only this factorization slice |
| Cross-gcd trident and one-partial-coordinate principle | Hand proof + exact 120-brick census | Structural theorem for primitive Euler bricks / perfect-cuboid valuation consequence; not a contradiction |

## Critical corrections and supersessions

- **Product-only support:** `PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md` is authoritative. The earlier `PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md` contains a valid initial lemma but also a withdrawn false inference. Do not use its withdrawn continuation.
- **Rank-two coordinates:** `RANK_TWO_PARITY_AUDIT_2026-12-09.md` begins with a correction. Its old \(X_i=-Nt_i\) formulas and downstream tables are invalid. Use `RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md` and `RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md`.
- **All-odd T branch:** the three-nonzero local pattern in early §75 is superseded by §76 and the full-N denominator-allocation note. The exact-one law applies only to that rank-two parity/target branch, not all cuboids.
- **Coordinatewise T squareclasses:** the identities in §77 are dependent consequences of the curve equations and \(q=Nr^2\), not independent descent conditions.
- **Sato manuscript:** future-dated, Hexagon-hosted, and not peer-reviewed; treat as an unverified lead only.
- **Solovyov divisor manuscript:** AX-136694 is hosted on an archive that disclaims peer review. Its common-odd-leg divisor variables coincide with product-only (x,y,z), but two proof gaps were found: the denominator-sign inequality is reversed, and its claimed fixed E1 reduction actually gives a variable curve Eu with u>1. Do not rely on the selected-root formula or complete-splitting exclusion as written.
- **Artifact manifest:** the former 25-entry artifact index referenced paths absent from this branch. The old manifest is preserved in `archive/ARTIFACT_INDEX_ORPHANED_2026-12-09.json`; the root index has been reconciled to actual files.

## Standing hypotheses

The user has authorized assuming standard abc over \(\mathbb Q\) and full standard Vojta over number fields as working hypotheses. Every dependent conclusion must remain explicitly conditional. Do not infer uniform number-field abc or an effective Vojta bound.

## Start here

1. `RESEARCH_PROTOCOL.md` — workflow and evidence standards.
2. This file — current state and priorities.
3. `research/CLAIM_LEDGER.md` — claim-by-claim status.
4. `research/DEPENDENCY_MAP.md` — what would imply what.
5. `research/FILE_CATALOG.md` — where supporting material lives.
6. `research/COMPUTATION_STATUS.md` — what was actually run and what remains provisional.
7. `RESEARCH_HANDOFF_2026-12-09.md` — chronological archive only; do not treat every historical "next task" as current.


9. **Three-derived-triangle congruent-number synthesis.** The three derived Pythagorean triangles have common area \(ABCD/2\), exact leg gcds \(K_A,K_B,K_C\), and square gcd product \(K_AK_BK_C=K_0^2\). Together with the strict 2-adic gap, this proves \([t_1t_2t_3]=[N]\). In the all-odd T branch, the remaining \(\prod(1-t_i)\)-square condition is equivalently
\[
(EF+AD+BC)(EG+BD+AC)(FG+CD+AB)=2(ABCZ)^2,
\]
where \(Z^2=1+\prod_i((1+t_i)/(1-t_i))\). Integrality forces \(ABCZ\in\mathbb Z\); in primitive Euclid parameters the six-factor product has the explicit square root \(ABCZ/(2K_0)\). Consequently, for each prime, the parity vector of the three triangle-wise Euclid-factor valuations is 000, 110, 101, or 011; in particular \(\sum_i v_2(m_i)\) is even. This is a denominator/support crosswalk for the existing Kummer condition, not an independent obstruction. See M-15 and THREE_DERIVED_TRIANGLE_CONGRUENT_STRUCTURE_2026-12-09.md.


## Literature database update (2026-12-09)

The first literature pass expanded the registry to 53 source records; the second-wave pass below subsequently increased it to 87. The companion [expanded bibliography](../EXPANDED_LITERATURE_BIBLIOGRAPHY_2026-12-09.md) now includes classical parameterizations and divisibility results, the Top–Yui survey and its semi-perfect/K3 antecedents, modern search algorithms, number-field cuboids, the Stoll–Testa surface classification, and current elliptic/master-tuple/fiber methods. Peer-reviewed results, preprints, formalization repositories, bounded computations, and unverified leads remain separately labelled. The sweep corrected the Top–Yui author metadata to Jaap Top and added direct cross-program priorities. This expands the literature database; it does not change the global mathematical status: the unrestricted rational perfect-cuboid problem remains open.


## Second-wave literature update (2026-12-09)

The source registry now contains **87 distinct records** after a second pass through the full Top–Yui bibliography and primary-source chains from Leech, Spohn, Chein, and Lagrange. The new [second-wave literature sweep](../SECOND_WAVE_LITERATURE_SWEEP_2026-12-09.md) adds the classical derived-cuboid exclusion chain, historical cuboid tables, Colman's iterative parametrizations and Gaussian-integer example, Luca's perfect-square-triangle equivalence, Freitag–Salvati Manni's theta-function parametrization of the full box surface, Hartshorne–van Luijk's adjacent K3 problem, and method references for generalized Fermat curves, Kummer surfaces, K3 lattices, and elliptic-surface Mordell–Weil groups.

Important correction to the novelty map: the pairwise-product derived-cuboid operation and its Eulerian-family exclusions are classical (Spohn; Chein; Lagrange). Current novelty claims remain restricted to the project's exact gcd-atom, square-class, and Kummer refinements. The global rational perfect-cuboid problem remains open.


## New cross-program matrix result (2026-12-09)

Added `ATOM_VISIBILITY_MATRIX_2026-12-09.md` and claim M-19. The existing physical incidence matrix M has rank 3; the derived-triangle character matrix T is redundant in its row space. The product-only partial-coordinate selector P contributes two new independent dimensions, so the combined matrix has rank 5 and one-dimensional kernel generated by (0,0,1,0,1,1), the formal class [e q_B q_C]. This identifies the unique atom combination invisible to the combined physical-incidence and product-only-selector data. It is a proved F2 linear-algebra synthesis, not a valuation theorem or a cuboid obstruction. The immediate next task is to determine whether the residual class controls a half-angle signed factor or an E1 normalization valuation, beginning with primes 3 and 5. The claim ledger now has 61 claims.


**M-19 refinement:** the residual direction is killed by either even-edge E1 normalization ratio, since h_B/g=q_B or h_C/g=q_C. The odd-edge ratio q_A does not kill it. Thus [M;P;Q_B] and [M;P;Q_C] have full rank 6, while [M;P;Q_A] remains rank 5. This completes the formal incidence reconstruction but does not prove the numerical E1 condition impossible.


The residual class has exact local fingerprints: at 3 it is divisible by 3 iff 3|e; at 5 it has odd valuation iff the unique 5-atom is e,q_B,or q_C. Combined with the E1 signature, this separates the e orientation from u,v even when the three E1 gcd valuations are equal. These facts focus the unresolved atom-to-half-angle map on p=3 and p=5, but do not determine the half-angle index.


## Second-generation crosslink pass (2026-12-09)

Added SECOND_GENERATION_CROSSLINK_MATRIX_2026-12-09.md and appended explicit cross-program links to the core six-atom, congruent-parameter, E1/5-adic, product-only, Kummer-T, rank-two, K3/Vojta, AMRAL p^2q, and Sharipov finite-sieve notes. The new matrix separates exact identities, theorem inputs, necessary conditions, audits, and speculative targets. It maps the full indexed file inventory into topic clusters and pairs major scripts/data with their evidence targets. No new mathematical claim ID was added: this pass is repository synthesis and cross-referencing, not a newly proved obstruction. The central open bridge remains physical atom -> half-angle index/sign -> signed Euclid factor. The perfect-cuboid problem remains open.


## Third-generation synthesis: K4 graph model (2026-12-09)

Added `K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md`. The six pairwise gcd atoms are the six edges of (K_4) on (A,B,C,D). The physical incidence matrix is the binary vertex-edge incidence matrix; its kernel is the cycle space. Derived-triangle characters are cuts, the product-only selectors are the star at odd vertex (A), and the residual class (eq_Bq_C) is the opposite triangle (BCD). Either even-edge E1 selector detects an edge of that triangle and completes the support matrix. This explains the existing rank calculations without claiming a new cuboid obstruction. New priority: derive (or disprove) a signed weighted-edge-to-half-angle map using actual (p)-adic valuations of (t_i) and (EF\pm BC,EG\pm AC,FG\pm AB). See the new note for exact scope and questions.


## Fourth-generation matrix synthesis: opposite-edge quotient (2026-12-09)

Added OPPOSITE_EDGE_SQUARECLASS_QUOTIENT_2026-12-09.md. The six K4 atoms pair into the three opposite-edge products X=[u q_B], Y=[v q_C], Z=[e q_A]. The derived-triangle gcd/Beauville classes are exactly XY, YZ, XZ. Their 3x3 F2 map has rank 2 and diagonal kernel <(1,1,1)>: the character plane forgets one common square-class twist. This is a precise compression and a new repository-level synthesis relative to the inspected K4/visibility notes, not an absolute priority claim. M-20 records the identity. No cuboid case is eliminated. The next task is to determine whether signed p-adic gaps on opposite pairs and the common twist control the Kummer-T index/sign; this requires valuation analysis of the actual half-angle formulas, including cancellation.


**M-20 refinement:** the common twist in the opposite-edge quotient is fixed by the physical six-atom product L=[uve q_Aq_Bq_C]=XYZ. Since K_AK_BK_C=L^2, the three derived-triangle classes plus L recover X=L[K_B], Y=L[K_C], Z=L[K_A]. This does not yet recover the Kummer-T index/sign.


## Fifth-generation matrix synthesis: joint six-atom reconstruction (2026-12-09)

Added JOINT_INCIDENCE_OPPOSITE_PAIR_RECONSTRUCTION_2026-12-09.md and joint_incidence_opposite_pair_audit.py. The earlier M-19 physical-plus-product matrix left the B-C-D triangle class [e q_B q_C]; M-20 compressed the six atoms into opposite-edge pair products. The new joint calculation stacks M (physical K4 incidence), P (product-only partial-coordinate selector), and O (opposite-edge pairing). Over F2 the combined rank is 6 with trivial kernel; even the first two rows of O complete rank six after M and P. The script exhaustively checks injectivity on all 64 parity vectors. This is a new repository-level synthesis, not a global cuboid restriction and not an external novelty claim. It does not recover valuation magnitudes or the Kummer-T index/sign. Next: lift to weighted p-adic data and analyze cancellation in the exact half-angle formulas.


## Matrix synthesis update (2026-12-10)

M-22 sharpens M-21: all six atom parities can be recovered from a minimal six-scalar observation basis, namely the physical A,B,C incidence rows, product-only selectors u and v, and the opposite-edge class [u q_B]. The inverse is explicit: u=U, v=V, q_B=X+U, q_A=a+U+V, e=b+V+X+U, q_C=c+b+V+X. This is an exact F2 statement and has an exhaustive 64-state audit. It does not determine valuation magnitudes or the Kummer-T index/sign. Next target: derive exact p-adic expansions of the half-angle parameters by K4 atom stratum and identify cancellation orders. See MINIMAL_SIX_OBSERVATION_ATOM_RECONSTRUCTION_2026-12-10.md.


## New exact torsion/atom bridge (2026-12-10)

Added `TORSION_SUM_DIFFERENCE_ATOM_SUPPORT_BRIDGE_2026-12-10.md` (M-23). The identities (EF+BC)(EF−BC)=A²D² and cyclic analogues give rationalized formulas for t_i, exact sum/difference valuation balances, and the necessary implication v_p(t_i)≠0 ⇒ p divides the corresponding endpoint pair (A,D), (B,D), or (C,D). For rank-two Kummer-T branches, this narrows the possible index from the physical atom: u excludes index 2, v excludes 3, e excludes 1; q-atoms do not distinguish indices. This is not a complete atom-to-index map or a global obstruction. Next: resolve valuations of the sum/difference factors in each atom stratum, especially at p=3 and p=5.


## Ordinary-edge atom to torsion-index theorem (M-24)

A new exact weighted refinement resolves the torsion index for every odd p|N in the three atoms u=(A,C), v=(A,B), e=(B,C): compare the two endpoint valuations; the larger endpoint selects t1, t2, or t3 according as it is A, B, or C. The proof handles possible cancellation in the denominator of the selected parameter, and cyclic symmetry gives all three atoms. In the all-odd rank-two Kummer-T branch, the existing exact-one allocation theorem then identifies this as the unique nonunit coordinate. The three diagonal atoms q_A,q_B,q_C and D-only/no-atom primes remain unresolved. See `ORDINARY_EDGE_ATOM_TORSION_INDEX_THEOREM_2026-12-10.md`; this is not a global obstruction.


## 2026-12-10 update: M-25 diagonal-atom completion

Added DIAGONAL_ATOM_TORSION_INDEX_COMPLETION_2026-12-10.md. In the all-odd rank-two Kummer-T branch, q_A,q_B,q_C force t_1,t_2,t_3 respectively; a prime supported only on D is impossible because all three torsion parameters would be nonunits. Combined with M-23 and M-24, the unique nonunit T-index is now determined for every odd p|N support stratum: all six atoms and singleton A/B/C. The sign of v_p(t_i), hence the signed Delta factor, still depends on the corresponding sum/difference factor. No global cuboid obstruction is claimed.


### M-25 refinement: edge-supported prime partition

The support-to-index classification gives pairwise-coprime squarefree factors \(N_1,N_2,N_3\) with \(N_{\rm odd}=N_1N_2N_3\) and \(N_1\mid A,N_2\mid B,N_3\mid C\). In the K4 graph, ordinary edges orient toward the higher-valuation endpoint; diagonal edges orient toward their A/B/C endpoint; D-only support is impossible. The matrix decoder identifies support, while the valuation leader supplies the orientation on the ordinary triangle.


## 2026-12-10 literature-driven update

Added LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md. It mines the exact Peschmann genus-three curve, Kummer character and 2-descent support rules; the master-tuple fiber theorem and its bounded m,n<=100 frontier; the explicitly conjectural exponent-one Gaussian blocker; Sharipov's S3-multisymmetric factor equations; Top–Yui's two separate semi-perfect Kummer surfaces; Tou's 2025 rational-cuboid elliptic parameterization; and Ramsden–Sharipov's earlier 2-/3-descent. Main new cross-program target: pull back the three Peschmann descent functions to the six physical atom divisors and compare their valuation-incidence matrix with M-22/M-25. No new global obstruction is claimed.


## 2026-12-10 literature and matrix update

The literature synthesis adds an (S_3)-equivariant refinement of M-22: all six permuted minimal observation matrices have rank six, with exhaustive checks over all 384 permutation/vector cases. See `LITERATURE_SYNTHESIS_MASTER_TUPLE_DESCENT_SYMMETRY_2026-12-10.md` and `s3_equivariant_atom_decoder_audit.py`.


## 2026-12-10: Asiryan exact point identification

The three repository parameters \(t_1,t_2,t_3\) are exactly the first coordinates of Asiryan's three positive rational points on \(D_N:N\eta^2=t-t^3\), with \(N=\operatorname{sf}(ABCD/2)\). M-25 therefore refines the local prime support of those three points: for odd \(p\mid N\) in the all-odd rank-two T branch, exactly one \(t_i\) is nonunit and \(p\mid N_i\mid\) its corresponding physical edge. Asiryan's unconditional rank theorem says these three points generate a subgroup of rank at least two; his paper also corrects a parity gap in the original Paulsen–West proof. Fixed-\(N\) finiteness from arXiv:2609.38650 does not imply total finiteness or nonexistence.


## 2026-12-10 literature update: Cipollini genus-five Kummer crosswalk (M-26)

Added GENUS_FIVE_KUMMER_ATOM_CROSSWALK_2026-12-10.md. The standard master tuple maps exactly to the direct genus-five curve in Cipollini's arXiv:2609.14526 by \((\tau,y_U,y_V,y_W)=(UB/A,UE/A,UG/A,UD/A)\). Its four split elliptic quotient points have explicit correlated halves, so all four 2-Kummer images are trivial. M-25's \(N_i\)-partition translates to \(N_1\mid U_1U/g,\ N_2\mid V_1U/g,\ N_3\mid U_1V/g\). This is a cross-coordinate identity, not an obstruction. Cipollini and Peschmann report exclusion of all 2,040 admissible fibers with \(m\le100\); no result for larger \(m\). The all-order p-adic height-tail proof is in Cipollini's companion package and has not been independently audited or replayed here. The new priority is to pull back the six atom divisors to the four elliptic halves and investigate their local denominators.


## New cross-coordinate result (2026-12-10)

- **M-27:** the explicit halves on the three pairwise elliptic quotients of the genus-five curve have Kummer coordinates given by pairwise products of ([t+y_i]), ([t+y_j]), and ([y_i+y_j]). Under the physical master-tuple map, the six linear forms are (B+E,B+G,B+D,E+G,E+D,G+D), forming a second K4 incidence pattern. This reuses the opposite-edge pairwise-product matrix but does not identify the two underlying class systems. The next open bridge is valuation incidence from these six sums to the original six gcd atoms and the M-25 torsion index.


## New genus-five half-Kummer local crosslink (2026-12-10; M-28)

The six half-point sum factors `(B+E,B+G,B+D,E+G,E+D,G+D)` have five square-product difference identities and one exceptional product `A^2-C^2`. In the all-odd rank-two Kummer-T branch, M-28 derives the local sum-valuation parity vector for every odd `p|N` support stratum using M-25. The three pairwise elliptic-half Kummer vectors form a `9×6` F2 map of rank 5, with kernel generated by the common six-edge twist. This is a new exact local cross-coordinate calculation relative to the inspected repository materials; absolute novelty is not established. It is not a global obstruction. The fourth quotient `E_Sigma` and simultaneous local-image compatibility remain open. Audit script: `genus_five_sum_kummer_local_fingerprints_audit.py` (identities and 64-state matrix only).


## Fourth genus-five quotient completion (2026-12-10; M-29)

The fourth elliptic quotient `E_Sigma` has now been incorporated. Its explicit half has Kummer coordinates equal to the pairwise products of `(E+G,E+D,G+D)`, the fourth face of the six-sum K4. The full four-quotient `12×6` map still has rank 5 and common-twist kernel `(1,1,1,1,1,1)`; the fourth quotient adds no independent F2 row. This is an exact algebraic completion of the incidence picture, not a new local obstruction. The next target is the actual simultaneous local Kummer image, not another parity-rank calculation. See `GENUS_FIVE_FOURTH_QUOTIENT_KUMMER_COMPLETION_2026-12-10.md`.


## Two-face local Kummer support (2026-12-10; M-30)

Combining M-28's physical atom-to-sum parity table with M-29's four-face Kummer matrix gives a sharper local shape theorem: whenever the single potentially odd sum-edge bit is nonzero, exactly the two elliptic quotient faces incident to that sum edge have nontrivial half-point Kummer vectors, each with two nonzero coordinates. The physical support-to-edge map includes `v→BE`, `e→BG`, `q_A→GD`, `q_B→BD`, `q_C→ED`, and singleton `B→EG`. The `u`, singleton-A, and singleton-C strata give the zero vector. This remains a local necessary pattern, not a Selmer contradiction.


## Dual quotient K4 interpretation (2026-12-10; M-31)

The M-30 two-face law can be rephrased on the dual K4 whose vertices are the four genus-five elliptic quotient halves. For a nonzero local bit, the physical supports `v,e,q_A,q_B,q_C` and singleton `B` map bijectively to the six dual edges. The `u`, singleton-A, and singleton-C strata give zero; singleton-D is impossible in the T branch. This is a combinatorial packaging of M-28–M-30, not additional arithmetic or an obstruction. See `PHYSICAL_SUPPORT_TO_DUAL_GENUS_FIVE_K4_2026-12-10.md`.


## Exact torsion-valuation magnitude update (2026-12-10; M-32)

A re-audit of the M-24 ordinary-edge proof found that its index conclusion was correct but its claim that the selected valuation is always positive was too strong. For equal-valuation summands in the selected denominator, the sum and difference valuations are `{m, 2r-m}`; either factor may carry the high valuation. The corrected result is that the selected torsion valuation has exact absolute value equal to the endpoint valuation gap on ordinary-edge atoms. Combining this with the already-proved diagonal-atom and singleton-support cases yields M-32: the exact magnitude is the endpoint gap on `u,v,e`, the endpoint sum on `q_A,q_B,q_C`, and the lone valuation on singleton `A,B,C`. The sign remains unresolved and determines the signed `Delta_i` factor. The atom-to-index classification is unchanged. See `EXACT_TORSION_VALUATION_MAGNITUDES_2026-12-10.md`; M-24 and the torsion/atom crosswalk were corrected accordingly. This is local arithmetic progress, not a global cuboid obstruction.


## Keyword-guided archive sweep (2026-12-10)

Added `LITERATURE_ARCHIVE_SWEEP_MATRIX_KUMMER_DIVISOR_2026-12-10.md`. The sweep follows the repository's current concepts into Peschmann's primary E1 text, Cipollini's genus-five/four-quotient work, Sato's global cuboid-surface manuscript, Solovyov's common-odd-leg divisor coordinates, Asiryan's degree-12 Sharipov factorization, and the Asiryan rank/fixed-squareclass results; Yi Yu's prime-cofactor paper was accessible only at abstract/metadata level. Key exact crosslink: repository M-04 refines Peschmann Lemma 4.13 by splitting the same normalization gcd into two coprime factors. New questions include a Gaussian two-channel gcd layer, a signed torsion/Gaussian valuation bridge, and a divisor-to-six-atom map. Evidence cautions are explicit: E1 remains conjectural; Sato's AI-generated manuscript has a consistent count (92 curves on the singular surface; 140 after adding 48 exceptional curves), but its proof remains unaudited; Solovyov's divisor chart is useful but two proof gaps remain; Yi Yu's proof is unaudited; the Sharipov factorization result leaves 22 patterns. No new global cuboid obstruction is claimed.


**Latest internal crosslink:** M-34 unifies physical atom support, torsion index/magnitude, and genus-five half-Kummer quotient-face support in a single local fingerprint table. The F2 incidence audit passes: support-state map rank 6, face-edge map rank 3, full Kummer map rank 5, and all 64 parity vectors respect the common twist. This remains branch-specific and is not a cuboid obstruction.


## Signed torsion valuation update (2026-12-10; M-35)

The sign ambiguity in M-32 is now isolated as an exact residue character. For the selected t_i, the normalized leading-unit ratio of the two equal-valuation factors in its product-difference identity is rho_i in {+1,-1}; the sign of v_p(t_i) is positive for rho_i=+1 and negative for rho_i=-1. Each rho_i splits into two local orientation signs of hypotenuse/leg pairs. This is more precise than the earlier statement that the sign depends on which sum/difference factor is highly divisible: it identifies the exact residue bit and the pairs controlling it. The current physical-atom and genus-five F2 matrices still do not determine that bit. See TORSION_SIGN_RESIDUE_CHARACTER_2026-12-10.md and its local valuation audit. No global obstruction is claimed.


## Coupled 5-adic torsion-sign test (M-36; 2026-12-10)

The q_A branch at p=5 has now been tested against all four coupled Pythagorean equations, not just the EF±BC product identity. The local data A=25,B=1,C=32 give square values 626,1649,1025,1650, all squares in Q_5. The two E-root branches E≡±1 mod 5, with F≡2 mod 5, give opposite signs v_5(t_1)=±3 while t_2,t_3 stay units. The support remains q_A and the triple (A,G,D) has total 5-adic valuation 4, meeting the Plick budget. Thus the elementary coupled local system and the 5^4 budget do not fix the sign. This does not lift to a global integer cuboid and leaves master-tuple/global constraints as the next possible source. See Q_A_5ADIC_TORSION_SIGN_LOCAL_FIBER_2026-12-10.md.


## Master-tuple 5-adic sign involution (M-37; 2026-12-10)

The M-36 q_A local sign ambiguity persists after passing to standard Euclid master parameters and imposing both square conditions. With x=a/b, x↦−1/x preserves U_1/V_1 and reverses W_1/V_1; the master norm M and E1 norm f_1 depend on these orientation factors only through squares. Thus rho_1 and v_5(t_1) reverse while the local physical ratios and square conditions remain fixed. This is a Q_5-local statement, not a positive coprime integer lift. Exact integer gcd normalization and Peschmann's global E1 blocker data remain untested as possible discriminants. See `MASTER_TUPLE_5ADIC_TORSION_SIGN_INVOLUTION_2026-12-10.md`.


## Signed q_A channel and E1 blocker test (M-38; 2026-12-10)

The q_A torsion sign is exactly the character of the signed gcd channel carrying p: d_{++},d_{--} give +1; d_{+-},d_{-+} give −1. The perfect-cuboid product-only gcd lemma excludes d_{--} but leaves both signs. Two positive integer Master-Hits exhibit opposite signs with q_A=5 and the same E1 valuation signature (2,1,1); both also satisfy the observed exponent-one blocker condition against the full 29-entry canonical list. Their f_1 values are nonsquares, so this does not lift to a perfect cuboid or address the additional f_1-square condition. See `QA_SIGNED_GCD_TORSION_CHARACTER_AND_E1_BLOCKERS_2026-12-10.md`.


## Nested master/E1 Gaussian-square reduction (M-39; 2026-12-10)

The master and E1 square conditions are now coupled by the identity f1=M+(U1U2)^2. If both norms are squares, (T,U1U2,S) is a Pythagorean triple, primitive after dividing by h=gcd(T,U1U2). In Gaussian form (T+iU1U2)/h is a square up to a unit. The primitive master and E1 Gaussian integers are also squares up to units, and their shared imaginary coordinate imposes the ratio d/g0. This sharpens the remaining task to compatibility of two linked Gaussian-square parameterizations with the signed gcd channels. No contradiction has yet been derived. See `NESTED_MASTER_E1_GAUSSIAN_SQUARE_CONDITION_2026-12-10.md`.


## Three-triangle Gaussian gluing (M-40; 2026-12-10)

The three M-39 normalization gcds have been identified exactly with physical gcd atoms: (d=ge), (g_0=gq_C), and (h=gq_A). The normalized Gaussian integers are the primitive cuboid triangles ((B,C,G)), ((E,C,D)), and ((A,G,D)). The common sides yield a compact side-gluing system for their three Euclid parameter pairs. This clarifies M-39's geometric content but does not itself create an obstruction. See `THREE_PRIMITIVE_TRIANGLE_GAUSSIAN_GLUING_2026-12-10.md`.


## Targeted literature keyword sweep (2026-12-10)

Added `LITERATURE_KEYWORD_SWEEP_KUMMER_ATOM_SURFACE_LFUNCTION_2026-12-10.md`. The targeted search rechecked the Peschmann genus-three/Kummer, master-tuple and E1 papers; Cipollini's 968-fiber genus-five/four-quotient descent; Asiryan's rank and fixed-squareclass finiteness papers; and Stoll–Testa's global cuboid surface. It also recovered and read Horie–Yamauchi, arXiv:2512.22520, computing the cuboid-surface (L)-function and the rank-64 Picard Galois module. Added source record `SRC-HORIE-YAMAUCHI-L` to `research/sources.json` and bibliography. Key boundary: the global Picard/modular representation layer is not yet identified with physical gcd-atom support or Kummer-half valuation characters. No mathematical claim was added or promoted; the new atom-to-Frobenius and atom-divisor pullback questions remain open.


## Primary-source E1 literature correction (2026-12-10)

Re-read arXiv:2605.00573 directly in HTML. Its HTML title is “Odd-exponent blockers and a Mordell–Weil construction of Euler bricks”; the universal exponent-one blocker (Conjecture 4.1) and normalized E1 square obstruction (Conjecture 4.14) are explicitly open, with finite verification on 151,575 fully factored Master-Hits. Proposition 4.10 supplies a useful new local filter: unequal valuations of the two real coordinates (W_1U_2) and (U_1V_2) force an even valuation of (f_1), so an odd blocker requires equal-coordinate valuations and cancellation. The paper's Remark 2.3 also says it does not claim every primitive body cuboid is a Master-Hit; reconcile this scope with the companion 2604.28072 classification theorem before merging. See `LITERATURE_PRIMARY_SOURCE_AUDIT_E1_GAUSSIAN_ATOM_2026-12-10.md`. No claim-ledger status was promoted.


## Latest exact E1 / signed-channel connection (M-41, 2026-12-10)

The four signed master gcd factors now have an exact Gaussian interpretation. Peschmann's two Gaussian gcds factor as G_+=d_{+-}d_{-+} and G_-=d_{++}d_{--}. For every odd p|q_A, the M-38 torsion residue rho_1 is −1 exactly on G_+ and +1 exactly on G_-. This identifies the q_A torsion-sign bit with the choice of Gaussian gcd channel. Since the squares G_+^2 and G_-^2 divide f1 by Peschmann Remark 4.20, every q_A prime has f1-valuation at least two and is a parameter-coincidental prime; it cannot be an exponent-one or outside-parameter blocker. Exponents 3,5,... remain possible, and the result does not prove E1. Exact proof and audit: GAUSSIAN_GCD_SIGNED_CHANNEL_CROSSWALK_2026-12-10.md and gaussian_gcd_signed_channel_audit.py. The exact identity passed 543,169 admissible tuples in the bounded audit.


## M-42 — Gaussian channel as the missing torsion-sign coordinate (2026-12-10)

Composed M-35, M-36, M-37, and M-41. For odd p|q_A, the torsion sign bit equals the indicator of Peschmann's G_+ Gaussian gcd channel; equivalently it is the sum of the two hypotenuse/leg orientation bits. The M-36/M-37 local involution flips this bit while preserving the physical support, endpoint valuations, master/E1 square conditions over Q_5, and the complete M-28/M-34 half-Kummer parity fingerprint. This is an exact local identifiability result, not a global sign obstruction. The practical implication is to augment the parity matrices by the signed Gaussian channel rather than adding more unweighted F2 rows. See GAUSSIAN_CHANNEL_TORSION_SIGN_COMPLETION_2026-12-10.md.


## M-43 — crossed triangle split-prime support (2026-12-10)

From M-40, D=q_C(r^2+s^2)=q_A(R^2+S^2), with gcd(q_A,q_C)=1. Therefore q_A divides r^2+s^2 and q_C divides R^2+S^2. Primitive parameter coprimality forces every odd prime dividing either q_A or q_C to be 1 mod 4. The same reduction identifies E/C (and B/C) as square roots of -1 modulo q_A primes; the relative root orientation is E/B, one factor of the M-35/M-42 torsion sign. This is a necessary condition and local orientation interpretation, not a sign obstruction. No restriction on e modulo 4 follows from the same argument. See CROSSED_TRIANGLE_SPLIT_PRIME_SUPPORT_QA_QC_2026-12-10.md.


## M-44 — exact coprime Brahmagupta split of E1 (2026-12-10)

Define R=W1W2+V1V2=(am+bn)^2+(an+bm)^2 and L=W1W2−V1V2=(am−bn)^2+(an−bm)^2. Then f1=RL. The exact identities q_B=gcd(W2,V1), q_C=gcd(W1,V2), and gcd(R,L)=q_Bq_C show that E1 is equivalent to both R/(q_Bq_C) and L/(q_Bq_C) being squares, separately and coprimely. Combining M-41/M-42 with Peschmann's G_+^2|R and G_-^2|L, the q_A torsion sign specifies which normalized square side contains its channel. This is a sharper necessary-condition package, not an obstruction. The bounded regression tested 543,169 admissible primitive opposite-parity tuples plus the two M-38 controls. See BRAHMAGUPTA_E1_COPRIME_SQUARE_FACTOR_SPLIT_2026-12-10.md and brahmagupta_e1_gcd_square_split_audit.py.


M-44's equivalent valuation formulation is v_p(R)≡v_p(L)≡v_p(q_Bq_C) mod 2 for every prime p. On the two M-38 controls with H=1, the q_A prime 5 is square-extracted on L for the positive torsion sign and on R for the negative sign, exactly as predicted by M-41/M-42; the other side still has odd-exponent factors. The factor-by-factor decompositions are recorded in the M-44 note.


## Latest E1 descent attempt (2026-12-10)

M-45 rewrites the M-44 simultaneous square condition as an equivalent coprime parameter system
\[
H(r^2+s^2)=W_1W_2,\qquad Hrs=2abmn,
\]
where H=q_Bq_C, gcd(r,s)=1, and (r,s) have opposite parity. The even member is forced to have 2-adic valuation 1+v_2(abmn), hence at least 3. This is a sharper exact parameterization of E1, but the elementary prime-allocation descent stalls after the cross-gcd (H) removes the obvious common prime support. The unresolved step is to combine this system with the Master-Hit quartic; no E1 or global nonexistence proof is claimed. See `E1_COPRIME_PARAMETER_DESCENT_ATTEMPT_2026-12-10.md` and Peschmann's still-open E1 Conjecture 4.14 (source `SRC-PES-E1`).


## Literature follow-up (2026-12-10)

A further targeted search using the new M-22/dual-K4/half-Kummer vocabulary found no exact prior cuboid-literature match for the six-atom decoder, but did re-read Cipollini's arXiv:2609.14526 primary PDF. It records the precise 2-primary-only scope of the odd-index Kummer projection and corrects the genus-three fiber resultant in Peschmann's earlier paper to 16 U^8 (the typo does not affect smoothness or genus). The all-order p-adic height tail derivation remains a package-level audit task. No new theorem claim was added. See `LITERATURE_FOLLOWUP_ATOM_MATRIX_GENUS_FIVE_2026-12-10.md`.


## Peschmann programme one-run synthesis (2026-12-10)

Added `PESCHMANN_COMPLETE_WORKS_SYNTHESIS_AND_CODE_AUDIT_2026-12-10.md`. The three listed Peschmann papers form distinct layers: (1) genus-three/Kummer reduction with residual descent classes; (3) complete master-tuple coverage plus 1,072 unconditional fixed-fiber exclusions; (2) Master-Hit Mordell–Weil generation plus conjectural universal exponent-one blocker and E1. Key source correction: Paper 2's blocker statement is Conjecture 4.1, not a theorem; `theorem_check.py` checks only currently fully factored database records. Paper 3's 1,072/2,040 result is bounded to max(m,n)<=100; Cipollini completes the other 968 bounded fibers. The note crosslinks the Peschmann g+/g- and R/L factorization with M-41–M-45, identifies the ~45% symmetric Gaussian-prime square-factor residual, and records code/README reproducibility caveats. No new mathematical claim is added.


## Literature crosslink: torsion translation and local factorization (2026-12-10)
Added LITERATURE_CROSSLINK_KUMMER_TRANSLATION_AND_LOCAL_FACTORIZATION_2026-12-10.md after reading the primary texts of Peschmann arXiv:2604.09328 and Asiryan arXiv:2611.10012, 2610.25319, and 2510.11768. New synthesis: Peschmann's function-field translation character and 2-descent three-bit support are distinct from the repository's prime-local torsion-sign character; the missing atom-to-descent pullback is stated explicitly. M-43's q_A/q_C split-prime support is compatible with Peschmann's Gaussian norm filter, but the Gaussian integers/norms are not identified. Asiryan's degree-12 paper supplies an all-prime root-valuation lemma and a Q2 factor-degree alternative, excluding 54 of 76 complete factorization patterns but neither rational roots nor full irreducibility. Its 3|r local ramification case is not the repository's 3-adic torsion asymmetry. The degree-10 paper uses rank-one Chabauty at 3 on a fixed genus-two curve, not the physical 3-adic atom data. No new cuboid obstruction or absolute novelty claim is added.


## M-46 — sparse local Kummer image (2026-12-10)
A new exact synthesis combines M-28 and M-29. The full 12x6 four-quotient Kummer matrix has rank 5 and kernel the common all-one twist, but M-28 restricts each admissible odd-prime local sum-parity vector to Hamming weight at most one. Since differences of two such vectors have weight at most two, the common twist cannot identify two admissible states. Therefore the four-quotient Kummer data reconstruct all six local sum parities in the all-odd rank-two T branch. A nonzero output identifies one sum edge and hence one of six physical support strata via M-34; zero output retains ambiguity. Created LOCAL_KUMMER_SPARSE_IMAGE_COMMON_TWIST_RECOVERY_2026-12-10.md and local_kummer_sparse_image_audit.py. Exhaustive JS audit passed: rank 5, kernel {000000,111111}, seven distinct sparse images, and each nonzero state affects exactly two quotient faces with Kummer-vector weight two on each. This is not a global obstruction and inherits M-28's branch scope.


## Signed local-to-global consolidation (M-47, 2026-12-10)

The q_A local fingerprint now has an exact endpoint in the global E1 factorization. For odd p|q_A, the physical support and M-32 fix t_1 and its absolute valuation; M-46 recovers the second-K4 sum-parity state when nonzero; M-35/M-41/M-42 identify the independent torsion sign with G_+ versus G_-; and M-44's coprime factorization f_1=R_0L_0 with gcd(R_0,L_0)=1 makes that sign choose the unique E1 side containing p. New M-47 states that after removing the known Gaussian square G_+^2 or G_-^2, the residual exponent on that side must be even if E1 holds. This is a precise local-to-global compatibility condition, not an obstruction: both signs remain possible, other primes must also satisfy square parity, and analogous Gaussian channels outside q_A are unknown. See SIGNED_LOCAL_TO_GLOBAL_FINGERPRINT_KUMMER_GAUSSIAN_E1_2026-12-10.md.

M-48's bounded regression audit passed on 23,104 admissible master-tuple quadruples and 6,542 common-content prime incidences. The audit does not replace the hand proof or extend its scope.

M-48 also completes the split-prime support of the diagonal trident: every odd prime in q_A,q_B,q_C is 1 mod 4, although q_B/q_C primes lie in neither G_+ nor G_-.


## Full atom-to-E1 support stratification (M-49, 2026-12-10)

The q_A-only signed Gaussian bridge has been extended to every odd prime in g=gcd(U_1,U_2). The same rho_1 character chooses G_- / L_0 for positive sign and G_+ / R_0 for negative sign; this includes the g-internal parts of ordinary atoms u and v. The remaining six-atom architecture is now explicit: q_B/q_C form the common E1 content H, while e and the g-external parts of u,v are invisible to the first R,L factorization. This identifies exactly why the first E1 orientation cannot control every physical atom. The other two E1 norm orientations are the next target. The bounded M-49 audit passed on 23,104 tuples; no global obstruction follows.


## Six-triangle Gaussian network (M-50, 2026-12-10)

All six physical gcd atoms now have a single geometric interpretation: each is the exact gcd normalizer of one of the three face or three body-diagonal right triangles. Their normalized Gaussian integers are primitive and have square norm. The three body-diagonal Gaussian representations have different normalizers gq_A,gq_B,gq_C but the same integer norm g²D²; the q_B representation is now explicitly crosslinked. This organizes the atom decoder, master square, and E1 square without adding a new obstruction.


## q_B/q_C residual Gaussian orientation (M-51, 2026-12-10)

The common-content residual selector has been decomposed exactly on the equal-valuation strata: lambda = rho_2 times the q_B body-Gaussian ratio times K/T, and symmetrically lambda = rho_3 times the q_C body-Gaussian ratio times K/T. The face triangle contributes one of the two face-orientation signs in rho_2/rho_3. The remaining body/master compatibility is open; no q_B/q_C side-selection theorem or global obstruction is claimed.


## 13-adic q_B orientation test (M-52, 2026-12-10)

Exact Z_13 local solutions lift to the Euclid/master parametrization on both q_B and q_C support strata, and all six normalized Gaussian integers are squares up to units in Z_13[i]. The corresponding torsion sign is 1 and the residual factor is 6 mod 13. Thus even local six-square compatibility does not force the proposed first-order identity. Global integer parity/gcd/positivity and simultaneous orientation compatibility remain open.


## Gaussian Pythagorean group literature integration (2026-12-10)

Extended LITERATURE_CROSSLINK_GAUSSIAN_PYTHAGOREAN_GROUPS_2026-12-10.md after further primary-source reading of Eckert–Vestergaard (1989) and Somboonkulavudi–Harnchoowong (2014), and a theorem-level recheck of Zanardo–Zannier (1991). The source registry now has 126 records. The new reading makes the ordered-leg involution explicit: swapping the two legs is the group inverse, so the complementary Gaussian orientation must be retained whenever the cuboid labels its legs. It also isolates the non-UFD class-group correction in Zanardo–Zannier; this correction is trivial over Z[i], so it is not a missing obstruction in our present setting. A close re-read of Wongpradit–Sangwisut Lemma 10 also records an exact p^2 conjugate-composition selector: under two square-norm congruences, exactly one of two cross-coordinate pairs is divisible by p^2. The exact substitution is now established in M-53: taking the two input coordinate pairs to be (P_+,Q_+) and (P_-,Q_-), the lemma's cross terms become (U_1W_2,V_1U_2) or (W_1U_2,U_1V_2). Its prime-power extension selects the q_B conjugate composition or q_C direct composition to the full common-content exponent. This does not determine the residual R/L selector lambda_p. The 1966 Sexauer, 1972 Kubota, 1986 Cross, and 1984 Eckert originals remain explicitly marked as bibliographic leads, not full-text reads.

The important correction to the research target is that **single-triangle Gaussian orientation is already classified**. For a primitive integer hypotenuse \(h=\prod_{j=1}^{k}p_j^{e_j}\), all \(p_j\equiv1\pmod4\), and
\[
h^2=\prod_j p_j^{2e_j},
\]
each split prime contributes one choice between \(\pi_j^{2e_j}\) and \(\bar\pi_j^{2e_j}\) in the Gaussian leg. Choices are independent prime by prime; global conjugation identifies complementary choices for an unordered positive triangle, giving \(2^{k-1}\) unordered normalized triangles. When the cuboid's two legs are labeled, the complementary orientation swaps the ordered legs and must be retained, giving \(2^k\) ordered choices. This is explicit in Busenhart et al. (2021), Theorem 4/Proposition 5, and Yekutieli (2023), Theorem 19/Corollary 20. Wongpradit–Sangwisut (2023) gives the Gaussian-coordinate free-abelian group formulation with prime-hypotenuse generators.

Consequently, the unresolved issue is the **coupled six-triangle problem**: which six individually admissible orientation vectors can coexist when the six M-50 triangles share \(A,B,C,E,F,G,D\), and what additional restrictions do the q_B/q_C torsion signs impose? None of the papers read proves that six-object gluing theorem. Colman's 1994 Gaussian cuboid has space diagonal zero and is not a positive-real perfect cuboid. No new global obstruction is claimed.


## M-53 — exact E1 translation of the Gaussian composition lemma

Wongpradit–Sangwisut Lemma 10 has been translated by substituting the two Brahmagupta coordinate pairs (P_+,Q_+) and (P_-,Q_-). A prime-power extension of the lemma proves that q_B primes select the conjugate Gaussian product Z_B=U_1W_2+iV_1U_2, while q_C primes select the direct product Z_C=W_1U_2+iU_1V_2, to the full common-content exponent. The proof and exact identities are in E1_WONGPRADIT_LEMMA10_COMPOSITION_TRANSLATION_2026-12-10.md.

This is the exact literature-to-master-coordinate translation, but it resolves the q_B/q_C common-content allocation between two Gaussian representations of f_1=RL—not the residual R-versus-L cancellation. M-52's lambda_13=6 local model satisfies the q_B composition branch, so the torsion/body/master residual selector remains open.


## Latest E1 Gaussian-orientation refinement (2026-12-10): M-54

The M-53 composition products are exactly the q_B and q_C body-triangle Gaussian integers multiplied by g: Z_B=g(F+iB), Z_C=g(E+iC). Substituting the M-51 torsion/body/master factorizations on either equal-valuation support stratum collapses the residual selector to the same physical ratio lambda_p=(EF/p^h)/(BC/p^h) mod p. The six cuboid equations give the exact product-diagonal Pythagorean identity (EF)^2=(BC)^2+(AD)^2, hence lambda_p^2-1 is a square modulo p. M-52's lambda_13=6 survives since 35=9 mod 13. This is a sharper local compatibility condition, not a fixed side selector or a global obstruction. Full proof: E1_RESIDUAL_SELECTOR_PRODUCT_DIAGONAL_IDENTITY_2026-12-10.md (M-54).


## Expanded literature sweep (2026-12-10)

A second keyword-diversified literature pass has been integrated in `LITERATURE_KEYWORD_SWEEP_CLASSICAL_SURFACES_SEARCH_ALGORITHMS_2026-12-10.md`. Primary texts read include de Grey–Gibbs–Helm (2024), Korec (1992), Plick (2017), Roberts (2010), Colman (1988), Spohn (1974), Chein (1977), MacLeod (2013), Top–Yui (2008), and Bremner (2018). This strengthens the prior-art boundary for elliptic rank/aspect-ratio methods, Gaussian factor allocation, 5-adic segment constraints, cuboid-surface/K3 geometry, and number-field-valued cuboids. It does **not** change the provisional novelty verdict for M-75–M-81: the candidate contribution remains the physical six-atom/master/E1/torsion/Kummer crosswalk, not the surrounding classical methods. The search is not an exhaustive MathSciNet/zbMATH or multilingual priority search. Leech (1977) plus erratum, Bremner (1988), van Luijk (2000), and Korec (1984) remain priority full-text leads.


## Deep classical literature review (2026-12-10)

The follow-up review is recorded in `LITERATURE_DEEP_REVIEW_LEECH_BREMNER_VANLUIJK_KOREC_2026-12-10.md` and crosslinked in `research/sources.json` / `research/claims.json`. Bremner (1988) and van Luijk (2000) were read in full for the relevant constructions; Korec (1983) was read from the original scan. Leech (1977) was reviewed through van Luijk's full thesis and the erratum checked, but the original article PDF remained inaccessible. Korec (1984) was reviewed through van Luijk's thesis, not the original scan; importantly, van Luijk identifies a formula error in the sequel's least-edge expression and cannot verify its impact on the program. Do not cite the advertised least-edge `>10^6` result as independently verified.

Novelty consequences: Euclid-pair parameterization, derived-cuboid pairwise products, generic p-adic valuation/signed-residue methods, elliptic pencils on the Euler-brick variety, and global cuboid-surface/K3 geometry are established prior art. M-81 global surface geometry is not new. The candidate new content remains only the physical six-gcd-atom support system and its exact master/E1/torsion/Kummer crosswalk.

## Further literature review (2026-12-10)

See `LITERATURE_DEEP_REVIEW_SHARIPOV_DEGREY_AMRAL_2026-12-10.md`. New primary-text reviews: Sharipov's S3 multisymmetric reduction, Ramsden–Sharipov inverse equations, and the second cuboid conjecture; full 2024 de Grey–Gibbs–Helm near-cuboid/BPC/elliptic-rank paper. The 2026 AMRAL self-hosted preprints were inspected and recorded provisionally, not treated as peer-reviewed: their (g=p^2q) Gaussian conjugation analysis leaves 22 open orbits; their (g\le10^{12}) search is explicitly within Matson's stronger published odd-edge bound; their (448:1073) slice is a single fixed-slice claim pending external replication.

Novelty boundary changes: S3 factor equations/inverse reconstruction, SFP stratification, elliptic rank filters, torsion-organized BPC families, Gaussian-prime conjugation/orientation and generic 2-adic gates are prior art (the AMRAL items are provisional). M-77 needs an explicit comparison to Sharipov/Ramsden; M-79 must isolate only the physical atom-to-E1 orientation map. M-78's candidate remains the map to Cipollini's specific genus-five Kummer halves.


## Additional classical arithmetic and elliptic-curve literature (2026-12-10)

The supplementary review [Korec–MacLeod–Lagrange](../LITERATURE_SUPPLEMENT_KOREC_MACLEOD_LAGRANGE_2026-12-10.md) adds a full primary-source comparison of Korec (1992) and MacLeod (2015), plus MacLeod (2013), Sawyer–Reiter (2011), and Lagrange (1983). Korec's (p\equiv1\pmod4) body-diagonal support theorem and Gaussian factor allocation are prior art; MacLeod's elliptic parameterization of classical rational cuboids and common square-difference constructions are prior art. MacLeod proves the face-diagonal square-difference extension for every classical rational cuboid, while his failed search for the edge square-difference extension is computational only. The candidate novelty boundaries in M-75/M-79 are narrowed accordingly: only the exact physical-atom-to-master/E1 and torsion-sign interfaces remain candidates, not generic Gaussian allocation or elliptic square-difference machinery.

## Derived-cuboid literature cross-check (2026-12-10)

The new [Spohn–Chein–Lagrange review](../LITERATURE_SUPPLEMENT_DERIVED_CUBOID_LINEAGE_2026-12-10.md) reads all three primary papers. Spohn (1974) factors the derived-Eulerian body-diagonal square into four quartics, with controlled gcd-5 exceptions and 705180 divisibility restrictions; Chein (1977) and Lagrange (1979) close the exceptional case and prove the derived Eulerian family is not perfect. This narrows M-75/M-77/M-79 novelty: pairwise-product derived cuboids, four-factor gcd extraction, 5-content exceptional cases, and family-specific descent are prior art. These theorems do not cover all primitive Euler bricks or all perfect cuboids, and they do not supply the six-physical-atom-to-master/E1 crosswalk.

## Korec 1992: direct three-body-diagonal comparison (2026-12-10)

The new [Korec crosswalk](../KOREC_1992_THREE_BODY_TRIANGLE_E1_CROSSWALK_2026-12-10.md) reads Lemma 2.2 and Theorems 3.1–3.3 against M-50/M-51. Korec already factors a selected prime of the common body diagonal simultaneously in all three body-diagonal triangles, with three (k_i\in\{0,1,2\}) Gaussian allocation labels and a shared quadratic compatibility relation. Therefore the *idea* of simultaneous three-body Gaussian allocation/compatibility is prior art. The remaining candidate refinement is the exact six-atom normalizer K4, the master identities with (gq_A,gq_B,gq_C), the E1 common content (H=q_Bq_C), and the translation of Korec's compatibility equation into M-51's (	heta_B,	heta_C,K/T) residual variables. No identification (k_i=\rho_i) is assumed.

## M-75/M-78/M-79 formula-level literature audit (2026-12-10)

See [M75_M78_M79_FORMULA_LEVEL_LITERATURE_AUDIT_2026-12-10.md](../M75_M78_M79_FORMULA_LEVEL_LITERATURE_AUDIT_2026-12-10.md). Key corrections to novelty boundaries: Plick 2017 and yachi Lean already cover the broad 5-divisibility/5^4 facts; Korec 1992 already coordinates the three body-diagonal Gaussian allocations; Cipollini supplies the genus-five curve and correlated halves; Peschmann 2604.28072 already proves f1=RL and the signed g_± square extraction. The remaining candidate refinements are the six-atom/E1 5-adic signature, the physical atom-to-genus-five half-Kummer map, and the exact common-content identity gcd(R,L)=q_Bq_C with its residual q_B/q_C orientation problem.

### M-55: Korec's three-body compatibility translated to M-51

The corrected primary-source reading gives (x_1,y_1)=(B,F), (x_2,y_2)=(C,E), (x_3,y_3)=(A,G); k_1=0,k_2=0,k_3=0 correspond to q_B,q_C,q_A. Theorem 3.1 gives theta_B=a_1/(4b_1), theta_C=a_2/(4b_2), theta_A=G/A=4b_3/a_3 on those respective rational q-blocks. Theorem 3.2 is Q_1+Q_2−Q_3=0, which is exactly B²+C²=G², an existing face equation. It supplies no independent lambda constraint. See the corrected Korec crosswalk and M-55 correction in QB_QC_RESIDUAL_GAUSSIAN_ORIENTATION_FACTOR_2026-12-10.md.

The diagonal-atom asymmetry is now recorded explicitly: q_A gives the GD Kummer edge and an exclusive signed Gaussian channel, while q_B/q_C give BD/ED edges inside the common E1 content and select conjugate/direct Gaussian composition. The q_B/q_C parity synchronization is not copied to q_A; its Kummer bit and torsion sign are independent. See Section 6 of the synchronization note.

## Product-diagonal primitive-triangle bridge (2026-12-10)

Added PRODUCT_DIAGONAL_PRIMITIVE_TRIANGLE_GCD_2026-12-10.md. The product identity (EF)^2=(BC)^2+(AD)^2 gives a seventh Pythagorean triangle attached multiplicatively to the six additive face/body triangles. In the hypothetical primitive perfect-cuboid domain, its exact common gcd is uvq_Bq_C=uvH, where H=q_Bq_C is the E1 Brahmagupta common content. Therefore the q_B/q_C residual selector from M-54 is the same local hypotenuse/leg slope in the primitive normalization of this product triangle. This is a hand-proved cross-family corollary, not a new obstruction; it does not extend to arbitrary Euler bricks because D must be integral. The 13-adic countermodel remains consistent.


## M-82 — q_B/q_C common-content parity is automatic (2026-12-10)

A new hand proof closes the q_B/q_C part of the E1 local square-parity test. For p|H=q_Bq_C, the normalized residual valuations are exactly {0, 2(v_p(D)-v_p(q_i))}; if the two Brahmagupta summands have unequal valuations, both residuals are zero. Hence q_B/q_C primes can never be odd-exponent blockers in R/H or L/H. The side selected by the residual unit ratio remains open, as does E1 at primes outside H. This is a component corollary within M-79, not a new overarching theorem family. See QB_QC_AUTOMATIC_E1_RESIDUAL_PARITY_2026-12-10.md.


M-82 also gives a complete support-level map for the first derived/congruent-number triangle: in the all-odd rank-two T branch, p|N divides exactly one primitive leg, AD/K_A or BC/K_A; the first occurs exactly for selected t_1, the second for t_2 or t_3. This joins the physical atom support, torsion index, and congruent-number triangle without adding a new obstruction.


## Three-matching normalizer crosslink (2026-12-10)

The three derived-triangle gcd normalizers \(K_A=uvq_Bq_C\), \(K_B=veq_Aq_C\), \(K_C=ueq_Aq_B\) are now organized as the complementary four-cycles of the physical K4 on \(A,B,C,D\). Their pairwise gcds are the three perfect matchings \(vq_C,uq_B,eq_A\), and their product is the square of the total six-atom product. At the parity level, \(k_A=b+c\), \(k_B=a+c\), \(k_C=a+b\); the three normalizer rows have rank two and add no information beyond physical A/B/C incidence. This crosslinks M-76/M-77 to the M-31 dual Kummer K4 and M-79/M-82 E1 visibility layers. It is an organizational synthesis of existing gcd identities, not a new obstruction. See THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.


The finer matching-pair table shows why the normalizer matrix is only a coarse quotient: each of its three signatures identifies one perfect matching but cannot distinguish the two atoms in that matching. The Kummer and E1/Gaussian maps split those pairs differently (notably \(u/q_B\), \(v/q_C\), and \(e/q_A\)). This is a cross-system composition, not a new local obstruction; see THREE_MATCHING_NORMALIZER_MATRIX_2026-12-10.md.

## Three-triangle torsion star code (2026-12-10)

Added `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md`. For every odd p|N in the all-odd rank-two T branch, the selected torsion index determines exactly one p-divisible leg in each of the three primitive matching-derived Pythagorean triangles. The three selected legs form a star in the physical K4: t2 is the B-star, t3 is the C-star, and t1 is the A- or D-star according to whether v_p(A) or v_p(D) is larger. The qB/qC cases use M-82's v_p(D)=v_p(q_i) refinement. The note is a scoped corollary of M-76/M-78/M-82, not a new active theorem family or a global obstruction. A finite valuation-pattern regression is in `three_triangle_torsion_star_audit.py`.


## K4 cut-space interpretation of the torsion star code (2026-12-10)

The six normalized-leg positions across the three matching triangles are ordered as the six edges of the physical K4. For odd p|N in the all-odd rank-two T branch, the prime-divisible leg vector is exactly one of the four vertex-star rows of the K4 incidence matrix. Those rows have rank 3 and span the cut space, orthogonal to the cycle space in `K4_GCD_GRAPH_CYCLE_CUT_SYNTHESIS_2026-12-09.md`. This is a different six-bit object from the physical gcd-atom support vector, despite sharing the edge labels. Details and finite audit: `THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md`, `three_triangle_torsion_star_audit.py`.


## Valuation-leader star theorem (2026-12-10)

Added `VALUATION_LEADER_STAR_THEOREM_2026-12-10.md`. It removes the all-odd rank-two Kummer-T hypothesis from the *geometric* part of the three-triangle star code: for every odd prime dividing N in any hypothetical primitive perfect cuboid, the three matching-triangle normalized legs divisible by p form the three-edge star centered at the unique vertex with largest p-adic valuation. The T-branch hypothesis is needed only to identify that center with the unique nonunit half-angle index (A/D ↔ t1, B ↔ t2, C ↔ t3). Singleton-D support is geometrically allowed and gives the D-star; its exclusion remains T-branch-specific. A finite regression checks 208 valuation vectors through bound 8; the proof is the symbolic support/normalizer calculation in the note. This is a structural corollary, not a new global obstruction.

## Weighted valuation-leader star reconstruction (2026-12-10)

Added WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md (M-83) and weighted_valuation_star_audit.py. Refining the branch-independent valuation-leader star theorem, the three positive normalized-leg valuations are (r+s, |r-s|, |r-s|) on every two-vertex atom support, with the unique sum on the leg corresponding to the supporting physical atom; singleton support gives (r,r,r). This weighted profile alone identifies the atom and recovers its two endpoint valuations. In the all-odd rank-two T branch, M-32 independently predicts torsion magnitude equal to the gap for ordinary atoms and the sum for diagonal atoms. The finite audit passes 480 support/valuation patterns through endpoint bound 12. The theorem is local and does not determine torsion sign, E1 allocation, or global nonexistence.

## Third-wave literature review (2026-12-10)

Added THIRD_WAVE_LITERATURE_GAUSSIAN_COMMON_HYPOTENUSE_P2Q_2026-12-10.md after reading the full Wongpradit–Sangwisut Gaussian PPT article, the relevant Korec 1992 primary sections, and the AMRAL overview plus all three companion Markdown papers. Main consequences: (i) individual primitive Gaussian Pythagorean triples have a free-abelian prime-generator factorization, but the six-triangle shared-side gluing is not covered; (ii) Korec already gives simultaneous Gaussian allocation labels for all three body-diagonal triangles; (iii) the AMRAL (g=p^2q) analysis leaves 22 open conjugation orbits and its 2-adic seven-state gate is a promising but as-yet untranslated comparison to the repository's primitive body-triangle normalizations; (iv) the (448:1073) genus-two Chabauty result is a single fixed slice, and the (10^{12}) search lies inside Matson's published bound. No claim-ledger entry or global obstruction was added.

## Genus-five 2-cover descent literature integration (2026-12-10)

Read Daniel R. Hast, arXiv:2009.10313v4, through the twisted Kummer surface construction, genus-five quotient, divisor pullback formulas, genus-one maps, Jacobian isogeny, and computational results. Registered as SRC-HAST-2COVER-2022. The paper supplies a method for constructing genus-five Kummer hyperplane sections whose Jacobians are isogenous to restrictions of scalars of elliptic Jacobians. Its curve is distinct from Cipollini's cuboid master-fibre curve and Stoll–Testa's modular curve. The actionable connection is to pull back Cassels squareclass functions and compute their divisors along physical atom divisors, but an explicit genus-two quotient/map is not yet known.

## S4/K4 atom representation crosslink (M-84)

Added S4_K4_ATOM_REPRESENTATION_M22_CROSSLINK_2026-12-10.md and s4_atom_representation_audit.py. The four square-coordinate labels (A^2,B^2,C^2,-D^2) sum to zero; their six pair-sum forms are the six K4 edges and match the six physical gcd atoms. Stoll–Testa's geometric S4 action therefore induces an edge-permutation representation, transported to M-22 observation coordinates by (T_\sigma=MP_\sigma M^{-1}). Projection onto the first three star observations is S4-equivariant, so they form an invariant quotient block. The audit checks all 24 permutations and the group law. This is geometric/representation-theoretic only; it does not preserve or constrain the positive integer locus by itself.

## General Pythagorean-group prior art (2026-12-10)

Added SRC-ZANARDO-ZANNIER-1991 after reading the full eight-page paper. It identifies primitive Pythagorean triples over a number field with the norm-one torus in (K(i)), and describes the free part through split prime ideals and class-group corrections. In the Gaussian rational case, the PID property removes the class-group obstruction and leaves the split-prime generator picture. This predates Wongpradit–Sangwisut's 2023 specialized Gaussian treatment. The repository's local Gaussian orientation character remains distinct from the global unit torsion (\{\pm1,\pm i\}).


## Coupled six-triangle Gaussian generator (2026-12-10)

Added COUPLED_SIX_GAUSSIAN_PRIME_GENERATOR_MATRIX_2026-12-10.md and coupled_six_gaussian_generator_audit.py. For each odd split prime, the six normalized hypotenuse valuations map through a 6x10 incidence matrix to the six norm exponents, and a parameterized 12-coordinate matrix assigns each exponent wholly to pi or bar-pi. The exact physical gluing equations are recorded separately because coordinate valuations involve cancellation and are not linear in Gaussian prime exponents. On q_A/q_B/q_C support, the three torsion signs are the pairwise products of the two always-active non-own body-triangle orientation characters; the resulting stacked 3x3 F2 matrix has rank two and formal common-flip kernel <111>; its rows apply on mutually exclusive q_A/q_B/q_C support strata, not simultaneously at one prime. This is an exact cross-family orientation identity within M-78/M-79. M-53 composition and the E1 residual selector remain distinct unresolved data; no global obstruction follows.


## M-85: cross-triangle Euclid-factor compensation (2026-12-10)

The all-odd rank-two Kummer-T exact-one allocation is now combined factor-by-factor with the global diagonal-sum square C_1C_2C_3=W^2. For p|N with unique nonunit t_i, v_p(C_i)=max(0,-v_p(t_i)); for each unit t_j, v_p(C_j) is zero when t_j=+1 mod p and is the positive odd value v_p(1+t_j) when t_j=-1 mod p. Hence the two other C-factor parities sum to 1 exactly when the selected t_i has negative valuation. On q_A, M-42 identifies this parity with p|G_+. The result adds a global cross-triangle factor location, but does not constrain all six Gaussian orientations or eliminate the T branch. See CROSS_TRIANGLE_EUCLID_FACTOR_COMPENSATION_2026-12-10.md.


## M-86: weighted-star to Euclid-factor incidence (2026-12-10)

The local factor-identification step left open by M-85 is now complete. For every odd p|N in the all-odd rank-two T branch, M-83 gives the unique p-divisible leg in each matching triangle; M-25 identifies the selected t_i triangle; and the sign of the selected valuation or residue sign of a unit t_j identifies the exact Euclid factor m_i, n_i, m_i-n_i, or m_i+n_i carrying p. This closes the local leg-to-factor dictionary. The remaining global problem is simultaneous compatibility across all primes with the six Gaussian coordinate equations and both E1 coprime-square conditions. See WEIGHTED_STAR_EUCLID_FACTOR_INCIDENCE_2026-12-10.md.


## M-87: q_A Gaussian common half-angle twist (2026-12-10)

For odd p|q_A∩N in the all-odd rank-two T branch, the Gaussian orientation signs epsilon_EB=E/B and epsilon_FC=F/C have product rho_1, while the two unit half-angle residues t_2,t_3 also have product rho_1. Therefore there is one common sign tau_p with t_2 residue=tau_p epsilon_EB and t_3 residue=tau_p epsilon_FC. This lifts the q_A product character to the two individual residues up to one bit; M-86 then locates p in the exact Euclid factors of triangles 2 and 3. The common twist is the remaining local degree of freedom; no relation across primes is proved. See QA_GAUSSIAN_COMMON_HALF_ANGLE_TWIST_2026-12-10.md.


## Cross-branch genus-five/K4 bridge (2026-12-10)

A new exact crosswalk identifies the genus-five master-fiber curve as the B-star cover of the physical cuboid K4: it is the common scaling of (A,B,E), (B,C,G), and (B,F,D), with atom normalizers (v,e,q_B). Its six elliptic-half linear forms form the second K4 on {B,E,G,D}. The same 3x3 pairwise-sum matrix appears in the half-Kummer map and as the linear part of the affine torsion-orientation map O2; the inputs remain distinct and the three O2 rows are mutually exclusive support strata. See `GENUS_FIVE_STAR_K4_CUBOID_CROSSLINK_2026-12-10.md` and its audit. This is an exact crosslink, not a new Selmer obstruction. It does not define Cipollini's full-five descent; the unresolved audit gate in the 968-fiber branch remains open.


M-88 is registered as a component crosslink inside the existing genus-five/Kummer and K4/Gaussian families, not as an eighth overarching theorem family. The claims registry and ledger record its scope and explicit non-results.


## Genus-five infinity character matrix (M-89)

The six half-Kummer functions (\tau+y_i) and (y_i+y_j) have divisors supported at the eight rational infinity points, with coefficient vectors the six weight-one/weight-two characters of (G=(\mathbb Z/2)^3). The missing weight-three character is the triple-product genus-two quotient, whose Jacobian supplies the last two elliptic factors. The 8-by-8 Hadamard matrix is audited; the displayed divisors are principal, so this is a geometric organization result, not a new Selmer obstruction. See `GENUS_FIVE_INFINITY_DIVISOR_CHARACTER_MATRIX_2026-12-10.md`.


## Fifth elliptic factor (M-90)

The complementary elliptic quotient E_B of the triple-product genus-two curve now has an explicit induced point P_B with trivial split-cubic Kummer image and an explicit half Q_B. Its Kummer map uses the same H3 pairwise-product matrix on three new weighted sums; those sums have two square-product difference identities and one exceptional (V^2-U^2)B^2 product. This extends the correlated five-point/five-half package but does not define the paper's full-five descent. See `GENUS_FIVE_FIFTH_ELLIPTIC_QUOTIENT_EXPLICIT_HALF_2026-12-10.md`.


M-90's exceptional weighted-sum factor has a further local restriction: if an odd prime p divides V^2-U^2, then (2/p)=1, so p is 1 or 7 mod 8. Thus the exceptional fifth-half channel splits into a split-Q(i) part (1 mod 8) and an inert-Q(i) part (7 mod 8). No relation p|N or global realization is established.


## Five-factor affine Kummer gluing (M-91)

The weighted E_B input classes satisfy an exact squareclass identity in terms of the six unweighted half-functions. The fifth Kummer vector is therefore an affine function of the first three pairwise quotient vectors and the Sigma quotient vector, with a fixed offset depending only on U,V,W. The combined 15x6 map still has rank 5 and the common all-six twist remains in its kernel. This is a useful gluing relation for the full-five audit, but it does not resolve the common twist or compute the Jacobian Selmer group. See `FIVE_FACTOR_KUMMER_GLUE_AFFINE_COMMON_TWIST_2026-12-10.md`.

M-91's composition with M-28's sparse local image has rank two and identifies opposite sum-K4 edges in pairs (BE/GD, BG/ED, BD/EG). This is a deterministic coarsening; M-46's four-quotient map still distinguishes all seven admissible local states.


The five-branch scope and integrity snapshot is recorded in `BRANCH_REFRESH_AUDIT_2026-12-10.md`; it preserves the independent Claude cyclotomic line and distinguishes the package-level 968 manifest from a Git-tree index.


## M-92 — fifth-factor weighted prime support meets the physical B-star (2026-12-10)

The M-90 exceptional weighted pair satisfies
\[
(VE+UG)(VE-UG)=(V^2-U^2)B^2.
\]
For an odd prime p dividing either weighted form, either p divides the physical edge B or p divides V²−U². In the latter case W²=U²+V² and gcd(U,V)=1 imply (2/p)=1, hence p≡1 or 7 mod 8. Therefore every p≡3 or 5 mod 8 in either weighted form must divide B; in particular, 5 in the weighted pair is forced onto B. Combining with M-75's one-atom 5-support law, its physical atom must be one of v,e,q_B, precisely the B-star support of the genus-five curve in M-88. The exceptional 1/7 mod 8 primes split/inert in Q(i), respectively. This is a necessary support refinement only: it does not force 5 into the weighted pair, determine valuations/orientations, or solve E1. Full proof and bounded audit: WEIGHTED_SUM_EXCEPTIONAL_PRIME_SUPPORT_BSTAR_2026-12-10.md and weighted_sum_exceptional_prime_split_audit.py.


## M-93 — the omitted triple character is the opposite-edge involution (2026-12-10)

M-89's six half-function characters are all nonzero elements of \(\mathbb F_2^3\) except the triple character \(\chi_{UVW}\). Addition by this omitted character pairs \((\chi_U,\chi_{VW})\), \((\chi_V,\chi_{UW})\), and \((\chi_W,\chi_{UV})\). Under M-88's exact second-K4 labeling these are precisely \((BE,GD)\), \((BG,ED)\), and \((BD,EG)\), the opposite-edge pairs that M-91's fifth-factor Kummer map identifies on the sparse one-hot image. Moreover, the stabilizer of \(\chi_{UVW}\) in \(GL(3,2)\) is order 24 and acts on the six remaining characters exactly as \(S_4\) acts on the edges of \(K_4\). This explains the existing M-91 collapse by character theory. The physical atom K4 and genus-five second K4 have isomorphic abstract edge representations, but no equivariant arithmetic map between them is proved. See GENUS_FIVE_CHARACTER_K4_OPPOSITE_EDGE_S4_CROSSLINK_2026-12-10.md and its finite-group audit.


## Main-branch crosslink refresh and M-94 (2026-12-10)

The canonical working tree is now \`main\`, following the three-parent consolidation recorded in \`BRANCH_CONSOLIDATION_AUDIT_2026-12-10.md\`. Earlier snapshot labels in this file and in historical atlas headers refer to their original source snapshots, not the current canonical branch. The post-consolidation inventory/index refresh is tracked separately; do not rely on pre-merge counts or snapshot hashes.

**M-94: a shared K3 incidence operator.** The physical opposite-edge compression \(O\) and the genus-five opposite-edge compression \(\Pi\) factor through the same \(3\times3\) matrix \(H\), the vertex-edge incidence matrix of a triangle:
\[
T=HO,\qquad \Phi=H\Pi.
\]
Here \(T\) is the physical derived-triangle character map and \(\Phi\) is the fifth elliptic quotient's Kummer linear map. The three outputs align after a stated bijection of the three perfect-matching classes. This reveals a common rank-two/even-weight code and a common diagonal twist kernel in two previously separate coordinate systems. It does **not** identify the physical atom inputs with genus-five sum-form inputs. The missing arithmetic bridge is a valuation-sensitive map \(Ox\leftrightarrow\Pi s\) that respects cancellations and the singleton-B exceptional state. Full derivation and a pure-Python exhaustive audit are in \`PHYSICAL_GENUS_FIVE_OPPOSITE_EDGE_QUOTIENT_INTERTWINING_2026-12-10.md\` and \`physical_genus_five_opposite_edge_intertwining_audit.py\`.

**Current research frontier remains unchanged:** the global perfect-cuboid problem is open; E1 is unproved. The most important remaining arithmetic bottlenecks are (i) q_B/q_C residual-side orientation under the master-hit quartic and shared six-Gaussian gluing, (ii) q_A residual square parity beyond the known signed channel, (iii) the physical-atom to genus-five sum-form valuation map, and (iv) extension beyond the rank-two T branch. No local or matrix crosslink closes these global gaps.


**M-95: legacy Gaussian twist meets the physical opposite-edge K4.** In the older \(Q(i)\)-coordinate \(s=(B+iC)/(D-A)\), the rational twist class \(c_1=[s]\) is exactly \([2eq_A]\) if \(v_2(B)<v_2(C)\), and \([eq_A]\) if \(v_2(C)<v_2(B)\), where \(e=\gcd(B,C)\) and \(q_A=\gcd(A,G)=\gcd(A,D)\). Thus the older twist class is the physical opposite-edge matching class \(Z=[eq_A]\), with the factor of 2 selected by the same 2-adic orientation that appears in the quarter-character framework. This sharpens docs/20's prior support-only containment. The proof uses only the two right triangles \((A,G,D)\) and \((B,C,G)\); it does not use all cuboid face-diagonal conditions and is not an obstruction. The exact derivation and bounded two-triangle regression are in \`LEGACY_GAUSSIAN_TWIST_TO_PHYSICAL_OPPOSITE_EDGE_CLASS_2026-12-10.md\` and \`legacy_gaussian_twist_atom_crosswalk_audit.py\`. The audit checked 1,702 primitive-triangle pairs in both parity orientations; it is a finite consistency check, not the proof.


## Consolidated inventory verification (2026-12-10)

After the crosslink updates, the canonical main tree contains 447 tracked blob files: 451 entries in research/repository_index.json (the index excludes its own self-referential blob) and 218 entries in ARTIFACT_INDEX.json. The 44 byte-preserved branch-conflict variants remain categorized as branch archives. A path-and-blob-SHA comparison against the live Git tree found zero missing or mismatched entries in either index. The repository index covers the full tree; the artifact index covers the executable, formalization, data, transcript, workflow, and selected handoff subset.


**M-96: the BC atom is the only possible common 3/5 channel.** M-95 puts the legacy \(c_1\) support in \(\{e,q_A\}\); M-92 puts any 3- or 5-divisor of the fifth-factor weighted sums in the B-star support \(\{v,e,q_B\}\). Their intersection is only \(e=\gcd(B,C)\). For 5, M-75's unique-atom theorem yields a complete six-atom possibility table; for 3, the q-atoms are units. This sharply localizes where the old twist and fifth-factor weighted Kummer channels can overlap, but it does not force a weighted-sum divisibility or an obstruction. See \`LEGACY_TWIST_FIFTH_FACTOR_3_5_SUPPORT_INTERSECTION_2026-12-10.md\`.


**M-97: the entire legacy twist triple is the physical opposite-edge matching triple.** The older \(Q(i)\) twist coordinates satisfy \((c_1,c_2,c_3)=(2^\epsilon Z,Y,X)\), where \(X=[u q_B]\), \(Y=[v q_C]\), \(Z=[e q_A]\), and \(\epsilon=1\) exactly when \(v_2(B)<v_2(C)\). M-95 supplies \(c_1\); the new norm identities and prime-by-prime gcd analysis give \(c_2=Y\) and \(c_3=X\). This is a full squareclass-coordinate bridge from the legacy twist model to the modern physical K4, not an identification of their covering curves or Selmer groups. See \`LEGACY_GAUSSIAN_FULL_TWIST_OPPOSITE_EDGE_DICTIONARY_2026-12-10.md\`.


**M-98: the B-star selects one atom from each legacy twist matching.** M-97's three twist supports are \(\{e,q_A\},\{v,q_C\},\{u,q_B\}\). For 5-adic support, M-92 and M-75 put weighted-sum divisibility in the B-star \(\{v,e,q_B\}\), giving intersections \(\{e\},\{v\},\{q_B\}\). At 3, M-92 only forces \(3\mid B\); the possible shared twist channels are \(c_1/e\) and \(c_2/v\), with \(c_3\) excluded. This creates a three-channel target for future valuation comparisons, but does not force divisibility or determine a Kummer sign. See \`LEGACY_TWIST_BSTAR_OPPOSITE_MATCHING_TRANSVERSAL_2026-12-10.md\`.

**M-99: three programs share a K3 matching-character interface.** M-94 factors the physical derived-triangle and genus-five fifth-factor maps through the same \(K_3\) incidence matrix \(H\); M-97 identifies the legacy Gaussian twist triple as \(\xi=(c_3,c_2,2^\epsilon c_1)\). Thus the legacy \(Q(i)\) coordinates are a third chart on the same three-dimensional squareclass interface, with a global \([2]^\epsilon\) squareclass factor whose valuation-parity effect is confined to \(p=2\). The actual inputs to the two M-94 maps and the covering curves remain distinct. See \`LEGACY_TWIST_COMMON_K3_MATCHING_INTERFACE_2026-12-10.md\`.


**M-100: quarter-character products have a fixed legacy-twist normal form.** Combining the quarter-character square/twice-square rules with M-97 gives \(([W_A],[W_B],[W_C])=(c_2c_3,2c_1c_2,c_1c_3)\), independent of which even edge has the larger 2-adic valuation. Their product is \([2]\). Dividing the middle coordinate by 2 recovers the exact M-20 \(K_3\) pairwise-product map, and the legacy total product fixes its diagonal common-twist ambiguity. This is a necessary squareclass identity, not an obstruction. See \`LEGACY_TWIST_QUARTER_CHARACTER_NORMAL_FORM_2026-12-10.md\`.


**M-101: the legacy Gaussian parameter is exactly the modular \(X(8)\) parameter.** The cuboid equation gives \(s=(B+iC)/(D-A)=(A+D)/(B-iC)=\xi\). Therefore the modular twists are \((d_1,d_2,d_3)=(2c_1,c_3,c_2)=(2^{1+\epsilon}Z,X,Y)\). This directly connects the \(X(8)\) twist classes to the physical opposite-edge atoms. It is a squareclass/input identification only, not an equivalence of covering curves or Selmer groups. See \`LEGACY_GAUSSIAN_X8_PARAMETER_IDENTIFICATION_2026-12-10.md\`.


**M-102: exceptional-prime support in modular \(X(8)\) coordinates.** For a 5-divisor shared by a fifth-factor weighted sum, the unique 5-atom is \(e,q_B,\) or \(v\), selecting modular twist \(d_1,d_2,\) or \(d_3\); the quarter-character \(W\)-triple then has exactly two coordinates with odd 5-valuation. At 3, the only possible common weighted-sum/twist channels are \(d_1/e\) and \(d_3/v\), while \(d_2/u\) is excluded. These are support statements only. See \`LEGACY_GAUSSIAN_X8_EXCEPTIONAL_PRIME_SUPPORT_2026-12-10.md\`.


**M-103: the modular exceptional-prime channels sharpen the E1 signatures.** If 5 divides a fifth-factor weighted sum, the only E1 support patterns are \(000,010,111\): the \(010\) case is the \(q_B/d_2\) channel, while \(e/d_1\) and \(v/d_3\) give equal support \(000/111\). At 3, the three E1 normalizers always have equal valuation because the q-atoms are 3-units. This is a support refinement only. See \`LEGACY_X8_E1_EXCEPTIONAL_PRIME_SIGNATURES_2026-12-10.md\`.


**M-104: independence audit.** The repeated \(K_3\) matrices and legacy/\(X(8)\) twist dictionaries are coordinate redundancies; the fifth Kummer block adds no rank. Physical atoms, sparse Kummer support, E1/Gaussian conditions, Euclid-factor placement, and weighted-sum support are complementary constraints. M-102/M-103 give conditional pruning, not an obstruction. The next arithmetic target is to derive valuations and leading-unit signs of the fifth weighted sums separately on \(v,e,q_B\). See \`INDEPENDENCE_AUDIT_AND_NEXT_ARITHMETIC_TARGET_2026-12-10.md\`.


**M-105: E1 and physical K4 body-diagonal gcd atoms are exactly equal.** The Pythagorean identities imply \(\gcd(A,G)=\gcd(A,D)\), \(\gcd(B,F)=\gcd(B,D)\), and \(\gcd(C,E)=\gcd(C,D)\). Thus the E1 cross-gcds used in the Gaussian twist dictionary are literally the physical K4 atoms, not merely analogous labels. See \`E1_CROSS_GCDS_EQUAL_PHYSICAL_K4_BODY_ATOMS_2026-12-10.md\`.


## M-106 — global E1 prime allocation

Added GLOBAL_E1_PRIME_ALLOCATION_CONSTRAINT_2026-12-10.md. It composes the exact E1 gcd split, automatic q_B/q_C residual parity, and the branch-specific signed q_A Gaussian channel. The result says that q_B/q_C primes cannot be odd-exponent E1 blockers; remaining obstruction primes lie outside H=q_Bq_C. It is a necessary-condition synthesis, not an E1 proof. The all-odd rank-two T restriction on q_A signs is not extended to other branches.


## Integrated global constraints M-107–M-111 (2026-12-11)

- **M-107 — six-leg product parity.** For each odd prime (pmid N=\operatorname{sf}(ABCD/2)), the product of the six normalized matching-triangle legs has odd (p)-adic valuation. This is a scalar consequence of M-83's valuation-leader star, not a contradiction.
- **M-108 — four-prime lower bound.** Using M-80's externally CI-build-verified edge-prime bounds, (\omega(N_{\rm odd})\ge4) by the seven-incidence count across the three edges. The count is sharp as an abstract support pattern.
- **M-109 — equality rigidity.** Given (\omega(N_{\rm odd})=4), the body diagonal must be a prime power and the remaining edge-prime supports have one of three patterns.
- **M-110 — five-prime lower bound.** Korec 1992, Theorem 5.1 excludes the prime-power diagonal forced by M-109, so (\omega(N_{\rm odd})\ge5), still conditional on M-80.
- **M-111 — fifth-half inert-prime parity.** For the exceptional weighted pair (VE\pm UG), the total (7\bmod8) valuation parity is exactly (1_{C>A}). It does not force this prime into (N) or a physical gcd atom.

The global star-divisor note packages M-83 into (\gcd(N_{\rm odd},L_{XY})=N_XN_Y) for all six normalized matching-triangle legs. The prior-art note compares this formulation with Roberts (2010), Plick (2017), and van Luijk's reviewed thesis. M-80's exact theorem-introducing Lean commit has a successful core `lake build`; M-108–M-110 and their M-113/M-115 descendants are now hand-proof-in-scope. The finite M-108/M-109 support audits were independently replayed. See the five theorem notes and bounded audit scripts catalogued in `research/FILE_CATALOG.md`.


## M-112 — cubic divisibility of the six normalized legs (2026-12-10)

The weighted valuation-leader star gives an exponent refinement of M-107. Partition \(N_{\rm odd}\) into \(N_1\) (singleton vertex support) and \(N_2\) (two-vertex physical gcd-atom support). For the product \(\mathcal P\) of all six normalized legs in the three matching triangles,
\[
\boxed{N_1^3N_2^5\mid\mathcal P.}
\]
At a singleton prime the exact exponent is \(3r\), with \(r\) odd; at an atom prime it is \(3r-s\ge5\), with \(r>s>0\) and \(r+s\) odd. Hence \(N_{\rm odd}^3\mid\mathcal P\), and \(N_2^2\mid\mathcal P/N_{\rm odd}^3\). The proof is branch-independent and universal under the primitive cuboid hypotheses; the companion audit checks 456 admissible local valuation patterns through bound 12. This is a stronger necessary divisibility condition, not a contradiction: no independent upper bound for \(\mathcal P\) is known. See [CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md](../CUBIC_SIX_LEG_DIVISIBILITY_CONSTRAINT_2026-12-10.md).


## Research-tool literature sweep (2026-12-10)

A broad tool-level sweep has been added in [RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md](../RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md), extending the existing [RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md](../RESEARCH_TOOL_LITERATURE_ATLAS_2026-12-10.md). New primary-source checks cover Hast's genus-five two-cover descent, Bruin–Stoll's Mordell–Weil sieve algorithm, Wongpradit–Sangwisut's Gaussian Pythagorean group, and the geometric quadratic Chabauty coefficient bound of Duque-Rosero–Hashimoto–Spelier. The latter gives a potentially reusable all-order p-adic height coefficient estimate, but its explicit constant and coordinate normalization must be verified before applying it to our \\(\\rho\\) series. The supplement inventories actual repository scripts and distinguishes established algorithms from cuboid-specific maps and experimental prototypes.


## Research-tool literature second pass (2026-12-10)

The second pass of the tool-literature sweep is integrated into [RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md](../RESEARCH_TOOL_LITERATURE_SWEEP_SUPPLEMENT_2026-12-10.md), Sections 5.1–5.5. It maps the \\(X(4)\\) coordinate in `scripts/isogeny_mod3.py` to Livné–Yui's standard Legendre parameter, links the biquadratic class-group experiments to Zanardo–Zannier and PARI/GP's `bnfinit` documentation, and records the Gaussian Picard ball-quotient references behind `picard_lattice_volume_crosscheck.py` and the rational-curve scripts. It also inspects the core scripts in Sato's tagged v1.0.0 repository while retaining the manuscript's unrefereed, AI-generated, unverified status. Important implementation caveats are recorded: `bnfinit(P,1)` is still GRH-conditional without `bnfcertify`, and numerical height-matrix determinants in the rank-three search are not rigorous rank certificates.


## Consolidated-main research-tool inventory reconciliation (2026-12-10)

The research-tool literature sweep was rechecked against canonical `main` after branch consolidation: 477 tracked files (476 entries excluding the self-index), 154 executable/formalization source files, and 148 bibliographic source records. The implementation supplement now maps the full code tree into method families and records direct prior art, reuse instructions, and non-equivalence cautions. The main reusable prior art includes Peschmann/Cipollini for master tuples and bounded fibers; Wongpradit–Sangwisut, Zanardo–Zannier and Yekutieli for individual-triangle Gaussian orientation; Bruin–Stoll and Hast for MW sieves/two-cover descent; Duque-Rosero–Hashimoto–Spelier for geometric quadratic-Chabauty coefficient bounds (normalization-dependent); Stoll–Testa/Freitag–Salvati Manni/Beauville/Top–Yui for surface geometry; and Asiryan for the Sharipov polynomial families.

The candidate project-specific work remains the exact shared-side six-triangle compatibility, physical six-atom observation/valuation maps, and proved atom-to-E1/Kummer/torsion cross-model translations. This is a literature-search assessment, not a novelty certificate. AMRAL's Gaussian common-hypotenuse, (p^2q), and fixed-slice work is recorded as close provisional grey-literature overlap, not peer-reviewed proof.


## New E1 global prime-allocation constraint (2026-12-10)

A hand proof now establishes that any hypothetical perfect cuboid with standard master tuple and E1 square root (S=\sqrt{f_1}) satisfies the exact identity (gcd(S,abmn)=q_Bq_C). Equivalently, the two physical diagonal cross-atoms are exactly the full common prime-power content between the E1 square root and the four Euclid parameters. The proof is the complementary Pythagorean identity (S^2+(V_1V_2)^2=(W_1W_2)^2) plus (gcd(W_1W_2,V_1V_2)=q_Bq_C). It is a derived global necessary condition within M-79, not a contradiction or a proof of E1. Peschmann's E1 decomposition and Cipollini's bounded-fiber master-tuple framework are prior art; the exact parameter-product gcd formulation was not located in the inspected primary texts. See `E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md`.


## M-116 — three-matching hypotenuse square-product law (2026-12-10)

The three primitive matching-derived hypotenuses factor pairwise through three positive integers:
\[
x_E=E/(vq_C),\quad x_F=F/(uq_B),\quad x_G=G/(eq_A),
\qquad (h_A,h_B,h_C)=(x_Ex_F,x_Ex_G,x_Fx_G).
\]
Consequently their product is the explicit integer square \((x_Ex_Fx_G)^2\). This is a new cross-matching factorization/parity law relative to the literature corpus inspected; it is not an obstruction and does not prove any one hypotenuse is square. Composing with the branch-independent M-83 valuation-star theorem further gives \(\gcd(N,x_Ex_Fx_G)=1\) for \(N=\operatorname{sf}(ABCD/2)\). See THREE_MATCHING_HYPOTENUSE_SQUARE_PRODUCT_THEOREM_2026-12-10.md.

## Cross-network theorem M-118 (2026-12-11)

Added SIX_HYPOTENUSE_CROSS_NETWORK_SQUARECLASS_THEOREM_2026-12-11.md. Combining M-116's matching-hypotenuse square product (h_Ah_Bh_C=Z^2) with M-117's body-hypotenuse gcd lattice gives (H_AH_BH_C=D^2T), (T=gcd(H_A,H_B,H_C)), and hence the exact six-hypotenuse identity (h_Ah_Bh_CH_AH_BH_C=(DZ)^2T). Thus the squarefree class of the product of all six primitive hypotenuses is precisely sf(T). Since M-116 gives gcd(Z,sf(ABCD/2))=1 and D is odd, gcd(Z,D)=1. This is an exact synthesis of the matching and body triangle networks, not a nonexistence result. The prior-art review is targeted, not exhaustive.


## M-119 — six-triangle diagonal-prime isolation (2026-12-11)

M-119 composes M-116, M-117, and M-83 into a prime-incidence theorem for all six primitive triangle hypotenuses. Every odd prime dividing the body diagonal is absent from all three matching-derived primitive hypotenuses, but divides exactly two or three of the three primitive body hypotenuses. It divides all three exactly when it divides the residual common content \(T=D/(q_Aq_Bq_C)\); the two-occupancy case is a diagonal atom whose physical-edge endpoint has larger valuation than \(D\). Thus \(T\) is exactly the triple-overlap layer of the body Gaussian representations, while \(q_A,q_B,q_C\) describe the exceptional two-overlap layers. The note also aligns this residual layer with the E1 common-content \(q_Bq_C\) and signed-exclusive \(q_A\) channels. This is a provisional synthesis-level novelty claim, a corollary of existing exact theorems, and not a square assertion or nonexistence result. See [SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md](../SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md).


## M-120 — E1 residual body-overlap exponent gap (2026-12-11)

Assuming the master-square and E1-square conditions, let \(S=gD\). If an odd prime \(p\mid T=D/(q_Aq_Bq_C)\) lies on a diagonal atom \(XD\), write \(d=v_p(D)>x=v_p(X)>0\). Then \(v_p(T)=d-x\). The E1 gcd channels determine the absorbed endpoint exponent exactly: on the \(q_A\) stratum, \(v_p(U_1U_2)=v_p(g)+x\), so the normalized gcd \(\gcd(S,U_1U_2)/g\) has exponent \(x\); on the \(q_B\) or \(q_C\) stratum, \(v_p(abmn)=x\). Thus the normalized gcd fingerprints see \(x\), not the residual gap \(d-x\). This is an exact conditional valuation theorem and a warning against inferring parity of \(v_p(T)\) from gcd minima alone. It does not show the full E1 square equations are blind to that gap. See [E1_RESIDUAL_BODY_OVERLAP_EXPONENT_GAP_THEOREM_2026-12-11.md](../E1_RESIDUAL_BODY_OVERLAP_EXPONENT_GAP_THEOREM_2026-12-11.md).


## M-133 — pairwise face-diagonal overlap primes modulo 8

For every hypothetical primitive perfect cuboid with integral body diagonal, every prime dividing one of the matching/face overlap factors \(r_{EF},r_{EG},r_{FG}\) is \(1\bmod8\). The proof uses the three face-diagonal identities: a prime dividing two face diagonals but not the third forces both \(2\) and \(-2\) to be quadratic residues. Hence all three overlap factors are \(1\bmod8\). If \(\epsilon_E=1\), then \(x_E\equiv1\pmod8\), and cyclically; thus M-132's singular matching/face case has at least two normalized face-diagonal quotients congruent to 1 mod 8. Also, the primitive matching triangles T_B,T_C have even legs with the same 2-adic valuation, giving x_E≡x_F mod 8 for every cuboid. Thus if the singular unit-epsilon pair includes ε_G, all three x-coordinates are 1 mod 8; the pair ε_E=ε_F=1 leaves x_G unrestricted by this argument. This adds a physical congruence restriction but does not eliminate the singular case.

Primary note: `PAIRWISE_FACE_DIAGONAL_OVERLAP_PRIMES_MOD_8_THEOREM_2026-12-11.md` (M-133).

## M-162 — quarter-character / matching-leg / nine-hypotenuse squareclass bridge

A full main-branch crosswalk from M-100 through M-161 yields the exact identity
\[
\left[\frac{(W_AW_BW_C)\,L6}
{G3(H9)\,\prod_{K\in H9}K}\right]
=\left[\operatorname{sf}(ABCD/2)\right].
\]
The six-atom class [P] cancels: M-142 and M-161 give the area/matching-leg quotient class [NP], while M-160 gives the area/three-fold-hypotenuse-energy quotient class [P]. This is an exact hand-proved synthesis. It uses no E1 assumption and does not prove that N is a square or that a perfect cuboid cannot exist. The targeted literature scan found adjacent congruent-number, Gaussian-cuboid, and rational-cuboid work but no equivalent quotient; priority is provisional, not exhaustive.

Primary note: QUARTER_CHARACTER_MATCHING_LEG_NINE_HYPOTENUSE_N_SQUARECLASS_BRIDGE_2026-12-11.md (M-162).


## M-174 — two-adic quarter-character / eighteen-network crosswalk (2026-12-11)

For a hypothetical primitive perfect cuboid, put b=v2(B), c=v2(C), m=min(b,c), M=max(b,c), and epsilon=1 exactly when b<c. Since v2(N)=b+c-1 and v2(P)=m, M-173's quotient [L6/Pi18]=[NP] has 2-adic valuation parity M-1. M-100's individual quarter-character [W_C]=c1c3 has 2-adic valuation parity epsilon+m (and [W_B] differs by one). Thus these two coordinates, with the known edge ordering, recover the parities of both even-edge valuations. The fixed total product [W_AW_BW_C]=[2] alone does not determine the larger-edge parity; that tempting inference is a false positive. Hand proof; no E1 or nonexistence consequence. See [TWO_ADIC_QUARTER_CHARACTER_EIGHTEEN_NETWORK_CROSSWALK_2026-12-11.md](../TWO_ADIC_QUARTER_CHARACTER_EIGHTEEN_NETWORK_CROSSWALK_2026-12-11.md).


## M-175 — six matching legs / nine primitive areas quotient orientation crosswalk

The early M-83 weighted matching-leg star and the later M-142/M-167 nine-area product give a second quotient character, distinct from M-173's eighteen-object quotient. M-161/M-116/M-142 give the exact global identity \([L_6/\Pi_A]=[NPDZ]\), where \(P=uveq_Aq_Bq_C\), \(Z=EFG/P\), and \(N=\operatorname{sf}(ABCD/2)\). For odd \(p\mid N_{\rm odd}\), subtracting the nine-area valuation from the M-83 matching-leg sum gives parity 1 on singleton-edge support, 0 on singleton-D support, \(\max(r,s)\) on an ordinary edge atom, 1 on an edge-leading diagonal atom \(XD\), and 0 on a D-leading diagonal atom. Thus this quotient detects the orientation of diagonal-atom support. At a balanced ordinary-edge prime \(p\mid v,x_E\), M-164/M-171 give parity \(c+\alpha\), agreeing with \([NPDZ]\) through the atom and normalized-hypotenuse factors in \(PZ\). This is a real exact cross-network identity and local character, not a new independent obstruction or E1 result. Targeted literature search found adjacent cuboid/Gaussian/prime-support work but no equivalent quotient; priority remains provisional. Full proof: [SIX_LEG_NINE_AREA_QUOTIENT_ORIENTATION_CROSSWALK_2026-12-11.md](../SIX_LEG_NINE_AREA_QUOTIENT_ORIENTATION_CROSSWALK_2026-12-11.md).


## Main-branch scan — nine-area common content is hypotenuse-blind

M-142's common content \(\Gamma\) is supported only on unequal-valuation ordinary-edge atoms. At such a prime the corresponding normalized face hypotenuse is a unit, and all nine primitive hypotenuses are units. Conversely, M-171's balanced ordinary-atom/normalized-face-hypotenuse overlap forces equal endpoint valuations, so its prime has zero \(\Gamma\)-valuation. Therefore \(\gcd(\Gamma,\prod\mathcal H_9)=\gcd(\Gamma,DZ)=\gcd(\Gamma,\mathcal B)=1\). This answers the apparent area-content/hypotenuse-network overlap: the supports are disjoint, not merely independent in the aggregate. Exact hand proof; targeted literature search found adjacent cuboid prime-support results but no equivalent nine-triangle common-content statement. No new M-number or E1/nonexistence conclusion. Full note: [nine-area common-content / hypotenuse-blindness crosswalk](../NINE_AREA_COMMON_CONTENT_HYPOTENUSE_BLINDNESS_CROSSWALK_2026-12-11.md).


## Main-branch scan — M-92 / M-111 fifth-half prime channels

M-90's exceptional identity (K_+K_-=(V^2-U^2)B^2) is the common source behind M-92 and M-111. Their combined conclusion is: a prime (p\equiv3,5\pmod8) in either weighted factor must divide (B); a 5-divisor is further localized by M-75 to exactly one of (v,e,q_B). A prime (p\equiv1\pmod8) is allowed through (V^2-U^2) and splits in (mathbb Z[i]), with no parity fixed here. A prime (p\equiv7\pmod8) is inert in (mathbb Z[i]), and the total valuation of this class in (K_+K_-) is odd exactly when (C>A). A 7-mod-8 prime may also divide (B); do not call the inert channel disjoint from the B-star. This is a real cross-era local-input decomposition, not a new M-number, Kummer-rank gain, E1 result, or nonexistence proof. Targeted literature search found no publication stating this exact combined dictionary; absolute priority is not claimed. Full note: [M-92 / M-111 exceptional fifth-half prime-channel crosswalk](../M92_M111_EXCEPTIONAL_FIFTH_HALF_PRIME_CHANNEL_CROSSWALK_2026-12-11.md).

## M-133 / M-140 cross-theorem residue: five-fold hypotenuse gcd energy

Added [FIVE_FOLD_HYPOTENUSE_GCD_ENERGY_MOD8_CROSSWALK_2026-12-11.md](../FIVE_FOLD_HYPOTENUSE_GCD_ENERGY_MOD8_CROSSWALK_2026-12-11.md). M-133 says every prime dividing any pairwise normalized-face overlap factor \(r_{EF},r_{EG},r_{FG}\) is \(1\bmod8\); M-124 gives \(R=r_{EF}r_{EG}r_{FG}\), and M-140 gives \(\mathfrak G_5=R\), \(\mathfrak G_4=R^5\Delta\), and \(\mathfrak G_2/\mathfrak G_1=R^4\Delta\). Therefore \(\mathfrak G_5\equiv1\bmod8\) and \(\mathfrak G_4\equiv\mathfrak G_2/\mathfrak G_1\equiv\Delta\bmod8\). Exact hand-proved corollary; \(R\) need not be 1, and no E1 or nonexistence conclusion follows. Targeted literature search found adjacent cuboid/Gaussian and reciprocity ingredients, but no equivalent five-fold energy statement; priority remains provisional.


## Cross-era squareclass scan — eighteen-object aggregate is redundant

Added EIGHTEEN_TRIANGLE_PHYSICAL_ATOM_SQUARECLASS_REDUNDANCY_CROSSWALK_2026-12-11.md. Scanning M-77/M-100 against M-139/M-140/M-159/M-160/M-172 reveals that the eighteen-object product and the nine-area × three-fold-hypotenuse-gcd-energy product have the same squareclass \([2P]\), where \(P=uveq_Aq_Bq_C\). Their quotient is exactly \((DZ/(R^4\Delta))^2\). Thus the apparent extra aggregate is a false positive as an independent parity constraint; it is a second realization of the total six-atom parity character. M-100/M-160 give the same early quarter-character normalization, while M-165 prevents identifying this physical character with the genus-five Kummer diagonal kernel. Targeted literature search found no equivalent cuboid-specific cross-network statement; the answer is an exact internal derivation. No new M-claim, E1 result, or nonexistence consequence.


## Main-branch scan — M-85 versus M-111 inert-prime character

Added [M85_M111_INERT_EUCLID_FACTOR_FALSE_POSITIVE_AUDIT_2026-12-11.md](../M85_M111_INERT_EUCLID_FACTOR_FALSE_POSITIVE_AUDIT_2026-12-11.md). The apparent identification of M-111's (7\bmod8) inert-prime parity with M-85's three matching-triangle Euclid-factor parity code is false in the (C>A) orientation: M-85 has (C_1C_2C_3=W^2), so its aggregate (7\bmod8) valuation is even, whereas M-111 makes that of (K_+K_-) odd. Thus the two products have different squareclasses in that case. Also, (7\bmod8) primes are inert in (ℚ[i]) and cannot be M-85's (q_A) split-Gaussian channel. For (C<A), only the projected inert parity agrees; no full squareclass identity follows. This is a false-positive audit / coordinate-separation result, not a new M-number, E1 proof, or nonexistence result. Targeted literature search found no published statement of this cross-theorem comparison; priority is not claimed.

## Six-leg / area / hypotenuse quotient dependency audit

Added [SIX_LEG_AREA_HYPOTENUSE_QUOTIENT_DEPENDENCY_AUDIT_2026-12-11.md](../SIX_LEG_AREA_HYPOTENUSE_QUOTIENT_DEPENDENCY_AUDIT_2026-12-11.md). Main-branch scan through M-175 identified the exact relation \([L_6/\Pi_A]=[L_6/\Pi_{18}][DZ]\): M-175 is globally dependent on M-173 and M-139. Primewise, the M-173 leader bit and M-139 D-content bit recover both labelled endpoint valuation parities on a diagonal atom; the M-175 orientation bit is their sum. This is a redundancy/consistency audit, not a new independent theorem or cuboid obstruction. Targeted literature search found adjacent cuboid/Gaussian constraints but no equivalent paired quotient decoder; no absolute priority claim.


## Six-leg / 81-entry cross-gcd energy squareclass crosswalk

A main-branch scan found an unrecorded direct comparison between the early six normalized matching-leg product and M-171's corrected 81-entry area–hypotenuse gcd energy. Combining M-175 with M-142/M-139 gives \([\mathcal L_6]=[2N]\); M-171 gives \([\mathscr C]=[D\Omega Z\mathcal B]\). Hence
\[
\left[\frac{\mathcal L_6}{\mathscr C}\right]=[2ND\Omega Z\mathcal B].
\]
At a balanced prime with atom valuation \(c\) and normalized face-hypotenuse valuation \(\alpha\), the local parity is \(\alpha+\min(2c,\alpha)\): it is zero for \(\alpha\le2c\), and equals \(\alpha\bmod2\) for \(\alpha>2c\). Thus the M-171 correction and the \(Z\)-coordinate cancel below the threshold and leave a tail parity above it. This is an exact dependent crosswalk, not an independent cuboid restriction, E1 proof, or nonexistence result. Targeted literature search found adjacent cuboid and Gaussian work but no equivalent six-leg/81-entry identity; priority is not exhaustive. Full derivation and scope: [SIX_LEG_81_CROSS_GCD_ENERGY_SQUARECLASS_CROSSWALK_2026-12-11.md](../SIX_LEG_81_CROSS_GCD_ENERGY_SQUARECLASS_CROSSWALK_2026-12-11.md).


## Full main-branch cross-theorem scan — no new independent character

Added [FULL_MAIN_BRANCH_CROSS_THEOREM_PATTERN_SCAN_2026-12-11.md](../FULL_MAIN_BRANCH_CROSS_THEOREM_PATTERN_SCAN_2026-12-11.md). The ledger-level scan across the early physical/K4 and quarter-character families through the nine-/eighteen-triangle network raised the question whether the eighteen-object product adds a new squareclass character. It does not: M-172 gives \([\Pi_{18}]=[2P]\), and M-139/M-140 give \(\Pi_{18}/(\Pi_A\mathfrak G_3)=(DZ/(R^4\Delta))^2\). This is a real exact pattern but a false positive for novelty/independence; the canonical detailed result was already recorded in EIGHTEEN_TRIANGLE_PHYSICAL_ATOM_SQUARECLASS_REDUNDANCY_CROSSWALK_2026-12-11.md. No new M-number or E1/nonexistence consequence. Targeted literature search found adjacent seven-segment divisibility, body-diagonal prime, and rational-cuboid results, but no equivalent normalized eighteen-object identity; priority is not claimed.


## Fifth-half inert channel versus normalized face-overlap core

Added [FIFTH_HALF_INERT_CHANNEL_FACE_OVERLAP_SEPARATION_2026-12-11.md](../FIFTH_HALF_INERT_CHANNEL_FACE_OVERLAP_SEPARATION_2026-12-11.md). Scanning M-90/M-111 against M-124/M-133 answers whether the fifth-half exceptional inert 7 mod 8 primes can sit in the pairwise normalized-face overlap core: they cannot, since M-133 forces every overlap prime to be 1 mod 8. The inert squareclass is nontrivial exactly when C>A, and lies outside R=r_EF*r_EG*r_FG. The 1 mod 8 part may still overlap; no full coprimality or Selmer/E1 obstruction is claimed. Targeted literature search found adjacent cuboid, Gaussian, and primitive-Pythagorean restrictions but no equivalent cross-network statement; the exact answer is the residue-class intersection of existing theorems. No new M-number.


## Balanced-overlap three-network valuation fingerprint

Added [BALANCED_OVERLAP_THREE_NETWORK_VALUATION_FINGERPRINT_2026-12-11.md](../BALANCED_OVERLAP_THREE_NETWORK_VALUATION_FINGERPRINT_2026-12-11.md). The full-main-branch scan found a cross-era local character not captured by the endpoint parity bits: M-172 sees (c\bmod2), M-175 sees (c+\alpha\bmod2), and M-171's balanced correction sees \(\min(2c,\alpha)\bmod2\). The third coordinate is independent of the first two (profiles (1,1) and (1,3) witness this) and detects odd \(\alpha\le2c\). Targeted literature search found no equivalent statement. This is an exact local synthesis, not a global obstruction; M-154 shows the two local square conditions do not immediately eliminate the balanced profile.


## Cross-era S4 module scan — physical K4 and genus-five character K4
- [Physical K4 / genus-five character S4 module crosswalk](../S4_PHYSICAL_K4_GENUS_FIVE_CHARACTER_MODULE_CROSSWALK_2026-12-11.md) — M-84/M-89/M-93/M-168: the six physical atom edges and six genus-five characters are isomorphic as abstract S4 permutation sets; the omitted triple character is fixed by the S4 stabilizer. The full S4 does not preserve the genus-five cover's three weight-one branch-inertia labels, so this is not a full S4 lift to the fixed curve. Exact representation result and geometric false-positive boundary; no arithmetic obstruction. The explicit labeling is AB↔e_U, BC↔e_V, BD↔e_W, AC↔e_U+e_V, AD↔e_U+e_W, CD↔e_V+e_W after choosing B↔0, A↔e_U, C↔e_V, D↔e_W. The stabilizer of w=e_U+e_V+e_W in GL_3(F_2) has order 24 and is S4. A transposition of 0 and e_U sends e_V to e_U+e_V, so the full group does not preserve the branch inertia set {e_U,e_V,e_W}. This blocks a deck-group-normalizing lift over the displayed base cover, without classifying exceptional automorphisms or unrelated correspondences.


## Four-star genus-five family and induced local system
- [S4-induced four-star genus-five family](../S4_EQUIVARIANT_FOUR_STAR_GENUS_FIVE_FAMILY_2026-12-11.md) — the B-star curve is realized as a relative genus-five family over the cuboid surface; its full stabilizer preimage preserves it, including the i-twisted generator. Inducing across four vertices gives a rank-40 H¹ local system whose four summand labels carry the S4 permutation action. The total fiber action retains the Stoll–Testa sign-kernel extension; no standalone S4 splitting, Picard–Jacobian correspondence, or new arithmetic obstruction is claimed. The B-star relative family is \(Y_A^2=t^2+A^2, Y_C^2=t^2+C^2, Y_F^2=t^2+F^2\), with section \(t=B,(Y_A,Y_C,Y_F)=(E,G,D)\). The B-stabilizer generator \(C\mapsto-iD,D\mapsto iC,F\mapsto-iG,G\mapsto iF\) transports parameters \((A,C,F)\mapsto(A,-iD,-iG)\) and roots \((E,G,D)\mapsto(E,iF,iC)\), preserving the equations. The four conjugate families are indexed by \(\widetilde G/\widetilde H_B\), whose permutation quotient is S4. The sign kernel can act nontrivially on fiber cohomology, so no S4 splitting is asserted. The G-stable smooth locus is the intersection of all 24 translates of the initial B-star smooth locus. This is a genuine relative-family/local-system bridge, not a cycle correspondence or cuboid obstruction.

## M-177 refinement — balanced-prime secondary-Euclid / area-normalizer valuation bridge

The [M-177 note](../BALANCED_PRIME_EIGHTEEN_TRIANGLE_VISIBILITY_CROSSWALK_2026-12-11.md) now also combines M-156, M-171, and M-172 to prove that at a balanced prime, the sign-selected secondary Euclid factor has valuation c while the M-172 area normalizer W has valuation exactly 3c. The eighteen-object product has valuation 7c+4alpha and therefore the same parity c. This is a valuation-magnitude/parity bridge only; it does not identify p-adic unit squareclasses or yield a global obstruction.

## M-178 — global E1/secondary-Euclid product bridge

M-148 and M-39/M-40 give the exact product identity \(r_+r_-(r'-s')(r'+s')=TU_1U_2\). Only balanced primes on \(v,x_E\) or \(u,x_F\) enter the secondary pair; the balanced \(e,x_G\) primes are absent from it. All balanced ordinary atoms contribute their cube to the area normalizer \(W\). For q_A primes in the M-87 branch, M-41/M-44 give the E1 root side \(\rho_1\), M-87 gives the body-secondary factor side \(\tau_p\), and M-85/M-86 locate the same prime in the matching-triangle Euclid factors. M-85's square product checks the \(\rho_1\)-parity but does not determine \(\tau_p\); the global relation remains open.
\n## M-179 — universal physical-atom squareclasses in the genus-five half-Kummer graph

Added [UNIVERSAL_PHYSICAL_ATOM_SQUARECLASSES_GENUS_FIVE_HALF_KUMMER_2026-12-11.md](../UNIVERSAL_PHYSICAL_ATOM_SQUARECLASSES_GENUS_FIVE_HALF_KUMMER_2026-12-11.md). The primitive Pythagorean triples (A,B,E), (B,C,G), (B,F,D), (C,E,D), and (A,G,D) give the odd-prime squareclasses of B+E, B+G, B+D, E+D, G+D as v,e,q_B,q_C,q_A. Substitution into M-27's elliptic-half Kummer formulas extends the first five M-77/M-78 coordinates to every odd prime of every hypothetical primitive cuboid, without the all-odd rank-two T-branch restriction. The only extra coordinate is epsilon_EG=v_p(E+G).

The balanced-prime routing is now complete across the three ordinary atoms incident to the odd edge: v,x_E maps to the BE Kummer edge and one secondary Euclid factor; e,x_G maps to the BG Kummer edge but is absent from the secondary pair; u,x_F is absent from all six odd half-Kummer parities but maps to one secondary Euclid factor. For u,x_F, F^2=A^2+C^2 and v_p(A)=v_p(C)=c, v_p(F)=c+alpha force v_p(A^2-C^2)=2c. Since (E+G)(E-G)=A^2-C^2 and E,G are p-units, E+G is either a unit or has valuation 2c, so the exceptional Kummer parity is even. Thus the three balanced atoms split into complementary half-Kummer/secondary-Euclid channels. This is a universal necessary squareclass map, not an E1 obstruction or nonexistence proof.

## Literature proof audit — Peschmann Theorem 6.2(a) (2026-12-12)
An exact non-torsion point on the s=4 specialization has δ₁=δ₂=−30, δ₃=1 and f(P)=91/289. This contradicts the intermediate squareclass claim f(P)≡2 in the printed proof, but does not contradict f(P) being nonsquare. Treat the δ₃=1 exclusion as unproved by that displayed argument until repaired; do not infer the main theorem is false.
Proof audit: [PESCHMANN_THEOREM_6_2A_SQUARECLASS_AUDIT_2026-12-12.md](../PESCHMANN_THEOREM_6_2A_SQUARECLASS_AUDIT_2026-12-12.md).


## M-192 — minus-factor 2-adic Kummer congruence
Added [M-192](../M-192_MINUS_FACTOR_2ADIC_KUMMER_CONGRUENCE_2026-12-12.md). For the general minus-factor curve (Y^2=X(X-d^2)(X-e^2)), with (d=a^2+b^2), (e=a^2-b^2) odd, every soluble first-isogeny Kummer class has signed representative (delta\equiv1\pmod4); if one quartic coordinate is even, (delta\equiv1\pmod8). Combined with the odd-prime obstruction, this removes all (3\pmod4) prime factors and fixes the sign class modulo four. Necessary local conditions only; the (1\pmod4) support and dual-isogeny image remain unresolved.


## Dual 2-isogeny local Kummer analysis (2026-12-12)
Added [dual-isogeny local analysis](../PESCHMANN_DUAL_ISOGENY_LOCAL_KUMMER_ANALYSIS_2026-12-12.md). At an odd prime \(p\mid a\), \(p\nmid b\), with \(p\mid\delta\), the dual quartic is locally soluble exactly when \(V\) is a unit and \(v_p(U)<2v_p(a)\); this is a coordinate valuation bound, not a restriction \(p\equiv1\pmod4\). At 2, even \(\delta\) forces \(U\) even and \(V\) odd; for odd \(\delta\), the cases \((U,V)\equiv(1,0),(1,1)\pmod2\) force respectively \(\delta\equiv1,5\pmod8\). These are local necessary conditions and do not determine the global Kummer image.


## Fixed ratio 11/61 — exact isogeny Selmer calculation (2026-12-16)

The (E_H) first-isogeny Selmer group has now been computed exactly: it has 32 classes, all locally soluble everywhere. Exhaustive (p^2) checks over all 128 signed squarefree divisors at the seven bad primes eliminate every other class; explicit Hensel witnesses, 2-adic square witnesses, and the Hasse bound at good primes certify local solubility of all survivors. The dual-isogeny Selmer group is exactly trivial. Thus (1le r(E_H)le3); the remaining issue is global rational solubility of the three nontrivial coset representatives, not further local testing. The exact certificate is [here](scripts/11_61_eh_exact_selmer_local.py), with the full derivation in [the fixed-ratio companion](../FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md).


## Fixed ratio 11/61 — higher 2-power descent prepared (2026-12-16)

A Magma driver has been added to run `TwoPowerIsogenyDescentRankBound` on all three rational 2-torsion kernels of (E_H). This is a prepared, unexecuted computation; Magma is unavailable in the current environment. No new rank bound is claimed. The exact established interval remains (1\le r(E_H)\le3), with the three global Kummer cosets unresolved. The driver has since been API-audited and corrected: its rank-bound mode now uses `MaxSteps:=6`, `Cutoff:=0`, and leaves `ReturnFourCoverings` false (the latter is a separate mode that ignores the step limit). It remains prepared but unexecuted. No new rank bound is claimed. See [the corrected driver](scripts/11_61_eh_higher_2power_magma.m) and [journal Entry 18](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md).


## Fixed-ratio audit correction (2026-12-16)

The previously recorded (11/61) parity proof is withdrawn: it used the false identity (3721=121\cdot31). The exact reduction and (399\mid ab) local support condition remain valid, but (11/61) is **open**. The (3/5) modulo-5 proof in the fixed-ratio ledger is also withdrawn: (-1) is a square modulo (5), not a nonsquare, so that argument proves no contradiction. See [research journal Entry 20](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md) for the complete audit and the universal exceptional-ratio system.


## Fixed ratio 3/5 — proved impossible (2026-12-16)

The exceptional \(3/5\) case is now excluded by a hand-checked factorization and 2-isogeny descent; no computer algebra is used. This supersedes the earlier audit entries marking \(3/5\) open. The former modulo-5 nonsquare proof remains withdrawn. Full derivation: [FIXED_RATIO_3_5_IMPOSSIBILITY.md](../FIXED_RATIO_3_5_IMPOSSIBILITY.md). The current fixed-ratio ledger has been updated.


## Audit correction — 5/13 genus-five/Stoll block was actually 11/61 (2026-12-17)

A direct comparison of the exact reduction notes found a material target conflation. The diagonal genus-five curve
\[
H^2=a^2+b^2,\quad M^2=3721a^2+121b^2,\quad N^2=121a^2+3721b^2
\]
is the 11/61 fixed-ratio curve, as recorded in FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md. It is not the 5/13 system
\[
U^2+V^2=k^2,\quad X^2=169U^2+25V^2,\quad Y^2=25U^2+169V^2.
\]
The previous 5/13 genus-five route note and the associated 5_13_stoll_*, 5_13_ten_diagonal_models.py, and 5_13_Ha_model_quartic_audit.py calculations are therefore misattributed and must not be used as evidence for 5/13. Entry 48 of the research journal is superseded on this point. The earlier 11/61 material remains a separate research record.

The correct 5/13 path is the paired-factorization/Gaussian-product reduction at the beginning of this status file, together with the exact map calculation in research/5_13_FULL_COVER_E0_AND_GENUS5.md and research/scripts/5_13_full_cover_E0_maps.py.

### Exact 5/13 full-cover map milestone (2026-12-17)

All sixteen surviving full-cover models (four (d,e) pairs, two cases, two signs) now have explicit rational birational maps to
\[
E_0:\ y^2=x(x+4225)(x+9409).
\]
The boundary point maps to (-9409,0); the normalized Kummer functions are [x+9409] and [-x(x+9409)]. Positivity is exactly
\[
-9409<x<-6305,\qquad y>0.
\]
The exact standard-library script checks the maps, inverse identities, Kummer translation, and the positivity endpoints.

Reinstating the original Pythagorean condition on the Gaussian legs gives a quartic with Jacobian
\[
E_{65}:\ \mathcal Y^2=\mathcal X^3-9360^2\mathcal X.
\]
Its pullback to E0 is universal across the sixteen models and yields the squarefree genus-three curve C3 and genus-five quotient C5:
\[
C_3:\ W^2=H(x),\qquad
C_5:\ V^2=x(x+4225)(x+9409)H(x),
\]
\[
H(x)=((x+4225)^2+4680^2)^4+
18720^2[x(x+4225)(x+9409)]^2.
\]
The full fiber product X9 has genus nine and Jacobian isogenous to E0 x J(C3) x J(C5). Every original solution yields a rational point on C5 in the positive interval and a lift to X9. C5 alone is a necessary quotient; rational points need not lift.

The genus-five quotient C5 has a further genus-two quotient C2: v^2=tau((tau-5184)^4+18720^2*tau^2), with positive solutions mapping to 0<tau<1024, v<0. Its Jacobian is isogenous to E+ x E-. Exact 2-isogeny descents give rank(E+)=1 and rank(E-)=2, hence rank J(C2)=3; ordinary Chabauty on C2 is unavailable. The derivations and certificates are in research/5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md, research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md, and the two corresponding scripts.

A further exact descent proves every rational C2 point has square tau. For a positive solution write tau=rho^2 with 0<rho<32; the C5 lift also forces z0^2=(rho^2-1024)(rho^2-26244). See research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md and its script.
The auxiliary genus-one quartic D0: z0^2=(rho^2-1024)(rho^2-26244) has Jacobian rank exactly 1, by the 2-isogeny descent in research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md and its script. An explicit non-torsion point is (rho,z0)=(10656754/55031, 61364718669408/3028410961), with rho>32. The quartic is birational to G:y^2=(x-6305)(x+3104)(x-2080), with 0<rho<32 equivalent to x>12610; its non-torsion point has a double in the interval, rejected by the D condition modulo 43. The exact model, map, and audit are in research/5_13_D0_EXPLICIT_NONTORSION_POINT.md and research/scripts/5_13_D0_explicit_nontorsion_point.py.

5/13 remains open. The simultaneous D,D0 fiber product is birational to the full genus-nine X9, via rho=-y/x, z=W/x^2, z0=x-6305^2/x and inverse x=(rho^2-13634+z0)/2, y=-x*rho, W=x^2*z. Thus there is no separate C5/X9 lifting step after both D and D0 conditions are imposed. The original positive branch is 0<rho<32, z>0, z0<0, equivalently -9409<x<-6305, y>0, W>0. The D quotient has an additional V4 decomposition J(D) ~ E_Q x J(C2); an exact 2-isogeny descent gives rank(E_Q)=1 and hence rank J(D)=4, exceeding its genus 3. Together with rank J(D0)=1, the alternate V4 decomposition gives rank J(X9) >= 5. Ordinary Chabauty on D is unavailable. See research/5_13_D_GENUS3_JACOBIAN_RANK4.md and its script. The remaining tasks are rational-point control on X9 in this region and the original primitive gcd/forced-support condition 11134893 | UV. Do not infer impossibility from rank(E0)=1, rank J(C2)=3, rank J(D)=4, the lower bound rank J(X9)>=5, or square tau alone. Full map and exact audit: research/5_13_X9_RHO_FIBER_PRODUCT_MODEL.md and research/scripts/5_13_X9_rho_fiber_product_map.py.


## Final correction — fixed ratio 5/13 proved impossible (2026-12-17)

The previously recorded open status is superseded. The exceptional 5/13 case is now excluded by a short quotient argument:

1. The exact square-coordinate descent gives \(\tau=\rho^2\), \(0<\rho<32\), for any hypothetical positive solution.
2. The rational discriminant of the \(C_5\) quadratic lift gives \(z_0^2=(\rho^2-1024)(\rho^2-26244)\).
3. Multiplying the two square equations gives a rational point on the genus-two curve
   \[
   \eta^2=Q(t)(t-1024)(t-26244),\quad t=\rho^2\in(0,1024).
   \]
4. Its reciprocal quotient maps to \(E:y^2=x^3+704545920^2x\), with
   \[
   x=780420096\left(1-\frac{37636}{u}\right),\quad
   u=\frac{(t+5184)^2}{t}.
   \]
   The interval forces \(u>37636\), hence \(x>0\).
5. The elliptic curve is isomorphic to \(Y^2=X^3+X\), whose rank is zero and whose rational points are exactly \(O,(0,0)\). Contradiction.

Thus the fixed ratio \(5/13\) is impossible. Combined with the elementary square-gap argument for every other feasible denominator, all feasible reduced ratios \(5/n\) are excluded.

Proof: [FIXED_RATIO_5_13_IMPOSSIBILITY.md](../FIXED_RATIO_5_13_IMPOSSIBILITY.md). Exact certificate: [5_13_G2_rankzero_obstruction.py](scripts/5_13_G2_rankzero_obstruction.py). This is a fixed-ratio result only; it does not solve the unrestricted perfect-cuboid problem.


## Audit correction — the attempted 5/13 rank-zero exclusion is withdrawn (2026-12-17)

The preceding entry claiming 5/13 impossible is withdrawn. It made a false Q-isomorphism assertion:
\[
704545920=130\cdot2328^2,
\]
so the elliptic quotient \(y^2=x^3+704545920^2x\) is Q-isomorphic to
\[
E_{130}:Y^2=X^3+130^2X,
\]
not \(Y^2=X^3+X\). The corrected exact 2-isogeny descent gives \(\operatorname{rank}E_{130}(\mathbb Q)=2\), and \(E_{130}\) has rational points in the image interval \(0<X<144\). Thus the purported contradiction is invalid.

The reciprocal quotient map and the reduction to
\[
\eta^2=Q(t)(t-1024)(t-26244),\qquad 0<t<1024,
\]
remain valid. What is unresolved is the rational lifting condition from \(E_{130}\) back to this genus-two curve, and ultimately the rational points in the required interval. The 5/13 case remains open.

Corrected proof/audit note: [FIXED_RATIO_5_13_IMPOSSIBILITY.md](../FIXED_RATIO_5_13_IMPOSSIBILITY.md). Corrected exact rank-two script: [5_13_G2_elliptic_quotient_rank2.py](scripts/5_13_G2_elliptic_quotient_rank2.py). The earlier rank-zero script is a deprecation stub and must not be cited.


## Further quotient decomposition — full X9 Jacobian rank floor is at least nine (2026-12-17)

The genus-five quotient \(C_{5,\rho}\) further splits under \(\rho\mapsto-\rho\) into a genus-two curve
\[
G_2:\eta^2=Q(t)R(t)
\]
and a genus-three curve
\[
G_3:v^2=tQ(t)R(t).
\]
The reciprocal involutions show \(J(G_2)\sim E_{130}\times E_-\), where \(\operatorname{rank}E_{130}=2\) by the corrected exact descent and \(E_-\) is the rank-one elliptic factor from \(C_2\). Thus \(\operatorname{rank}J(G_2)=3\).

The genus-three factor \(G_3\) has elliptic quotient
\[
E_3:y^2=x^3+33800x^2+636048400x.
\]
The rational point \((624260,506797200)\) is non-torsion: \(\#E_3(\mathbb F_p)\) at \(p=7,11,17,19\) is \(4,8,20,28\), and its reduction modulo 11 has order 8, while the torsion order is bounded by 4. Hence \(\operatorname{rank}J(G_3)\ge1\).

It follows that \(\operatorname{rank}J(C_{5,\rho})\ge4\) and
\[
\boxed{\operatorname{rank}J(X_9)(\mathbb Q)\ge4+1+4=9.}
\]
This equals the genus of \(X_9\); ordinary Chabauty on the full genus-nine curve is unavailable. This rank floor is structural progress only; the rational points in the required real region and the original primitive conditions remain unresolved.

Details: [genus-five quotient rank-floor note](5_13_GENUS5_QUOTIENT_RANK_FLOOR.md), [E130 rank-two audit](scripts/5_13_G2_elliptic_quotient_rank2.py), [E3 non-torsion audit](scripts/5_13_G3_elliptic_quotient.py).


## Replacement proof audit — fixed ratio 5/13 (2026-12-17)

The earlier Entry 60 / E130-to-rank-zero closure remains withdrawn and is not evidence for 5/13. The current replacement proof in FIXED_RATIO_5_13_IMPOSSIBILITY.md is a distinct argument: it maps the full genus-nine cover to G3, then to the genus-two curve H, and determines H(Q) using two elliptic quotients of the rank-zero curve E_H:y^2=x(x-25)(x+144). The required positive branch forces X>16900, while H(Q) consists only of (-20736,0), (0,0), (16900,0), and infinity.

An independent audit of the original paired-factor/Gaussian reduction, all sixteen full-cover models, the G3-to-H map, the two quotient maps, the 2-isogeny descent, and the torsion bound is recorded in research/5_13_REPLACEMENT_PROOF_AUDIT.md. Exact symbolic rational-function checks and the finite descent are in research/scripts/5_13_H2_symbolic_audit.py. The replacement proof supersedes the stale "5/13 remains open" statements above; the false E130 proof remains withdrawn. This closes only the fixed-ratio 5/13 case, not the unrestricted perfect-cuboid problem.
