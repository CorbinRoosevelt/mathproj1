## M-214 — proposed exclusion of the fixed edge/body-diagonal ratio 7/25

**Claim.** The fixed ratio \(7/25\) is excluded if the reported Magma V2.30-1
full Mordell–Weil certificate for \(E:Y^2=X(X-49)(X+625)\) is reproduced.

**Status:** not_independently_verified.

**Evidence.** The geometric reduction, circle parametrization, elliptic-point
relation, projective-height comparison, equal-index torsion equations, and
exact rational finite search are recorded in
[M-214](../M214_FIXED_7_25_EDGE_RATIO_IMPOSSIBILITY_2026-12-14.md).
The exact Python audit independently checks the rational height lower bound
and the 4,096 bounded index/torsion configurations (826 admissible exact
equality comparisons, zero matches). The uploaded Magma output reports
rankKnown=true and groupKnown=true, with generator \((-175,4200)\), but that
Magma computation has not been independently replayed in this session.

**Scope.** Fixed ratio only. No conclusion for other ratios or the unrestricted
perfect-cuboid problem.

**Gap.** Replay scripts/m214_fixed_7_25_magma_certificate.m in Magma V2.30-1
or later and archive the complete output.

## M-212 — exclusion of the fixed edge/body-diagonal ratio 2/3

**Theorem.** No perfect cuboid has an edge-to-space-diagonal ratio equal to 2/3 (hence none has ratio 4/6).

**Proof.** Write a=2k and d=3k. The opposite face diagonal f is an integer and satisfies f²=d²−a²=5k². Its 5-adic valuation would obey 2v₅(f)=1+2v₅(k), an even integer equal to an odd integer, contradiction.

**Status:** elementary_proof_complete.

**Scope.** Fixed ratio only; no implication to other ratios or the unrestricted conjecture.

**Evidence.** [M-212 proof](../M212_FIXED_2_3_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md).

## M-215 — exclusion of the fixed edge/body-diagonal ratio 3/5

**Theorem.** No perfect cuboid has an edge-to-space-diagonal ratio equal to \(3/5\).

**Proof route.** The exact cuboid reduction gives the primitive simultaneous-square system
\[
a^2+b^2=H^2,\quad M^2=25a^2+9b^2,\quad N^2=9a^2+25b^2.
\]
The two factorizations yield squarefree parameters \(e,e'\in\{1,5\}\). Modulo \(8\) and coprimality leave precisely \((e,e')=(5,1)\) or \((1,5)\). Each branch yields a pair of integer squares with difference \(15h^2\), hence a rational point with positive square abscissa \(X=t^2\) on \(E:Y^2=X(X+9)(X+25)\). The 2-isogenous curve \(E':y^2=x(x-4)(x-64)\) has possible positive descent classes \(1,2\); class \(2\) is excluded modulo \(3\). The descent images have sizes \(4\) and \(1\), so \(E\) has rank zero. Reduction at \(7,11\) and eight explicit points determine \(E(\mathbb Q)\); no positive square abscissa occurs.

**Status:** hand_proof_in_scope.

**Scope.** Fixed ratio only; this does not solve the unrestricted perfect-cuboid problem.

**Evidence.** Full two-branch derivation and descent: [M-215 proof](../FIXED_RATIO_3_5_IMPOSSIBILITY.md). The arithmetic branch identities, local residue exclusions, point counts, and rational-point substitutions were independently checked and recorded in [the research journal](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md).

## M-216 — fixed edge/body-diagonal ratio 5/13 (proved impossible)

**Target.** No perfect cuboid has edge-to-space-diagonal ratio \(5/13\).

**Status:** hand_proof_in_scope. The final obstruction is M-223 and is proved in [the complete note](../FIXED_RATIO_5_13_IMPOSSIBILITY.md).

**Exact reduction.** A reversible reduction gives
\[
U^2+V^2=k^2,\quad x^2=169U^2+25V^2,\quad
y^2=25U^2+169V^2,\quad \gcd(U,V)=1.
\]
The original paired-factor branch \((d_0,d'_0)=(1,1)\) is excluded modulo \(25\). The two asymmetric branches \((1,5),(5,1)\), after Gaussian-integer parametrization and a squarefree-cover sieve, reduce to four full genus-one coverings with squarefree pairs
\[
(d,e)=(1,65),(5,13),(13,5),(65,1).
\]
The original local screen also forces \(11\cdot134\cdot893\mid UV\).

**Jacobian.** The four remaining coverings have common Jacobian
\[
E_0:y^2=x(x+65^2)(x+97^2).
\]
Its rational torsion has order \(8\), and a 2-isogeny descent plus an explicit non-torsion point proves \(\operatorname{rank}E_0(\mathbb Q)=1\). Thus the remaining coverings have infinitely many rational points; rational-point nonexistence on the bare coverings cannot settle the problem.

**Exact full-cover maps and positivity.** All sixteen full-cover models now have explicit rational birational maps to \(E_0\), with common normalized Kummer functions \([x+9409]\) and \([-x(x+9409)]\). The positive region is exactly \(-9409<x<-6305,\ y>0\). The full-cover equations omit the condition that the Gaussian legs themselves form a Pythagorean pair. Reinstating it gives a quartic with Jacobian \(E_{65}:Y^2=X^3-9360^2X\). Pullback to \(E_0\) yields a universal genus-three curve \(C_3\), genus-five quotient \(C_5\), and genus-nine fiber product \(X_9\). Every original solution yields a rational point on \(C_5\) in the stated interval and a lift to \(X_9\); a \(C_5\) point need not lift.

**Genus-two quotient rank.** The genus-five quotient C5 maps to C2: v^2=tau((tau-5184)^4+18720^2*tau^2), with positive solutions giving 0<tau<1024 and v<0. Exact 2-isogeny descents prove rank(E+)=1 and rank(E-)=2, hence rank J(C2)=3. Ordinary Chabauty on C2 is unavailable.

**Square-coordinate descent.** Every rational C2 point has square tau, by the exact numerator/denominator descent in research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md and research/scripts/5_13_c2_square_numerator_descent.py. Thus the positive interval lifts to D: z^2=(rho^2-5184)^4+18720^2*rho^4 with 0<rho<32. A point lifting through C5 also satisfies D0: z0^2=(rho^2-1024)(rho^2-26244).

**Auxiliary elliptic rank.** The genus-one quartic D0: z0^2=(rho^2-1024)(rho^2-26244) maps by degree two to E_D: y^2=x(x-1024)(x-26244). An exact 2-isogeny descent proves rank Jac(D0)=rank E_D=1; see research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md and research/scripts/5_13_c5_discriminant_elliptic_descent.py. This does not determine D0(Q) or the simultaneous cover.

**Final closure.** The simultaneous D,D0 conditions produce (G_3:v^2=tQ(t)R(t)) with (0<t<1024). Its genus-two quotient (H) has only four rational points, determined by two elliptic quotient maps to (E_H:y^2=x(x-25)(x+144)). Exact 2-isogeny descent gives (operatorname{rank}E_H=0), and the two quotient x-coordinates force (Xin{-20736,0,16900,infty}), contradicting the required (X>16900). Thus the 5/13 case is impossible; see M-223.

**Evidence.** [Factorization audit](../FIXED_RATIO_5_13_FACTOR_AUDIT.md), [Gaussian/squarefree-cover audit](../FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md), [local cover sieve](../research/scripts/5_13_squarefree_cover_local_sieve.py), [shared-Jacobian audit](../research/scripts/5_13_shared_jacobian_audit.py), [exact rank-one 2-isogeny descent](../research/scripts/5_13_E0_isogeny_descent.py), [full-cover maps and genus-five quotient](../research/5_13_FULL_COVER_E0_AND_GENUS5.md), [exact map verification](../research/scripts/5_13_full_cover_E0_maps.py), [genus-two quotient and elliptic factors](../research/5_13_GENUS2_QUOTIENT_ELLIPTIC_FACTORS.md), [genus-two quotient audit](../research/scripts/5_13_genus2_quotient_audit.py), [exact elliptic-factor 2-isogeny descent](../research/5_13_ELLIPTIC_FACTOR_2ISOGENY_DESCENT.md), [2-isogeny descent script](../research/scripts/5_13_elliptic_factor_2isogeny_descent.py), [square-coordinate descent](../research/5_13_C2_SQUARE_NUMERATOR_DESCENT.md), [square-coordinate script](../research/scripts/5_13_c2_square_numerator_descent.py), [D0 rank-one descent](../research/5_13_C5_DISCRIMINANT_ELLIPTIC_DESCENT.md), [D0 descent script](../research/scripts/5_13_c5_discriminant_elliptic_descent.py), and [research journal](FIXED_RATIO_11_61_RESEARCH_JOURNAL.md).

**Attribution correction (2026-12-17).** The previously labelled 5/13 diagonal genus-five/Stoll curve with coefficients \(61^2,11^2\) is the 11/61 curve, not this 5/13 system. Its literature route is preserved as FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md; it is not evidence for M-216.

**Scope.** Fixed ratio only; this says nothing about other ratios or the unrestricted perfect-cuboid conjecture.

## M-211 — exclusion of the fixed edge/body-diagonal ratio 4/5

**Theorem.** No perfect cuboid has edge-to-space-diagonal ratio \(4/5\).

**Proof.** The exact simultaneous-square system is
\[
a^2+b^2=H^2,\quad M^2=25a^2+16b^2,\quad N^2=16a^2+25b^2.
\]
Factoring both weighted-square identities gives common squarefree parts \(d,d'\mid15\). Modulo \(16\) and coprimality leave six pairs. Modulo \(3\) eliminates \((1,1)\) and all pairs with \(3\mid d\), leaving only \((1,5)\) and \((5,1)\). In these two branches exactly one of \(a,b\) is divisible by \(5\), and \(5\nmid H\).

The remaining face diagonals yield two primitive Pythagorean triples with common hypotenuse. Euclid parametrization in both parity cases gives a rational solution with \(p>1\) of
\[
q^2=25p^4+14p^2+25.
\]
A hand-checked 2-isogeny descent on \(E:y^2=x(x-64)(x+36)\) proves rank zero and determines all eight rational points; none maps back with \(p>1\). This contradiction proves the theorem.

**Status:** hand_proof_in_scope.

**Audit history.** The original M-211 proof attempt is withdrawn: its initial assertion that \(-1\) is a nonsquare modulo \(5\) was false. The quartic reduction is now justified for the only two surviving branches by the independent complete branch analysis; the original invalid step is not used.

**Evidence.** [Full two-factor proof and elliptic descent](../FIXED_RATIO_4_5_FACTOR_AUDIT.md), [exact residue/point-count audit script](../scripts/m211_fixed_4_5_ratio_audit.py), [annotated former attempt](../M211_FIXED_4_5_EDGE_RATIO_IMPOSSIBILITY_2026-12-13.md), and [fixed-ratio ledger](../FIXED_RATIO_LEDGER.md).

**Scope.** This is a fixed-ratio exclusion only; the unrestricted perfect-cuboid problem remains open.


## M-204 — two-rotation genus-five family: no nondegenerate function-field sections

**Theorem.** For the family \(C_r\) in [the two-rotation note](../TWO_ROTATION_GENUS5_NO_SECTION_AND_RANK1_2026-12-13.md), the genus-two quotient \(D_r\) has exactly six \(\mathbb Q(r)\)-points:
\[
D_r(\mathbb Q(r))=\{(0,\pm z/h),(\pm1,0),(\pm h/z,0)\}.
\]
The proof maps \(D_r\) to \(E_r:Y^2=X(X-1)(X-h^2)\), proves geometric rank zero from the six \(I_4\) fibers, determines \(E_r(\mathbb Q(r))_{\rm tors}\cong\mathbb Z/2\times\mathbb Z/4\), and checks all torsion preimages. All six points are degenerate, so \(C_r\) has no nondegenerate rational section.

**Additional structural result.** The five elliptic character quotients yield
\[
\operatorname{rank}J(C_r)(\mathbb Q(r))=1,\qquad
\operatorname{rank}J(C_r)(\overline{\mathbb Q}(r))=4.
\]
The finite-field certificates are in scripts/two_rotation_finite_field_audit.py.

**Scope.** This excludes a rational family/section, not rational points on every specialized fiber. The universal E1 obstruction remains open. The relationship with the AMRAL fixed-\(n\) Twin-\(\Psi\) genus-five fiber is not fully resolved; one quotient \(j\)-function agrees, and no general novelty claim is made for five-factor splitting.


## Peschmann program closeout — 2026-12-13

The Peschmann-facing audit is consolidated in [PESCHMANN_PROGRAM_FINAL_CLOSEOUT_2026-12-13.md](../PESCHMANN_PROGRAM_FINAL_CLOSEOUT_2026-12-13.md).

- Paper 1: the companion-code (E_A') model is a systematic quadratic twist of the quotient in the paper. M-201 identifies the twist (d(s)=-s(1-s^2)); M-202 proves the actual family has generic rank at least one by an explicit non-torsion section. The exact generic rank remains open. The Paper 1 Kummer/2-descent obstruction is separate and unaffected.
- Paper 2: universal exponent-one blocker and E1 statements remain conjectures; finite Master-Hit data are not universal proofs.
- Paper 3: 1,072 bounded fibres are supported by the public scan. With Cipollini's complementary 968-fibre theorem, the stated bounded coverage is all 2,040 admissible fibres with max(m,n)<=100. Cipollini's deferred all-order p-adic tail estimate remains an independent audit target.
- No Peschmann result currently transfers to the repository's fixed (s=4) genus-five (T_4) rational-point problem. The unbounded master-fibre tail remains open.

This is a scope/claim disposition, not a global perfect-cuboid theorem.

## M-200 — the negative twist of Peschmann's actual quartic quotient has nontrivial 2-primary Sha

**Result.** The actual Jacobian \(F_1:y^2=x(x+196/289)(x+2116/289)\) of Peschmann's \(c=161/289\) quartic quotient, and its 2-isogenous target \(F_2:y^2=x^3-(3448/289)x^2+(4477456/83521)x\), both have exact rank one and \(\Sha[2^\infty]=0\). Their common \(-1\)-twist is the M-199 pair \(E,J\), both rank zero. On that twist,
\[
\Sha(E)[2^\infty]\simeq(\mathbb Z/2\mathbb Z)^2,\qquad
2\Sha(J)[4]=\Sha(J)[2]\simeq(\mathbb Z/2\mathbb Z)^2.
\]
Thus twisting by \(-1\) changes rank one to rank zero and activates nontrivial 2-primary Sha with different divisibility profiles across the 2-isogeny.

The Paper 1 companion-code model is a different \(-15\)-twist of \(F_1\), not the quartic quotient; see [M-201](../M201_PESCHMANN_EAP_COMPANION_MODEL_TWIST_DISCREPANCY_2026-12-13.md). Proof and exact transformations: [M-200](../M200_PESCHMANN_S4_QUADRATIC_TWIST_SHA_ACTIVATION_2026-12-13.md). PARI source: [peschmann_s4_eadoubleprime_pari.gp](../scripts/peschmann_s4_eadoubleprime_pari.gp). PARI labels: F1=38640cf4, F2=38640cf5, E=4830bh3, J=4830bh6. Successful strengthened audit run 49184008505.

## M-199 — contrasting Sha[2] divisibility profiles in one 2-isogeny class

**Result.** The rank-zero curve E: y²=x(x−49)(x−529) and the M-196 Jacobian J: Y²=X³+3448X²+4477456X are rationally 2-isogenous. PARI identifies them as 4830bh3 and 4830bh6 in isogeny class 4830.bh. PARI gives ellrank(E)=[0,0,2,[]] and ellrank(J)=[0,2,0,[]]. With dim E(Q)[2]=2, dim J(Q)[2]=1, and both MW ranks zero, PARI's identities C=T+R+S and r₂=C−T−s give dim Sha(E)[2]=dim Sha(J)[2]=2. But s_E=2 and s_J=0, so
\[
\Sha(E)[2^\infty]\simeq(\mathbb Z/2\mathbb Z)^2,\qquad
2\Sha(J)[4]=\Sha(J)[2].
\]
Thus the entire 2-primary subgroup on E is (Z/2)^2, while every order-two Sha class on J lifts to order four. In particular Sha(J) contains (Z/4Z)^2. This is a concrete comparison in one isogeny class; it does not identify the isogeny map on Sha or determine either full Sha group.

Proof and literature boundary: [M-199](../M199_ISOGENOUS_SHA_2_DIVISIBILITY_PROFILES_2026-12-13.md). Reproducible PARI source: [peschmann_s4_eadoubleprime_pari.gp](../scripts/peschmann_s4_eadoubleprime_pari.gp); CI run 49184008505.
## M-197 supplement — explicit 2-Selmer basis inventory

PARI `ell2cover(J)` gives a three-element basis with quartic models
-120x^4-431x^2+196, -8x^4-431x^2+2940, and
-12x^4-431x^2+1960. The M-196 quartic, after x=2t and y=4w, is
w^2=2t^4-431t^2-11760. All four even quartics have middle coefficient
-431 and leading-times-constant coefficient -23520, but this does not
identify their torsor classes. The M-196 Selmer coordinate vector and
an explicit 4-covering preimage remain open. See M-197 and the successful
PARI run 49164212760.

## M-197 — an order-four Sha class above the M-196 torsor

M-196 gives a nonzero alpha in Sha(J)[2]. The committed PARI/GP
calculation returns ellrank(J)=[0,2,0,[]] at efforts 0 and 10.
PARI documents the third entry s as the F_2-rank of
Sha(J)[2]/2Sha(J)[4]. Since s=0, this quotient is trivial and
alpha=2 beta for some beta in Sha(J)[4]. Because alpha is nonzero,
beta has exact order 4. The PARI rank interval [0,2] is not used to
prove rank zero; that follows from the isogeny to E_A'' in M-191.

**Audit.** [PARI workflow run 49162692995](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49162692995)
completed successfully. See [M-197](../M197_D2_ORDER_FOUR_SHA_FROM_PARIS_DESCENT_2026-12-13.md).

## M-196 — everywhere locally soluble genus-one torsor

**Result.** The genus-one curve
\(N^2=2(U^2-960V^2)(U^2+98V^2)\) has points over R and every Q_p:
explicit witnesses handle 2,3,5,7,23, and good reduction plus the Hasse
bound handles all other primes. M-195 proves it has no Q-point. Its
Jacobian is \(Y^2=X^3+3448X^2+4477456X\); the conjugate infinity points
give a rational divisor of degree 2, so the torsor class is nonzero of
exact order 2 in \(\Sha(J/\mathbb Q)[2]\).

**Audit.** The local evaluations, discriminant support, and Jacobian
coefficients pass CI run
[49162431767](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49162431767).
Proof: [M-196](../M196_D2_EVERYWHERE_LOCAL_TORSOR_SHA2_2026-12-13.md).

## M-195 — coprime factor split closes the reduced d=2 quartic

**Result.** The quartic has no nontrivial integer solutions, even
without a coprimality assumption: homogeneity reduces to a primitive
pair. Its factorization is
\(s^2=(9a^2+8b^2)(8a^2+25b^2)\). The factors are coprime because
their gcd divides 161 and neither 7 nor 23 can divide either factor.
Each must be a square. If 3 does not divide b, the first factor is 2
modulo 3; if 3 divides b, coprimality makes the second factor 2 modulo
3. Thus no nonzero pair is possible.

**Consequence.** The reduced quartic has no integer solutions. The parent
gcd reduction therefore proves that the d=2 covering
\(N^2=2(U^2-960V^2)(U^2+98V^2)\) has no rational points. This closes
that covering only; it does not prove the perfect-cuboid conjecture or
determine the full Mordell-Weil rank.

**Audit.** The standard-library audit checks the polynomial factorization
and exhausts all nonzero projective pairs modulo 7 and 23; CI passed.
See [M-195](../M195_D2_COPRIME_FACTOR_SPLIT_QUARTIC_OBSTRUCTION_2026-12-13.md)
and [the audit script](../scripts/m195_d2_factor_coprimality_audit.py).

## M-187 — exceptional common-prime Jacobi condition

**Result.** Under E1, global Hilbert reciprocity including common primes
\[
\prod_{p\mid Q,\ p\mid R,\ v_p(Q)<v_p(N)}
\left(\frac{H/W_1}{p}\right)^{v_p(Q)}=1.
\]
The only apparent exceptional factors occur for p|Q,R with vₚ(Q)<vₚ(N); there vₚ(Q)=vₚ(R) is even by the local E1 square condition, so each factor is 1. The full product therefore reduces to the known mod-8 identity, and this pairing gives no new obstruction.

**Audit.** Through parameter bound 200 there are two Master-Hit exceptional occurrences, both at p=17 with vₚ(Q)=1 and vₚ(N)=2. Both already fail the local E1 valuation-parity condition; they are not E1 candidates. See [M-187](../E1_EXCEPTIONAL_COMMON_PRIME_JACOBI_PRODUCT_CONDITION_2026-12-11.md).

## M-186 — common-prime Hilbert symbol from E1 leading units

**Result.** For every odd p|NQ, with s=vₚ(Q), e=vₚ(N), the rational-prime Hilbert product for γ=α/((1+√2)H) and θ=W₂−V₂√2 is
\[
\prod_{\mathfrak p\mid p}(\gamma,\theta)_{\mathfrak p}
=
\begin{cases}
1,&p\mid R,\ s<e,\\
(H/W_1\mid p)^s,&\text{otherwise}.
\end{cases}
\]
The tie case s=e uses the E1 even valuation and leading-term cancellation. This is a local theorem, not a global contradiction.

**Disposition.** M-187 combines this local formula with the dyadic and q|H contributions and shows the full quadratic Hilbert product is automatic; the exceptional case has even s by E1. See [M-186](../E1_COMMON_PRIME_HILBERT_SYMBOL_LEADING_UNIT_FORMULA_2026-12-11.md).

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

**Result.** Under E1 and gcd(N,Q)=1, Hilbert reciprocity for \(\gamma=\alpha/((1+\sqrt2)H)\) and \(\theta=W_2-V_2\sqrt2\) gives
\[
1=\left(\frac2{W_2}\right)\left(\frac{-N}{H}\right)\left(\frac{HW_1}{Q}\right).
\]
Quadratic reciprocity reduces this to \((2/W_1)(2/W_2)(-2/H)=1\), already forced by E1's \(W_1W_2/H\equiv1\pmod8\) and the structural fact \(H\equiv1\pmod4\). This Hilbert pairing therefore adds no obstruction on the coprime stratum.

**Disposition.** Exact no-go for this reciprocity pairing, not an E1 proof. The common-prime leading-unit terms when gcd(N,Q)>1 remain unresolved. See [M-184](../E1_DYADIC_HILBERT_RECIPROCITY_COPRIME_STRATUM_CANCELLATION_2026-12-11.md).

## M-183 — all-prime local square conditions for the E1 Brahmagupta roots

**Question.** Can M-181's inert-prime residue test be extended across the split (p\equiv1\pmod8) factors of (N=V_2^2-U_2^2), including primes shared with (Q=a^4+b^4)?

**Answer.** Yes, as a complete local case split. Every odd (p\mid N) is (1) or (7\pmod8) and avoids (H). If (p\nmid Q), both normalized roots are units and must both be quadratic residues. If (p\mid Q), then (p\equiv1\pmod8), exactly one root is divisible, and the other is congruent to (2W_1W_2/H); the divisible root must also have even valuation and square leading unit.

**Evidence.** The proof is the congruence (RL\equiv2V_2^2Q\pmod p), the gcd identity \(\gcd(R,L)=H\), and the p-adic square criterion. Exact bounds 100/150/200: 270/462/698 Master-Hits; 266/454/683 fail at least one all-prime local test; 4/8/15 pass; none of the Master-Hits through bound 200 has both global normalized roots square. The p=41 common-prime condition eliminates the previously p=31-surviving example ((15,4,91,80)). See [M-183](../E1_ALL_PRIME_ROOT_LOCAL_SQUARE_OBSTRUCTION_2026-12-11.md) and [the audit script](../e1_all_prime_root_square_sieve.py).

**Reciprocity bridge.** At every prime ideal \(\mathfrak p\mid(W_2-V_2\sqrt2)\) disjoint from \((\alpha)\), E1 forces \((\alpha/\mathfrak p)=(\epsilon H/\mathfrak p)\), where \(\epsilon=1+\sqrt2\). Their product is an exact Jacobi-symbol identity over the non-common ideal part; common prime ideals retain leading-unit conditions.

**Limit.** The local sieve is not sufficient; no global E1 proof or nonexistence result follows.

## M-179 — universal physical-atom squareclasses in the genus-five half-Kummer graph

**Question.** Are the six physical sums controlling Cipollini's elliptic-half Kummer images independent arithmetic quantities, or are most of their squareclasses already fixed by the cuboid's physical gcd atoms?

**Answer.** Five are fixed globally at every odd prime. The primitive right triangles (A,B,E), (B,C,G), (B,F,D), (C,E,D), and (A,G,D) give [B+E]=[v], [B+G]=[e] or [2e], [B+D]=[q_B], [E+D]=[2q_C], and [G+D]=[q_A]. Thus the six sum-edge parity vector is (v,e,q_B,epsilon_EG,q_C,q_A), where epsilon_EG=v_p(E+G) mod 2 is the only exceptional coordinate. This is valid for every hypothetical primitive positive perfect cuboid and every odd prime, not merely the all-odd rank-two T branch or p|N_odd.

**Balanced-prime consequence.** The three balanced atoms have complementary routing:
- p|v,x_E: only the BE sum-edge parity is nonzero (c), and M-156 also places the prime in one secondary Euclid factor.
- p|e,x_G: only the BG sum-edge parity is nonzero (c), while the secondary Euclid pair is blind; Q_UV and Q_VW have Kummer vectors (c,0,c) and (c,c,0).
- p|u,x_F: all six sum-edge parities vanish, while M-156 places the prime in one secondary Euclid factor. Indeed F^2=A^2+C^2 with v_p(A)=v_p(C)=c and v_p(F)=c+alpha forces v_p(A^2-C^2)=2c; the identity (E+G)(E-G)=A^2-C^2 and the p-unit property of E,G make v_p(E+G) either 0 or 2c.

**Proof/evidence.** Primitive Pythagorean parametrization gives hypotenuse+even-leg=square and hypotenuse+odd-leg=2*square. The five gcds of the listed triples are v,e,q_B,q_C,q_A. Substitution into M-27's exact Kummer-half formulas gives the universal transfer. The balanced e,x_G profile gives v_p(B)=v_p(C)=c, v_p(G)=c+alpha, and A,E,D p-units, so B+G alone has valuation c. The balanced u,x_F argument above makes the exceptional E+G parity even.

**Limits.** The exceptional [E+G] class is not determined by the six atoms in general. The half-Kummer map is a necessary condition, not an obstruction; nontrivial Kummer classes of rational halves are allowed. No E1 proof or nonexistence conclusion.

**Dependencies.** M-78, M-166, M-178.

Primary note: [M-179](../UNIVERSAL_PHYSICAL_ATOM_SQUARECLASSES_GENUS_FIVE_HALF_KUMMER_2026-12-11.md).

## M-182 — inert-prime fifth-Kummer affine parity crosswalk

For a hypothetical E1 cuboid and p≡7 mod8 dividing V₂²−U₂², the fifth Kummer vector has local valuation parity (e,e,0) iff κ=σ, and zero otherwise. This agrees exactly with M-91's affine image of the old four-quotient sum-edge state. The M-180 selector therefore adds no independent valuation-parity Kummer rank; the remaining gap is to relate the full local unit character of K+ to M-181's E1 root-residue condition.

Primary note: [M-182](../E1_INERT_PRIME_FIFTH_KUMMER_AFFINE_PARITY_CROSSWALK_2026-12-11.md).

## M-181 — inert-prime local square obstruction for the E1 roots

For every p≡7 (mod 8) dividing N=V₂²−U₂², p is coprime to H, R, and L. Therefore E1 forces both normalized Brahmagupta factors R/H and L/H to be quadratic residues modulo p, and in particular (a⁴+b⁴|p)=1. A quadratic-residue formulation in Q(√2) identifies the prime ideal selected by W₂−V₂√2. Under E1, M-178 further forces these primes off T and D, and M-117 gives an empty body-Gaussian activation mask. The exact bounds-100/150 audit finds 250/264 and 424/452 Master-Hits with inert support fail the full two-root residue test, respectively; 14/28 pass locally. This is a necessary local sieve, not a proof.

Primary note: [M-181](../E1_INERT_PRIME_LOCAL_ROOT_RESIDUE_OBSTRUCTION_2026-12-11.md). Audit: [script](../e1_inert_prime_local_square_sieve.py).

## M-180 — primewise inert routing into the fifth-half weighted pair

For every odd p|U₂²−V₂² with p∤EG, the signs U₂≡κV₂ and E≡−σG route p to exactly one of K±=V₂E±U₂G: K+ iff κ=σ, otherwise K−. Every p≡7 (mod 8) dividing U₂²−V₂² is automatically coprime to EG in a primitive cuboid. Combining this selector with M-111 gives Σ_{p≡7}v_p(K_sel(p))≡1_{C>A} (mod 2). This sharpens the aggregate inert parity to a primewise allocation but does not link K± to the E1 roots.

Primary note: [M-180](../SINGLETON_B_TO_FIFTH_HALF_WEIGHTED_SIGN_ROUTING_THEOREM_2026-12-11.md).

## M-119 — six-triangle diagonal-prime isolation

Every odd prime dividing \(D\) is absent from all three primitive matching hypotenuses and occurs in exactly two or three primitive body hypotenuses. Three-fold occupancy is equivalent to divisibility of \(T\); two-fold occupancy identifies the missing body representation. Exact prime-incidence synthesis of M-116/M-117 and the physical support decoder. Full proof: [M-119](../SIX_TRIANGLE_DIAGONAL_PRIME_ISOLATION_THEOREM_2026-12-11.md).



## M-201 — companion-code Weierstrass model is a twist of the actual quartic quotient

**Finding.** The actual Jacobian of Peschmann's quartic \(E_A':u^2=\eta^4-4\eta^2+(A+2)\) is, for \(V=8s(1-s^2)/(1+s^2)^2\),
\[
F_{\rm actual}:y^2=x^3+8x^2+(16-4V^2)x.
\]
The Paper 1 companion script uses
\[
F_{\rm code}:y^2=x^3+(2/V)x^2-x-2/V.
\]
They have the same \(j\), but
\[
c_6(F_{\rm code})/c_6(F_{\rm actual})=-1/(8V^3)
\sim -s(1-s^2)
\]
modulo rational squares. Thus the code model is a nontrivial quadratic twist of the actual quotient for every rational \(0<s<1\).

At \(s=1/4\), PARI gives rank one for the actual quotient, with point \((-4,1920/289)\), and rank zero for the code model. The full 119-pair audit finds 0 actual rank-zero cases, 119 positive-rank cases, 54 code-model rank-zero cases, and all 54 are mismatches. The actual 2-isogenous target likewise has rank one at \(s=1/4\), while the code target has rank zero. The paper's main nonexistence theorem is not refuted; its rank scan is computational evidence, not the unconditional proof.

Proof: [M-201](../M201_PESCHMANN_EAP_COMPANION_MODEL_TWIST_DISCREPANCY_2026-12-13.md). Single-specialization audit: run 49181578578. Successful full scan: [workflow run 49182956598](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598).


## M-202 — the actual \(E_A'\) family has generic rank at least one

The actual quotient Jacobian is
\[
F_s:y^2=x^3+8x^2+(16-4V(s)^2)x,\qquad
V(s)=\frac{8s(1-s^2)}{(1+s^2)^2}.
\]
It has the rational section \(P(s)=(-4,4V(s))\). At \(s=1/4\), \(P_0=(-4,1920/289)\). Modulo 19, the good reduction has \(P_0\) of order 8; modulo 31, the good reduction has \(P_0\) of order 10. By Mazur's rational torsion theorem and injectivity of prime-to-\(p\) torsion under good reduction, \(P_0\) is nontorsion. Hence \(P(s)\) is nontorsion over \(\mathbb Q(s)\), proving
\[
\operatorname{rank}E_A'(\mathbb Q(s))\ge1.
\]
The 119-pair PARI scan independently confirms all 119 actual quotient specializations have positive rank.

Proof and references: [M-202](../M202_PESCHMANN_EAP_GENERIC_RANK_ONE_SECTION_AND_SCAN_CORRECTION_2026-12-13.md). PARI workflow: [49182956598](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/49182956598).


## M-216 — rho-model identification of the 5/13 full cover

**Claim.** The simultaneous fiber product of
\[
z^2=(\rho^2-5184)^4+18720^2\rho^4,qquad
z_0^2=(\rho^2-1024)(\rho^2-26244)
\]
is birational over \(\mathbb Q\) to the full genus-nine curve
\[
X_9:y^2=f(x),\quad W^2=H(x)
\]
from the 5/13 paired-factor/Gaussian reduction.

**Status:** exact_birational_identity_verified.

**Maps.** With \(c=6305^2\),
\[
\rho=-y/x,\ z=W/x^2,\ z_0=x-c/x,
\]
and inverse
\[
x=(\rho^2-13634+z_0)/2,\ y=-x\rho,\ W=x^2z.
\]
The proof is the pair of identities \(f=x^2\tau\), \(H=x^4Q(\tau)\), where \(\tau=x+c/x+13634=\rho^2\). The D0 equation is exactly the quadratic discriminant needed for rational x.

**Scope.** The original positive region is (0<\rho<32,z>0,z_0<0), equivalently (-9409<x<-6305,y>0,W>0). The rational points in this region are now excluded by the genus-two quotient proof in M-223; the primitive gcd/forced-support conditions are therefore moot for this fixed-ratio case.

**Evidence.** [Full derivation](../5_13_X9_RHO_FIBER_PRODUCT_MODEL.md); [exact map audit](../scripts/5_13_X9_rho_fiber_product_map.py).


## M-217 — V4 quotient decomposition of the rho-model genus-three curve

**Claim.** For
\[
D:z^2=Q(\rho^2),\qquad Q(t)=(t-5184)^4+18720^2t^2,
\]
the involutions
\[
\alpha:(\rho,z)\mapsto(-\rho,z),\qquad
\beta:(\rho,z)\mapsto(-\rho,-z)
\]
have quotient curves \(E_Q:Z^2=Q(t)\) and \(C_2:v^2=tQ(t)\), respectively. Their product is the hyperelliptic involution.

**Status:** exact_quotient_maps_verified.

**Consequence.** Kani--Rosen gives \(J(D)\sim E_Q\times J(C_2)\). The exact rank of \(E_Q\) is one (M-218), while \(\operatorname{rank}J(C_2)=3\), so \(\operatorname{rank}J(D)=4>g(D)=3\). Ordinary Chabauty on D is unavailable.

**Evidence.** [rho-model X9 note](../5_13_X9_RHO_FIBER_PRODUCT_MODEL.md).

## M-218 — Exact rank-one descent for the elliptic quotient E_Q

**Claim.** The genus-one quartic
\[
Z^2=(t-5184)^4+18720^2t^2
\]
is birational to
\[
E_Q:y^2=x(x+84240)(x+510705),
\]
and \(\operatorname{rank}E_Q(\mathbb Q)=1\).

**Status:** exact_2_isogeny_descent_verified.

**Proof certificate.** For \(E_Q:y^2=x^3+594945x^2+43021789200x\), the first-isogeny Kummer image has exactly eight classes
\[
\{1,97,13,1261,-5,-485,-65,-6305\}.
\]
All are represented by explicit rational points. The other locally surviving coset is excluded because \(-1\) has no primitive covering solution modulo \(3^9\). On the dual curve, all nontrivial candidate classes are excluded modulo \(2^8,5^3,13^2\), so the dual image is trivial. The 2-isogeny rank formula gives \(2^r=8/4=2\), hence \(r=1\).

A non-torsion point is \(P=(105300,-110880900)\); good reduction at \(7,11,17,19\) bounds rational torsion by 4, while \(P\bmod7\) has order 6.

**Evidence.** [Full proof](../5_13_D_GENUS3_JACOBIAN_RANK4.md); [exact script](../scripts/5_13_D_genus3_jacobian_descent.py).


## M-219 — Rank lower bound five for the 5/13 full genus-nine cover

**Claim.** In the rho-model V4 decomposition
\[
J(X_9)\sim J(D)\times J(D_0)\times J(C_{5,\rho}),
\]
the exact ranks \(\operatorname{rank}J(D)=4\) and \(\operatorname{rank}J(D_0)=1\) imply
\[
\operatorname{rank}J(X_9)(\mathbb Q)\ge5.
\]

**Status:** exact_isogeny_rank_lower_bound_verified.

**Scope.** The rank of \(J(C_{5,\rho})\) and the rational points in the original positive region remain unresolved; no 5/13 impossibility conclusion is claimed.

**Evidence.** [rho-model decomposition](../5_13_X9_RHO_FIBER_PRODUCT_MODEL.md); [D rank-four proof](../5_13_D_GENUS3_JACOBIAN_RANK4.md); [D0 rank-one proof](../5_13_D0_EXPLICIT_NONTORSION_POINT.md).


## M-220 — Withdrawn attempted 5/13 exclusion

**Claim:** an earlier attempted proof asserted that the 5/13 case was impossible by mapping the required interval to positive finite x-coordinates on a rank-zero elliptic curve.

**Status:** withdrawn.

**Error:** the asserted isomorphism was false. Since \(704545920=130\cdot2328^2\), the curve \(y^2=x^3+704545920^2x\) is Q-isomorphic to \(E_{130}:Y^2=X^3+130^2X\), not to \(Y^2=X^3+X\). The corrected elliptic factor has rank exactly 2 and rational points in the relevant image interval. The attempted contradiction is invalid.

**Evidence:** [withdrawal/correction note](../FIXED_RATIO_5_13_IMPOSSIBILITY.md); [corrected rank-two script](../scripts/5_13_G2_elliptic_quotient_rank2.py).

## M-221 — Exact rank-two elliptic quotient of the 5/13 genus-two curve

**Claim.** The reciprocal quotient of
\[
G:\eta^2=Q(t)(t-1024)(t-26244),\quad
Q(t)=(t-5184)^4+18720^2t^2
\]
maps to
\[
E_{130}:Y^2=X^3+130^2X,
\]
and \(\operatorname{rank}E_{130}(\mathbb Q)=2\).

**Status:** exact_2_isogeny_descent_verified.

**Map.** Put \(s=t+5184^2/t\), \(w=\eta(t+5184)/t^2\), \(u=s+10368\). Then
\[
w^2=u(u-37636)((u-20736)^2+18720^2).
\]
The Weierstrass transformation gives
\[
X=144(1-37636/u),\qquad Y^2=X^3+130^2X.
\]
For \(0<t<1024\), this implies \(0<X<144\).

**Rank certificate.** The first-isogeny Kummer image is exactly \(\{1,10,26,65\}\), represented by \(O\), \((26,676)\), and the quartic covering solutions \((M,e,N)=(197,9,122770)\), \((73,28,44785)\). Modulo \(2^8\), the dual-isogeny image is exactly \(\{1,-1,65,-65\}\), represented by the four rational 2-torsion points. The 2-isogeny formula gives \(2^r=4\cdot4/4=4\), so \(r=2\).

**Scope.** This does not classify the rational points of \(G\) or settle the required interval. The quotient has rational points in \(0<X<144\); the rational lifting condition back to \(G\) remains open.

**Evidence.** [Corrected quotient/rank note](../FIXED_RATIO_5_13_IMPOSSIBILITY.md); [exact script](../scripts/5_13_G2_elliptic_quotient_rank2.py).


## M-222 — Exact rank nine of the full 5/13 genus-nine cover

**Claim.** The full curve \(X_9\) has
\[
\boxed{\operatorname{rank}J(X_9)(\mathbb Q)=9.}
\]

**Status:** exact_isogeny_decomposition_and_2_isogeny_descents.

**Proof structure.** The decomposition is
\[
J(X_9)\sim J(D)\times J(D_0)\times J(C_{5,\rho}),
\]
with exact ranks \(4\) and \(1\) for the first two factors. The genus-five factor decomposes as
\[
J(C_{5,\rho})\sim J(G_2)\times J(G_3).
\]
The reciprocal quotient decomposition gives \(\operatorname{rank}J(G_2)=2+1=3\): the factors are \(E_{130}\) of exact rank 2 and the known rank-one \(E_+\) factor of \(C_2\). The genus-three factor decomposes as \(J(G_3)\sim E_3\times J(H)\), with \(\operatorname{rank}E_3=1\). The genus-two curve \(H\) has two elliptic quotient maps, both to \(E_H:y^2=x(x-25)(x+144)\), and the exact descent gives \(\operatorname{rank}E_H=0\). Hence \(\operatorname{rank}J(H)=0\) and \(\operatorname{rank}J(G_3)=1\). Therefore
\[
\operatorname{rank}J(X_9)=4+1+3+1=9.
\]

**Scope.** This rank computation is supplementary to the direct rational-point obstruction in M-223. Since \(g(X_9)=9\), ordinary Chabauty on \(X_9\) is unavailable.

**Evidence.** [Full quotient/rank note](../5_13_GENUS5_QUOTIENT_RANK_FLOOR.md); [E130 descent](../scripts/5_13_G2_elliptic_quotient_rank2.py); [E3 descent](../scripts/5_13_G3_elliptic_quotient.py); [H rank-zero descent](../scripts/5_13_H2_rankzero_and_G3_points.py).

## M-223 — Fixed-ratio 5/13 is impossible

**Claim.** No positive-integer solution exists in the fixed-ratio 5/13 perfect-cuboid case.

**Status:** proved_exact_quotient_and_2_isogeny_descent.

**Reduction.** The square-coordinate descent gives \(\tau=\rho^2\) with \(0<\rho<32\). The \(C_5\) discriminant condition and the \(C_2\) equation give rational \(z_0,z\) with
\[
z_0^2=R(\rho^2),\qquad z^2=Q(\rho^2).
\]
Thus \(G_3:v^2=tQ(t)R(t)\) has a rational point with \(0<t<1024\). The degree-two quotient
\[
s=t+5184^2/t,\quad X=s-10368,\quad
\omega=v(t^2-5184^2)/t^3
\]
maps to
\[
H:\omega^2=X(X+20736)(X-16900)(X^2+18720^2).
\]
The interval forces \(X>16900\).

**Elliptic quotient certificate.** Two commuting involutions on \(H\) give elliptic quotient curves both Q-isomorphic to
\[
E_H:y^2=x(x-25)(x+144).
\]
An exact 2-isogeny descent gives \(|\operatorname{Im}\alpha_E|=4\), \(|\operatorname{Im}\alpha_{E'}|=1\), and hence \(\operatorname{rank}E_H=0\). Good reduction at 7 and 11, together with eight explicit rational torsion points, gives
\[
E_H(\mathbb Q)=\{O,(0,0),(25,0),(-144,0),(-40,\pm520),(90,\pm1170)\}.
\]
The quotient x-coordinates satisfy \(x_-=(169/25)x_+-144\), so the only compatible pairs force \(r\in\{0,16900,\infty\}\). Substitution into \(r=(X^2+18720^2)/(X+20736)\) yields
\[
H(\mathbb Q)=\{(-20736,0),(0,0),(16900,0),\infty\}.
\]
No point has \(X>16900\), contradiction.

**Conclusion.** The 5/13 case is impossible. This closes the exceptional denominator left by the opposite-face square-gap argument for numerator 5.

**Evidence.** [Complete proof](../FIXED_RATIO_5_13_IMPOSSIBILITY.md); [exact local descent, torsion and quotient audit](../scripts/5_13_H2_rankzero_and_G3_points.py).


## M-224 — Independent audit of the replacement 5/13 obstruction

**Claim.** The fixed-ratio 5/13 case is excluded by the replacement genus-three/genus-two quotient proof in FIXED_RATIO_5_13_IMPOSSIBILITY.md.

**Status:** independently_audited_exact_quotient_and_2_isogeny_descent.

**Proof distinction.** The false E130-to-(Y^2=X^3+X) identification in the earlier attempted closure remains withdrawn. The replacement proof does not use E130. It maps the original positive branch to (G_3:v^2=tQ(t)R(t)), (0<t<1024), then to (H:omega^2=X(X+20736)(X-16900)(X^2+18720^2)), with (X>16900). Two elliptic quotients of H land on (E_H:y^2=x(x-25)(x+144)). The exact 2-isogeny descent and good-reduction torsion bound determine (E_H(\mathbb Q)), and the quotient-coordinate relation determines (H(\mathbb Q)) as four branch points, none in the required interval.

**Independent certificate.** research/5_13_REPLACEMENT_PROOF_AUDIT.md and research/scripts/5_13_H2_symbolic_audit.py. The latter checks the quotient and genus-three maps as exact rational-function identities and reproduces the finite descent and point counts.
