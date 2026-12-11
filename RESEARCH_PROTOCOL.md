# Research protocol for the perfect-cuboid project

> [!IMPORTANT]
> **MANDATORY REPOSITORY WRITE POLICY: `main` ONLY.**
> Read the root `AGENTS.md` and `README.md` before every substantial session.
> Inspect and edit the latest `main` state only. Every other branch is READ-ONLY:
> do not create, switch to, write to, push, stage on, or merge from another branch.
> Do not use pull requests or staging branches as a workaround. If a direct write to
> `main` is unavailable, stop and report the blocker. Verify every write on `main`.
> This rule overrides any conflicting branch instruction elsewhere in this document,
> in older handoffs, or in generic agent conventions.


**Version:** 1.3  
**Date:** 2026-12-09  
**Canonical write target:** `main` (all other branches are read-only).  
**Purpose:** prevent narrow-result drift, repeated dead ends, overclaiming, and unverified mathematics.

This protocol governs future research sessions. It supplements, and where priorities conflict supersedes, informal conversational momentum. It does not claim a solution.

## 1. Session initialization: read the project, not just the conversation

At the beginning of every substantial session:

1. Read `README.md`, this protocol, `research/STATUS.md`, `research/CLAIM_LEDGER.md`, and `research/DEPENDENCY_MAP.md`.
2. Read `research/COMPUTATION_STATUS.md` before relying on any script or formalization claim.
3. Treat `RESEARCH_HANDOFF_2026-12-09.md` as a chronological archive; consult only the sections linked by the current status/claim ledger and check their supersession notes.
4. Read `AGENTS.md` and the README branch-policy notice. Inspect the latest `main` commit and work directly against `main` only. Treat every other branch, including `research/internet-update-2026-12-09` and the legacy `ccr` branch, as read-only. Never use a staging branch or merge from another branch.
5. Read the active mathematical note and companion code before extending it. Search the literature and relevant repositories for existing theorems/tools before deriving a result.
6. Record standing constraints, including the instruction not to work on the 968-fiber package unless explicitly requested.

If README, STATUS, claim ledger, and dated notes disagree, do not silently choose one. Identify the conflict and reconcile the canonical STATUS, claim ledger, dependency map, and README. Treat the chronological handoff as archival; add a dated correction only when preserving provenance is important.

## 2. Global coverage comes before attractive local lemmas

Every proposed route must state exactly which hypothetical cuboids it covers and which it leaves open.

Maintain separate coverage for:

- the unrestricted primitive-cuboid problem, including nonprimitive face Pythagorean triples and all scale-factor cases;
- the congruent-number model, distinguishing generated rank two from generated rank three;
- in generated rank two, all seven nonzero parity patterns and both allowed Kummer torsion targets;
- any restricted parametrization or fiber family, with a proved bridge from every cuboid to that family.

A rank-two relation cannot address generated rank three. A fixed-parameter or bounded-fiber result cannot be presented as a global argument without a proved exhaustive reduction. A local condition is not a branch elimination unless it actually contradicts the branch.

**Priority rule:** use `research/STATUS.md` as the sole current priority authority. The current primary target is the universal master-tuple E1 obstruction because, if proved, it rules out every perfect cuboid through the complete primitive Euler-brick parametrization. The product-only three-parameter reduction is the main independent global cross-check and should be integrated with the master-tuple gcd/support analysis, not treated as an unrelated competing project. The common-hypotenuse/Gaussian-state formulation is paused because of prior-art overlap. Kummer, Vojta, polynomial, and bounded-fiber work are supporting tracks with explicit scope limits.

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

- Make new research changes on canonical `main` (the three-parent consolidation completed 2026-12-10). The older instruction to work only on `research/internet-update-2026-12-09` and never modify `main` is historical and superseded.
- Preserve the `ccr-...` and `research/internet-update-...` branches as historical backups; do not rewrite or delete them. The external `968-fibers-(Cipollini)` snapshot remains separate.
- Keep proofs, code, and status labels together; link every audit script from its note.
- After a commit, fetch the committed files and inspect their content. For important changes, fetch the commit metadata too.
- When priority or claim status changes, update research/STATUS.md, research/CLAIM_LEDGER.md, research/claims.json, research/DEPENDENCY_MAP.md, and README together. Do not append another competing priority to the chronological handoff; add only a concise archival correction when needed.
- Report the exact commit and the evidence level. Do not say a script passed unless it was run.
- Distinguish "I inspected", "I derived", "I executed", "I independently verified", and "I proved". They are not synonyms.
- Give the user substantive mathematical findings, failed approaches, and scope limitations—not progress narration.

## 9. Current priority arbitration

The current status and priority decision are maintained in [research/STATUS.md](research/STATUS.md). The single primary target is the universal master-tuple E1 obstruction: prove or refute that the primitive pair arising from the additional space-diagonal square condition can never have square sum. Peschmann's master-tuple theorem supplies the global bridge from primitive Euler bricks; E1 itself remains a conjecture.

The product-only three-parameter reduction is the principal independent global normal form. Its corrected h1,h0,s0 support analysis should be cross-walked with the master-tuple gcd split. Do not revive the withdrawn h1=1 or gcd(s,m)=1 claims.

Supporting lines:
- congruent-number/Kummer: rank exactly two only; rank three remains separate;
- abc/Vojta: conditional, with exceptional curves and radical upper bounds unresolved;
- Sharipov polynomial: third degree-12 rational-root patterns remain;
- fixed-fiber calculations: bounded/isolated only; do not work on the 968-fiber package unless explicitly requested;
- common-hypotenuse/Gaussian state: paused due prior-art overlap.

This arbitration is based on global coverage and the sharpness of the E1 target, not a claim that E1 is easy or true. Reassess only when a source audit or mathematical result changes the dependency picture.

## 10. Session-end checklist

Before stopping, record:

- the exact universal target attempted;
- what was proved, disproved, computed, or merely conjectured;
- which cases remain untouched;
- scripts actually executed and their outputs;
- independent verification performed or still missing;
- literature searched and novelty confidence;
- whether the global priority changed;
- the next single bottleneck;
- consistency of README, STATUS, claim ledger, JSON database, dependency map, and artifact index.

The project remains open unless a complete proof covers every possible cuboid.


## 11. User-authorized conditional assumptions: abc and Vojta

The user has explicitly authorized assuming standard abc over Q and full standard Vojta for algebraic points over number fields as working hypotheses. See [CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md](CONDITIONAL_HYPOTHESES_ABC_VOJTA_2026-12-09.md).

- Use either conjecture when it genuinely advances a proof; label every dependent statement conditional.
- Do not silently strengthen rational abc to uniform number-field abc, or qualitative Vojta to an effective/computable bound.
- For Vojta, specify the variety, divisor, height setup, number field, and exceptional closed set; analyze the exceptional components rather than assuming them away.
- The current Vojta application is a supporting conditional branch. Its general-type double-cover model and Riemann-Hurwitz filter reduce the issue to low-genus exceptional curves, but those curves are not classified and isolated rational points remain a separate obstacle.
- The current abc applications yield inequalities but lack the needed radical upper bounds.
- These hypotheses do not alter the global-coverage and independent-proof standards.

