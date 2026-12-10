# Research protocol for the perfect-cuboid project

**Version:** 1.2  
**Date:** 2026-12-09  
**Working branch:** `research/internet-update-2026-12-09`  
**Purpose:** prevent narrow-result drift, repeated dead ends, overclaiming, and unverified mathematics.

This protocol governs future research sessions. It supplements, and where priorities conflict supersedes, informal conversational momentum. It does not claim a solution.

## 1. Session initialization: read the project, not just the conversation

At the beginning of every substantial session:

1. Read this file and the repository `README.md`.
2. Read the beginning and the latest dated sections of `RESEARCH_HANDOFF_2026-12-09.md`; do not rely on an old summary or an earlier assistant message.
3. Check the current branch and the latest commits. Work only on `research/internet-update-2026-12-09`; never modify `main`.
4. Read the current active mathematical note and its companion code before extending it.
5. Record the user's standing constraints. In particular, do not spend time on the 968-fiber package unless explicitly requested.

If README, handoff, and dated notes disagree, do not silently choose one. Identify the conflict, compare dates and mathematical scope, and reconcile the active priority in both README and handoff before substantial new work.

## 2. Global coverage comes before attractive local lemmas

Every proposed route must state exactly which hypothetical cuboids it covers and which it leaves open.

Maintain separate coverage for:

- the unrestricted primitive-cuboid problem, including nonprimitive face Pythagorean triples and all scale-factor cases;
- the congruent-number model, distinguishing generated rank two from generated rank three;
- in generated rank two, all seven nonzero parity patterns and both allowed Kummer torsion targets;
- any restricted parametrization or fiber family, with a proved bridge from every cuboid to that family.

A rank-two relation cannot address generated rank three. A fixed-parameter or bounded-fiber result cannot be presented as a global argument without a proved exhaustive reduction. A local condition is not a branch elimination unless it actually contradicts the branch.

**Priority rule:** choose the global line only after reconciling coverage, the latest handoff, and prior-art overlap. An exhaustive reduction can be a global route even if its residual branch is narrower, provided the bridge from every cuboid is proved. Do not treat a mathematically valid reformulation as the primary line when its main mechanism duplicates a developed external programme. The current priority is the three-parameter product-only reduction in §9; the common-hypotenuse/Gaussian-state formulation is paused as supporting work.

## 3. Define a mathematical target before calculating

For each task, write a short target card in the handoff or working note:

- **Universal statement sought:** what would be proved if successful?
- **Hypotheses and variables:** include positivity, integrality/rationality, coprimality, squarefree assumptions, and exceptional cases.
- **Coverage:** which rank/scale/parity cases are included and excluded?
- **Known reductions:** exact forward and inverse maps; list points or parameter values where maps fail.
- **Bottleneck:** the one mathematical implication that is currently missing.
- **Falsifier:** what computation, local example, or special case would show the proposed lemma is false?

Do not begin by generating more cases, primes, or symbolic identities without a stated mechanism by which they could yield a uniform contradiction.

## 4. Literature and novelty discipline

Before describing a result as new:

1. Search the exact equation, invariant, map, and claimed conclusion—not merely broad keywords.
2. Inspect primary sources, not only abstracts, search snippets, AI reviews, or aggregator summaries.
3. Compare hypotheses, quantifiers, exceptional cases, and the exact curve/surface. Similar-looking elliptic curves or parametrizations are not interchangeable.
4. Record what was searched and what was actually read.
5. Use provisional language unless the search is sufficiently comprehensive to justify more.

A standard identity in a new notation is not a novel obstruction. A finite-prime sieve with nonempty local classes is not a global exclusion. A necessary condition that still admits local examples must be recorded as a surviving possibility, not celebrated as a breakthrough.

## 5. Proof and computation gates

Keep the following evidence levels distinct:

- **Proved:** a complete written argument with all hypotheses and cases.
- **Formally verified:** the exact theorem compiles in a named proof assistant and the source/build provenance is recorded.
- **Independently computationally verified:** a second implementation or independent CAS reproduces the exact result.
- **Audited computationally:** exact code and tests pass, but they share assumptions or implementation with the derivation.
- **Experimental:** bounded searches, heuristics, numerical evidence, or unverified external claims.
- **Conjectural:** a proposed pattern or mechanism not yet proved.

For every symbolic or computational claim:

1. Use exact integer/rational arithmetic; avoid floating-point evidence for proof claims.
2. Run the submitted audit script and its regression tests. A script that has merely been read or uploaded has not been run.
3. Check the algebra independently on paper or with a second method; a test that repeats the same formula is not independent verification.
4. Test boundary cases, sign changes, valuation ties, exceptional points of birational maps, and deliberately chosen counterexamples.
5. For load-bearing Selmer, rank, or local-image claims, obtain an independent Magma/Sage/Lean computation or an explicit hand-checkable certificate. Internal regression tests alone do not suffice.
6. If the script fails, correct it and rerun it. Do not report a correction as verified until the corrected version has actually passed.

For every claimed theorem, state whether the proof depends on an external result and quote that result's exact scope. Do not silently upgrade a source-level inspection into an independent build or verification.

## 6. Decision gate: does the result move the global problem?

Before committing a result, answer:

1. Does it eliminate a nonempty case, reduce the number of unrestricted cases, or give a genuinely stronger uniform bound?
2. Does it use the full cuboid conditions, or only a projection that loses essential square/compatibility data?
3. Does it leave an obvious complementary case (especially generated rank three or nonprimitive face triples)?
4. Is it stronger than known literature, or merely a reformulation?
5. Has it survived the proof and computation gates above?

Classify the outcome by actual force:

- **Global elimination / uniform theorem**
- **Substantial branch elimination**
- **Strict new necessary condition**
- **Structural reformulation**
- **Computational filter**
- **Negative result / route closed**

Do not promote a lower category into a higher one in prose, filenames, README headlines, or commit messages. A negative result that disproves a proposed route is useful: record it, explain the exact failure, and stop repeating that route.

## 7. Research-loop discipline

Work one bottleneck at a time:

1. Derive the claim.
2. Try to break it with exact examples, local analysis, and adversarial edge cases.
3. If it survives, prove it.
4. Verify it independently to the appropriate level.
5. Check prior art.
6. Decide whether it changes the global plan.
7. Only then write the durable note and commit.

Do not substitute persistence for progress. Do not manufacture a lemma merely to have an update. If a substantial session yields no theorem, say so plainly and record the failed route only if it will prevent wasted repetition.

Avoid spending a long session refining a narrow branch while a more global branch remains untouched. Set a stopping rule in advance: if the chosen local method produces only compatible local examples or repeats known squareclass data, stop and return to the global bottleneck.

## 8. Repository and communication discipline

- Make changes only on `research/internet-update-2026-12-09`.
- Never modify `main`.
- Keep proofs, code, and status labels together; link every audit script from its note.
- After a commit, fetch the committed files and inspect their content. For important changes, fetch the commit metadata too.
- Update README's active priority and the handoff's latest section when the priority or status changes. Do not leave contradictory "next task" statements.
- Report the exact commit and the evidence level. Do not say a script passed unless it was run.
- Distinguish "I inspected", "I derived", "I executed", "I independently verified", and "I proved". They are not synonyms.
- Give the user substantive mathematical findings, failed approaches, and scope limitations—not progress narration.

## 9. Current priority arbitration

Do not choose the next line by reading one headline or by continuing the most recent conversation thread. Reconcile the README, latest handoff sections, active mathematical notes, and prior-art audit. An exact unrestricted reformulation is not automatically the best research target if the same mechanism is already developed elsewhere.

**Current primary line: the three-parameter product-only reduction** in `Kantharr/PerfectCuboidResearch`, as audited in `GITHUB_LANDSCAPE_AUDIT_2026-12-09.md` §§2–2.4 and `RESEARCH_HANDOFF_2026-12-09.md` §27. The Lean source gives a normal form and exact converse: after the proved quartic exclusion of (y^2=xz), every hypothetical cuboid lies in the product-only branch (x>y>z>0), odd primitive, (R=(x^2+y^2)(x^2-z^2)(y^2-z^2)=\kappa^2), (Q>0), with the branch equation and the explicit no-bad-prime condition. This is an exhaustive global reduction if the source theorems are correct; our audit is source-level and has not independently built the external Lean project. The bottleneck is the remaining product-only square-radicand family, especially the simultaneous square conditions arising from (m_1=m/\gcd(m,\kappa)) and (e=S/(m_1-\kappa/\gcd(m,\kappa))), together with no-bad-prime.

**Paused supporting line: unrestricted common-hypotenuse/Gaussian-state reduction.** It is a valid unrestricted equivalence and retains nonprimitive face triples, but the direct literature audit in `UNRESTRICTED_COMMON_HYPOTENUSE_REDUCTION_2026-12-09.md` §§16–17 finds substantial prior-art overlap with the AMRAL (p^2q) orbit programme. Do not extend its general Gaussian-state or basic 2-adic machinery. Resume only to resolve a named open orbit or prove a factorization-uniform theorem not already in that programme.

**Parallel line: congruent-number compatibility surface.** Keep generated rank two and rank three separate. Rank-two Kummer work must cover all seven nonzero parity patterns and both allowed targets; it cannot silently assume rank exactly two. The rank-three intersection problem remains open.

The third-polynomial fixed-prime sieve is a necessary filter only; handoff §43 proves that no preselected finite set of root-mod-prime tests can finish it. The quarter-triangle route is conditional. The fixed-fiber/Selmer work is supporting, not a global substitute. Do not work on the 968-fiber package unless explicitly requested.

This priority is a working choice based on global coverage, a concrete residual arithmetic target, and prior-art overlap—not a theorem that this route is easiest or will succeed. Reassess it when an audited result changes the balance.

## 10. Session-end checklist

Before stopping, record:

- the exact universal target attempted;
- what was proved, disproved, computed, or merely conjectured;
- which cases remain untouched;
- scripts actually executed and their outputs;
- independent verification performed or still missing;
- literature searched and novelty confidence;
- whether the global priority changed;
- the next single bottleneck.

The project remains open unless a complete proof covers every possible cuboid.


## 11. User-authorized conditional assumptions: abc and Vojta

The user has explicitly authorized assuming that both the standard abc conjecture over Q and the full standard Vojta conjecture for algebraic points over number fields are true. These are standing working hypotheses for future sessions. See [CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md](CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md) for the precise baseline formulations and use policy.

- Use either conjecture when it genuinely advances a proof; do not ignore this authorization.
- Label every dependent result as conditional on abc, Vojta, or both.
- For Vojta applications, specify the number field, variety, divisor, big divisor, degree bound, height normalization, and exceptional Zariski-closed set. Prove the cuboid points are not all hidden in the exceptional set, or analyze those components separately.
- Do not silently strengthen rational abc to uniform abc over number fields, or qualitative Vojta to an effective/computable bound.
- This authorization changes the allowed hypotheses, not the evidence status of the conjectures and not the project's global-coverage or proof-audit standards.
- Current next target: the K3 double-cover branch-resolution and canonical-bigness derivation is recorded in §8 of ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md. Classify curves on this general-type surface that could contain rational cuboid points, especially rational and elliptic curves meeting the cuboid open. Do not assume Vojta's exceptional set is effective or consists only of known boundary curves. In parallel, seek radical upper bounds for the two primitive abc triples. Obtain independent algebraic-geometry review of the double-cover resolution before promoting it beyond a derived conditional reduction.
