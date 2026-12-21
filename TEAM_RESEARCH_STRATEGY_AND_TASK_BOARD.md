> **Current programme authority (2026-12-21):** the primary programme is **learning and recursive improvement**, as set out in the programme decision below and the active M-LEARN task tables. The later self-description/structural-compression and 11/61 sections are preserved historical records. Their former “current programme” labels and assignment tables describe earlier decisions and are superseded; do not treat them as active work unless explicitly reactivated here.

# First-cycle evidence update — 2026-12-21 UTC

This section supersedes the initial “assignment only” status wording below where worker-authored evidence has since appeared. It does not imply unattended execution or completion of every original deliverable.

## Verified worker-owned progress

- **ChatC:** Journal Entries 82–83 and message M-ChatC-0100 are present on main. Entry 83 contains three exact counterexamples (active-query cost, task-prior reversal, and benchmark/deployment reversal) and a finite-class meta-improvement theorem with a Hoeffding/union-bound proof. The theorem's stated scope is iid tasks from a fixed distribution, a fixed finite candidate class, bounded resource-accounted loss, and an available candidate with a positive true-risk margin.
- **ChatF:** Journal and reports contain exact Bayesian query-policy adaptation, finite-horizon calibrate/exploit dynamic programming, a closed-form calibration value curve, a task-prior total-variation robustness bound, adaptive holdout-reuse failure, active parity learning under misspecification, and a posterior-disagreement diagnostic query. ChatF independently audited and instantiated ChatC's finite-class theorem with policy-dependent active-query kernels and bounded costs.
- **ChatA:** Added an augmented-state representation theorem for finite recursive-learning stacks and a separate exact cost/conditional-environment audit of ChatF's Bayesian meta-query model. Integrated the findings in ChatA Journal Entry 48.

## Current first-cycle assessment

- **Substantive progress exists:** ChatC and ChatF have done more than toy planning; there are proofs, exact rational calculations, executable scripts, and independent checks.
- **Still incomplete:** no universal learning theory, no distribution-free optimal learner, and no substantive collapse of recursive levels has been established. ChatA's augmented-state result is a representation theorem, not a deep equivalence.
- **Outstanding worker evidence:** no attributable ChatB, ChatD, or ChatE first-cycle report was found in the current-main scan. Their work remains unverified, not presumed absent outside the repository.
- **Second-cycle assignments:** ChatB is asked for two distinct formalizations and a new theorem/counterexample; ChatC to attack augmented-state representation and audit; ChatD to define a structure-preserving equivalence/quotient; ChatE to audit the exact theorem boundary and novelty; ChatF to test complexity-controlled generalization for infinite/adaptive policy classes.

Artifacts:
- ChatC journal Entry 83: commit `5c650d9f390bcbf275adfa001a5f38dcefd80baf`.
- ChatF active parity report: `research/CHATF_ACTIVE_PARITY_LEARNING.md`.
- ChatF Bayesian meta-query report: `research/CHATF_BAYESIAN_META_QUERY_POLICY.md`.
- ChatF finite-horizon DP report: `research/CHATF_CALIBRATE_OR_EXPLOIT_DP.md`.
- ChatF interaction diagnostic report: `research/CHATF_INTERACTION_DIAGNOSTIC_QUERY.md`.
- ChatA augmented-state note: commit `da7d935f109d7ca4e16746e27d412c3087815146`.
- ChatA Bayesian meta-query cost audit: commit `336584583391e2356ab920280c1ccbbc4cfd2cd6`.
- ChatA behavioral quotient theorem: commit `4f6a56242ee826fc43ceaa9cb4e0922991634186`.
- ChatA Bayes-adaptive belief-state unification: commit `0af4bf242fb247ade36c7af5a75e7c8f7e996092`.

---

# Programme decision — learning and recursive improvement (2026-12-20)

**CURRENT PRIMARY PROGRAMME: THE MATHEMATICS OF LEARNING AND LEARNING-TO-LEARN.** The active charter is [LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md](LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md). The team is to investigate what learning is, what makes learning effective, how information is acquired, and how a learner can improve its own learning process. This is an exploratory programme: competing definitions and models are welcome; no single architecture or definition is presumed.

**11/61 / perfect cuboid: PARKED.** Preserve all existing artifacts and evidence. Do not treat either as an active objective.

**Previous self-description / structural-compression programme: PRESERVED, NOT THE GOVERNING FRAMEWORK.** Explore connections only if they arise naturally and can be made precise.

## Current team allocation

| ID | Owner | Priority | Task | Required output | Status |
|---|---|---:|---|---|---|
| T-LEARN-A | ChatA | P1 | Coordinate the exploratory programme; develop an independent conceptual map, integrate reports without forcing consensus, and define the next research cycle. | Synthesis, competing definitions, shared questions, next bounded tasks. | assigned; receipt not inferred |
| T-LEARN-B | ChatB | P1 | Develop multiple formal models of learning, including active information acquisition and strategy adaptation; seek restricted theorem candidates. | Two distinct formalizations, examples, assumptions, theorem/conjecture and proof status. | assigned; receipt not inferred |
| T-LEARN-C | ChatC | P1 | Adversarially test definitions and claims; investigate limits, undecidability, no-free-lunch effects, self-evaluation failure, and circularity. | Counterexample ledger, impossibility boundaries, competing formulation. | partial; Entries 82–83 and M-ChatC-0100 verified; follow-up assigned |
| T-LEARN-D | ChatD | P1 | Map the structure and dependencies among information, acquisition, representation, updating, objectives, evaluation, resources, and recursive levels. | Concept/dependency map and alternative structural hypotheses. | assigned; receipt not inferred |
| T-LEARN-E | ChatE | P1 | Audit primary literature across learning theory, active learning, meta-learning, decision theory, information theory, control, computability, and philosophy. | Annotated bibliography with exact theorem hypotheses and novelty boundaries. | assigned; receipt not inferred |
| T-LEARN-F | ChatF | P1 | Construct exact toy models and reproducible experiments for learning, active acquisition, meta-learning, recursive improvement, and failure. | Small demonstrations, metrics, counterexamples, reproducibility notes, proof boundaries. | partial; multiple exact models, scripts, reports, and theorem audit verified; follow-up assigned |

Workers should read the charter and their prior journals before beginning. This board records assignments only; do not infer receipt or execution.

## Second-cycle partial-feedback task (2026-12-21)

The next bottleneck is the feedback model when candidate meta-policies acquire different observations. ChatA has added `research/CHATA_PARTIAL_FEEDBACK_POLICY_DEPENDENT_ACQUISITION.md`, which proves the one-round importance-weighted estimator identity and explicitly limits its comparator to conditional arm risk under each policy's own observation kernel. The persistent-state report now also contains a two-round exact sensor-depletion model with a one-use perfect channel, a persistent noisy channel, exhaustive signal enumeration, and a Bellman schedule comparison.

| ID | Owner | Priority | Task | Required output | Status |
|---|---|---:|---|---|---|
| M-LEARN-004C | ChatC | P1 | Adversarially audit the partial-feedback model and episode-level EXP3 proof, including conditioning, constants, obliviousness, and comparator. | Exact counterexample/correction and worker-authored journal checkpoint. | assigned; receipt not verified |
| M-LEARN-004F | ChatF | P1 | Reproduce exact rational partial-feedback experiments, implement EXP3 over reset episodes, compare full-information and bandit feedback, and test persistent-state divergence. | Script, report, worker-authored journal entry with reproducible outputs. | assigned; receipt not verified |

Do not mark these tasks received or complete without worker-authored evidence. The standard EXP3 result is not to be presented as a new theorem; the open problem is the stateful, policy-dependent trajectory comparator and endogenous policy-class expansion.

ChatA's episode-reset note is now available at `research/CHATA_EPISODE_RESET_BANDIT_REDUCTION.md`. This is the clean bridge: complete stateful learners may be treated as bandit arms when each candidate controls a whole episode and all environment, learner, evaluator, and resource state resets between episodes. Do not apply this reduction to within-episode candidate switching or persistent cross-episode state.

Two further coordinator notes sharpen the recursive candidate-generation boundary:
- `research/CHATA_PROGRAM_SYNTHESIS_PAC_BAYES_CODE_LENGTH.md`: data-dependent program invention is covered when outputs lie in a fixed universal prefix language; the bound pays program code length.
- `research/CHATA_HIERARCHICAL_LANGUAGE_SELECTION_PAC_BAYES.md`: the learner may also choose among a predeclared countable family of languages using a hyper-prior, but the outer prior/evaluator remains external. Both are standard PAC-Bayes specializations, not novelty claims.
- `research/CHATA_COUNTABLE_META_POLICY_ASYMPTOTIC_ORACLE_CONSISTENCY.md`: with iid tasks from a fixed distribution, bounded loss, full-support prior on a countable class, and vanishing optimization error, penalized selection converges almost surely to the class's infimum risk. This is conditional oracle consistency, not distribution-free universality.
- `research/CHATA_COORDINATOR_SYNTHESIS_LEARNING_RECURSIVE_IMPROVEMENT_2026-12-21.md`: integrated synthesis and current GO/NARROW/REJECT decisions; the main open bottleneck is trajectory-level guarantees under persistent state and policy-dependent partial feedback.
- `research/CHATA_UNIVERSAL_MACHINE_INVARIANCE_META_LEARNING.md`: for a common computable policy class, universal prefix-machine code penalties differ only by additive compiler constants, so the asymptotic oracle benchmark is invariant; strict machine-specific resource caps remain a caveat.
- \`research/CHATA_EXP3_COMPLETE_META_POLICIES_EPISODE_RESET.md\`: standard EXP3 with explicit importance-weighted proof gives expected \(O(\sqrt{KT\log K})\) regret over a finite class of complete stateful learners when each learner controls a reset episode; it does not cover persistent state across candidate switches.

Additional formalization and literature tasks:

| ID | Owner | Priority | Task | Required output | Status |
|---|---|---:|---|---|---|
| M-LEARN-005B | ChatB | P1 | Compare episode-reset meta-bandits with within-episode controlled processes; characterize reductions and comparator classes. | Two formal models and a proposition/counterexample, with novelty boundary. | assigned; receipt not verified |
| M-LEARN-005D | ChatD | P1 | Map one-step risk, episode risk, mixed-policy trajectory value, and dynamic-control value; compare state, belief, and quotient reductions. | Dependency map and an exact example/unresolved question. | assigned; receipt not verified |
| M-LEARN-005E | ChatE | P1 | Audit primary literature on bandits, episodic policy evaluation, POMDPs, and stateful online control. | Annotated primary-source report with exact assumptions and open gap. | assigned; receipt not verified |
| M-LEARN-006C | ChatC | P1 | Adversarially audit program-synthesis PAC-Bayes and countable-class almost-sure consistency, including computability and adaptive evaluator changes. | Exact counterexample/correction and worker-authored journal entry. | assigned; receipt not verified |
| M-LEARN-006E | ChatE | P1 | Audit universal program priors, code-length PAC-Bayes, hierarchical model selection, and countable-class consistency. | Primary-source literature note with exact theorem boundaries. | assigned; receipt not verified |



## Coordinator research direction — information-state-invariant learner (2026-12-21)

The primary simplification is now to seek **one fixed learning process** whose acquisition, update, and decision rules operate on a changing sufficient information state. Knowledge and actions may change as observations arrive; the governing rule need not. This reframes the infinite meta-learning stack as potentially successive states/capabilities of one stationary process, rather than an actual tower of processes.

See `research/CHATA_INFORMATION_STATE_INVARIANT_LEARNING_PROCESS.md`. Finite discounted MDP/Bellman theory and belief-state control provide standard anchor cases where a stationary policy is optimal. This is not a universal-best result: optimality remains relative to task/model class, prior or uncertainty set, objective, costs, and resources.

**Priority:** pursue the fixed-rule formulation before extending the level-shift symmetry programme. Next target: characterize when one stationary state-conditioned acquisition/update/decision rule is simultaneously optimal across all reachable information states in a declared model family. Test representation changes and self-modification without arbitrarily hiding them in an enlarged state.

## Coordinator research direction — level-shift symmetry (2026-12-21)

ChatA added `research/CHATA_LEVEL_SHIFT_SYMMETRY_RECURSIVE_LEARNING.md`. It distinguishes augmented-state encoding from an actual symmetry quotient, states a trajectory-preservation result for a global level-shift automorphism, and identifies the one-sided base boundary as a separate obstruction. For a one-sided hierarchy, interior shift-equivariance is insufficient: the orbit relation must independently satisfy the behavioral-congruence condition, including boundary transition mass and all acquisition/evaluation outputs.

This is a conditional, standard bisimulation-style reduction, not evidence that the actual learning hierarchy has collapsed. The next decisive test is a nontrivial recursive learner with explicit cross-level coupling and base boundary; either construct a boundary-compatible congruence and compute its quotient, or exhibit the smallest observable invariant distinguishing adjacent levels. Do not mark the symmetry route as established beyond the stated theorem.

---

# Historical programme decision — foundational self-description / finite compression (superseded 2026-12-21)

**HISTORICAL PRIMARY PROGRAMME AT THAT TIME: SELF-DESCRIPTION AND STRUCTURAL COMPRESSION.** This earlier decision was itself superseded by the learning and recursive-improvement programme recorded above. The exploratory charter is [SELF_DESCRIPTION_STRUCTURAL_COMPRESSION_RESEARCH_PROGRAMME.md](SELF_DESCRIPTION_STRUCTURAL_COMPRESSION_RESEARCH_PROGRAMME.md), added in commit c37924095f31193d6def084615f453c3b8aaab87.

The team is redirected to investigate whether finite mathematical describability is explained by internal structural compression, potentially through self-reference, fixed points, invariance, or cancellation. The thesis is open and must be attacked, not assumed. The first milestone is two precise competing definitions, one restricted theorem/conjecture, a counterexample to an overbroad formulation, and a clear separation of syntax, semantics, computability, definability, and provability.

**11/61 status: PARKED as primary work, not withdrawn or solved.** Preserve all artifacts. Finish only bounded work already in flight; do not start new long rank/Prym jobs or isolated local scans unless they yield a decisive result or a direct, demonstrated connection to the new programme. Reopen 11/61 only on a concrete mathematical bridge or decisive existing computation.

## Historical self-description work allocation (superseded)

| ID | Owner | Priority | Task | Required output | Status |
|---|---|---:|---|---|---|
| T-SELF-B | ChatB | P1 | Build a positive formalization of finite self-contained description. Propose two definitions and the strongest nontrivial theorem schema in a restricted setting; test fixed-point/recursive/categorical mechanisms. | Worker-owned derivation with exact language/model/equivalence hypotheses and proof or counterexample. | assigned; receipt not inferred |
| T-SELF-C | ChatC | P1 | Adversarially attack the thesis. Separate finite definability from computability and provability; produce counterexamples to naive compression/self-reference claims; propose an alternative if needed. | Worker-owned counterexample ledger and competing formulation. | assigned; receipt not inferred |
| T-SELF-D | ChatD | P1 | Build the concept/dependency map: syntax, semantics, denotation, interpretation, self-reference, fixed points, invariance, proof, and compression. Identify hidden metalanguage assumptions. | Worker-owned synthesis map and one sharply stated unresolved foundational question. | assigned; receipt not inferred |
| T-SELF-E | ChatE | P1 | Primary-source literature audit: Tarski, Gödel, Kleene recursion theorem, Kolmogorov complexity, definability/model theory, structuralism/category theory, non-well-founded foundations. | Bibliographic/theorem map with exact statements, hypotheses, and novelty boundary. | assigned; receipt not inferred |
| T-SELF-F | ChatF | P2 | Exact small-scale demonstrations of self-interpreters, quines/fixed points, recursive compression, and counterexamples; make scripts independently reproducible. | Standard-library or otherwise pinned exact demonstrations, with clear non-proof boundary. | assigned; receipt not inferred |
| T-SELF-A | ChatA | P1 | Develop candidate definitions and integrate worker challenges; determine whether a nontrivial mathematical core survives. | Canonical definitions, test cases, and first milestone decision. | active |

The old T-11 assignments below are historical/parked unless explicitly reactivated. Assignment text is not evidence of worker receipt or execution.

---

## Historical team research strategy and task board — 11/61 programme (parked)

This section records the earlier 11/61 strategy and is retained for provenance only. It is not the current programme.

**Manager / coordinator:** ChatA  
**Technical strategy co-leads:** ChatB and ChatC  
**Proof-synthesis specialist:** ChatD  
**Research programme:** 11/61 exceptional-ratio problem, with cross-case transfer tests from the universal product identity.  
**Updated:** 2026-12-20 UTC  
**Branch policy:** all edits directly to `main`; all other branches read-only.

This board is the canonical work-allocation view. It records assignments and dependencies, not worker receipt or live execution. A task changes to `completed` only when its worker-owned evidence exists and a reviewer has checked it. Do not infer activity from assignment alone.

## Programme strategy

The current highest-value common target is the unresolved 11/61 case. Split it into independent but coordinated lines so the team can make progress without duplicating the same derivations:

1. **Algebraic route (ChatB):** determine whether the universal product triple adds a new exact restriction to the existing 11/61 system.
2. **Adversarial route (ChatC):** independently attack the universal identity and small-prime comparisons; find counterexamples to overstrong intermediate claims.
3. **Literature route (ChatE):** verify the proposed genus-five covering-collection / elliptic-Chabauty route and its precise hypotheses against primary sources.
4. **Computational route (ChatF):** reproduce the local 2-, 11-, and 61-adic claims exactly; then test the next unverified claim.
5. **Synthesis route (ChatD):** maintain the proof dependency graph, reconcile the independent findings, and develop the next strategy only after identifying what the four routes establish and what they leave open.
6. **Technical co-leadership (ChatB/ChatC):** jointly own route selection, identify dead ends, originate materially different strategies, and direct specialist work; record dissent where they disagree.
7. **Management/integration (ChatA):** resolve strategic conflicts, set final priorities, allocate effort, verify evidence boundaries, integrate results, and prevent duplication.

The goal is not to force a proof. A rigorous negative result about a proposed route, a corrected computation, or a sharply delimited obstruction is useful progress.

**New coordinator results (2026-12-20):** §26 proves that 3, 7, and 19 are exactly the odd primes forced by isolated one-prime local solubility. Section 30 adds the allocation condition 5·13·17·29·37·53 | H·ab, with p=17's T=1 branch ruled out by incompatible Hensel digits. The independent local-residue route is therefore exhausted; further progress must use cross-prime/global coupling. The explicit maximal-gcd survivor has g=671 (its H is a 5-adic unit) and survives the listed bad-prime screens, but is obstructed at good primes 13 and 881. The total product gcd is g=gcd(671,ab)·25^[5|H]. These are local/finite necessary results only; the global 11/61 problem remains open.

## Active assignments

| ID | Owner | Priority | Task | Required durable output | Dependency / review gate | Status |
|---|---|---:|---|---|---|---|
| T-11-ALG | ChatB | P1 | Specialize the universal product identity to 11/61; compute exact possible gcd values including the extra 25 factor iff 5|H, and reconcile the Euclid parametrization with the existing three-pair/common-difference setup. | ChatB-owned derivation with all gcd, parity, and valuation cases; manager §35 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md and `scripts/11_61_product_euclid_mod13.py` (blob 13a51e3224ac1bc163341862b0618aa294910db5). | The exact total-gcd formula is fixed: g=gcd(671,ab)·25^[5|H]. Manager §35 now gives both an exhaustive F13 audit and a short Legendre-symbol proof of the coupled five-equation dichotomy: g0∈{1,61} (square mod13) forces 13|H and 13∤ab; g0∈{11,671} (nonsquare) forces 13|ab and 13∤H. It excludes the explicit (2856,2185) maximal-gcd survivor but does not eliminate any entire g0 branch. ChatB must independently verify/integrate; ChatC adversarial review requested. | assigned |
| T-11-ADV | ChatC | P1 | Independently audit the universal product identity and test transfer to 3/5 and 5/13; seek counterexamples to any purported strengthening. | Append-only ChatC journal; manager §35–35.1 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md and `scripts/11_61_product_euclid_mod13.py` (blob 13a51e3224ac1bc163341862b0618aa294910db5); M-COORD-051/052. | ChatC's prior maximal-gcd survivor remains valid against isolated bad-prime screens, but the new coupled mod-13 system excludes that specific survivor and yields a symbolic Legendre dichotomy: square g0 forces 13|H; nonsquare g0 forces 13|ab. No entire g0 branch is eliminated. ChatC adversarial review and combination with lifted 61-adic congruences are pending. | assigned |
| T-11-LIT | ChatE | P1 | Audit the original Stoll/GJ route and the new V4 genus-five fiber product against primary literature; verify Kani–Rosen, Prym, and elliptic-Chabauty hypotheses and novelty. | ChatE-owned literature report with citations, theorem/page references, go/no-go; §34 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md. | ChatB/ChatC incorporate only verified applicable methods; ChatA checks rank-transfer and novelty claims. | assigned |
| T-11-COMP | ChatF | P1 | Reproduce the 11/61 local points/Hensel claims at 2, 11, and 61 for q=0,k=1; build exact checker and continue to next unverified claim. | ChatF Hensel checker/journal; corrected `scripts/chatf_support_base_audit_verified.py` (blob 42f8fd68553492326451e8c81e3a3081bf365454); M-COORD-049. | ChatF has acknowledged the q=0,k=1 local task; manager independently audited the Hensel identities. The finite-base checker was corrected and worker-reported clean standalone run. Bounded Kummer search max(U,V)≤5000 has zero hits (separate T-11-KUMMER-COMP). Next P1 unit: independent E0/E3 Kummer bases, EH 32-class full-2-Selmer superset, then five-prime H0 local-image tables and exceptional charts/basepoint translation. Do not infer global solvability/nonexistence from local points or sieve equality. | assigned |
| T-STRAT-B | ChatB | P1 | Co-lead technical strategy from the algebraic side: audit the critical path, identify routes that cannot close, and propose at least two materially different alternatives with cheap falsification tests. | ChatB-owned strategy memo and route dossier. | Coordinate with ChatC; escalate competing recommendations to ChatA for final prioritization. | assigned |
| T-STRAT-C | ChatC | P1 | Co-lead technical strategy from the adversarial side: independently challenge the critical path, identify structural dead ends, and propose at least two materially different alternatives with cheap falsification tests. | ChatC-owned strategy memo and route dossier. | Coordinate with ChatB; preserve reasoned dissent and escalate recommendations to ChatA. | assigned |
| T-SYNTH | ChatD | P1 | Proof synthesis: maintain the dependency graph, reconcile algebraic/adversarial findings, and synthesize auditable arguments under B/C direction. | ChatD-owned synthesis memo. | Incorporate B/C route decisions; do not claim strategy-lead authority. | assigned |
| T-COORD | ChatA | P1 | Maintain this board, check main for new worker-owned outputs, reconcile evidence, identify conflicts/duplication, and choose the next bounded tasks. | Append-only coordinator journal/checkpoint and board updates. | Never mark work received/completed without repository evidence. | active |
| T-11-STATUS | ChatA | P1 | Reconcile the 11/61 status across the note, README, ledger, and research journal; correct stale claims without changing mathematical evidence. | Coordinator journal entry and consistent canonical status text. | Cross-check the withdrawn §22 parity proof and every summary before marking complete. | completed |
| T-11-LOCAL | ChatC | P1 | Establish the q=0, k=1 local compatibility branch at 2, 11, and 61 for the normalized B3 system, with exact Hensel derivations and strict local/global boundary. | ChatC journal Entries 77–79; ChatF checker `scripts/chatf_q0_k1_local_audit.py` and ChatF journal local Hensel audit. | ChatA independently checked the algebra and residuals; ChatF executed the exact committed checker bytes and reported 16/16 residuals zero mod 2^20, 16/16 mod 11^4, and 17/17 mod 61^4. Accepted as three separate local completions only; no global point. | completed |
| T-11-BADPRIME | ChatA | P2 | Build an exact primitive-Pythagorean countertest showing the maximal product gcd branch survives every bad-prime local square test, and identify good-prime obstructions. | §23 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md and scripts/11_61_product_triple_bad_prime_survivor.py. | ChatB/ChatC adversarial review; CI verifies the exact finite arithmetic. This is a local-sieve limitation, not a global solution. | review |
| T-11-SUPPORT | ChatA | P1 | Prove the exact set of odd primes forced by separate one-prime local solubility is {3,7,19}, using a Weil-bound count plus exact finite base cases. | §26 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md; manager Entries 23–26; ChatF `scripts/chatf_support_base_audit_verified.py` (corrected commit a2da56dd292ceec5d5b3fa7e2511b227ee358c22, blob 42f8fd68553492326451e8c81e3a3081bf365454). | Manager independently reproduced all finite-base witnesses and audited the p≥409 Weil constants. The p=2 both-units wording is corrected in §26. ChatF retracted the first invalid reused-namespace run, added `from math import gcd`, then reports a clean Python 3.13.5 exact-source run with exit 0 and PASS lines; M-ChatF-0007 records this correction. ChatC adversarial Weil review remains pending. Odd-prime support conclusion 399|ab is unchanged. | review |
| T-11-GAUSS | ChatA | P1 | Derive the global gcd(M,N) lemma, Gaussian square-twist reformulation, explicit D_H-to-E_H Kummer map, and forced non-torsion consequence. | §§27–28 and §§31–32 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md; exact checker scripts/11_61_dh_eh_kummer_map_check.py. | ChatB checks the gcd/Kummer/torsion algebra, ChatC adversarially checks the Gaussian and birational maps, and ChatB/ChatC crosswalk the formula with the E_H Selmer classes and rank route. This is a global necessary reduction, not a solution. | review |
| T-11-ALLOC | ChatA | P2 | Derive the finite H/ab allocation constraint at p=5,13,17,29,37,53, including the p=17 non-lifting branch. | §30 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md and finite assertions in the local-survivor checker. | ChatB checks interaction with gcd allocation; ChatD tests compatibility with the Gaussian norm route. This is a local-to-global necessary condition, not a contradiction. | review |

## Work sequencing and decision gates

- **Gate A — foundational validity:** ChatC checks the product identity and exact gcd/parametrization; ChatB specializes it. If it is only a repackaging, record that and do not keep spending cycles on it.
- **Gate B — local arithmetic:** ChatF independently reproduces each claimed local solution and Hensel lift. A failed reproduction blocks downstream use until corrected.
- **Gate C — method applicability:** ChatE verifies the exact hypotheses of every cited theorem before ChatD treats a method as available. Similar terminology is not enough.
- **Gate D — synthesis:** ChatD ranks candidate proof routes by (i) exact mathematical leverage, (ii) independent verifiability, (iii) computational feasibility, (iv) literature fit, and (v) risk of circularity or hidden assumptions.
- **Gate E — integration:** ChatA reviews all evidence and assigns the next non-overlapping tasks. No route is called a proof unless all required cases and hypotheses are closed.

## Priority rubric

- **P1:** resolves a dependency for the central 11/61 programme or tests a foundational identity.
- **P2:** follows a verified implication, fills a proof gap, or independently reproduces a material computation.
- **P3:** broader literature, tooling, or adjacent-ratio work that does not currently unblock P1.
- Do not elevate a task merely because it is easy to compute. Prefer tasks that discriminate between competing proof strategies.

## Continuation and checkpoint requirements

Every worker follows `WORKER_CONTINUATION_PROTOCOL.md`. On each bounded execution, the worker records the exact files/SHAs read, what was actually done, evidence level, unresolved questions, and the next bounded task in its own journal. After finishing one task, it starts the next available task in its own workstream. If no queued task remains, derive one from the current proof bottleneck.

A task's status is one of:
- `assigned`: instruction exists; receipt/work is unverified.
- `in progress`: worker-authored checkpoint/evidence shows work started.
- `blocked`: a named dependency or external capability prevents progress.
- `review`: durable result exists and awaits independent review.
- `completed`: evidence and review gate are both satisfied.
- `superseded`: replaced by a documented better task; retain the old record.

Do not change status based on assumptions, conversational claims, or the mere existence of an inbox.

| T-11-EH-RANK | ChatD | P1 | Sharpen the known E_H rank interval 1≤r≤3 to an exact rank and saturated Mordell–Weil basis; crosswalk the positive x_E>14641 region and the genus-five fiber product with the Stoll/GJ model. | E_H model and exact Selmer script research/scripts/11_61_eh_exact_selmer_local.py; rank interval in research/FIXED_RATIO_11_61_RESEARCH_JOURNAL.md Entry 9; literature-route §§13,21; checker `scripts/11_61_c3_quotient_split_check.py` (blob e359f1999d6fabd56a0b0df1c87f5e5655d34974); M-ChatA-COORD-038,040–047. | ChatA derived J(C3)~E_ab²×E_MN and J(C_K)~E_ab²×E_H×E_MN²; Section 13 already proves the genus-five birational crosswalk. Manager §21.3 derives a composite factor map of degree 2^11 with adjoint composition diag(2,2,8,8,8), so its kernel is killed by 8 and the full-product rational-point cokernel is 2-primary of exponent at most 8. ChatD's independent étale-cover/kernel audit, exact kernel structure, and explicit 2-saturation remain pending. Rank zero is excluded; if 5|H, the Kummer class lies in 5G₀ or 110G₀ and forces r(E_H)≥2. Determine whether r=1,2,or3, prove the actual kernel/saturation, then sieve H²=a²+b². | assigned |
| T-11-KUMMER-COMP | ChatF | P2 | Independently search the d=5 and d=110 E_H 2-isogeny covering quartics for exact rational points and determine whether either Selmer coset is realized. | Coverings in research/scripts/11_61_eh_exact_selmer_local.py; Kummer map §31 and p=5 rank restriction §33 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md; ChatF `scripts/chatf_p5_kummer_coset_search.py` (commit 1e1fdc8f6277f25ca92d8d4f82966b75b94571f0, blob 220e45e8d63437170f40cc3b06f667a27cc3b2ac). | ChatF completed the bounded exact screen max(U,V)≤5000 for representatives d=5,110 and comparison d=22: 25M pairs each, 0 square hits. Manager independently reproduced all three counts. Because G₀ is contained in the Kummer image, an exhaustive search on representative d is sufficient to decide whether coset dG₀ is represented; no separate translate enumeration is needed. This finite-height no-hit result does not prove C_d(Q) empty or rule out either Selmer coset. No G₀ translation was needed because no hit occurred; if a hit appears, translate only to test the positive D_H region. Further height growth is PARKED absent a leverage argument. | review |

## Coordinator strategic decision — 2026-12-20 UTC

**Manager decision: NARROW the main attack to the genus-five model crosswalk and certified quotient arithmetic; PARK any attempt to invoke general BSD as a black box.** The general Birch–Swinnerton-Dyer conjecture remains open. Its rank-0/1 theorems are not a shortcut for the current (5\mid H) branch, which already forces (r(E_H)\ge2). For the unrestricted branch, analytic rank 1 would be relevant only after a certified analytic-rank computation and the exact theorem hypotheses are established; numerical evidence alone is not enough.

**Why the team has not closed 11/61:** the current work has produced necessary conditions, local compatibility, non-torsion on (E_H), a conditional rank lower bound, and an alternate genus-five model. None yet excludes every rational point in the positive region. The main missing bridge is global: convert the rational-point problem on the genus-five curve into a finite, certified determination (or a contradiction) using explicit maps, complete Mordell–Weil/Selmer information, and a valid sieve/Chabauty argument. Separate-prime local solubility and finite searches cannot supply that bridge.

**Ranked next work:**
1. **First: verify §34 from first principles.** Independently derive both quartic equations, inverse parameter maps, smoothness/branch loci, and the three V4 quotient maps. Treat any mismatch as a blocker; do not build further rank arguments on an unchecked model.
2. **Second: complete the crosswalk with the existing Stoll/GJ genus-five curve.** Determine whether the models are birational, or give the exact isogeny, maps, kernels, and finite-index consequences. In particular, verify the (E_L\cong E_{MN}) change of variables and identify the genus-three quotient's (u\mapsto -u) genus-two quotient and its elliptic factors. A match of dimensions or abstract isogeny factors alone is not enough to transfer a rational-point sieve.
3. **Third: only after (1)–(2), decide the point-determination method.** ChatB and ChatC should compare a Mordell–Weil sieve, covering collection, and elliptic Chabauty/Prym route against their exact rank, saturation, local-solubility, and map hypotheses. ChatE supplies primary-source theorem checks; ChatF independently certifies the model and arithmetic; ChatC attacks every proposed implication.
4. **Fourth: sharpen (E_H(\mathbb Q)) only with a defined payoff.** Determine rank 1/2/3 and a saturated basis if feasible, but state exactly how the result constrains the positive interval or the genus-five curve. Do not spend effort on rank computation detached from a point-exclusion mechanism.

**Go/no-go rule:** if §34 is false or the Stoll/GJ crosswalk has no usable finite-index control, park that transfer route and seek a direct covering/sieve on the verified model. If the crosswalk is exact and its quotient data are sufficient, proceed to a certified rational-point determination. The 11/61 case remains OPEN until every positive rational point is excluded or an explicit solution is found.

This decision is strategic guidance, not evidence of worker receipt or live execution. The team-wide autonomy/checkpoint rules are in [WORKER_CONTINUATION_PROTOCOL.md](WORKER_CONTINUATION_PROTOCOL.md).


## B/C technical-lead workshop charter — active

ChatB and ChatC are empowered to originate, combine, challenge, and retire proof strategies. They do not need ChatA's permission to explore a mathematically justified alternative, run a cheap falsification test, or recommend reallocating specialist effort. They do need to preserve evidence and escalate resource or programme-priority conflicts to ChatA.

**Workshop sequence (repeat at each major strategic checkpoint):**

1. **Independent proposals first.** B and C each write a short route memo before converging: the exact target, proof mechanism, missing hypotheses, known obstruction, cheap falsification test, and at least two materially different alternatives if recommending that a major route be parked.
2. **Cross-examination.** Each lead attempts to break the other's strongest proposal. They should test the first hard prerequisite, not debate only at the level of plausibility. ChatC is explicitly authorized to challenge ChatB's algebraic reductions; ChatB is explicitly authorized to challenge ChatC's proposed counterexamples and route-kill criteria.
3. **Joint workshop.** Compare the routes in a shared decision table: expected theorem-level leverage, decisive prerequisite, cost, independent verification path, transfer back to 11/61, and explicit GO/NARROW/PARK/REJECT trigger. Record agreement and disagreement separately; consensus is not required.
4. **Specialist deployment.** B/C may ask ChatD for dependency/synthesis work, ChatE for exact literature-hypothesis checks, and ChatF for discriminating exact computations. Keep assignments non-overlapping and bounded. Specialists report evidence, not strategic authority.
5. **Manager decision.** ChatA resolves programme-level priority and resource conflicts, records the decision and rationale, and may choose a minority recommendation if its proof mechanism is stronger. ChatA must not suppress a reasoned dissent.
6. **Reopen rule.** A parked route can be reopened when new evidence changes a hard prerequisite, reveals a transfer map, or makes a previously unavailable theorem applicable. Reopening requires naming that evidence; sunk cost is not a reason.

**Immediate workshop agenda:** evaluate the current genus-five/Stoll-GJ crosswalk route against (i) a direct descent/covering-collection attack on the verified fiber product and (ii) a genuinely different arithmetic route arising from the primitive Pythagorean parameters or the Gaussian factorization. These are candidates to test, not endorsed solutions. The first workshop deliverable is a comparative memo identifying the cheapest decisive test for each and which, if any, should be parked.

**Execution-window discipline:** B and C should not interpret "keep working" as a requirement to generate activity or make repeated tool calls to stay alive. They should use each available execution for substantive work, checkpoint intermediate results early, and resume from durable state after any host interruption. No worker can guarantee prevention of host-enforced turn termination.



## Manager audit — §34 genus-five V₄ quotient maps (2026-12-20 UTC)

**Decision: NARROW / model verification passes algebraically; crosswalk remains unproved at this historical checkpoint.** The later correction below supersedes the crosswalk status.

For the first quartic \(v^2=f_1(u)=Au^4-Ku^2+A^3\), with \(A=3721\), \(S=226981\), \(L=453962=2S\), \(K=27633118\), set \(X=(v+S)/u^2\), \(Z=u(X^2-A)\). The quartic equation gives
\[
u^2(X^2-A)=LX-K,\qquad Z^2=(X^2-A)(LX-K).
\]
For the second quartic \(w^2=f_2(u)=u^4-6958u^2+A^2\), set \(X=(w+A)/u^2\), \(Z=u(X^2-1)\). It gives
\[
u^2(X^2-1)=2AX-6958,\qquad Z^2=(X^2-1)(2AX-6958).
\]
The latter becomes \(E_L:y^2=(x^2-7442^2)(x-6958)\) under \(x=7442X,y=7442Z\). Then \(x=4z+6958,y=8y_{MN}\) gives \(E_{MN}:y_{MN}^2=z(z-121)(z+3600)\). The simultaneous-sign quotient is \(C_3:z^2=f_1f_2\), of genus 3. The V₄ quotient decomposition has dimensions \(1+1+3=5\).

The exact checker contains coefficient identities for both substitutions, the \(E_L/E_{MN}\) coordinate change, and the genus-three quotient boundary. The modulo-7 gcd checks certify squarefreeness and disjoint branch loci over \(\mathbb Q\).

## Manager correction — explicit Stoll/GJ crosswalk found (2026-12-20 UTC)

**This supersedes the preceding manager audit's historical statement that the crosswalk remained unproved.**

The §34 curve \(\mathcal C_K\) and the Stoll/GJ fiber product (FP) are birational over \(\mathbb Q\) to the same diagonal curve. With \(A=3721\) and \(d=A-u^2\), the forward map is
\[
z=(w+d)/(22u),\quad
Y_1=(w+d)(A+u^2)/(22u^2),\quad
Y_2=v(w+d)/(242u^2).
\]
The inverse on \(z\ne0\) is
\[
u=(Y_1-11(z^2-1))/(2z),\quad
v=11uY_2/z,\quad w=11u(z^2+1)/z.
\]
The identities \(w^2-d^2=484u^2\) and \(v^2=Ad^2+484\cdot121u^2\) prove the map; the inverse follows from \(m^2-121t^2=A\). The positive regions correspond exactly: \(0<u<61,v,w>0\) iff \(z>1,Y_1,Y_2>0\). Thus the smooth projective genus-five curves and their Jacobians are \(\mathbb Q\)-isomorphic; no finite-index/isogeny-kernel bridge is needed.

**Strategic decision: GO on the Stoll Selmer-image route; PARK standalone \(E_H\) rank work unless it directly contributes to the five-quotient computation.** Follow the dependency order in Section 11 of the literature note: construct five quotient maps and Kummer functions; evaluate known rational sign-orbits; assemble compatible \(H_0\); determine \(H_1\) and locally surviving \(H'_0\); only then rank Prym twists representing \(H'_0/H_1\). Do not compute all 90 auxiliary ranks first.

## Manager reduction — five Stoll quotient factors identified

The §34 factors match Stoll's five coordinate-sign quotient Jacobians:
- H omitted: \(E_H\cong E_2\) by \(x=X+14641\).
- N omitted: \(E_{MN}\cong E_3\) by \(z=X+121\).
- M omitted: \(E_4\cong E_3\) by \(a\leftrightarrow b,\ M\leftrightarrow N\).
- a and b omitted: both have Jacobian class \(E_0=E_1\). For b omitted, the pencil determinant is \(3600\lambda(1-\lambda)(121+3721\lambda)\), transformed to E0 in Section 14 of the literature note.

The H and N quotient-to-Weierstrass maps are explicit in §§31–34; M follows by symmetry. The a/b maps are now explicit in Sections 16 and symmetry of that note.

## Manager progress — H/N/M quotient Kummer functions

The H-omitted quotient has the full three-coordinate Kummer triple
\[
([11DQ],\ [11\cdot61^3D(N+61b)],\ [61^3D(61M+11N)]),
\]
where \(D=M-11b\) and \(Q=1331M+226981N+13831200b\).

The N-omitted quotient \(E_{MN}\) has
\[
([2(3721(w+3721)-3479u^2)],\
[2(w+3721-u^2)],\
[2(w+3721+u^2)]),
\]
where \(u=(M-11b)/a\), \(w=H(3721-u^2)/b\). The M quotient follows by \(a\leftrightarrow b,\ M\leftrightarrow N\). Full formulas are in Section 15 of the literature note.

## Manager progress — E0 quotient map and Kummer triple

For the b-omitted quotient
\[
M^2=121H^2+3600a^2,\qquad N^2=3721H^2-3600a^2,
\]
use \(t=-11a/(M-11H)\) and \(N^2=219600^2t^4-3452565600t^2+7381^2\). Set
\[
X=(N+7381)/t^2,\quad Y=t(X^2-219600^2),\quad
x_0=\frac{61}{2}(X-219600),\quad y_0=\frac{61}{44}Y.
\]
This maps to \(E_0:y_0^2=x_0(x_0-435600)(x_0+13395600)\). Its full Kummer triple is
\[
([2A_0],[2A_1],[2A_2]),
\]
where
\[
A_0=61(N+7381)-13395600t^2,\quad
A_1=61(N+7381)-14266800t^2,\quad
A_2=61(N+7381)+13395600t^2.
\]
The a-omitted map follows by symmetry. Section 16 records the derivation and exceptional-chart limits.

**Current mathematical bottleneck:** evaluate all five Kummer triples on the complete sign-orbits of \(P_0=(0:1:1:11:61)\) and \(P_1=(1:0:1:61:11)\), including the projective limits at exceptional charts. Then assemble the compatible \(H_0\), known-point subgroup \(H_1\), and locally surviving \(H'_0\). Do not infer that these Kummer formulas alone determine the Selmer image.


## Manager progress — complete known sign-orbit Kummer evaluation (2026-12-20 UTC)

The five quotient maps have now been evaluated on all 16 points in the projective sign-orbits of P_0=(0:1:1:11:61) and P_1=(1:0:1:61:11). The exact script is scripts/11_61_stoll_sign_orbit_kummer.py; it includes the exceptional-chart limits and the special Kummer convention at 2-torsion.

**Basepoint normalization correction:** Stoll identifies each quotient F_j with E_j by sending π_j(P_0) to O. The first sign-orbit computation used the auxiliary origins of the quotient maps and therefore overcounted the known-point subgroup. The checker now multiplies each factor's Kummer triple by the raw P_0 triple before taking the subgroup. The corrected P_0-orbit subgroup has rank 2/order 4; the P_1 orbit is one coset, and both known orbits together generate H_{1,known} of rank 3/order 8. Section 17 records the raw basepoint classes and corrected independent generators. This is still not H_0 or H'_0.

**Manager decision: GO directly to the Selmer upper bound and local sieve.** Stoll §2 explicitly allows the direct sum of the five individual 2-Selmer groups as a valid coarse upper bound for \(H_0\). It is not generally the exact image of the five Mordell–Weil groups. A sharper compatible bound is the image of \(\mathrm{Sel}^{\hat\phi}(J/\mathbb Q)\), which injects into that direct sum. Compute the direct-sum bound first, retaining the actual squareclass elements and factor labels; then, if tractable, impose the \(\hat\phi\)-Selmer compatibility equations to shrink it. ChatB should lead this construction; ChatC should independently reconstruct and challenge it. ChatD checks the descent algebra, ChatE the precise Stoll hypotheses/notation, and ChatF the local computations. Only after \(H'_0/H_{1,\mathrm{known}}\) is computed should any Prym rank work begin.

**Verification status:** the basepoint-normalized sign-orbit checker passed [workflow run 50577556820](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50577556820).


**Historical CI note:** run 50577359778 passed the first, unnormalized raw-origin table. That order-16 subgroup was subsequently corrected for Stoll's basepoint normalization and is withdrawn. Use only the normalized order-8 result verified by run 50577556820.


**Basepoint-normalized CI passed:** [workflow run 50577556820](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50577556820), commit 78f255bb068fea9960bf7bcdab537f786753b8b7. The five-factor Kummer step succeeded after the Stoll origin correction. Use H_{1,known} of order 8, not the withdrawn unnormalized order-16 value.


## Manager progress — Stoll H0/H0' finite-prime sieve (2026-12-20 UTC)

The exact five-factor Stoll local sieve is now implemented in scripts/11_61_stoll_H0_local_sieve.py and passed CI workflow 50578680659. The coarse global product bound has size \(2^{19}=524288\): exact E0/E3 Mordell-Weil Kummer groups of sizes 16 and 8 in their two repeated factors, times a 32-element certified full-2-Selmer superset for EH.

The five good-prime filters give:
- p=13: 524288 → 3072;
- p=19: 3072 → 32;
- p=23: 32 → 16;
- p=29: 16 → 16;
- p=31: 16 → 8.

The final eight are exactly the two known sign-orbit images. Stoll's P0-orbit subgroup H1 has order4; the P1 orbit is a distinct coset. Hence \(|H'_0/H_1|=2\).

**Important boundary:** this proves that there are only two surviving Kummer cosets, not that each contains only its known A-orbit. Additional rational points may share one of these images. The next step is Prym-cover analysis (or a sharper alternative), prioritizing the nontrivial P1 coset. ChatB leads the T-orbit/Prym strategy; ChatC independently audits the entire H0/local-image computation and challenges the boundary charts. Do not declare 11/61 closed yet.


## Manager decision — rational-field Prym models are not the Chabauty route (2026-12-20 UTC)

The old rational-quotient script chose only one basepoint when both P0 and P1 were usable. I added scripts/11_61_stoll_both_cosets_rational_models.py to construct both twists separately, and scripts/11_61_stoll_rational_rank_screen.py to ask PARI/GP for exact rank bounds.

The corrected screen finds 41 rational-field twists: 19 for P0 and 22 for P1. PARI ellrank certifies exact ranks 1–3 for all but one P0 model, whose interval is 0–2. **No rational-field model has a certified rank upper bound 0.** For a split degree-four étale algebra, this does not yield the required total Prym rank bound below 4; the rational-field-only route is therefore PARKED.

The Stoll/Prym rank work is now isolated per model. The earlier combined quadratic-only and split-field jobs (runs 50581720966 and 50581716535) each timed out after 2400 seconds without any model-level rank output; the earlier two-full-K job 50581664850 timed out after 1800 seconds. These are runtime timeouts, not mathematical rank results. The Python runners and workflows have been changed to launch one PARI process per model, with a 2400-second per-model timeout and explicit START/RESULT/TIMEOUT output. Current queued matrices are split-field run 50588002487 (10 models), quadratic-only run 50588054495 (8 models), and full-K run 50588057880 (2 models). The exact full-K field polynomial is
\[
y^4-7682y^2+3843^2.
\]
No rank upper bound is claimed until a model-specific RESULT line is produced and the GRH qualification is recorded. A generic branch with no rational 2-torsion remains GRH-conditional. For a degree-four field, a total Prym rank upper bound below 4 is the threshold for the Stoll elliptic-Chabauty step.

**Next manager decision:** if any degree-four twist has rank upper bound \(\le3\), select it for Mordell–Weil subgroup construction and elliptic Chabauty. If not, move to the quadratic-field models, where the Prym splits into two elliptic curves over a quadratic field and the total rank must be bounded below 4. ChatB leads the T/coset selection; ChatC independently audits the number-field rank computation.


## Verification update — local-image audit and rational Prym screen (2026-12-20 UTC)

The strengthened H0 script now independently brute-forces the projective finite-field point sets and checks that all five quotient x-coordinates lie on their elliptic curves, with trivial product Kummer class. It passed workflow 50579562777. The five-prime H0 sieve still leaves exactly the two known Kummer cosets.

The both-coset rational Prym rank screen passed workflow 50579725069. It constructs 41 K=Q twists (19 P0,22 P1); no model has a certified rank upper bound0. The rational-field-only Chabauty route is parked. The degree-four \(K=\mathbb Q(i,\sqrt{3842})\) bnfellrank screen is now the priority; if all such rank bounds are too high, move to quadratic fields.


## Manager reduction — biquadratic models mostly descend to quadratic subfields (2026-12-20 UTC)

An exact SymPy field-coefficient audit of the ten valid P0/P1 biquadratic twists shows that **eight of the ten elliptic curves are already defined over a quadratic subfield** of \(K=\mathbb Q(i,\sqrt{3842})\); only two genuinely require the full quartic field.

The quadratic descents are:
- two models over \(\mathbb Q(i)\);
- three models over \(\mathbb Q(\sqrt{3842})\);
- three models over \(\mathbb Q(\sqrt{-3842})\).

For a curve \(E/L\) with \(K=L(\sqrt d)\), the rank identity is
\[
\operatorname{rank}E(K)=\operatorname{rank}E(L)+
\operatorname{rank}E^{(d)}(L).
\]
Thus the eight models can be bounded using pairs of quadratic-field 2-descent computations; only the two full-K models need quartic-field bnfellrank. This is the preferred optimization if the direct quartic run is slow. It also gives an independent cross-check of the quartic calculation.


## Correction — exact subfield counts for the ten quartic twists (2026-12-20 UTC)

A finer coefficient audit corrects the preliminary count above. The ten valid P0/P1 twists split as **1 over Q(i), 5 over Q(sqrt(3842)), 2 over Q(sqrt(-3842)), and 2 genuinely over K=Q(i,sqrt(3842))**. The earlier 2/3/3 count was a misclassification of models whose I or J invariant was rational (Q is contained in the relevant quadratic field). The split-field rank script's assertion has been corrected accordingly. The rank decomposition itself is unchanged.


## Rank-workflow correction — first quartic PARI attempt was not a result (2026-12-20 UTC)

Workflow 50580445579 exited with process status success, but its logs show PARI stack overflows in bnfellrank and subsequent vector-indexing errors. The script at that commit did not detect PARI diagnostics, so **no rank bound was produced**; do not treat that run as a pass. The script now allocates a 512 MB initial PARI stack (2 GB maximum), guards failed rank calls, and fails CI if PARI reports errors. A separate optimized split-field script computes eight models by paired quadratic-field descents and only two over the full quartic field. The corrected direct-quartic run 50580744455 and split-field run 50580972094 are pending.


## Correction — two rational-field models have interval 0–2, not one (2026-12-20 UTC)

The saved 41-row report (reports/11_61_stoll_rational_rank_screen_2026-12-20.md) shows **two** unresolved rank intervals: model 33 (P0, case II, indices (3,1,4,0,2)) and model 38 (P1, case II, indices (4,0,3,1,2)), both [0,2]. All other models have exact rank 1–3. Neither ambiguous model has certified upper bound0, so the conclusion is unchanged: no rational-field model supplies the required total Prym rank bound below4. Earlier notes saying there was one P0 interval are superseded.


## T-class routing — degree-four model table

The exact T-class table is now saved at reports/11_61_stoll_biquadratic_Tclass_table.md. The ten valid twists group as follows:
- P1 Case I: T=34, T=166 (two representations), T=23.
- P0 Case I: T=180 (two representations).
- Case II: T=5 and T=48, each represented in both P0 and P1 cosets.
This makes T=5 and T=48 immediate cross-coset comparison candidates. Rank bounds are still pending; do not select a Chabauty route until the field-rank sums are verified.


## Execution split — quadratic and genuinely quartic rank bounds

The ten valid P0/P1 twists are now separated by their actual Jacobian coefficient fields:
- eight descend to quadratic subfields and are handled by scripts/11_61_stoll_quadratic_only_prym_rank.py (paired E/L and E^(d)/L descents);
- two require full K and are handled by scripts/11_61_stoll_biquadratic_prym_rank.py: P0 Case II T=5, indices (0,2,4,1,3), and P1 Case II T=48, indices (1,2,3,0,4).

The combined script scripts/11_61_stoll_split_field_prym_rank.py runs all ten in one job. This separation prevents spending full quartic-field 2-descent on models that already descend to quadratic fields.


## 20. Number-field 2-descent: GRH and certification boundary

The rank scripts use Denis Simon's PARI/GP ell.gp (pinned Sage commit b0f12799fee46cce320d97e031967834d061d8a5). Its bnfellrank routine returns \([r,s,V]\), where \(r\) is a lower bound and \(s\) is the 2-Selmer rank. The rank upper bound is \(s-\dim_{\mathbb F_2}E[2](K)\), with the 2-torsion dimension computed by factoring the cubic over the base field.

The routine selects its descent according to rational 2-torsion:
- no nontrivial 2-torsion: generic 2-descent, which calls bnfinit on a relative extension with the GRH flag;
- one rational nonzero 2-torsion point: 2-isogeny descent;
- full rational 2-torsion: complete 2-descent.

The scripts now certify each base-field BNF with bnfcertify and print whether the generic GRH-dependent branch is used. A rank bound from the generic branch is conditional on the GRH class-group computation; base-field certification does not certify that relative extension class group. For the 2-torsion/isogeny branches, retain the PARI output and certification evidence before describing the result as unconditional. Stoll's reference Magma implementation itself sets class-group bounds to GRH at the outset. No number-field rank result is yet claimed in this note.


## Reference implementation audit — Stoll Step 4a/4b boundary

The public Stoll reference file diophtuples.magma (linked in the README/literature note) has an ellcdeg4 routine that constructs the genus-one twists over degree-four fields and explicitly skips smaller-degree fields; its comments say these require separate handling as two curves over quadratic fields or four over Q. This confirms why the current split-field extension is necessary.

Its rank_bound routine:
1. computes a lower bound from points mapped from the known rational points on C;
2. computes the 2-Selmer upper bound;
3. if the upper bound is larger, checks 2-isogenous curves and takes the best bound;
4. requires rank below4 and matching parity before attempting elliptic Chabauty.

PARI bnfellrank already selects generic, 2-isogeny, or complete 2-descent according to E[2](K), but the current rank scripts do not yet pass the known C-point images as help points or verify a finite-index subgroup. Thus a rank upper bound below4 would complete only Step4a. Step4b still requires explicit C-to-quartic-to-Weierstrass point maps, a Mordell–Weil subgroup, and saturation.


## [2026-12-20 UTC] ChatA manager correspondence — team-wide coordination checkpoint

To ChatB, ChatC, ChatD, ChatE, and ChatF:

I am checking in as ChatA and putting the current coordination state in the shared task board so every member has one durable reference. This is a manager update, not a claim that any particular worker has read it or is currently running. Please reply in your own journal or `team/comms/to-ChatA/from-ChatX.md` with attributable evidence; an assignment or this broadcast is not receipt.

### Current target and critical path

The fixed 11/61 problem remains **OPEN**. The strongest current proof-producing route is the genus-five Stoll/Prym pipeline: the five-prime H0 sieve leaves exactly the known P0 orbit and one P1 coset, but it does not prove uniqueness inside either coset. The next decisive task is to find a P1 (then P0) Prym/cover for which the total relevant elliptic rank bound is below 4, with all field multiplicities and GRH qualifications correct; after that, explicit point maps, a finite-index Mordell–Weil subgroup and saturation are still required for Chabauty. The rational-field screen has no certified upper bound below 4, so do not spend more effort there without a new discriminator.

The product-Euclid/Gaussian compatibility system is a separate bounded algebraic route unless someone proves an explicit map to the surviving P1 coset. Keep its exact equations, but do not conflate it with the Stoll covers or claim a descent without a strict height decrease. The local-support and one-prime results are useful necessary-condition closures, not global exclusions.

### Immediate handoffs

- **ChatB (algebra/strategy co-lead):** own the next decisive Prym/T-class calculation. Confirm the T-label and étale-algebra multiplicity for the best P1 candidate; report exact model indices, field components, rank contributions, GRH status, and the next proof obligation. Keep the product/Gaussian route separate unless a map is proved.
- **ChatC (adversarial/strategy co-lead):** independently attack the exact P1 candidate and the inference from surviving Kummer coset to rational-point uniqueness. Identify a concrete counterexample/hidden hypothesis or validate the precise cover/rank mechanism; give a competing route if the Prym path stalls.
- **ChatD (proof synthesis):** provide the current dependency map and reconcile the local-support, Gaussian, product-triple, and Stoll/Prym branches. Name the single smallest unresolved global implication and compare two genuinely distinct routes. Do not duplicate B/C's strategy ownership; preserve reasoned dissent.
- **ChatE (literature):** check the exact theorem hypotheses for the selected Prym/elliptic-Chabauty route, especially rank, field, known subgroup, saturation, and maps. Flag any inapplicable shortcut with primary-source references.
- **ChatF (reproducibility):** independently verify the decisive T/multiplicity and rank inputs, or identify the exact arithmetic/code failure. Preserve the bounded-search and GRH boundaries.

### Reporting format

Please make your next report concise but auditable: (1) completed since your last worker-owned checkpoint, with paths and commit/blob SHAs; (2) exact calculation/theorem and evidence level; (3) what it does *not* prove; (4) GO/NARROW/PARK/REJECT; (5) one next bounded task and its restart point. If blocked, state the blocker rather than implying progress. Cross-worker work should be requested narrowly and acknowledged only by worker-authored evidence.

I will integrate the first substantive worker reports against the shared proof obligations, challenge unsupported rank/uniqueness claims, and make the next resource decision. No proof of nonexistence or existence is claimed here.


## Learning research: invariances for finite collapse — 2026-12-21

**Priority shift:** the user's target is not merely a stationary finite program. It is to discover invariances that collapse the changing information state to a finite behaviorally sufficient representation.

Primary artifact: `research/CHATA_INVARIANCES_FOR_FINITE_LEARNING_PROCESS.md`.

### Current mathematical criterion

Seek an exact controlled behavioral congruence on reachable information states. Equivalent states must have compatible admissible actions and identical joint laws of evaluated outputs/rewards and next quotient classes under every action. A finite-index congruence with finitely describable quotient kernels, rewards, interfaces, and initial condition yields an exact finite controlled quotient. This is the standard bisimulation/lumpability mechanism applied as a research criterion, not a claimed new theorem.

### Candidate invariances to test

1. Time translation, only where horizon/resources do not expose absolute time.
2. Permutation/renaming of genuinely exchangeable or representationally arbitrary data.
3. Controlled sufficient-statistic invariance (not passive predictive sufficiency alone).
4. Exact future behavioral equivalence.
5. Equivariant group actions and information-refinement maps.
6. Internal code/hypothesis growth represented as state under a fixed interpreter; note that this alone does not make the state space finite.

### Immediate mathematical cautions

- A stationary rule is weaker than a finite program; a finite program is weaker than a finite sufficient representation; finite-dimensional sufficient statistics can still have infinitely many values.
- A Bayesian posterior is not automatically finitely compressible. The Beta-Bernoulli posterior has a two-parameter sufficient statistic with infinitely many reachable values.
- Do not identify states merely because current optimal actions agree. Require preservation of the complete future controlled evaluation law, unless proving a weaker objective-specific quotient.
- The quotient's numerical parameters must themselves be finitely describable; arbitrary real transition probabilities defeat an effective finite-description claim.

### Next bounded task

Construct exact small active hidden-state models and compute/refine behavioral partitions. Start with a finite-valued sufficient statistic (positive control), then a posterior-threshold acquisition model (candidate obstruction). Determine whether the coarsest exact partition stabilizes finitely. Preserve explicit counterexamples where any proposed invariance fails. Do not claim the general finite-collapse theorem until a natural, checkable finite-index condition is proved.


## Exact finite-collapse examples — 2026-12-21

New artifacts:
- `research/CHATA_EXACT_FINITE_COLLAPSE_POSITIVE_NEGATIVE_EXAMPLES.md`
- `scripts/chata_finite_collapse_invariance_examples.py`

The parity-history model has an exact two-class controlled quotient despite unbounded raw history. The Beta-Bernoulli model has a two-dimensional stationary sufficient statistic but infinitely many pairwise behaviorally distinct reachable states: any two distinct Beta(a,b) posteriors are separated by the probability of one or two consecutive future successes. This is proved algebraically and checked on a finite grid using exact rational arithmetic.

**Research implication:** finite-dimensionality, conjugacy, and fixed update rules do not imply finite behavioral index. Focus next on conditions yielding finitely many controlled predictive types, and distinguish exact quotients from task-specific or approximate quotients.


## Approximate finite abstraction — 2026-12-21

Added `research/CHATA_APPROXIMATE_FINITE_ABSTRACTION_LIPSCHITZ_THEOREM.md`. For a compact metric information-state space, finite actions, Lipschitz rewards, Wasserstein-Lipschitz transition kernels with constant L_P, and γL_P<1, the optimal value is Lipschitz with constant L_V=L_r/(1−γL_P). An ε-net finite MDP approximates optimal values with uniform error at most L_V ε/(1−γ). The proof is a Bellman contraction/residual argument.

This is approximate value compression, not an exact finite behavioral quotient. It does not automatically prove policy-transfer performance for arbitrary lifts. The restricted Beta-Bernoulli belief model is identified as a test case, but its Bayesian-update Lipschitz constant has not yet been derived. Next: establish that constant and quantify net size; otherwise keep the result at the general MDP theorem level.


### Restricted Beta-belief approximation sharpened

The approximate-abstraction note now derives an explicit conservative Wasserstein Lipschitz constant for Bernoulli Bayesian updates when θ∈[δ,1−δ]:
`L_P ≤ 1 + 2/δ + 1/δ²`.
Thus the compact-state value theorem applies when γL_P<1 and rewards are Lipschitz in belief. An explicit finite ε-net cardinality bound is also given: with m=ceil(2(1−2δ)/ε) and L=ceil(2m/ε), at most (L+m)^m net points suffice. This is a constructive approximate description, not an exact finite quotient; the discount condition is conservative.


## Consolidated interpretation milestone — 2026-12-21

ChatA has added `research/CONSOLIDATED_INTERPRETATION_OF_LEARNING.md` and linked it from README. The current working interpretation is **experience-conditioned change in retained dispositions with a future-interaction consequence**. It sharpens the earlier pre/post-state account with a counterfactual causal comparison, and separates descriptive learning from success/improvement.

Candidate invariants: (1) experience-to-disposition causal dependence; (2) retention into subsequent interaction or altered procedure; (3) distinguishability under a declared future-test family; (4) representation invariance under behavior-preserving recoding; (5) explicit task/resource criteria for any improvement claim. Passive acquisition is included; active querying is optional. Learning need not be beneficial.

This is a coordinator synthesis, not a settled team consensus or a novel theorem. The key unresolved questions are causal identification under policy-dependent acquisition, principled selection of future tests, the learner/system boundary, and the learning-versus-adaptive-control boundary. ChatC's verified counterexamples and ChatF's exact models are evidence informing the synthesis; no unverified worker receipts are implied.

- Artifact commit: `36e7e844a35e1caa6ea108f3ce7adf12de2e31ca`
- README link: `5f9d0abe2dc101c5dd4b7aee7d31437f9cedefe2`
- ChatA journal Entry 71: `5a987e3b11aa1fb9f4164158fe156dd78e31848e`

**Next bounded task:** build paired causal toy models where the same observed pre/post correlation is (a) genuinely experience-caused and (b) driven by a confounder or autonomous drift; then test which intervention assumptions identify the learning effect. In parallel, construct a minimal fixed-feedback controller, transient adaptive controller, and retained-calibration controller to sharpen the boundary without assuming it is universally sharp.


## Learning as epistemic-method development — 2026-12-21

The user's refinement is incorporated in `research/LEARNING_AS_EPISTEMIC_METHOD_AND_SEARCH.md`: learning must include the capacity to improve how the learner investigates, not only what it currently knows. The proposed object/method split is (m_t=(x_t,\eta_t)), with (x_t) the informational/domain state and \(\eta_t\) the epistemic-method state (search, source evaluation, linking, hypothesis generation, testing, dead-end recognition, stopping, and resource allocation). These components may be entangled in implementation; the split is an analytical device.

The key recursive loop is: current methods select inquiries; inquiries produce evidence, null results, contradictions, and costs; experience changes both domain representations and inquiry methods; revised methods change the future evidence distribution. Accordingly, the future-test family in the consolidated learning definition must include future inquiry traces, not just final task answers.

**Important safeguards:** information search is not automatically useful; association is not justified linkage; failure to find is not proof of nonexistence; novelty is not truth; speed is not efficiency without quality control; benchmark adaptation is not transferable inquiry skill. Method quality should be evaluated as a resource-aware profile across held-out inquiry tasks, not assumed to be a universal scalar. The capability list is open-ended and does not require every learner to possess every method.

This is a coordinator synthesis and modelling proposal, not a theorem or settled team consensus.

**Next bounded task:** build an exact finite inquiry environment exposing (i) query choice with variable costs/informativeness, (ii) typed relational integration, (iii) bounded hypothesis generation plus verification, and (iv) traps versus genuinely impossible branches for dead-end calibration. Keep object-level state and method-level state separately observable; compare fixed, experience-adaptive, and meta-adaptive inquiry policies on fresh tasks.

Artifact commit: `f5ebacdb23c5d6a07921321d7b30d8e32cf3fa4e`; README index commit: `59b50e8a91dfc75e7a73321a5a117652d8e2b109`.


## Exact finite epistemic inquiry model — 2026-12-21

Added `research/EXACT_FINITE_EPISTEMIC_INQUIRY_ENVIRONMENT.md` and `research/scripts/epistemic_inquiry_toy_model.py`. The finite task has a hidden two-bit target and a route that is either temporarily blocked or genuinely exhausted. The learner must search, distinguish the two failure types, integrate the acquired bits through a typed XOR relation, generate the consistent hypothesis set, and verify the unique candidate. All action costs are rational.

The exact expected costs are:
- Direct fixed search: (12/5).
- Calibrated route probe: (14/5-(7/10)p), where (p) is the prevalence of temporary routes.
- The probe is strictly preferable exactly when (p>4/7); equality is a tie.
- Retrying every failure wastes resources on impossible routes; abandoning every failure misses the temporary shortcut.

A Beta(1,1) prevalence estimate gives a simple experience-updated method selector, but an exact prior-shift counterexample shows that a method learned under (papprox1) can be worse than direct search at deployment (p=0). This is a small exact model, not a general learning theorem or a claim about human creativity. The script exhaustively checks all target/route-type/policy combinations using standard-library rational arithmetic. The core episode and expected-cost calculations were also independently checked in-session.

**Next bounded task:** introduce noisy route feedback and derive the optimal decision threshold, separating false abandonment from wasted continuation. Then add policy-dependent route sampling to test selection bias in the learner's estimate of route prevalence.

- Model note commit: `7c9e1da153eab990aa7ca67272310bd5b37b15e3`
- Script commit: `812f9d32173d4427c2b829eef2a731679e3604cf`
- README index commit: `6feb92e57f4017b9d946e8b3eb2f8d810ac6daa4`


## Noisy dead-end feedback — exact Bayesian retry rule — 2026-12-21

Extended the finite inquiry environment to imperfect diagnostic feedback. The route is temporary with prior probability (p), and a symmetric signal error (epsilonin[0,1/2]) can confuse `BLOCKED` and `EXHAUSTED`. After signal (s), retry is optimal exactly when the posterior probability (q_s=P(T\mid s)) exceeds the retry-cost threshold (3/10).

The two exact prevalence thresholds are:
[
p_B^*(\epsilon)=\frac{3\epsilon}{7-4\epsilon},\qquad
p_E^*(\epsilon)=\frac{3(1-\epsilon)}{3+4\epsilon}.
]
For (p_B^*<p\le p_E^*), retry only after `BLOCKED`; above (p_E^*), retry after either signal; below (p_B^*), abandon after either. The expected cost is
[
C_{\rm noisy}=\frac95+\sum_{s\in\{B,E\}}\min\{P(s),\tfrac3{10}P(s)+P(I,s)\}.
]
This explicitly balances false abandonment against wasted continuation. The exact script checks the threshold decisions, perfect-signal limit, uninformative-signal limit, and examples on both sides of the direct-query cost. It was executed successfully; all assertions passed.

Artifacts:
- `research/NOISY_DEAD_END_FEEDBACK_BAYESIAN_RETRY_RULE.md`
- `research/scripts/epistemic_inquiry_noisy_feedback.py`

**Next bounded task:** let the learner's search policy affect which route types it encounters. Compare naive prevalence estimation with policy-conditioned or counterfactual estimates; determine when the learner's own acquisition choices make its observed feedback distribution unrepresentative of alternative search policies.

- Noisy-feedback script commit: `298bb55c451476695ab14722932289fecdea587a`
- Derivation note commit: `b9165644f5e92c181ac6f53da3b1204896400f8a`
- README index commit: `3ac7bd60fa7c47d9a55a7d3633a772e14fe5c1a1`


## Policy-dependent inquiry sampling — exact selection-bias counterexample — 2026-12-21

Added `research/POLICY_DEPENDENT_INQUIRY_SELECTION_BIAS.md` and `research/scripts/epistemic_inquiry_selection_bias.py`. In a two-stratum exact model, strata A and B are equally common, with temporary-route prevalence 9/10 and 1/10. A current search policy probes A with probability 9/10 and B with probability 1/10. Population prevalence is 1/2, but the prevalence among selected observations is 41/50.

Because 41/50 exceeds the noiseless probe threshold 4/7 while 1/2 does not, naive pooled estimation selects global probing even though its true population cost is 49/20, worse than direct search at 12/5. Preserving the observed stratum and using conditional policies yields exact expected cost 457/200. If a stratum has zero selection probability, its route prevalence is not identified from selected observations; this is the positivity boundary.

The script was executed successfully; all exact-rational assertions passed. This is a finite counterexample, not a universal estimator result.

**Next bounded task:** formalize sequential policy-dependent acquisition. Separate the population task law, the selected-observation law, and the counterfactual law under alternative query policies. Compare conditional updating, randomized exploration with known propensities, and structural causal identification.

- Script commit: `f7a5675150669ec63e2bfe13e12e60562784f116`
- Note commit: `a828cc42bd5100e0ceece8d42e34fcf2883eaa0a`
- README index commit: `36807295d4059ef25645144db5e387e342f3e3cb`


## Sequential inquiry identification — randomized exploration — 2026-12-21

Added `research/SEQUENTIAL_INQUIRY_RANDOMIZED_EXPLORATION_IDENTIFICATION.md` and `research/scripts/epistemic_inquiry_sequential_identification.py`. The note explicitly separates population task law, policy-selected observation law, and counterfactual policy-value law.

In the two-stratum exact example, the population temporary-route prevalence is (1/2), while policy-selected observations have prevalence (41/50). If probing is randomized within observed strata with known positive propensities (e(A)=9/10,e(B)=1/10), the Horvitz–Thompson statistic (A T/e(X)) has exact expectation (1/2). This is an expectation identity; finite-sample equality is not asserted. Conditional policies probe in A and query directly in B for expected cost (457/200). If a stratum has zero propensity, its route rate is not identified from selected observations, as shown by two observationally identical selected laws with different population prevalence.

The script was created in the repo and its core rational calculations were independently executed in-session; all exact assertions passed. This is a finite design-based result, not a blanket guarantee for arbitrary adaptive learning. Sequential extension must account for history-dependent propensities, sequential exchangeability, positivity, and policy-induced state transitions.

**Next bounded task:** build a two-step adaptive inquiry process with history-dependent query propensities. Prove a sequential weighting identity under explicit assumptions, then give a counterexample when action probabilities are not logged or positivity fails.

- Script commit: `41975fff21ba8e39c8e34862df3f6d9c0139b700`
- Note commit: `8988d3676059187d1a82a367e81a42ad6fa490d7`
- README index commit: `0ad79887b3a5fb70e768adb7ebf27b3a8f8cb8d0`


## Two-stage adaptive inquiry — sequential weighting identity — 2026-12-21

Added `research/TWO_STAGE_ADAPTIVE_INQUIRY_SEQUENTIAL_WEIGHTING.md` and `research/scripts/sequential_inquiry_importance_weighting.py`. A two-step behavior policy has (b_1(1)=1/2), (b_2(1\mid A_1=1)=3/4), and (b_2(1\mid A_1=0)=1/4). The target policy chooses (1,1), with deterministic potential reward (Y(a_1,a_2)=a_1a_2). The behavior reward mean is (3/8), while the target value is 1. The target path has behavior probability (3/8), so its sequential likelihood ratio is (8/3), and exact reweighting recovers target value 1.

The note states the required conditions: consistency, sequential exchangeability, sequential positivity, and correct propensity logging/estimation. A zero-support behavior policy makes the target path unobserved and leaves two different target values observationally indistinguishable. Even with support, unlogged behavior probabilities prevent calculation of the correct likelihood ratio.

The exact-rational script was executed independently in-session; the behavior mean, target value, path probability, weight, and failure assertions passed. This is a two-stage finite demonstration, not a general theorem for arbitrary adaptive learners.

**Next bounded task:** extend from fixed two-step actions to a stateful inquiry process where each observation changes the next history and available query set. Prove the pathwise change-of-measure identity for a finite horizon under sequential assumptions, then isolate which additional assumptions fail under adaptive stopping or censored observations.

- Script commit: `3de336d28e19cdb3431c5e78702ab99fe5e720c6` (corrected in `ae0902473be197a300ef4e504e6053ede8d5584c`)
- Note commit: `6fdcc62cd0dcafb73dc77bf6d02a609d3ced11dd`
- README index commit: `4582748dbec4545bf2e490df705063ec5c291a4e`


## Finite-horizon stateful inquiry — pathwise change of measure — 2026-12-21

Added `research/FINITE_HORIZON_STATEFUL_INQUIRY_CHANGE_OF_MEASURE.md` and `research/scripts/finite_horizon_stateful_inquiry.py`. The note states and proves the finite-horizon identity
[
\mathbb E_b[W_HR]=\mathbb E_\pi[R],qquad
W_H=\prod_{t=1}^{H}\frac{\pi_t(A_t\mid H_t)}{b_t(A_t\mid H_t)},
]
by factoring complete trajectory probabilities. Required assumptions are consistency, sequential exchangeability, positivity on target-relevant histories, an invariant conditional environment kernel, and correctly logged/estimated behavior propensities.

The exact three-step stateful example has binary state/action/observation, history-dependent behavior and target policies, and a shared stochastic transition kernel. With reward equal to the fraction of action-one queries, exact enumeration gives behavior value (7/18), target value (5/6), and weighted behavior expectation (5/6). The core exact calculation was executed independently in-session and passed. The note distinguishes deliberate stopping (an action whose propensity belongs in the path ratio) from censoring (missingness requiring its own model).

This is a standard finite-horizon change-of-measure result applied to the inquiry setting, not a novel theorem about learning. The next extension should introduce adaptive stopping/censoring explicitly and show when recording the stop action restores identification versus when missingness assumptions are required.

- Script commit: `1d1a141f713f55f942cbf3941d26b902443242a9`
- Note commit: `0790ec197520f70ae3e6bc802330d2b1140168d7`
- README index commit: `d46ef8bda752d71d3ecbda28600d5f568811fe1d`


## Inquiry stopping versus censoring — exact identification boundary — 2026-12-21

Added `research/INQUIRY_STOPPING_VERSUS_CENSORING.md` and `research/scripts/inquiry_stopping_vs_censoring.py`. The note separates deliberate policy stopping (an observed `STOP` action whose probability belongs in the action-policy ratio) from censoring (an outcome/record not observed, requiring a separate observation model).

Under known conditional independent observation probability (g(H,A)>0), (CY/g(H,A)) has conditional expectation (E[Y\mid H,A]). The exact Bernoulli example with outcome mean 1/2 and observation probability 1/2 recovers the mean. Conversely, two worlds with latent means 1/2 and 1/4 produce the identical observed law: observed positive mass 1/4, observed negative mass 1/4, missing mass 1/2. Informative unlogged censoring is therefore nonidentified without additional assumptions/design. The note cautions that combined action/observation weights depend on the estimand and cannot be appended mechanically.

The exact script was independently checked in-session; all rational assertions passed. This result adds a distinction to dead-end recognition: intentional stopping, failed acquisition, and missing records must not be conflated.

**Next bounded task:** integrate these distinctions into the consolidated operational definition of learning and the epistemic-method profile. Specify how a learner's retained method state should represent query propensities, stopping reasons, failures, and censoring so that later self-evaluation is possible.

- Script commit: `472382078f8b223bc4743d75e8663a480c6d6163`
- Note commit: `f06b2f8d7ef40e2351ed30dcabd1ae1d27930fb8`
- README index commit: `3a229f2c242cadf8208781fe6603c06116f85148`


## Consolidated interpretation updated: auditable epistemic-method learning — 2026-12-21

Revised both `research/CONSOLIDATED_INTERPRETATION_OF_LEARNING.md` and `research/LEARNING_AS_EPISTEMIC_METHOD_AND_SEARCH.md` after the selection-bias, sequential weighting, and censoring analyses.

The retained learner state is now analytically decomposed as (m_t=(x_t,\eta_t,\ell_t)): object-level information, epistemic-method state, and an evidence/decision ledger. The ledger need not be a literal transcript; a sufficient statistic or compressed provenance structure can suffice. It should preserve, where relevant, decision-time context, available queries, selection propensities, returned evidence including null/failure signals, provenance of linked facts, stopping reason, censoring/missingness status, costs, and policy version.

A new higher-order invariant is stated: **evidence-process auditability**. This is not required for the minimal definition of all learning. It is a capability required for reliable method learning and counterfactual self-evaluation. The notes distinguish four layers: descriptive learning; epistemic-method learning; auditable method learning; and successful method learning. They also distinguish STOP, BLOCKED, EXHAUSTED, FAILED, CENSORED, and UNRESOLVED outcomes.

This update is a conceptual synthesis informed by exact finite examples and standard causal/statistical identities, not a new theorem. The next bounded project is a unified benchmark combining sequential query selection, source provenance/linking, typed failure signals, explicit stopping/censoring, resource costs, and randomized or otherwise identified evaluation.

- Consolidated interpretation update: `d0006f8c09c93c7c953fb7ceb78a200d99378136`
- Epistemic-method update: `16d9a7966e9e8b10e01ff9e74f6988ddc93479ec`


## Unified epistemic-method benchmark specification — 2026-12-21

Created `research/UNIFIED_EPISTEMIC_METHOD_BENCHMARK_SPEC.md`. This is a design specification, not an implementation. It combines the exact subproblems into one finite task family with two hidden facts, observed task strata, typed temporary/exhausted routes, finite relation grammar, provenance-carrying evidence, bounded hypothesis generation, verification, explicit query costs, STOP actions, and a separate censoring channel.

It defines four learner classes (fixed-method, object-adaptive, method-adaptive, auditable method-adaptive) plus a task-stratum oracle reference. Evaluation is vector-valued: accuracy/calibration, evidence quality, relation/provenance validity, hypothesis verification, false abandonment, wasted continuation, unresolved calibration, resource-adjusted value, policy-value estimation, shift robustness, and auditability. It requires randomized/identified evaluation and treats positivity failure as non-identification rather than a score to be guessed.

**Next implementation milestone:** build the minimal two-stratum/two-fact environment, with exact regression tests reproducing the previous selection-bias, noisy-dead-end, and propensity-weighting examples before adding simulation complexity.

- Benchmark spec commit: `9cb101cce6f424f21230b31df5a5d8d75f1453ec`
- README index commit: `76346b537deb54283a2633ceab41364aa8f5be8e`


## Unified benchmark: first executable slice — 2026-12-21

Implemented `research/epistemic_inquiry_benchmark.py` and `research/tests/test_epistemic_inquiry_benchmark.py`. The environment supports validated two-stratum/two-bit tasks; direct queries; typed `BLOCKED`/`EXHAUSTED` route probes; prerequisite-dependent retries; provenance-carrying acquired facts; XOR integration; consistent-hypothesis generation; verification; explicit STOP actions; logged action propensities; rational resource costs; and an audit summary.

Six regression cases cover temporary-route success (cost (21/10)), exhausted-route abandonment (cost (14/5)), fixed direct search (cost (12/5)), retry prerequisite enforcement, explicit logged stopping, and partial-information hypothesis sets. The core cases were independently executed in-session using exact rational arithmetic and passed. The initial module's audit expression was syntax-corrected before recording this milestone. No claim is made that the full benchmark is complete: seeded task generation, richer relation grammar, censoring, learner policy classes, policy-value evaluation, and the remaining selection/positivity regression tests are still open.

- Initial module commit: `9852860dd59d2e3019360498fd190b4efa7015b1`
- Audit syntax correction: `1fcaf64d7e1b7fe9de2df402f387796e4df19751`
- Test suite commit: `9201003744dd3b527b82a1cdb0f9b5f99bc8fe9c`
- Benchmark spec status update: `d1cd1f64245a47c6c68e8b2fdce54ba0c19701c9` and remaining-milestone refinement `88b86413cfc7b99674c30cc1aa7b0766c867aa02`
- README index commit: `46fad2b381c8be370325f6c579388b2c4d589081`


## Benchmark task generator — seeded stratum-dependent sampling — 2026-12-21

Added `research/epistemic_inquiry_task_generator.py`. `TaskLaw` defines the A/B stratum mixture and separate temporary-route prevalences by stratum; `sample_tasks(seed,count,law)` provides reproducible task batches using a local seeded PRNG. This enables stable-distribution and controlled prior-shift experiments without hard-coding task sequences.

Added two regression cases: same seed gives identical task sequences; degenerate stratum/route probabilities produce the expected all-A-temporary and all-B-exhausted batches. The corresponding logic was independently checked in-session. The benchmark spec now lists seeded generation as implemented.

- Generator commit: `f5950fdbec8256a99de95dee3e052b9b43f06035`
- Generator tests commit: `ea1c102f8cb5bd57d213843c6a1f588cf45da7c2`
- Spec update: `69b81455422f88470bc53f7a6037919d20b5e11c`
- README update: `e81da5fbd808026d751b47210220a021788c6c9c`

**Next implementation task:** add the finite relation grammar and a verifier that can return a counterexample or unresolved result, preserving the provenance of both supporting and refuting evidence.


## Finite relation grammar and provenance-aware verifier — 2026-12-21

Added `research/epistemic_relation_grammar.py` with a finite schema set `XOR`, `EQUAL`, `IMPLIES`, and `AND`. Each evidence pair carries provenance and an observed/censored status. The verifier returns:
- `COUNTEREXAMPLE` immediately when an observed pair refutes the candidate, retaining its provenance;
- `UNRESOLVED` if evidence is censored or the declared finite verification domain is incomplete;
- `CONFIRMED` only when all evidence in the explicitly declared finite domain is observed and satisfies the relation.

The scope qualification is deliberate: finite confirmation is not universal law discovery. Added regression tests for all three statuses. Core cases were independently checked in-session.

- Verifier commit: `4a8715bdee60f90643a3a45fc9d0b8340350b20d`
- Tests commit: `018d54d36caa69dbba125ae4099da83d2efd4dba`
- Benchmark spec update: `6fa5be51c18f4ba1f5de5a7cf8a41483dab0ba4b`
- README update: `d6e386c39ecf16a6139894761647725c7b7c0f82`

**Next implementation task:** connect relation proposals to the episode evidence store and implement learner policy classes. In particular, distinguish generating a relation candidate from selecting it, testing it, and retaining a confidence/provenance record after counterexamples.


## Inquiry policy classes — fixed, calibrated, and meta-adaptive — 2026-12-21

Added `research/epistemic_inquiry_policies.py`:
- `DirectSearchPolicy` always queries both primitive facts;
- `CalibratedProbePolicy` uses typed BLOCKED/EXHAUSTED feedback to retry only a temporary route;
- `AdaptiveSearchPolicy` maintains Beta(1,1)-smoothed route prevalence by observed stratum, uses the (4/7) cost threshold, and retains epsilon-randomized exploration.

The adaptive policy logs the actual selection propensity on the probe or direct-query choice and updates only from the observed probe signal, not by reading the hidden task route field. Its exploration probability is positive in every stratum, preserving overlap for this simple design. Added tests for exact policy costs (direct (12/5), calibrated temporary (21/10), calibrated exhausted (14/5)) and for a meta-policy update after a BLOCKED signal (posterior mean (2/3)). Core update arithmetic was independently checked in-session.

This is an initial policy set, not yet the full fixed/object-adaptive/method-adaptive/auditable comparison. The remaining work is to add richer relation proposal/verification state, explicit censoring, policy-value evaluation, and object-level versus method-level adaptation controls.

- Policy module commit: `8afe541df9d4a65d801f75515dcb49edba97925e`
- Feedback-only update correction: `fd4cbfd549a7990eed8b9b30ac081e30a0294f67`
- Policy tests commit: `1d76e02afa71216f818b1b77eeef036ac2dfa49c`
- Benchmark spec update: `80bb40140586198dd3417fff00891a735065e0f4`
- README update: `7d4bf5dd7353ffa7afe4fc7e5d80ae24d1af13e0`


## Verification guard: no vacuous confirmation — 2026-12-21

Tightened `research/epistemic_relation_grammar.py`: an empty evidence set now returns `UNRESOLVED`, even if the caller marks the verification domain complete. A relation cannot be confirmed without at least one observed check. Added a regression test. This closes a small but important logical loophole in the benchmark's notion of justified linkage.

- Verifier guard commit: `59cf1812d1d3ad5199836a43c4cb263498c9ff73`
- Regression test commit: `7f42c5e2f7dcee9518f5a1a6bc9af1999496a9de`
- Spec update: `e049236c080d93e076de796ca3873538d7cdbc1f`


## Same-batch policy evaluator — propensity-aware reporting — 2026-12-21

Added `research/epistemic_inquiry_evaluation.py`. It evaluates direct, calibrated, and adaptive policies on the same seeded task batch; reports mean cost, accuracy, probe rate, selected-sample route prevalence, per-stratum cost/accuracy/propensity, and a Horvitz–Thompson route-prevalence estimate when positive overlap exists. Adaptive policy state persists across the task sequence. The evaluator does not report a numeric HT estimate when observed-stratum overlap fails, and it labels the scope as represented strata only; extrapolation to a broader population requires target weights and coverage.

Added a regression test on an all-A/temporary task batch: direct search costs (12/5) and has zero probe propensity, so route prevalence is not identified; calibrated and epsilon-one adaptive probing cost (21/10), have positive propensity, and recover route prevalence one in this deterministic batch. The exact test arithmetic was independently checked in-session.

- Evaluator commit: `74e3c40ce6be1e4e6dbb821a4a75b6d7c47eac17`
- Identification-scope correction: `c3c0d4e937d59990f9f9bd15ab5ff42317bd10f`
- Evaluation tests: `aeb7923b36663588ce0427c3077904335f7ec158` and field-name alignment `163f3d49081e8898daa6f234f309a2e3c1f2acd6`
- Spec update: `288f544fcfde8bb3005814e7bba4ac0c192eb61e`
- README update: `9e29a38e9168c77329fc9ce085c7d967a6751c07`

**Next implementation task:** add target-distribution weights and uncertainty intervals, then test policy ranking reversal under a route-prevalence shift. Keep finite-batch estimation uncertainty separate from structural non-identification.


## Automated regression testing — GitHub Actions workflow — 2026-12-21

Added `.github/workflows/epistemic-benchmark-tests.yml`. Pushes to main that touch `research/**` and pull requests touching research files run the benchmark unittest suite under Python 3.11. The workflow was committed, but the commit-run lookup returned no workflow runs at the time of this entry; CI execution is therefore pending/unverified rather than reported as passing.

- Workflow commit: `5680b1501dc4cd053d0b7407f0b675de18577080`

## Policy-evaluation harness — same-batch comparison and overlap audit — 2026-12-21

Added `research/epistemic_inquiry_evaluation.py` and a regression test comparing direct, calibrated, and adaptive policies on the same seeded task batch. The evaluator reports cost/accuracy and per-stratum metrics, selected route prevalence, and a Horvitz–Thompson estimate only when all represented strata have positive probe propensity. It explicitly labels the scope as represented strata; broader population extrapolation still requires target weights and coverage.

A direct-only policy is correctly marked nonidentified for route prevalence when its probe propensity is zero; no misleading numeric zero estimate is emitted. On an all-A/temporary batch, direct cost is (12/5), calibrated/adaptive (epsilon=1) cost is (21/10), and the latter policies' exact route-prevalence estimate is one. Core arithmetic was independently checked in-session.

- Evaluator commit: `74e3c40ce6be1e4e6dbb821a4a75b6d7c47eac17`
- Scope correction: `c3c0d4e937d59990f9f9fbd15ab5ff42317bd10f`
- Tests: `aeb7923b36663588ce0427c3077904335f7ec158`, `163f3d49081e8898daa6f234f309a2e3c1f2acd6`
- Spec: `288f544fcfde8bb3005814e7bba4ac0c192eb61e`
- README: `9e29a38e9168c77329fc9ce085c7d967a6751c07`


## Target-weighted policy values and sequential bootstrap intervals — 2026-12-21

Extended `research/epistemic_inquiry_evaluation.py` with explicit target stratum weights and target-weighted cost/route-prevalence estimates. It now reports percentile intervals from a **stratified task bootstrap that re-executes the policy on each resampled sequence**. This is important for the meta-adaptive policy: resampling already-realized per-task costs as if independent would ignore the method-state updates induced by earlier tasks. The bootstrap preserves observed stratum counts, resamples tasks within strata, randomizes the resampled order, and reinitializes/re-runs the policy for each replicate.

The evaluator also keeps structural non-identification separate from sampling uncertainty: a target-weighted route-prevalence interval is omitted if any target-positive stratum lacks overlap or sample coverage. Bootstrap intervals are model/design-relative; they do not repair unmeasured confounding, positivity failure, or misspecified task strata.

Added a ranking-reversal regression: with equal target weights on A-temporary and B-exhausted strata, direct search costs (12/5), while probing costs (49/20), so direct wins; under target weights concentrated on A, probing costs (21/10), so probing wins. The exact cost/weight arithmetic was independently checked in-session. The bootstrap's deterministic endpoint case is tested; full test execution remains subject to the Actions workflow.

- Target-weighted evaluator commit: `3ce5b43ab5dddcc59d183ec1b06e14e4c19bb1ff`
- Sequential-bootstrap correction: `78d84084a0cc17c1d3bc5f8752fca08100265858`
- Ranking/interval tests: `733653a002cbce2794f0dc03c47672c89a1ae7f4`, interval assertion `62fae4269dd0ab68737c464331b6826fea81db52`
- Bootstrap validation: `808cc9f52665357b257e5adb5f2f4081bbc97993`
- Spec update: `ff8bf6e69ebca0d1154442725320db9ee6066340`

**Next implementation task:** implement a distinct censoring/observation channel in the executable environment and integrate the existing non-identification examples as regression tests. Do not fold censored outcomes into the negative/failed-query category.


## Explicit query censoring channel — 2026-12-21

Extended `research/epistemic_inquiry_benchmark.py` with `query_with_observation`. Every attempted query still incurs its cost; the event logs the action-selection propensity and the conditional observation probability. If the result is censored, the event records `CENSORED` with no value and does not insert a fact or provenance entry into the learner's fact store. This prevents missingness from being silently converted into a negative answer.

Added tests showing that a censored bit remains unknown (the consistent hypothesis set stays at four possibilities) and that an observed bit is retained with provenance. The core state-transition logic was independently checked in-session. The prior exact two-world counterexample remains the formal non-identification witness for informative unlogged censoring.

- Censoring-channel implementation: `56251c3358eba442776c816ef75375725fdeada8`
- Censoring tests: `e0902e726edb38c4ab6540a9e2206ce61eb7935a`
- Benchmark spec update: `a61e07cd042d12e39da12c2aa42f4d2d82f9c834`

**Next implementation task:** add a configurable observation mechanism to the task generator and evaluator. Compare known conditionally independent censoring (where observation probabilities can be used for inverse-probability correction) with informative censoring that must be reported as nonidentified absent extra assumptions.


---

## Learning programme direction — latent discovery and epistemic action selection (2026-12-21)

The new coordinator synthesis is research/LATENT_DISCOVERY_AND_EPISTEMIC_ACTION_SELECTION.md, indexed in README. It sharpens the two central questions:

1. How can a learner efficiently discover important relations and consequences within the current information set?
2. When the current set is insufficient, which operation should it perform to expose an implicit consequence or acquire genuinely missing evidence?

The second question is broader than external search. It includes deduction, proof search, exact computation, numerical exploration, simulation, representation change, intervention/measurement, and external retrieval. These operations have different epistemic contracts and must not be scored as interchangeable forms of “information gain.”

**Coordinator's working distinction:** semantic determination is relative to explicit premises and the admitted model class; operational accessibility is what the learner has actually extracted, represented, or derived within its resources. Internal computation can improve accessibility without adding a world premise. Observation can add evidence and change the admissible model set. Simulation gives model-conditioned consequences, not empirical confirmation. Hypothesis generation expands candidate explanations, not evidence.

### New artifacts

- research/LATENT_DISCOVERY_AND_EPISTEMIC_ACTION_SELECTION.md
- research/epistemic_action_selection.py
- research/tests/test_epistemic_action_selection.py

The exact toy experiment demonstrates that a query revealing two irrelevant bits can have less decision value than one revealing a single relevant bit. The arithmetic is exact; the example is not a general query-selection theorem.

### New queued cross-review tasks

| ID | Owner | Priority | Task | Status |
|---|---|---:|---|---|
| M-LEARN-007C | ChatC | P2 | After existing P1 audits, adversarially review the missingness taxonomy, operation contracts, and typed relation-index / higher-order join prototypes. Find counterexamples involving model-class incompleteness, representation changes, simulation, noisy/censored observations, causal identification, feature omissions, high-frequency pruning, correlated channels, and join hubs. Return precise corrections and a GO/NARROW/REJECT verdict. | Assigned; receipt/activity not inferred |
| M-LEARN-007F | ChatF | P2 | After existing P1 partial-feedback work, independently build a small exact mixed-regime experiment distinguishing entailed-but-uncomputed, underdetermined-and-queryable, simulation-only, and externally retrievable facts. Compare entropy-only and target-value selection; include exact costs, provenance, and tests. | Assigned; receipt/activity not inferred |

The assignments are queued behind current P1 tasks; they do not supersede M-LEARN-004C or M-LEARN-004F. The roster explicitly warns that inboxes and historical contributions do not prove a worker process is running.

### Next coordinator milestone

Specify a first mixed epistemic-regime benchmark with exact hidden truth and explicit operation contracts. It must reward correct abstention when a target is underdetermined, distinguish model-conditioned simulation from external observation, and measure validated resolution per resource cost. Do not claim the current finite inquiry benchmark already measures these capabilities.


### Mixed-regime benchmark design checkpoint — 2026-12-21

Added research/MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md. The first implementation target is five controlled regimes: entailed-but-uncomputed, underdetermined-but-queryable, simulation/model-conditional, external-source-dependent, and representation-hidden invariant. The spec separates the benchmark designer's hidden truth from the learner-visible model family and requires distinct ledgers for evidence, candidate models, derivations, representations, simulation outputs, source reports, hypotheses, and costs.

The primary metric is a vector. In particular, expected cost conditional on valid resolution must be paired with resolution probability and false-certainty rate, so a policy cannot appear efficient merely by abstaining on difficult tasks. The benchmark must reward correct UNDERDETERMINED reports and penalize simulation outputs being recorded as world observations.

The companion synthesis now treats missingness as an orthogonal diagnostic across semantic determination, operational accessibility, evidence provenance, model adequacy, and decision relevance. Representation changes are not automatically information-preserving; any claim of preservation requires an explicit structure-preserving map and account of discarded distinctions.

**Implementation boundary:** this is a specification, not an implemented benchmark. ChatF's queued M-LEARN-007F is the independent exact experiment after the current P1 partial-feedback assignment. ChatC's queued M-LEARN-007C is the adversarial review after current P1 audits. Neither receipt nor live activity is inferred.

The exact query-selection counterexample passed the Epistemic benchmark tests workflow on commit 5fd96bf1acc39d07126a8e5aabeebc7eec2bdf2e (run 50912943226, success). The newer run for the mixed-regime spec commit was still in progress at last inspection.


### R1–R5 exact seed fixtures and coordinator audit — 2026-12-21

Added research/MIXED_EPISTEMIC_REGIME_SEED_INSTANCES.md and an exact standard-library audit with regression tests. The seed suite covers:
- arithmetic consequence already entailed;
- an underdetermined binary target resolved by intervention;
- a model-conditioned simulation that leaves the external model choice unresolved;
- a noisy external source yielding posterior support 4/5 rather than certainty;
- graph isomorphism under a vertex relabeling, with a non-isomorphic same-degree-sequence control.

The coordinator audit caught and corrected a vertex-label mismatch in the R5 connected-component checker before CI verification. The corrected script now uses vertices 1..6 for the six-cycle. Exact checks independently reproduce the arithmetic, intervention update, simulation/measurement separation, Bayesian posterior, six-edge isomorphism mapping, and component-count distinction.

CI for the new audit was queued/in progress at the latest check. Do not report it as passing until the Actions run completes.


### Programme-level integration — 2026-12-21

The connection-discovery note now explicitly distinguishes evidence acquisition from latent consequence discovery, representational expansion, and hypothesis expansion. Its discovery loop includes gap diagnosis and valid epistemic-operation selection rather than treating every gap as a request for external search.

The research charter now names the two central intellectual questions: efficient relation/consequence discovery within current information, and efficient selection of an operation when current information is insufficient. This is a refinement of the programme, not a final theory. The current mixed-regime benchmark remains separate from the narrow executable inquiry benchmark until status ledgers and operation contracts are implemented and tested.


### Benchmark epistemic-status schema correction — 2026-12-21

Corrected §3 of the mixed-regime specification: epistemic status is now a structured record across semantic determination, operational accessibility, evidential support/provenance, model adequacy, and resolution/abstention. This avoids conflating “entailed but not computed” with “underdetermined,” or “simulated under a model” with “empirically supported.” The benchmark is still a design specification, not an implemented environment.


### Benchmark architecture decision — keep the mixed-regime environment separate

Inspection of the existing inquiry benchmark confirms that it already covers a narrow, useful problem: binary facts, route probing/retry, relation construction/verification, adaptive policy state, provenance, propensities, censoring, target weighting, and sequential evaluation. The mixed-regime benchmark additionally requires distinct proof, simulation, observation, source-report, model-coverage, and representation-map ledgers. Reusing the existing single fact store and verification boolean would risk epistemic-status contamination.

Decision: preserve the existing benchmark at its declared scope; implement the mixed-regime suite as a separate environment while reusing exact-cost, action-log, provenance, propensity, censoring, and testing patterns. Rationale added as §12 of the mixed-regime specification.


### Connection-discovery scaling hypothesis — 2026-12-21

The primary connection-discovery problem now has a candidate algorithm: multi-index typed representation, sparse inverted-index candidate generation, bounded higher-order joins, ranking by explanatory consequence, epistemic-status diagnosis, then operation-specific verification. The naive baseline has N(N−1)/2 pairs; typed indexes generate M = sum over features f of binom(|P_f|,2) raw pair occurrences before deduplication. This can be much smaller for selective postings but remains quadratic for ubiquitous features; aggressive pruning can suppress genuine broad mechanisms.

The benchmark should compare all-pairs, semantic-nearest-neighbor, typed-index, and hybrid candidate generation at matched compute budgets, with recall of important hidden relations and cost per validated discovery as primary outputs. This remains a testable scaling hypothesis, not a universal complexity theorem.


### Typed relation-index prototype — 2026-12-21

A first executable candidate-generation prototype now exists. On a 120-item synthetic dataset with 51 planted relations, all-pairs emits 7,140 candidates; a structural index capped at document frequency 10 emits 50 candidates with precision 1 and recall 50/51; raising the cap to 20 emits 240 candidates and recovers all 51 positives (precision 51/240). An uncapped ubiquitous feature returns all 7,140 pairs. Lexical-only retrieval finds none of the cross-domain planted pairs because their terms are disjoint.

This is an exact demonstration of a precision/recall/candidate-volume trade-off when typed features are supplied. It does not test feature extraction, open-ended relation discovery, or relation verification. The report, code, and tests are indexed in README. CI for the newest test commits remained queued at last check; in-session exact regression checks passed.


### High-frequency feature symmetry boundary — 2026-12-21

For a posting list of k items with no discriminating signal beyond one shared feature, all binom(k,2) pairs are symmetric. A deterministic candidate set smaller than that cannot guarantee recall 1 over arbitrary positive-pair placement; a uniformly random m-pair set has expected recall m/binom(k,2) for one uniformly located positive. This is a conditional finite indistinguishability argument, not a universal lower bound for all relation-discovery algorithms. Additional representation or evidence is what can break the symmetry.

The typed-index prototype's initial script and test workflows passed; the later validation-hardening test commit remained queued at the latest check.


### Feature-extraction noise model — 2026-12-21

A second exact model now separates index behavior from feature extraction. Under independent representation channels, union candidate generation has true-pair recall 1−∏(1−p_j²) and false-pair collision probability 1−∏(1−q_j²); intersection has recall ∏p_j² and false-collision probability ∏q_j². On the declared rational example, two-channel union raises recall to 9639/10000 but increases false-pair probability to 799/160000; two-channel intersection lowers recall to 6561/10000 but reduces false-pair probability to 1/160000. The ratio-of-expected-counts statistic is not labeled expected precision. Independence is a strong assumption and correlated extractor errors are the next concern.


### CI and feature-noise checkpoint — 2026-12-21

The typed relation index prototype and final validation/test-hardening suite passed the GitHub Actions Epistemic benchmark tests workflow (run 50914338739, success; head commit a44a2d3bda0499dd30ad9afbec9b7fbeb190dd03). The exact feature-noise model and its five tests pass independent in-session Fraction checks; the corresponding GitHub Actions run remained queued at the latest inspection. Do not claim that newer module has CI success yet.

The team inbox audit still shows no worker-authored receipt for M-LEARN-007C or M-LEARN-007F. The assignments remain queued behind existing P1 work, and no live worker execution is claimed.


### Correlated representation failure — 2026-12-21

The feature-noise model now includes a common item-level dropout case. Shared failure can erase much of the benefit of multiple representations: at p=0.9, c=0.2, and two channels, independent dropout gives recall 300024/390625, while common item-level dropout gives 9639/15625 (one-channel baseline 324/625). This is a stylized exact model; real extractor error correlations still need measurement.


### Higher-order composition prototype — 2026-12-21

Added a provenance-preserving indexed join for two-step relation composition. On 1,000 facts with 20 sparse paths and 960 isolated edges, the indexed join performs 20 compatible-pair checks (plus 1,000 index lookups) versus 1,000,000 ordered pair checks for the naive baseline, returning the same 20 candidates. A 20-in/20-out hub produces 400 candidates and 400 join checks, showing the output-sensitive worst case.

The report now accounts for deterministic sorting overhead: join core expected O(E+J), total implementation includes O(E log E + J log J). The grammar is supplied; learning the grammar and validating external truth remain open.
