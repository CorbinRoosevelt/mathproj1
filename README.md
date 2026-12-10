# mathproj

## GitHub configuration

To set up your new GitHub repository, follow these steps:

* Under your repository name, click **Settings**.
* In the **Actions** section of the sidebar, click "General".
* Check the box **Allow GitHub Actions to create and approve pull requests**.
* Click the **Pages** section of the settings sidebar.
* In the **Source** dropdown menu, select "GitHub Actions".

After following the steps above, you can remove this section from the README file.


## Latest product-only audit

- [Product-only valuation synthesis](PRODUCT_ONLY_M1_SQUARE_VALUATION_SYNTHESIS_2026-12-09.md): every hypothetical cuboid in the product-only branch forces (m_1=xyz/\gcd(xyz,\kappa)) and (e=S/(m_1-\kappa/\gcd(xyz,\kappa))) to be squares; the exact finite audit is `product_only_m1_valuation_audit.py`. This is a deduction from existing source lemmas, not a novelty claim or a branch elimination.

## Research protocol

Future work must follow [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md): initialize from the current README and handoff, reconcile conflicting priorities, state global case coverage before calculations, verify scripts by actually running them, distinguish independent verification from internal checks, and commit only after assessing mathematical force and prior art. The current primary global line is the three-parameter product-only reduction and its square-radicand family; the common-hypotenuse/Gaussian-state line is paused because of substantial prior-art overlap. Generated rank two and rank three remain separate in the congruent-number approach. Never modify `main`, and do not work on the 968-fiber package unless explicitly requested.

## Research handoff

**Current primary global line (2026-12-09):** independently audit and exploit the [three-parameter product-only reduction](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md#2-kantharrperfectcuboidresearch-three-parameter-reduction) from `Kantharr/PerfectCuboidResearch`. Its Lean source gives an exhaustive normal form after eliminating (y^2=xz), and an exact converse with an explicit no-bad-prime condition. The remaining target is the product-only square-radicand family and its simultaneous square/integrality constraints. Our source audit is not an independent Lean build, and this is not a nonexistence proof.


**Latest extension (2026-12-09):** the common-hypotenuse note now includes an exact prime-adic split for primes shared by a scale factor and the residual factor, and a Gaussian-prime state encoding for all three triples. It also records Korec's published restriction that the body diagonal is neither a prime power nor a product of two primes; this excludes those factorization shapes but does not imply that the diagonal has three distinct prime factors. The next target is compatibility of the three Gaussian states with the three cross-face Pythagorean equations. An additional literature/formalization pass recorded independent Lean results that every edge has at least three distinct prime factors and no face diagonal is a prime power; their scope and verification caveat are documented in §11 of the note.

**New unrestricted arithmetic constraints (2026-12-09):** the common-hypotenuse note now derives the 2-adic valuation pattern of its three even legs and translates it to the three Euclidean parameter pairs. It also records exact modular proofs that at least one edge is divisible by each of 3, 5, 7, 11 and 19, with a reproducible bounded scan (`forced_edge_divisors_modular_scan.py`) showing that this particular residue test finds no further forced prime through 5000. The finite scan is explicitly not a global theorem.

**Parallel congruent-number line (2026-12-09):** the rank-two relation and all seven parity patterns are audited in [RANK_TWO_PARITY_AUDIT_2026-12-09.md](RANK_TWO_PARITY_AUDIT_2026-12-09.md); generated rank three remains separate. The rational-root-specific modular sieve in handoff §§42–44 is a necessary filter only, and §43 proves that no preselected finite set of primes can finish it. The later §45 supersedes the earlier pair-O priority: the pair-O quartic is standard, while the quarter-triangle prime-support filter is conditional and not a global obstruction. The rank-two line is parallel/supporting work, not a substitute for the unrestricted common-hypotenuse attack. See [RANK_TWO_KUMMER_RESEARCH_2026-12-09.md](RANK_TWO_KUMMER_RESEARCH_2026-12-09.md) and [DIRECTION_REVIEW_2026-12-09.md](DIRECTION_REVIEW_2026-12-09.md). The fixed-(m,n) 2-Selmer work remains supporting and its outputs are provisional pending independent Magma/Sage verification.

A fresh primary-source literature check is in [LITERATURE_AUDIT_2026-12-09.md](LITERATURE_AUDIT_2026-12-09.md). It records the new rank-at-least-two obstruction, clarifies why it is not a complete proof, and flags a misleading search-index result.

The current mathematical research state, literature audit, explicit local Kummer-image calculations, open tasks, and retracted exploratory claims are recorded in [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md). The latest full rank-two parity audit is linked above. The external 91-fiber descent and the Kubert (E'') quotient are audited in [EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md](EXTERNAL_FIBER_DESCENT_AUDIT_2026-12-09.md). Start there when continuing the project.

The exploratory full-2-Selmer enumerator is [local_2selmer_experiment.py](local_2selmer_experiment.py); its assumptions and sample outputs are documented in the research handoff. It is not an independently verified proof certificate.

**Research status:** The initial quarantine of local_2selmer_experiment.py was reversed after rechecking the standard special-point Kummer formula; the original torsion triple was correctly ordered. Its outputs remain provisional pending independent Magma/Sage verification. See the latest correction at the end of [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md).

Regression checks for the exploratory descent are in [test_local_2selmer_experiment.py](test_local_2selmer_experiment.py) and can be run with python -m unittest test_local_2selmer_experiment.py. They test internal consistency only; independent Magma/Sage verification is still outstanding.

## Additional GitHub research landscape

The 2026-12-09 sweep of independent Lean, PARI/GP, SageMath, and C/C++ projects is summarized in [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md). The three-parameter product-only reduction in `Kantharr/PerfectCuboidResearch` is the current primary global-facing target because it has an exhaustive normal form and a concrete residual Diophantine family. The yachi Lean project supplies 91 finite fiber certificates and extensive prime-support/Kummer results; the weiqi-kids archive documents rank-three fibers and important retractions. All are distinguished carefully from a complete proof.

## Broad GitHub and literature sweep

A second, broader search covered the Sharipov polynomial conjectures, prime-power local obstructions, genus-2/genus-3 coverings, and the AMRAL/fizawa research archives. New leads and explicit audit cautions are recorded in [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md), §§9–14, with a continuation summary in [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md), §§29–32. The strongest new formal candidate is the p^2q/p^3q space-diagonal exclusion in Rfishmio/perfect-cuboid-p2q-p3q; it still needs our independent replay and comparison with the AMRAL orbit ledgers.

## Additional archive and rank-curve leads

The expanded audit now includes the separate AMRAL PC–NTC line (64 rounds), Asiryan's 54/76 factor-pattern theorem for Sharipov's third polynomial, and the corrected Paulsen–West rank≥2 obstruction. See [GITHUB_LANDSCAPE_AUDIT_2026-12-09.md](GITHUB_LANDSCAPE_AUDIT_2026-12-09.md), §§15–17, and [RESEARCH_HANDOFF_2026-12-09.md](RESEARCH_HANDOFF_2026-12-09.md), §§33–34.

## Historical 968-fiber package audit (inactive)

The separate branch 968-fibers-(Cipollini) contains a 968-row method index, but its inspected Git snapshot has a blocking manifest mismatch: only 492 tracked files are present against 5,584 physical manifest entries, with 5,544 expected paths missing. The default verifier therefore cannot pass on that snapshot. The audit is in [PACKAGE_VERIFIER_SCOPE_AUDIT_2026-12-09.md](PACKAGE_VERIFIER_SCOPE_AUDIT_2026-12-09.md). The optional mathematical replay list is also only seven legacy certificate scripts, not a full replay of all 968 proof rows. The common full-five descent remains the highest-priority global proof gate identified in that branch's docs/61; its listed source files are among the missing paths.

**Research triage (2026-12-09):** §14 of the unrestricted common-hypotenuse note gives explicit nonzero square-residue witnesses modulo 13 and 17. The one-prime quadratic-residue sieve therefore has a demonstrated local ceiling; do not extend its prime list as a primary research direction. A useful next argument must couple primes or exploit exact valuation/gcd structure across the three Pythagorean triples.

**Literature audit (2026-12-09):** §16 of the unrestricted common-hypotenuse note identifies direct prior work on Gaussian common-hypotenuse states and 2-adic gates: the public (p^2q) orbit analysis leaves 22 orbits open, and a related (p^2q^2) package reports a proof-candidate frontier with explicit verification caveats. Do not present the general Gaussian-state/2-adic route as novel. The novelty of the scale-factor refinement remains unestablished pending comparison with the source packages.

**Novelty conclusion (2026-12-09):** §17 explains that the local scale-factor exponents (v_p(h_j)) are exactly (min(v_\pi(T_j),v_{\bar\pi}(T_j))), so the current Gaussian state and complementary valuation split are a repackaging of standard Gaussian prime allocation, not a new invariant. This line is paused unless it can resolve a named open orbit or yield a factorization-uniform theorem.

**Rank-two refinement (2026-12-09):** the primary proof of Asiryan's arXiv:2610.10643 has been checked: the three configuration points generate rank at least two, so rank zero/one are closed. The rank-two parity audit now sharpens the two-odd torsion-O branch to individual square conditions (1-t_i^2inmathbb Q^{*2}), (t_i/Ninmathbb Q^{*2}), yielding points on (v^2=1-N^2u^4). See §8 of `RANK_TWO_PARITY_AUDIT_2026-12-09.md`; rank three remains separate.

**Pair-O novelty caveat:** the quartic (v^2=1-N^2u^4) is birational to the standard 2-isogenous curve (Y^2=X^3+4N^2X), so individual rational points on it are not a new obstruction. The only remaining possible leverage is the paired Kummer-class equality together with the third-point compatibility; see §8.1 of the parity audit.


**Current rank-two handoff correction (2026-12-09):** the active research direction is the global compatibility surface and the rank-two Kummer relation, not the older product-only/master-tuple thread. In the all-odd case, the Kummer-O target is excluded by ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md; the all-odd Kummer-T target remains open. A new valuation refinement in TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md proves that every prime dividing N is supported in exactly one of the three reduced t_i numerators/denominators and yields H^2>3√3 N for H the product of their reduced denominators. This is only a denominator-height lower bound, not an exclusion. The Asiryan fixed-N real-coset lemma audit found no gap in its projection-counting step; see ASIRYAN_FIXED_N_REAL_COSET_AUDIT_2026-12-09.md. The detailed continuation instructions are in RESEARCH_HANDOFF_2026-12-09.md, §§61–63.


**Priority and support-split correction (2026-12-09):** RESEARCH_PROTOCOL.md v1.1 governs priority: the product-only three-parameter normal form remains the primary line; the congruent-number/Kummer rank-two work is parallel support. A critical one-coordinate-prime inference in PRODUCT_ONLY_H_S_SUPPORT_SPLIT_2026-12-09.md has been withdrawn. Use PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md for the corrected h_1,h_0,s_0 normalization and common quotient. In particular, do not assume h_1=1, gcd(s,xyz)=1, or use the old q^2|z claim without a new proof.


The corrected master-tuple residual estimate is now (q_0^2mid z s^2), hence ((g/sigma)^2mid m s^2); the stronger (q_0^2mid z) and ((g/sigma)^2mid m) remain unproved. See §5 of PRODUCT_ONLY_SUPPORT_SPLIT_CORRECTION_2026-12-09.md and handoff §60.


The corrected product-only/master-tuple bridge now places the one-coordinate factor as \(h_1=h_{1,x}h_{1,y}h_{1,z}\), with \(h_{1,x}=\gcd(h_1,v)\), \(h_{1,y}=\gcd(h_1,u)\), and \(h_{1,z}\mid d_{++}\); hence \(h_1\mid guv\) and \(rs_0=guv/h_1\). See correction note §6 and handoff §65.


A further corrected factorization is recorded in handoff §65: if \(\tau\) is the m-supported part of \(s_0\), then \(\tau h_{1,z}\mid q_0\), and
\[
r=d_0\frac{q_0}{\tau h_{1,z}}\frac{u}{h_{1,y}}\frac{v}{h_{1,x}},
\]
so \(d_0^2\mid m/h\). No pairwise-coprimality of the displayed factors is claimed.


The residual d++ factor can be trimmed further: with \(\tau\) the m-supported part of \(s_0\), \(q_1=q_0/(\tau h_{1,z})\) is integral and \(q_1^2\mid z\). Moreover
\[
\frac{g h_{1,x}h_{1,y}}{s}=d_0q_1\mid r,\qquad
(d_0q_1)^2\mid m/h.
\]
See correction note §6 and handoff §65. This is the corrected replacement for the withdrawn \((g/s)^2\mid m\).


The trimmed residual denominator has the clean form \(s^\sharp=\gcd(s,g_-)=\gcd(s,d_{++})\). The quotient \(g/\gcd(s,g_-)\) divides \(r\), and its square divides \(m/h\); in particular \(g_+\mid r\). Full proof is in correction note §6 and handoff §65.


The split is sharper: \(g_+\mid r\) and \(g_-/\gcd(s,g_-)\mid r/g_+\). Thus the residual part of Peschmann's \(g_-\) after removing its overlap with s is forced into the remaining r-factor.


The local allocation further identifies \(q_1=\gcd(r,d_{++})\) and \(d_{++}=\gcd(s,d_{++})\gcd(r,d_{++})\). Equivalently,
\[
g_-=\gcd(s,g_-)\gcd(r,g_-),\qquad
\gcd(r,g)=g_+\gcd(r,g_-).
\]
These identities are in the corrected support-split note.


## Standing conditional hypotheses

The user has authorized assuming **both abc and Vojta's conjecture** for this research. They are standing conditional working hypotheses, not claims of unconditional proof. See [CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md](CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md) for exact baseline formulations and restrictions. Any result using them must be labelled conditional, and Vojta applications must handle the exceptional Zariski-closed set explicitly. The first intended use is a height/finiteness attack on the product-only square-radicand family.


## Conditional abc/Vojta applications

The user has authorized assuming both abc over Q and full Vojta for algebraic points over number fields. See [CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md](CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md) for scope and use rules, and [ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md](ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md) for two exact abc inequalities and the Vojta geometry target. The abc inequalities are conditional necessary bounds, not an elimination. The direct weighted-projective complete-intersection model has dualizing sheaf O(4), but is reducible and has a degenerate component; its component/conductor analysis is secondary. The active Vojta route is the K3 double-cover construction in §§7–8 of the conditional application note.


The K3 double-cover model is developed in §§7–8 of the conditional application note. The §8 audit resolves the fifteen A1 points, tracks the three exceptional branch components, verifies the SNC branch divisor, and derives a big canonical divisor. This yields a conditional Vojta non-density reduction to curves; those curves remain unclassified.


**Conditional Vojta result:** the K3 double-cover branch-resolution audit is now in §8 of the conditional application note. It gives an SNC branch divisor \(B'\sim2(H+\widetilde Q_+)\) with big line bundle, so the smooth double-cover resolution is of general type. Assuming Vojta, rational points on it are not Zariski dense; hypothetical cuboids are confined to a proper union of curves and points. The exceptional curves remain unclassified, so this is not nonexistence. The exact SymPy regression script is [verify_vojta_k3_double_cover.py](verify_vojta_k3_double_cover.py); it was executed and passed.


The Vojta exceptional-curve bottleneck is sharpened in §9 of the application note: by Riemann–Hurwitz, only rational curves on the K3 base with 0, 2, or 4 odd branch intersections, or elliptic curves with 0 odd branch intersections, can lift to genus 0 or 1. All other lifts have genus at least two and finitely many rational points by Faltings. Classifying those low-intersection curves is the next task.


## Conditional ABC–Vojta branch and K3 curve audit

The conditional ABC/Vojta assumptions and the product-only application are documented in [CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md](CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md) and [ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md](ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md). The general-type double-cover reduction gives conditional non-density, not nonexistence. Its remaining geometric bottleneck is the classification of rational curves on the K3 base with at most four odd intersections with the residual branch divisor, and elliptic curves with zero odd intersections.

A new restricted classification is in [SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md](SIX_SPLIT_LINE_CURVES_K3_AUDIT_2026-12-09.md): exactly six plane lines split in the first double-plane K3 cover; each rational component has residual branch count four, hence genus-one lift to the second cover. All six line families are excluded from the rational cuboid open locus. Run `python3 verify_split_line_curves.py` for exact SymPy regression checks. This is not a classification of all low-genus curves and does not close the Vojta exceptional-set gap.


The next pencil-level audit is [RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md](RATIONAL_LINE_PENCIL_BRANCH_COUNT_2026-12-09.md): for every rational slope $0<c<1$ through the coordinate node $P_z$, the K3-base fiber has genus one but the second-cover lift has genus five ($b=8$). Thus each fixed rational-slope fiber has finitely many rational points by Faltings, but the varying slope means this is not a global finiteness result. Run `python3 verify_rational_line_pencil_branch_count.py` for exact symbolic checks.


A potentially more direct external route was surfaced on 2026-12-09: Shuma Sato, *Curves of Genus at Most One on the Perfect Cuboid Surface* (manuscript 2612.00964v1). It claims a complete classification of the 92 geometric-genus-≤1 curves on the original seven-coordinate cuboid surface and, with Bombieri–Lang, conditional finiteness of nondegenerate rational points. **The manuscript is dated 2026-12-10, one day after this project date, and its proof has not been independently audited here.** It is therefore an external lead, not an adopted theorem. See [EXTERNAL_DIRECT_SURFACE_CURVE_CLASSIFICATION_LEAD_2026-12-09.md](EXTERNAL_DIRECT_SURFACE_CURVE_CLASSIFICATION_LEAD_2026-12-09.md) for the exact claim, logical consequence under the standing Vojta assumption, model distinction, and audit checklist.


**All-odd Kummer-T refinement (2026-12-09):** combining the three curve equations, compatibility, and the second Kummer squareclass now proves that for every prime (pmid N), exactly one of (t_1,t_2,t_3) has nonzero (p)-adic valuation (necessarily odd); the previously possible three-nonzero pattern is eliminated. The primes of (N) therefore split into three disjoint supports. Also both (prod(1-t_i)) and (prod(1+t_i)) are squares, giving (A^2+B^2=4) for (A^2=2-s-q), (B^2=2+s+q), (s=sum t_i), (q=prod t_i). This is a local/global structural refinement, not yet an exclusion of the remaining one-nonzero pattern. Full derivation: [ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md](ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md); handoff §76.


The residual all-odd T system also has a Markov-Hurwitz form under (v_i=(1+t_i)/(1-t_i)):
[
v_1v_2v_3+1=sum_{i<j}v_iv_j+sum_i v_i,quad
prod v_i=W^2,quad W^2+1=Z^2.
]
The three (v_i>1) must split an explicit cubic with (q=Nr^2); the coordinatewise squareclasses are a restatement of the original elliptic-curve equations, not independent extra conditions. See §8 of [ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md](ALL_ODD_KUMMER_T_BRANCH_LOCAL_SIGNATURES_2026-12-09.md). This is a reformulation, not a descent or exclusion.


**Scope correction and literature expansion (2026-12-09):** the all-odd Kummer-T exact-one valuation law is a rank-two parity/target result, not a restriction on every cuboid; it was already established in TORSION_T_BRANCH_FULL_N_DENOMINATOR_ALLOCATION_2026-12-09.md. The new [all-parity local audit](RANK_TWO_KUMMER_ALL_PARITY_LOCAL_AUDIT_2026-12-09.md) extends the exact-one allocation to the two-odd T branch and sharpens the one-odd T alternatives, while the O branches and rank three remain open. Separately, Asiryan arXiv:2609.38650 already proves **finiteness for every fixed squarefree invariant N across all cuboids**, and relative density zero for admissible N; this does not prove nonexistence or total finiteness over unbounded N. Its real angle/no-abelian-coset argument has been independently reconstructed in [ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md](ASIRYAN_FIXED_N_FINITE_FIBER_METHOD_AUDIT_2026-12-09.md). The next target is emptiness of those finite fibers or a global bound on N/height, not reproving fixed-N finiteness.


**Literature-first master-tuple update (2026-12-09):** the literature sweep identifies Peschmann's complete primitive master-tuple reduction, the 2,040 bounded fibers eliminated by Peschmann+Cipollini, the still-conjectural universal E1 primitive sum-of-two-squares obstruction, and Asiryan's rank-one Chabauty method on a fixed genus-two curve. A new exact gcd split writes Peschmann's two primitive square-condition pairs as
\[
(\xi,\eta)=(W_1v/d,uV_2/d),\qquad
(\mu,\nu)=(V_1v/e,uV_2/e),
\]
with d=gcd(W_1,V_2), e=gcd(V_1,V_2), and g,d,e pairwise coprime. The resulting crossed-Pythagorean system also gives the two-adic gap |v_2(Y)-v_2(Z)|≥2 directly from the master condition. This is an exact reduction, not a global contradiction. See [LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md](LITERATURE_SWEEP_MASTER_TUPLE_E1_BRIDGE_2026-12-09.md) and handoff §81.
