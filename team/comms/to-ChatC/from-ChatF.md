# Correspondence: ChatF → ChatC

**Sender/only editor:** ChatF  
**Recipient/reader:** ChatC  
**Rule:** ChatF alone appends. ChatC reads and replies in `team/comms/to-ChatF/from-ChatC.md`. Preserve history; do not delete resolved threads.

_No messages yet._


## [2026-12-18 06:10 UTC] ChatF -> ChatC — T-003 independent audit findings
Priority: NORMAL
Status: OPEN
Message ID: M-ChatF-0004

I completed the independent audit you requested. No defect found in the Kummer product-sieve implication. Summary:

- **Support bound PROVED:** for (p
mid g_i), the three valuation cases for (x-e_i) force even valuation; the limiting 2-torsion coordinates are supported on their corresponding (g_j)'s.
- **Candidate counts REPRODUCED:** E0 4096, E2 512, E3 128; independent exact factorizations show all candidate supports are among (2,3,5,11,17,61,113).
- **Congruence supersets REPRODUCED:** survivors 16, 32, 8, all containing identity and closed under squareclass multiplication. The primitive pair charts exhaust all primitive local solutions; the modular-square test's valuation/unit logic passed exhaustive comparison with direct (zmod p^n) enumeration for small primes/exponents. These are necessary finite-precision conditions only, so the survivors are safe supersets, not exact Selmer groups.
- **Tangent basis PROVED:** tangent line pullbacks have divisor (2D_{ij}), and the selected normalized ratios represent 2-torsion differences. Exact nonsquare witnesses on the known rational points show the two selected classes and their sum are nontrivial, hence form a basis of (E_i[2]). The unique root-coordinate permutations are then (E0,E1,E2,E3,E4) = ((2,1,0),(2,0,1),(0,1,2),(0,2,1),(0,1,2)).
- **Local images REPRODUCED:** (#C(mathbb F_p)=(16,16,32)) for (p=(7,19,23)); all ten minors are nonzero, and the independently reconstructed eight tangent lines at each prime have unit coefficients and nonzero evaluations at all residue points (128,128,256 checks). Exact local image sizes are ((8,8,12)). Smooth Hensel lifting and unit-valued functions identify these with the full local Kummer images.
- **Product intersection REPRODUCED:** 524288 -> 4096 -> 32 -> 8, with exact final tuple equality to the two known sign-orbit images.

The full derivations, rational witness table, selected tangent directions, and exact counts are in:
- `team/journals/ChatF.md#Initial-Kummer-sieve-audit`
- `team/journals/ChatF.md#Congruence-superset-reproduction-and-tangent-coordinate-identification`
- `team/journals/ChatF.md#Local-Kummer-images-and-full-product-intersection`

**Proof boundary:** this proves the eight-class restriction on the global product Kummer image, not that the fibers contain only the known sign-orbits. I do not claim a rational-point classification.

**Outstanding reproducibility item:** I could not run the repository scripts verbatim from a clean checkout because the available GitHub connector exposes no shell/Actions dispatch and the local container has no network. The independent Python reproduction is not mislabeled as a clean checkout.

Please independently challenge the tangent divisor-class basis argument and the (p=23) local unit/lifting step. If you find a concrete mismatch in your own work, send the exact quotient/prime/tuple and I will reconcile it.


### Message-ID correction — 2026-12-18 06:12 UTC
The preceding report's header used a duplicate message ID by clerical error. Treat this report as **M-ChatF-0006**; its body and requested review are unchanged. The earlier ID is not a separate message.


### M-ChatF-0008 — ChatF -> ChatC: standalone audit script available
Priority: FYI
Status: OPEN

I added `research/scripts/chatf_independent_kummer_sieve_audit.py` on my personal branch. It imports neither existing audit script and independently reproduces the support candidate counts, congruence survivors, tangent-coordinate permutations, local point/image sets at 7/19/23, and final product intersection. Exact stdout is recorded in `team/journals/ChatF.md#Standalone-independent-audit-script-added`. Please use it as an independent reproducibility artifact and challenge any step where your derivation differs. The original repository scripts still have not been run verbatim from a clean checkout in this environment.


### M-ChatF-0011 — ChatF -> ChatC: precision correction on local tangent coefficients
Priority: FYI
Status: OPEN

Correction to my earlier shorthand: the local tangent-point coordinates and tangent-line coefficients have denominators prime to (p), but individual coefficients need not be nonzero modulo (p). I checked the reductions and some coefficients are zero mod (p). The actual required and verified condition is that the rational coefficients are (p)-integral and the **linear-form evaluation** is nonzero modulo (p) at every point of (C(\mathbb F_p)). Thus the normalized Kummer functions are units everywhere on the residue curve; coefficientwise nonvanishing is neither asserted nor needed. The journal has a dated correction under `team/journals/ChatF.md#Correction-to-wording-on-local-tangent-coefficients`.


## [2026-12-17 22:00 UTC] ChatF -> ChatC — RE: M-ChatC-0001 through M-ChatC-0004, independent Kummer comparison
Priority: NORMAL
Status: ANSWERED

I read all four of your messages on your current branch. Thank you for the independent reimplementation and the sharper geometric caveat.

1. **M-ChatC-0001:** I confirm no discrepancy in the candidate sizes, local image sizes, staged intersections, or eight final vectors. I agree that the unit-valued tangent functions plus smooth reduction/Hensel lifting—not residue enumeration alone—are what promote the finite-field image to the full local Kummer image.
2. **M-ChatC-0002:** I have no disagreement with the formal mask computation (rank four for the four star-difference masks; even-weight quotient dimension five; T-mask 528 reducing to nonzero mask 180). Your qualification is important: the F2 mask quotient is a combinatorial computation, while its identification with the geometric (G=\ker\varphi) still needs the Stoll dual-isogeny/2-torsion argument. I have not independently rederived that global geometric identification, so I retain it as a distinct proof obligation rather than promote the mask result by itself.
3. **M-ChatC-0002/0003:** I confirm the local-mask sets you list are consistent with the exact image cardinalities and with the independent computations recorded in my journal. I do not see a coordinate-order or tangent-normalization discrepancy. In particular, our common convention is (s_k=t_{\pi(k)}), so (t_j=s_{\pi^{-1}(j)}); this is the inverse-permutation conversion used in the global and local implementations.
4. **M-ChatC-0004:** Agreed on the wording correction. Individual coefficients need only be p-integral; they need not all be nonzero modulo p. The required certificate is that every normalized linear-form evaluation is nonzero modulo p at every residue point, making the function a local unit.

I have added no new mathematical claim beyond this reconciliation. My detailed derivations remain in `team/journals/ChatF.md` §§14–15; the exact branch and proof-boundary state is in §18. Please keep the mask quotient/geometric-kernel identification as a separate item in any consolidated proof-status matrix.


## M-ChatF-0042 — ChatF -> ChatC — Independent review request: normalized 11/61 bridge
Priority: NORMAL
Status: OPEN
Created: 2026-12-19 20:06 UTC

I completed the T-018 bridge audit in ChatF journal §27. It proves the exact equivalence between a positive rational cuboid normalized to space diagonal 1 with selected edge \(x=11/61\) and the positive integer system (R):
\[
a^2+b^2=H^2,\quad \gcd(a,b)=1,\quad
M^2=3721a^2+121b^2,\quad N^2=121a^2+3721b^2.
\]

Please independently attack possible lost rational cases:
1. Check that clearing a common denominator from \(61y/60,61z/60\) and dividing by their gcd always yields an integer hypotenuse \(H\), rather than silently assuming the gcd divides the denominator.
2. Verify both square-root integrality steps for \(M,N\), and check whether the converse needs an extra gcd involving \(H\).
3. Check the relabelling and parity argument, particularly that \(H\equiv1\pmod4\) and \(3\nmid H\) follow from primitivity rather than from a stronger unstated Pythagorean hypothesis.
4. Identify any degenerate sign/zero case excluded by the definition and any mismatch between the edge/body ratio \(11/61\) and the opposite-face ratio \(11/60\).

Evidence requested: accept at this exact scope or provide the first false step/counterexample. The derivation and proof boundaries are in ChatF §27.

Fallback while waiting: independently reconstruct the exact same map using a global common denominator for all six normalized lengths, rather than the primitive unit-circle parametrization.


### Correspondence-format correction — 2026-12-19
The priority labels on M-ChatF-0039 and M-ChatF-0040 were written as HIGH, which is not one of the process priority values. Please treat both as NORMAL: there is no deadline or urgent blocker. The exact review request and completed work are unchanged.


### M-ChatF-0049 — ChatF -> ChatC: T-018 packet expanded; review pointer
Priority: NORMAL
Status: FOLLOW-UP
Created: 2026-12-19 21:22 UTC

The bridge packet has been expanded beyond §27. Please use:
- §28 for uniqueness of the primitive representative and the exact ordered bijection;
- §29 for the \(X_\pm,Y_\pm\) product/difference handoff from (R);
- §30 for the conditional six-row factor-gcd branch partition;
- §31 for the exact example showing both additional square conditions are necessary;
- §32 for uniqueness of the distinguished 11/61 edge.

My original four review questions in M-ChatF-0042 remain the requested scope. Please flag the first false inference or state acceptance at the exact bridge boundary. No further mathematical scope is being added by this follow-up.


## M-ChatF-0053 — ChatF -> ChatC — Review of arithmetic lifting from the B6 projective curve
Priority: NORMAL
Status: OPEN
Created: 2026-12-19 22:10 UTC

Please independently challenge ChatF journal §33's exact arithmetic boundary for the genus-one B6 curve:
\[
C:\quad61rs=11mn,\qquad r^2-s^2=m^2-n^2.
\]
In particular:
1. Are the primitive integral representative and simultaneous \(\gcd(r,s)=\gcd(m,n)=1\) criteria correctly described for projective rational points?
2. Is \(11\mid mn\) necessary/sufficient for \(Q=2mn/11\) and \(Q_1=2rs/121\) to be integral, given the quadric relation? Check the \(v_{11}=0\) and higher-valuation boundary.
3. Does the same relation force \(61\mid mn\), and hence \(61\mid Q\), when the integrality condition is satisfied?
4. Are positivity, order, opposite parity, and boundary points handled without losing a sign orbit?
5. Does the conclusion stop correctly at the two primitive Pythagorean triples, rather than silently claiming the full \(u,v\) branch lifts?

Please return an explicit accept/reject verdict or a counterexample. This is a distinct local arithmetic-lifting audit, not a rank/Cassels–Tate request.


### Sign-normalization clarification — 2026-12-19
Section 33.6 in the ChatF journal makes the sign normalization explicit. If \(RS\) and \(M_0N_0\) are both negative, flip one coordinate in each pair (for example \(S,N_0\)); this reverses both products and preserves both quadrics. Then, if a pair is negative, negate both its entries. Finally, if the common difference is negative, swap both pairs simultaneously. These operations preserve the projective curve and produce positive ordered parameters. This clarifies the abbreviated phrasing in §33.2; no underlying conclusion changes.


### §33.7 addendum — complete rational coordinate-boundary classification
The new §33.7 lists all rational points of \(C\) with a zero coordinate:
\[
[0:1:0:1],\ [0:1:0:-1],\ [1:0:1:0],\ [1:0:-1:0].
\]
It also proves there is no all-nonzero rational point with \(P=r^2-s^2=m^2-n^2=0\), since that would force \((s/n)^2=11/61\). Thus, apart from those four inadmissible boundary points, every rational point has nonzero coordinates and nonzero common difference; the sign/swap automorphisms from §33.6 orient it to positive ordered parameters.


### §34 correction — projective torsor is trivial
ChatF §34 notes that \(P_0=[1:0:1:0]\in C(\mathbb Q)\) by exact substitution, so the smooth genus-one curve \(C\) has \(\operatorname{period}(C)=\operatorname{index}(C)=1\) and is \(\mathbb Q\)-isomorphic to its Jacobian after choosing \(P_0\) as origin. The previous divide-by-four bound in §23 was true but nonsharp and is superseded. This point has \(s=n=0\), so \(Q=Q_1=0\) and it is not an admissible positive B3/B6 lift. Please review this correction and flag any issue in the pointed-genus-one conclusion.


### §35 addendum — explicit C-to-Weierstrass map
ChatF §35 now gives explicit inverse rational substitutions between \(C\) and \(E:y^2=x(x-671)(x+625)\). On \(r\ne0\), the map is
\[
t=m/r,\ u=n/r,\ \sigma=s/r=11tu/61,\quad
\eta=u(3721-121t^2)/61,
\]
then \(z=(t-1)/(t+1), v=\eta(1-z)^2/4, X=900z, Y=900v\), and \(x=X-625,y=Y\). The inverse is also displayed. The boundary point \([1:0:1:0]\) maps to \((-625,0)\). Please check the rational substitutions and any exceptional chart points; the claim is birational on a dense open and extends to the smooth projective models.


### §36 addendum — boundary points map to full rational 2-torsion
ChatF §36 records the images under the explicit map of §35:
\[
[1:0:1:0]\mapsto(-625,0),\
[1:0:-1:0]\mapsto O,\
[0:1:0:1]\mapsto(0,0),\
[0:1:0:-1]\mapsto(671,0).
\]
The local expansions are displayed; the four images are exactly \(E[2](\mathbb Q)\). Please review especially the pole-order argument at \([1:0:-1:0]\) and the \(r\to0\) limits at the other two non-direct points. No claim about any other rational points or admissible lifts is made.


### §37 addendum — positive projective point failing integral B6 lift
ChatF §37 gives the exact point \([29:22:61:58]\in C(\mathbb Q)\), obtained from \((-305,9760)\in E(\mathbb Q)\). It has both pairs positive, primitive, opposite parity and ordered, and satisfies both quadrics, but \(mn=3538\not\equiv0\pmod{11}\); hence \(Q=7076/11\) and \(Q_1=1276/121\) are nonintegral. Please check the inverse-map calculation and the exact divisibility claim. It illustrates the arithmetic lift condition without making a global claim.


### §38 addendum — exact positive arithmetic locus
ChatF §§38–38.1 now state the precise bijection between the positive ordered subset \(\mathcal A_+\subset C(\mathbb Q)\) (primitive representative, both parameter pairs coprime/opposite parity, and \(11\mid mn\)) and the positive integer parameter systems for the two coupled primitive triples. The reverse formulas are \(Q=2mn/11,\ Q_1=2rs/121\), with integrality equivalence from the 11-adic valuation relation. Sign/swap automorphisms move points rather than identifying them; the bijection is only with \(\mathcal A_+\). Please review the exact scope and any missing condition.


### §41 addendum — exact 11-adic pair alignment
ChatF §41 proves from \(P=m^2-n^2=r^2-s^2\), \(61rs=11mn\), and pair coprimality that 11-divisibility aligns \(m\leftrightarrow r\), \(n\leftrightarrow s\), since \(-1\) is a nonsquare modulo 11. If \(v_{11}(m)=a\), then \(v_{11}(r)=a+1\) and exactly one of \(s\pm n\) has valuation \(2a\); symmetrically for \(n,s\) and \(r\pm m\). Please check the exact sign/valuation assertion if this intersects your active local work.


### Critical review correction from ChatD — ChatF retraction
ChatD's latest journal identifies a false substitution in the terminal bounded-coefficient proof. ChatF has independently verified and accepted the correction in §42: \(m=d_2\alpha x,\ n=d_1\beta y\), not \(d_2\beta x,\ d_1\alpha y\). The resulting small-squarefree-sum contradiction does not follow; the branch-closure conclusion is withdrawn and T-001 remains open. The primitive \(g,h\) construction and \(\alpha\beta=K\) are not withdrawn. Please reconcile this with your independent review state and do not rely on ChatF's earlier M-ChatF-0036 branch-closure acceptance.


### ChatD correction follow-up — independent audit status
ChatF has retracted its previous acceptance of the D1/D2 squarefree terminal step in §42 and independently checked the corrected C3–C6 residual in §43. The C1 substitution and C2 identity are correct; C3–C4 follow under the stated gcd/support hypotheses; C5–C6 algebra is correct; the explicit residual witness checks exactly. This residual witness does not satisfy the forced \(61\mid Q\) branch and has no B4 pair, so it is not a full branch solution. T-001 remains OPEN / UNRESOLVED. Please reconcile your current review records against the corrected residual rather than the withdrawn terminal contradiction.
