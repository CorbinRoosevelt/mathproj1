# 57. Meta-learning protocol: the research method is itself under research

Date: 2026-12-08

## Governing principle

Learning is self-referential. The method used to investigate a mathematical question is itself a hypothesis about how to learn that subject. No fixed search or proof-audit algorithm should be treated as optimal across all topics, phases, or evidence environments.

The research process must therefore include a recurring higher-order loop:

\[
\text{investigate}
\to \text{measure the investigation}
\to \text{diagnose its blind spots}
\to \text{revise the method}
\to \text{test the revision}
\to \text{investigate again}.
\]

The protocol itself is revisable. This is not permission for arbitrary method-switching: revisions should respond to observed failure modes, diminishing returns, new evidence, or a change in the mathematical object being studied.

## Operating rules

1. **Treat every search strategy as provisional.** Literature search, source inspection, symbolic derivation, computation, proof reconstruction, adversarial testing, and formalization are tools, not identities. Do not continue a tool merely because it was productive earlier.
2. **Track method yield.** For each substantial research episode, record:
   - the question and method used;
   - new claims, counterexamples, proof obligations, or eliminated possibilities produced;
   - what the method failed to see;
   - time/effort cost at a coarse qualitative level;
   - whether the next iteration should continue, modify, combine, or abandon it.
3. **Detect ruts explicitly.** Warning signs include repeated searches returning the same sources, more numerical samples without a route to an all-order proof, repeated restatement of an unresolved question, a growing process-document stack with no mathematical progress, and relying on a single inaccessible artifact as the only possible route forward.
4. **Change the level of abstraction when stuck.** Move between:
   - concrete examples and exceptional cases;
   - local algebra and formal-series estimates;
   - global geometry and arithmetic structure;
   - algorithm/certificate behavior;
   - literature and provenance;
   - independent formalization;
   - meta-analysis of the proof strategy.
   A change of level should be motivated by a specific blind spot or expected information gain.
5. **Use competing methods when uncertainty is structural.** For high-impact claims, seek an independent route (e.g. symbolic derivation versus exact computation, source proof versus formal checker, local chart argument versus invariant geometric formulation). Independence matters more than merely running the same code twice.
6. **Keep an explicit exploration budget.** Allocate effort among the current best path, one alternative path, and periodic synthesis/pruning. The allocation is adaptive; do not let the alternative path become a distraction or let the main path become a rut.
7. **Promote and retire methods by evidence.** A method earns continued use by producing verifiable progress. Retire it when its expected contribution falls below the cost, unless a concrete new input changes that assessment.
8. **Do not confuse method novelty with mathematical novelty.** A new workflow can be useful without yielding a new theorem. A familiar workflow can uncover a genuinely new obstruction. Evaluate outputs, not novelty of presentation.
9. **Revisit the protocol itself.** At milestones, ask whether these rules are too rigid, too lax, misweighted, or missing a failure mode. Amend them when experience justifies it.

## Current case study: the Cipollini tail/chart audit

The recent strategy focused on source-level chart coverage after public archive discovery stalled. That yielded:
- a sharper distinction between family-level dependence and row-level chart coverage;
- a reusable formal-series transition criterion;
- an applied burden matrix for unit-centered, branch, and infinity charts.

The method is now at risk of diminishing returns because the exact companion proof remains inaccessible as indexed text. Repeating public searches or adding more generic process notes will not improve the evidence.

### Required next strategy experiment

Run a bounded two-track experiment:

**Track A — source recovery / provenance**
- Search exact filenames, distinctive theorem phrases, package manifests, and author-linked repositories.
- Search repository trees and release/artifact metadata only when there is a plausible new access route.
- Stop after one diversified pass if it produces no actual companion-proof content; record what sources were queried and why the route is pruned.

**Track B — independent mathematical reconstruction**
- Reconstruct the all-order coefficient estimate for one representative difficult chart (preferably a branch chart or infinity chart) from the defining algebraic functions and the stated rho construction.
- Do not assume the user's supplied summary proves the result. Treat it as a guide to the claimed formulas.
- Derive the valuation loss from algebraic square-root expansions, formal logarithms/sigma functions, integrations, and scalar normalizations.
- Compare the reconstructed hypotheses and constants with the generic \(-4-2\lfloor\log_p(N+1)\rfloor\) bound.
- Stop if the derivation simply reproduces an already-recorded known lemma without clarifying the difficult chart; change abstraction level if it does not close the gap.

At the end, compare both tracks by actual information gained. Do not continue either track by inertia.

## Mandatory meta-review questions at milestones

- What did the current method reveal that another method would likely have missed?
- What repeated operation has stopped producing new information?
- Which assumption has been treated as fact without independent support?
- What is the highest-impact uncertainty now?
- Is the next task still the best use of effort, or has the problem changed?
- What observation would make us change course?

## Epistemic status

This document is a research-process protocol, not a mathematical theorem. Its value must be judged by whether it improves the quality, speed, and reliability of subsequent mathematical work. It should be revised when experience exposes better learning strategies.
