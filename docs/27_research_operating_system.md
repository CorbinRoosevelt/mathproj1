# 27. Research operating system: progress, efficiency, and self-correction

Status: working protocol, introduced Dec 8, 2026. This document supplements (does not replace) the mathematical status, failure filter, and idea ledger.

## Purpose

Optimize two things together:
1. Mathematical progress toward deciding the perfect-cuboid problem.
2. The efficiency and reliability of the research process that seeks that progress.

Do not optimize activity, page count, number of ideas, computations, speed, or apparent novelty. The aim is sound mathematical judgment over time: make progress, learn what matters, and use effort responsibly. This is not a numerical objective and must not become one. Do not invent scores, benchmarks, or proxy measures of intelligence. If a heuristic starts distorting judgment, suspend or revise it.

Efficiency is not synonymous with choosing the cheapest task. Some important mathematics requires sustained exploration before a decisive test is available. Balance quick diagnostics with deep work, foundational work, and exploratory detours whose potential value is real but uncertain.

## Read-in order for a new research session

1. `docs/20_status.md`: current mathematical state and actual bottlenecks.
2. This document: how to choose and execute work.
3. `docs/16_failure_modes_filter.md`: known traps and cheap kill tests.
4. `docs/28_route_map.md`: conservative map of tested mechanisms and open directions.
5. `docs/29_quarter_triangle_external_audit.md`: current Kummer/quarter-triangle lead.
6. `docs/17_idea_ledger.md`: previous predictions, outcomes, and retrospectives.
7. Relevant source documents and scripts; then check `docs/02_literature.md` for prior art.

The README's verification report remains important when auditing foundational claims. Do not treat any status summary, ledger label, or prior assistant statement as proof: open the underlying argument and independently verify claims that the proposed work depends on.

If documents disagree, do not silently choose the more convenient version. Identify the conflict, trace it to primary sources or calculations, correct the source-of-truth document, and record the correction. Keep the status page concise and point to detailed proofs.

## The decision loop

### 1. Orient before generating

State in a few sentences:
- the precise global goal;
- the strongest established reductions;
- the current load-bearing obstruction(s);
- what has changed since the last session;
- which claims are proved, computationally checked, conditional, conjectural, or merely strategic.

Do not assume the latest conversation contains the whole project state. Re-read the repository entry points.

### 2. Diagnose the bottleneck

Ask what actually prevents the desired conclusion. Distinguish:
- the original theorem from an intermediate target;
- a necessary condition from a sufficient one;
- a reformulation from a genuine reduction;
- a local/per-instance result from a uniform result;
- a structural description from an arithmetic consequence.

For each proposed intermediate target, explicitly ask: if we proved it, would that settle the original problem? If not, what additional theorem would be needed, and is that additional theorem at least as hard?

Do not assume the currently named bottleneck is fundamental. Periodically challenge it: perhaps it is an artifact of the current formulation, or a stronger target than necessary.

### 3. Generate genuinely different approaches

When the problem is stuck, deliberately widen the search beyond nearby reformulations. Use several independent starting points rather than making many cosmetic variations of one idea. This is a prompt for breadth, not a quota: do not force a fixed number of approaches when one promising line deserves careful development.
- intrinsic structure of the mathematical objects;
- known theorems and their missing hypotheses;
- consequences of assuming a solution exists;
- known failure mechanisms and what they leave untouched;
- adjacent mathematical fields and alternative formulations;
- computational experiments designed to distinguish competing explanations.

Cluster related ideas by their underlying mechanism. Ten parametrizations that all need the same unbounded-prime estimate are one research direction, not ten independent ones.

### 4. Choose the next task by decision value

Decision value is an aid to judgment, not the sole admissible source of value. Foundational lemmas, conceptual understanding, tool-building, and exploratory work can be worthwhile even when their immediate decision consequence is uncertain. Be explicit about that uncertainty rather than pretending every task has a crisp near-term payoff.

Before starting substantial work, answer:

1. What concrete mathematical or strategic uncertainty does this task resolve?
2. What decision will we be able to make after it that we cannot make now?
3. What is the cheapest experiment or theorem check that could settle that uncertainty?
4. If the result is negative, what reusable knowledge remains?
5. What other task might be more valuable to do first?

Prefer high-information, low-cost tests when they are available; also make room for reusable lemmas, work that unlocks multiple branches, and sustained investigations with credible upside. Do not automatically choose the cheapest task or the task with the largest possible theorem.

Consider impact, plausibility, information value, cost, reusability, dependencies, and prior-art risk qualitatively. Do not manufacture numerical scores. A cheap literature check or counterexample test can dominate a lengthy derivation.

### 5. Pre-register the approach

Use the ledger in proportion to the commitment: a substantial branch deserves a prediction and review/stop conditions; a quick exploratory calculation does not need paperwork. Avoid turning the ledger into a gate that prevents curiosity.

Before substantial computation, add an idea-ledger row with:
- precise proposed statement and intended implication;
- mechanism expected to prove it;
- known prior art or search terms still to check;
- applicable F-filters and any new failure risk;
- the cheapest decisive test;
- predicted outcome and confidence;
- explicit stop condition.

For a long project, also record dependencies: which lemma is needed, which result it would unlock, and whether another route bypasses it.

A one-line idea may need only a one-line row. Do not let paperwork exceed the expected value of the work.

### 6. Run cheap tests in increasing-cost order

Use the order that best fits the problem, usually:
1. conceptual implication check;
2. literature and theorem search;
3. symbolic/algebraic verification;
4. adversarial examples and degenerate cases;
5. small computation or independently written check;
6. structural test: does the proposed mechanism actually control the obstruction?
7. full model construction, large computation, or proof development.

Move literature earlier when duplication risk is high. Move a tiny symbolic test earlier when the proposed identity is uncertain. The order is a heuristic, not bureaucracy.

Design tests to break the idea: shared factors, exceptional primes, zero denominators, singular fibers, boundary cases, nonprimitive inputs, failure of coprimality, and loss of uniformity. Typical examples alone are weak controls.

### 7. Audit before claiming

For a substantial claim:
- verify definitions, hypotheses, and all exceptional cases;
- check both directions of equivalences and the converse of every parametrization;
- independently derive key identities where feasible;
- test dimensions, degrees, divisors, gcds, valuations, and signs;
- distinguish exact proof from numerical evidence;
- check whether a quotient or normalization loses relevant information;
- identify what is uniform and what depends on fixed data;
- trace the claim to primary literature or a reproducible calculation.

A failed computational test falsifies the tested claim or implementation. A successful finite test does not prove a universal statement.

### 8. Update the research map

After the task, record:
- actual result versus prediction;
- what was proved, checked, conjectured, or left open;
- why the approach succeeded, failed, or stalled;
- reusable outputs and scripts;
- which other approaches share the same obstruction;
- whether the bottleneck map or priority order changed.

Write a retrospective when there is a learning signal: a wrong prediction, unexpected result, newly recognized failure mode, search inefficiency, or useful process change. Avoid repetitive diary entries.

## Literature-search protocol

Search at multiple levels:
1. problem name and standard terminology;
2. exact equations, invariants, curves, surfaces, groups, and constructions;
3. the theorem needed to complete the argument;
4. equivalent formulations in adjacent fields;
5. references and citations of the closest primary sources;
6. preprints, databases, archives, code, and formalization repositories where relevant.

Search both before and after developing a substantial result. Beforehand prevents duplication; afterward compares the actual theorem, not just its vocabulary, with prior art.

Classify findings conservatively:
- known result;
- known method, new application;
- equivalent reformulation;
- related but non-equivalent result;
- not found in the targeted search;
- potentially new, pending expert and primary-source verification.

Absence from this repository or a keyword search is not evidence of novelty. Record source, version/date, exact theorem or section, and what was independently checked. Distinguish an author's claim from a verified proof.

## Computation and tool efficiency

- First inspect existing scripts, tests, cached results, and dependencies. Reuse them where valid; do not rerun expensive work without a reason.
- Prefer small discriminating tests before broad searches. Estimate expected hits and runtime before launching searches; a null result with expected hits much less than one is uninformative.
- Make computations reproducible: record command, parameters, software/dependency versions where material, runtime, output location, and whether the calculation is exhaustive.
- Use independent implementations or theoretical checks for high-stakes computations. Avoid testing code against itself.
- Cache intermediate results when they are expensive and stable; make scripts accept parameters and document what they certify.
- Automate repetitive verification only after the mathematical specification is clear. Automation can scale a correct test or a mistaken assumption.
- Stop computations when their output cannot change the next decision.

## Stop, redirect, or continue

A stop condition is a prompt to reassess, not an automatic guillotine. Stop or redirect a specific mechanism when:
- its key symmetry, identity, or lifting condition fails;
- its output is equivalent to the original obstruction with no imported theorem;
- the required estimate is per-instance while the problem needs uniformity;
- the argument only treats a special/closed locus, not the generic case;
- a random or generic point already satisfies the proposed size inequality;
- its computation has negligible expected information;
- the needed hypotheses are unavailable and no credible route to them is identified.

Do not stop merely because an idea is difficult. If the direction has high potential and the obstacle is sharply identified, isolate the smallest lemma or experiment that tests the obstacle.

Sunk cost is not a reason to continue. But a killed approach may contain reusable lemmas, examples, code, or a better diagnosis; preserve those.

Periodically spot-check a previously rejected direction, especially when new theorems, data, or formulations change its assumptions. The failure filter is a fallible map of observed failure modes, not a blacklist. Before applying a filter, identify the exact logical step that triggers it; distinguish superficial resemblance from the same mechanism. If a supposedly dead idea survives a new test, update the filter. Also look for false negatives: approaches we may have dismissed too early.

## Balance exploration, diagnosis, and development

Research has different modes, and no single mode should dominate by default:
- **Exploration:** generate conjectures, analogies, examples, and unfamiliar connections. Some attempts will be low-yield; that is not automatically waste.
- **Diagnosis:** isolate a bottleneck, test a symmetry or hypothesis, check prior art, and design discriminating experiments.
- **Development:** carry a promising idea through detailed calculations, proof, formalization, and independent verification.

Move between modes as evidence changes. Too much exploration creates a pile of untested ideas; too much diagnosis creates endless preflight; too much development creates sunk-cost attachment. Do not impose quotas. Notice the current imbalance and correct it.

A useful question is: *What kind of thinking have we underused lately?* Sometimes the right next step is not another test but a period of open-ended mathematical exploration; sometimes it is to stop exploring and prove the lemma already in hand.

## Process improvement without infinite meta-work

Treat research-process improvement as an ordinary research direction with a cost and a test.

Change the process when there is a concrete repeated inefficiency or a meaningful missed opportunity. Examples:
- late algebraic errors -> add earlier symbolic checks;
- repeated rediscovery -> improve literature search and source records;
- poor task selection -> require a decision-value statement;
- duplicated approaches -> cluster by underlying obstruction;
- forgotten failure reasons -> improve the ledger and handoff;
- expensive uninformative searches -> estimate expected hits and decision impact first.

Make the smallest change likely to help. Evaluate it on subsequent work. Do not endlessly optimize the protocol instead of doing mathematics.

## Handoff contract for every future research session

A future researcher should be able to answer, from the repository:
1. What is the exact goal and current best global reduction?
2. What is the present load-bearing obstruction?
3. Which claims are proved, computationally checked, conditional, or conjectural?
4. Which approaches have been tried, and why did they fail?
5. What prior art is relevant?
6. What is the highest-value next task, what would it decide, and what is its stop condition?
7. What tools, scripts, and data can be reused?

If these questions cannot be answered quickly, improve the handoff before launching another large exploratory branch.

## Session closeout template

Keep this short; omit fields that genuinely do not apply.

- **State read / changed:**
- **Question attacked:**
- **Why this task was prioritized:**
- **Cheapest decisive test and outcome:**
- **Result class:** proved / computationally checked / conditional / conjectural / reformulation / dead end.
- **What changed in the bottleneck map:**
- **Prior-art status:**
- **Reusable artifacts:**
- **Next best task and why:**
- **Process lesson (if any):**

The standard is not that every session produces a theorem or a process improvement. Some sessions should be devoted to understanding, exploring, or carefully developing an idea whose value is not yet measurable. The aim is cumulative, honest mathematical progress—not compliance with this document. If following the protocol becomes less useful than exercising judgment, exercise judgment and then improve the protocol.


## Two safeguards learned from the latest audit

- For curves and covers, compare the actual function fields, branch divisors, deck groups, quotient genera, and fields of definition. A shared genus or a superficially similar Jacobian decomposition is not evidence that two curve families are isomorphic. Nearby fixed-slice constructions must be classified as related until an explicit correspondence is proved.
- When a mathematical claim is retracted, mark the original claim as withdrawn in place and point to the correction. Do not leave a false claim looking current merely because a later addendum corrects it. Corrections should propagate to summaries, literature notes, and ledgers where they affect decisions.
# 27. Research operating system: progress, efficiency, and self-correction

Status: working protocol, introduced Dec 8, 2026. This document supplements (does not replace) the mathematical status, failure filter, and idea ledger.

## Purpose

Optimize two things together:
1. Mathematical progress toward deciding the perfect-cuboid problem.
2. The efficiency and reliability of the research process that seeks that progress.

Do not optimize activity, page count, number of ideas, computations, speed, or apparent novelty. The aim is sound mathematical judgment over time: make progress, learn what matters, and use effort responsibly. This is not a numerical objective and must not become one. Do not invent scores, benchmarks, or proxy measures of intelligence. If a heuristic starts distorting judgment, suspend or revise it.

Efficiency is not synonymous with choosing the cheapest task. Some important mathematics requires sustained exploration before a decisive test is available. Balance quick diagnostics with deep work, foundational work, and exploratory detours whose potential value is real but uncertain.

## Read-in order for a new research session

1. `docs/20_status.md`: current mathematical state and actual bottlenecks.
2. This document: how to choose and execute work.
3. `docs/16_failure_modes_filter.md`: known traps and cheap kill tests.
4. `docs/17_idea_ledger.md`: previous predictions, outcomes, and retrospectives.
5. Relevant source documents and scripts; then check `docs/02_literature.md` for prior art.

The README's verification report remains important when auditing foundational claims. Do not treat any status summary, ledger label, or prior assistant statement as proof: open the underlying argument and independently verify claims that the proposed work depends on.

If documents disagree, do not silently choose the more convenient version. Identify the conflict, trace it to primary sources or calculations, correct the source-of-truth document, and record the correction. Keep the status page concise and point to detailed proofs.

## The decision loop

### 1. Orient before generating

State in a few sentences:
- the precise global goal;
- the strongest established reductions;
- the current load-bearing obstruction(s);
- what has changed since the last session;
- which claims are proved, computationally checked, conditional, conjectural, or merely strategic.

Do not assume the latest conversation contains the whole project state. Re-read the repository entry points.

### 2. Diagnose the bottleneck

Ask what actually prevents the desired conclusion. Distinguish:
- the original theorem from an intermediate target;
- a necessary condition from a sufficient one;
- a reformulation from a genuine reduction;
- a local/per-instance result from a uniform result;
- a structural description from an arithmetic consequence.

For each proposed intermediate target, explicitly ask: if we proved it, would that settle the original problem? If not, what additional theorem would be needed, and is that additional theorem at least as hard?

Do not assume the currently named bottleneck is fundamental. Periodically challenge it: perhaps it is an artifact of the current formulation, or a stronger target than necessary.

### 3. Generate genuinely different approaches

When the problem is stuck, deliberately widen the search beyond nearby reformulations. Use several independent starting points rather than making many cosmetic variations of one idea. This is a prompt for breadth, not a quota: do not force a fixed number of approaches when one promising line deserves careful development.
- intrinsic structure of the mathematical objects;
- known theorems and their missing hypotheses;
- consequences of assuming a solution exists;
- known failure mechanisms and what they leave untouched;
- adjacent mathematical fields and alternative formulations;
- computational experiments designed to distinguish competing explanations.

Cluster related ideas by their underlying mechanism. Ten parametrizations that all need the same unbounded-prime estimate are one research direction, not ten independent ones.

### 4. Choose the next task by decision value

Decision value is an aid to judgment, not the sole admissible source of value. Foundational lemmas, conceptual understanding, tool-building, and exploratory work can be worthwhile even when their immediate decision consequence is uncertain. Be explicit about that uncertainty rather than pretending every task has a crisp near-term payoff.

Before starting substantial work, answer:

1. What concrete mathematical or strategic uncertainty does this task resolve?
2. What decision will we be able to make after it that we cannot make now?
3. What is the cheapest experiment or theorem check that could settle that uncertainty?
4. If the result is negative, what reusable knowledge remains?
5. What other task might be more valuable to do first?

Prefer high-information, low-cost tests when they are available; also make room for reusable lemmas, work that unlocks multiple branches, and sustained investigations with credible upside. Do not automatically choose the cheapest task or the task with the largest possible theorem.

Consider impact, plausibility, information value, cost, reusability, dependencies, and prior-art risk qualitatively. Do not manufacture numerical scores. A cheap literature check or counterexample test can dominate a lengthy derivation.

### 5. Pre-register the approach

Use the ledger in proportion to the commitment: a substantial branch deserves a prediction and review/stop conditions; a quick exploratory calculation does not need paperwork. Avoid turning the ledger into a gate that prevents curiosity.

Before substantial computation, add an idea-ledger row with:
- precise proposed statement and intended implication;
- mechanism expected to prove it;
- known prior art or search terms still to check;
- applicable F-filters and any new failure risk;
- the cheapest decisive test;
- predicted outcome and confidence;
- explicit stop condition.

For a long project, also record dependencies: which lemma is needed, which result it would unlock, and whether another route bypasses it.

A one-line idea may need only a one-line row. Do not let paperwork exceed the expected value of the work.

### 6. Run cheap tests in increasing-cost order

Use the order that best fits the problem, usually:
1. conceptual implication check;
2. literature and theorem search;
3. symbolic/algebraic verification;
4. adversarial examples and degenerate cases;
5. small computation or independently written check;
6. structural test: does the proposed mechanism actually control the obstruction?
7. full model construction, large computation, or proof development.

Move literature earlier when duplication risk is high. Move a tiny symbolic test earlier when the proposed identity is uncertain. The order is a heuristic, not bureaucracy.

Design tests to break the idea: shared factors, exceptional primes, zero denominators, singular fibers, boundary cases, nonprimitive inputs, failure of coprimality, and loss of uniformity. Typical examples alone are weak controls.

### 7. Audit before claiming

For a substantial claim:
- verify definitions, hypotheses, and all exceptional cases;
- check both directions of equivalences and the converse of every parametrization;
- independently derive key identities where feasible;
- test dimensions, degrees, divisors, gcds, valuations, and signs;
- distinguish exact proof from numerical evidence;
- check whether a quotient or normalization loses relevant information;
- identify what is uniform and what depends on fixed data;
- trace the claim to primary literature or a reproducible calculation.

A failed computational test falsifies the tested claim or implementation. A successful finite test does not prove a universal statement.

### 8. Update the research map

After the task, record:
- actual result versus prediction;
- what was proved, checked, conjectured, or left open;
- why the approach succeeded, failed, or stalled;
- reusable outputs and scripts;
- which other approaches share the same obstruction;
- whether the bottleneck map or priority order changed.

Write a retrospective when there is a learning signal: a wrong prediction, unexpected result, newly recognized failure mode, search inefficiency, or useful process change. Avoid repetitive diary entries.

## Literature-search protocol

Search at multiple levels:
1. problem name and standard terminology;
2. exact equations, invariants, curves, surfaces, groups, and constructions;
3. the theorem needed to complete the argument;
4. equivalent formulations in adjacent fields;
5. references and citations of the closest primary sources;
6. preprints, databases, archives, code, and formalization repositories where relevant.

Search both before and after developing a substantial result. Beforehand prevents duplication; afterward compares the actual theorem, not just its vocabulary, with prior art.

Classify findings conservatively:
- known result;
- known method, new application;
- equivalent reformulation;
- related but non-equivalent result;
- not found in the targeted search;
- potentially new, pending expert and primary-source verification.

Absence from this repository or a keyword search is not evidence of novelty. Record source, version/date, exact theorem or section, and what was independently checked. Distinguish an author's claim from a verified proof.

## Computation and tool efficiency

- First inspect existing scripts, tests, cached results, and dependencies. Reuse them where valid; do not rerun expensive work without a reason.
- Prefer small discriminating tests before broad searches. Estimate expected hits and runtime before launching searches; a null result with expected hits much less than one is uninformative.
- Make computations reproducible: record command, parameters, software/dependency versions where material, runtime, output location, and whether the calculation is exhaustive.
- Use independent implementations or theoretical checks for high-stakes computations. Avoid testing code against itself.
- Cache intermediate results when they are expensive and stable; make scripts accept parameters and document what they certify.
- Automate repetitive verification only after the mathematical specification is clear. Automation can scale a correct test or a mistaken assumption.
- Stop computations when their output cannot change the next decision.

## Stop, redirect, or continue

A stop condition is a prompt to reassess, not an automatic guillotine. Stop or redirect a specific mechanism when:
- its key symmetry, identity, or lifting condition fails;
- its output is equivalent to the original obstruction with no imported theorem;
- the required estimate is per-instance while the problem needs uniformity;
- the argument only treats a special/closed locus, not the generic case;
- a random or generic point already satisfies the proposed size inequality;
- its computation has negligible expected information;
- the needed hypotheses are unavailable and no credible route to them is identified.

Do not stop merely because an idea is difficult. If the direction has high potential and the obstacle is sharply identified, isolate the smallest lemma or experiment that tests the obstacle.

Sunk cost is not a reason to continue. But a killed approach may contain reusable lemmas, examples, code, or a better diagnosis; preserve those.

Periodically spot-check a previously rejected direction, especially when new theorems, data, or formulations change its assumptions. The failure filter is a fallible map of observed failure modes, not a blacklist. Before applying a filter, identify the exact logical step that triggers it; distinguish superficial resemblance from the same mechanism. If a supposedly dead idea survives a new test, update the filter. Also look for false negatives: approaches we may have dismissed too early.

## Balance exploration, diagnosis, and development

Research has different modes, and no single mode should dominate by default:
- **Exploration:** generate conjectures, analogies, examples, and unfamiliar connections. Some attempts will be low-yield; that is not automatically waste.
- **Diagnosis:** isolate a bottleneck, test a symmetry or hypothesis, check prior art, and design discriminating experiments.
- **Development:** carry a promising idea through detailed calculations, proof, formalization, and independent verification.

Move between modes as evidence changes. Too much exploration creates a pile of untested ideas; too much diagnosis creates endless preflight; too much development creates sunk-cost attachment. Do not impose quotas. Notice the current imbalance and correct it.

A useful question is: *What kind of thinking have we underused lately?* Sometimes the right next step is not another test but a period of open-ended mathematical exploration; sometimes it is to stop exploring and prove the lemma already in hand.

## Process improvement without infinite meta-work

Treat research-process improvement as an ordinary research direction with a cost and a test.

Change the process when there is a concrete repeated inefficiency or a meaningful missed opportunity. Examples:
- late algebraic errors -> add earlier symbolic checks;
- repeated rediscovery -> improve literature search and source records;
- poor task selection -> require a decision-value statement;
- duplicated approaches -> cluster by underlying obstruction;
- forgotten failure reasons -> improve the ledger and handoff;
- expensive uninformative searches -> estimate expected hits and decision impact first.

Make the smallest change likely to help. Evaluate it on subsequent work. Do not endlessly optimize the protocol instead of doing mathematics.

## Handoff contract for every future research session

A future researcher should be able to answer, from the repository:
1. What is the exact goal and current best global reduction?
2. What is the present load-bearing obstruction?
3. Which claims are proved, computationally checked, conditional, or conjectural?
4. Which approaches have been tried, and why did they fail?
5. What prior art is relevant?
6. What is the highest-value next task, what would it decide, and what is its stop condition?
7. What tools, scripts, and data can be reused?

If these questions cannot be answered quickly, improve the handoff before launching another large exploratory branch.

## Session closeout template

Keep this short; omit fields that genuinely do not apply.

- **State read / changed:**
- **Question attacked:**
- **Why this task was prioritized:**
- **Cheapest decisive test and outcome:**
- **Result class:** proved / computationally checked / conditional / conjectural / reformulation / dead end.
- **What changed in the bottleneck map:**
- **Prior-art status:**
- **Reusable artifacts:**
- **Next best task and why:**
- **Process lesson (if any):**

The standard is not that every session produces a theorem or a process improvement. Some sessions should be devoted to understanding, exploring, or carefully developing an idea whose value is not yet measurable. The aim is cumulative, honest mathematical progress—not compliance with this document. If following the protocol becomes less useful than exercising judgment, exercise judgment and then improve the protocol.


## Two safeguards learned from the latest audit

- For curves and covers, compare the actual function fields, branch divisors, deck groups, quotient genera, and fields of definition. A shared genus or a superficially similar Jacobian decomposition is not evidence that two curve families are isomorphic. Nearby fixed-slice constructions must be classified as related until an explicit correspondence is proved.
- When a mathematical claim is retracted, mark the original claim as withdrawn in place and point to the correction. Do not leave a false claim looking current merely because a later addendum corrects it. Corrections should propagate to summaries, literature notes, and ledgers where they affect decisions.


## Additional symmetry-search lesson

For a double cover \(z^2=F(P)\), do not test a base automorphism only by asking whether \(F(P')/F(P)\) is a square. If the transformed radicand is \(F(P)^{-1}\), the map \(z\mapsto z^{-1}\) is a valid lift. Check reciprocal and sign-changing transformations before declaring a translation or involution unable to lift. In the present genus-five cover, overlooking this reciprocal lift hid a free \(V_4\)-action and the larger \(D_8\times C_2\) symmetry.



When a double cover is branched on a union of torsion cosets, compute the full stabilizer of the branch divisor in the relevant torsion subgroup, not only its \(2\)-torsion. A translation by a rational \(4\)-torsion point may preserve the branch divisor and lift only over a quadratic extension; test the resulting square-multiplier and its powers. In the present cover this produces an order-four lift \(\lambda\) with \(\lambda^2=\upsilon\), enlarging the known symmetry subgroup to order 32.



When a finite automorphism group emerges, identify its abstract group (including a presentation, center, commutator subgroup, and element orders) and search classifications by **group plus ramification signature**, not only by the curve equation or problem name. Compare quotient genera and branch-cycle data; matching group order alone is insufficient. This check has identified the present order-32 action with the known group \((32,27)\), preventing a false novelty claim and revealing a canonical-model comparison.



When a curve has a finite abelian group action, test whether a rational elementary-abelian subgroup has quotient \(\mathbb P^1\). For a \((\mathbb Z/2)^4\)-cover branched at five rational points, the canonical curve is a diagonal genus-five curve; this can unlock a specialized covering-collection/elliptic-Chabauty method even when ordinary Chabauty fails. Do not stop at a five-elliptic isogeny: identify the sign subgroup, its inertia groups, and the rationality of the branch points.



When computing inertia in a Galois cover obtained by lifting a base group action through a double cover, **do not identify inertia solely from the base stabilizer**. Evaluate the lift on the fiber above a fixed base point: the deck involution may have to be multiplied in (or removed) for the lift to fix a point. Record the fixed-point equation and the fiber multiplier. In this genus-five cover, the base reflection \(B\) has \(F=-1\) at its fixed points, so the actual inertia is \(\delta B\); over another branch value the actual inertia is \(\upsilon B\), not \(\delta\upsilon B\). This corrected the inertia vectors and therefore the character labels, while leaving the branch-value set unchanged.



When importing a named arithmetic-geometric method, inspect its actual rank threshold and intermediate objects rather than paraphrasing it as “Chabauty applies.” Stoll's diagonal-genus-five method uses a 2-torsion covering collection and elliptic Chabauty on genus-one curves over quartic fields; its key threshold is rank \(<4\) on those curves, not rank \(<5\) on the original genus-five Jacobian. Record exactly which group, field, Selmer set, and rank condition the method requires.



Before importing a generic heuristic from a method's paper, test it on the actual distinguished point and group orbit in the present curve. Stoll remarks that a typical orbit on a diagonal genus-five curve contributes positive rank on each elliptic factor; that is not automatic. Here the distinguished point lies on the branch divisor, and its entire sign-group orbit maps to torsion on every elliptic factor. Record both sides: this avoids a generic rank lower bound, but also removes a source of non-torsion Mordell–Weil generators.



If an isogeny-product argument normally invokes “the factors are pairwise non-isogenous,” check whether the group action gives a stronger representation-theoretic reason for cross-correspondences to vanish. Distinct one-dimensional characters can force the off-diagonal homomorphisms to be zero even when two elliptic factors become isomorphic over an algebraic closure (as happens for quadratic-twist pairs here). State the field of definition and the actual equivariance argument.



For a covering-collection construction, a rational point on each conic is not enough: the tangent-line product must be normalized so that the desired rational point lifts. If the distinguished point lies on every tangent line, use its finite group orbit and select an orbit point off the chosen pair; if no such point exists, compute the local leading coefficient at the branch point. Keep the formal combinatorial class count separate from independence in the actual Jacobian.



For independence of divisor classes supported on the branch locus of a double cover, use the deck involution on functions: if a principal divisor is deck-invariant, then \(f\) is an eigenfunction. Invariant functions descend and have even valuation at every branch point; anti-invariant functions are \(z\,g\) and have odd valuation at every branch point. Thus the only possible parity vectors of principal divisors supported entirely on the branch set are zero and the all-branch-points vector. This can turn a formal \(\mathbb F_2\) incidence calculation into an actual Jacobian 2-torsion independence proof.



For descent methods over number fields generated from a diagonal conic pencil, inspect the squareclasses of the conic coefficients before constructing every extension separately. If all coefficients lie in a small squareclass subgroup, every quartic field in the covering collection may lie in one common multiquadratic extension. This can replace dozens of apparently unrelated field computations by a single local analysis.



When a descent method reduces a four-dimensional Prym to a Weil restriction, assess the rank of the *whole Weil restriction*, not the rank of one elliptic factor. A split quartic étale algebra can make the field look simpler while producing four rational elliptic factors whose ranks add. Before doing detailed Selmer calculations, instantiate one representative cover, derive its genus-one models, and compare the resulting rank sum with the method's strict threshold. A generic rank equal to the threshold is already a negative result for that cover.



Also distinguish three base fields explicitly in every specialization argument: the original constant field, the intermediate function field where a family is simplest, and the larger function field obtained by adjoining the parameterization data. A rank computation over the intermediate field gives a lower bound after base change, but a geometric rank upper bound may increase under that base change. Do not silently transfer an exact rank across a nontrivial function-field extension.


For function-field rank calculations, do not stop at a geometric Shioda–Tate bound if the Chabauty threshold is one lower. Look for a useful tower of quadratic function-field extensions. Decompose the Mordell–Weil group into invariant and anti-invariant parts under the deck involution; compute the two twist ranks separately. A geometric rank-two bound can then yield arithmetic rank one if the two geometric generators lie in distinct Galois eigenspaces and only one eigenspace descends to the required constant field. Keep the distinction between generic function-field rank and ranks of rational specializations explicit: specialization can jump, so the former is not a uniform bound on the latter.


For multiquadratic covering constructions, retain the étale algebra as a tensor product of quadratic algebras until every factor is decomposed. Do not replace it prematurely by the compositum field: if one radicand is a square, the tensor product may be a product of two copies of the other quadratic field. Count every factor, its multiplicity, and its rank in the Weil restriction before comparing with the Chabauty threshold. This exact bookkeeping caught and corrected the initial Case-1 degree error in docs/26 §2.31.


For any rank-threshold method (Chabauty, Dem'yanenko–Manin, or a rank-based descent criterion), perform an adversarial **target-point lower-bound check before promoting it**: determine whether the very kind of point being excluded, through its orbit or independent quotient images, would force the target Jacobian/abelian variety to have rank at least the method's threshold. If so, the method is unavailable on the target fibers unless one proves an exceptional torsion relation. Record the conditional hypotheses explicitly; generic “usually” statements do not establish them for every target point. The rank-nine DM audit in docs/26 §2.37 is the current example.
