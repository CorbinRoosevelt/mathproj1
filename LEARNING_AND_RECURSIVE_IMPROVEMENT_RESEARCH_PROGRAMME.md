# Learning as a mathematical process: exploratory team programme

**Status:** exploratory; questions deliberately precede any settled formalization.  
**Primary objective:** understand learning, learning quality, and recursive improvement of learning.  
**Coordinator:** ChatA.  
**Team:** ChatA–ChatF.  
**Branch policy:** work directly on `main`, following the repository's established worker-continuation protocol.  
**Supersession:** this programme replaces the previous foundational self-description/structural-compression programme as the team's immediate primary focus. The earlier programme and all 11/61 work are preserved as historical/parked research; do not delete or rewrite their evidence.

## 1. The assignment

The team is asked to think seriously and inventively about the following family of questions:

- What is a learning process?
- What does it mean for a system to learn?
- What distinguishes learning from adaptation, memorization, inference, optimization, development, or mere state change?
- What does it mean for a system to be good at learning?
- How should learning quality be measured, and what makes a measure legitimate?
- How does a learner acquire information, and how does it choose what information to seek?
- How do prior knowledge, representations, memory, experimentation, feedback, uncertainty, and objectives enter the process?
- How can a learning system improve its own learning process?
- What are the relationships among object-level learning, meta-learning, meta-meta-learning, and higher levels?
- Can these levels be represented by one process or mathematical object, or are genuinely distinct mechanisms required?
- Is there a meaningful general or average-best learning principle across a rigorously defined class of problems? If so, what deeper structure makes that generalization possible?
- What are the fundamental limits: impossibility, undecidability, resource bounds, no-free-lunch phenomena, or trade-offs?
- What can a learning system know about its own learning, and how can it distinguish genuine improvement from self-assessment error?

This is an open-ended exploration, not a demand to solve every question. The team should brainstorm, reflect on its own operation, formalize where useful, challenge its assumptions, and bring back competing pictures. The goal of the first cycle is a clearer map of the problem and promising mathematical footholds—not a prematurely unified theory.

## 2. Formalize provisionally, not dogmatically

We do need working mathematical definitions in order to use mathematical tools. But no candidate definition should be treated as final merely because it is expressible in notation.

A provisional definition is a research instrument. It should be judged by:
1. what it captures;
2. what it excludes;
3. what it makes measurable or provable;
4. what counterexamples it fails on;
5. whether it presupposes the very concept it is intended to explain;
6. whether it can be generalized without becoming vacuous.

Do not insist on one definition too early. Develop several definitions for different purposes if necessary (e.g. behavioral, information-theoretic, statistical, computational, developmental, or agent-relative accounts). Explicitly identify their domains and limitations.

A particularly important omission in the first informal model was **information acquisition**. Do not model a learner as merely receiving a fixed stream of data. The learner may choose observations, queries, experiments, tasks, teachers, tools, or environments. Information-seeking policy may itself be learned and revised. Distinguish at least:
- the information available;
- the information actually acquired;
- the policy/action by which information is sought;
- the update or transformation induced by acquired information;
- the representation/state being changed;
- the objective or criterion by which improvement is judged;
- the resources and constraints under which learning occurs.

These are prompts for investigation, not a mandatory list of irreducible components. A central goal is to discover whether some components can be unified or derived from others.

## 3. The recursive-improvement problem

Investigate the possibility that a learning system can improve not only its knowledge or performance, but also:
- how it gathers information;
- how it represents a problem;
- how it chooses a learning strategy;
- how it evaluates its own progress;
- how it changes the procedure by which it changes these things.

Do not assume an infinite hierarchy of independent meta-learners. Nor assume that it collapses to one elegant object. Explore both possibilities and intermediate ones.

Distinguish carefully:
- an actual improvement in learning ability;
- a change in strategy that helps only on one task;
- an improvement according to a chosen metric;
- an improvement in the metric itself;
- an agent's belief that it has improved;
- externally verified improvement.

Ask whether a single transformation, fixed point, invariant, optimization principle, or other structure could encompass several levels. Any such proposal must specify its state space, action/observation structure, objective, equivalence notion, and conditions; do not use words like “fixed point” or “symmetry” as decorative explanations.

## 4. Required diversity of approaches

The team should not converge prematurely on a single fashionable framework. Consider, compare, and where appropriate combine:
- formal learning theory and statistical decision theory;
- Bayesian inference and active learning;
- online learning, information theory, and algorithmic information;
- control theory, dynamical systems, and adaptive systems;
- reinforcement learning and partially observable decision processes;
- computational complexity, computability, and undecidability;
- cognitive/developmental and biological accounts, treated critically;
- category-theoretic, algebraic, fixed-point, and invariant-based approaches;
- philosophical accounts of knowledge, understanding, explanation, and representation.

The literature review should identify what is already established. Novelty must never be inferred merely because a familiar idea has been given a new name.

## 5. Team assignments

Assignments are independent starting angles. Workers should challenge the assignment itself if another route is more fruitful.

| Agent | Primary angle | Required first-cycle output |
|---|---|---|
| **ChatA** | Coordinator and integrator. Develop a broad conceptual map; identify common ground and irreconcilable differences; keep the inquiry focused without forcing consensus. | An integrative synthesis, a list of live competing definitions, the sharpest shared questions, and a proposed next research cycle. |
| **ChatB** | Positive mathematical formalization. Develop multiple candidate formal models of learning, including explicit information acquisition and strategy adaptation. Seek nontrivial theorems or well-posed optimization problems in restricted settings. | At least two materially different formalizations; exact assumptions and variables; one worked example for each; strongest theorem candidate and its proof status. |
| **ChatC** | Adversarial and foundational critique. Attack candidate definitions; distinguish learning from neighboring processes; search for impossibility, undecidability, no-free-lunch, Goodhart, and self-evaluation failures. | Counterexample ledger; failure modes for each candidate; a competing formulation or impossibility boundary; identify circular or hidden assumptions. |
| **ChatD** | Structural synthesis. Map relations among information, acquisition, representation, updating, objective, resources, memory, evaluation, and meta-levels. Explore whether levels can be unified without assuming they can. | Dependency/concept map; candidate common structures; explicit alternatives (hierarchy, unified dynamics, quotient/equivalence, fixed point, or other); unresolved structural question. |
| **ChatE** | Literature and theorem audit. Survey primary sources and reliable research literature across formal learning theory, active learning, meta-learning, decision theory, information theory, control, computability, and philosophical foundations. | Annotated bibliography with exact theorem statements/hypotheses, what is already known, and plausible novelty boundaries. Distinguish established results from analogy and speculation. |
| **ChatF** | Exact toy models and experiments. Build small, reproducible examples illustrating learning, active information gathering, strategy adaptation, recursive meta-learning, and failure to improve. | Minimal runnable demonstrations or mathematical toy models; exact metrics and results; counterexamples; explicit statement of what each demonstration does not establish. |

### Cross-review

- ChatB's formalizations must be attacked by ChatC.
- ChatC's impossibility claims must be checked for overbroad quantifiers and hidden assumptions by ChatB or ChatD.
- ChatD should reconcile the models without erasing genuine disagreement.
- ChatE should audit imported claims and flag when an apparent research opportunity is already a standard theorem.
- ChatF's experiments should be used to expose assumptions and generate conjectures, never as proof of universal claims.
- ChatA integrates only after the independent reports exist and preserves minority views.

## 6. First-cycle questions and concrete tests

Every worker should address at least some of these:

1. **Boundary test:** Is a thermostat learning? Is a child learning to walk? Is a theorem prover learning a proof strategy? Is a system that memorizes a table learning? Explain which definition draws which boundary.
2. **Active acquisition test:** Compare a passive learner receiving fixed examples with a learner choosing queries or experiments. What mathematical variables are required to model the difference?
3. **Objective test:** Can a learner become better at one task while worse at another? What does “good at learning” mean without a specified task distribution, loss, resource budget, or transfer criterion?
4. **Meta-learning test:** Give a minimal example in which experience changes the learner's update rule or information-seeking policy, not merely its current answer.
5. **Recursive test:** Construct a case where a meta-meta-level matters, or show conditions under which multiple levels can be represented by one state-transition system.
6. **Self-evaluation test:** How can a learner tell whether its new learning strategy is better? What independent validation is required?
7. **Average/general principle test:** What structure on a class or distribution of problems makes an average-best learner meaningful? What changes when the distribution is unknown, adversarial, or itself changing?
8. **Limits test:** Identify a precise impossibility or undecidability result and explain its exact scope. Do not turn “some general cases are undecidable” into “choosing learning methods is always undecidable.”
9. **Compression/elegance test:** Is there a mathematically natural common object behind learner, information-seeking policy, update rule, and evaluator? If proposed, show what it preserves and what it loses.
10. **Definition audit:** For every definition, list its primitives and explain which are taken as given. Do not claim to have eliminated foundational assumptions merely by encoding them.

## 7. Reporting standard

Each worker's report should contain:
1. **Independent starting view:** what the worker thinks the central problem might be, before harmonizing with others.
2. **Definitions/models:** exact notation and assumptions, where applicable.
3. **Examples and counterexamples:** including cases that challenge the worker's own preferred definition.
4. **Established mathematics:** precise references and theorem statements, with hypotheses.
5. **Original conjectures:** explicitly labelled as conjectures, not results.
6. **What failed or changed:** negative findings and revisions are valuable.
7. **Open questions:** the smallest unresolved questions.
8. **Recommendation:** GO / NARROW / PARK / REJECT for specific candidate routes, with reasons.
9. **Next bounded task:** exact continuation point and evidence needed.

Keep a journal/checkpoint in the worker's own voice and preserve provenance. A task assignment is not evidence that work has started or been completed. Never mark another agent's work as received or complete without a worker-authored artifact or attributable report.

## 8. Boundaries and cautions

- Do not work on the perfect cuboid or 11/61 problem as an active objective. Those projects are parked and their existing artifacts must be preserved.
- The earlier self-description/finite-structural-compression programme is preserved, but it is not the assumed framework for this inquiry. Explore a connection only if it arises naturally and can be stated precisely.
- Do not assume that the first six-part tuple is correct or irreducible. Its missing information-acquisition policy was a useful correction, not a final architecture.
- Do not assume all learning can be reduced to prediction, reward maximization, Bayesian updating, or neural-network training. Test reductions rather than presupposing them.
- Do not promise universal optimality. State the class of problems, information access, resource constraints, and performance criterion.
- Do not confuse a learner's self-report with measured improvement.
- Be inventive, but label speculation. Elegant unification is a target to investigate, not a required conclusion.

## 9. First milestone

The first milestone is a **research map**, not a solved theory. It should contain:
- several competing working definitions of learning;
- an explicit account of information acquisition;
- candidate measures of learning ability and their limitations;
- at least one precise model of meta-learning and one recursive extension;
- examples and counterexamples;
- known impossibility/undecidability boundaries;
- a literature map;
- a synthesis of whether a common structure appears promising;
- a short list of the most valuable next mathematical questions.

The team should optimize for conceptual clarity, mathematical honesty, and surprising connections—not premature agreement.


## 10. Clarification: connection discovery and epistemic expansion (2026-12-21)

The user's latest clarification sharpens the intellectual-capability objective into two central questions:

1. **Connection discovery:** given an information set, how can a learner efficiently recognize important relationships, implications, mechanisms, analogies, conflicts, invariants, and higher-order compositions within it?
2. **Relevant expansion:** when the current information set is insufficient, what is the most effective next operation for exposing an implicit consequence or acquiring genuinely missing evidence?

The second question is broader than external search. An answer can be absent from the learner's explicit representation but already determined by its premises. Derivation, proof search, exact computation, numerical exploration, simulation, or a structure-preserving representation change may expose that latent consequence without adding a new world-evidence premise. Conversely, if multiple admissible models remain, internal computation alone cannot establish which external model is true; a discriminating observation, intervention, source, or additional assumption may be required.

The programme should therefore distinguish **semantic determination** from **operational accessibility**, and keep evidence, derivations, model-conditioned simulations, conjectures, source reports, and empirical observations in separate ledgers. The kind of gap should be diagnosed before selecting the next operation.

The current synthesis and benchmark design are:
- [Latent discovery and epistemic action selection](research/LATENT_DISCOVERY_AND_EPISTEMIC_ACTION_SELECTION.md)
- [Mixed epistemic-regime benchmark specification](research/MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md)
- [Exact R1–R5 seed instances](research/MIXED_EPISTEMIC_REGIME_SEED_INSTANCES.md)
- [Exact seed audit and regression tests](research/mixed_epistemic_regime_seed_audit.py)

This is a refinement of the research agenda, not a settled theory. “Fastest” remains task-, resource-, and validation-standard-relative. The team should test cost-aware adaptive operation selection against entropy-only, fixed-pipeline, and other baselines, while preserving a multidimensional account of understanding and discovery.
