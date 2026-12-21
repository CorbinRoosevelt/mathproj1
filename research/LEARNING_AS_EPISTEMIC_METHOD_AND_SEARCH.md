# Learning as the development of epistemic methods

**Status:** research extension to the consolidated interpretation, 2026-12-21.  
**Role:** expands the learner's retained dispositions to include the methods by which it investigates, connects, evaluates, and generates knowledge.  
**Claim level:** conceptual synthesis and formal modelling proposal; not a universal theorem or claim of novelty.

## 1. The missing dimension: learning changes how the learner learns

A learner does not merely accumulate answers about a domain. Across experience, it can also acquire and refine methods for:
- locating relevant information and choosing where to search next;
- deciding which sources, observations, and instruments deserve trust;
- linking separate facts, models, observations, and concepts;
- detecting contradiction, redundancy, missing premises, and unsupported inference;
- recognizing when a line of inquiry is unlikely to pay off;
- generating candidate explanations, conjectures, analogies, abstractions, and experiments;
- designing discriminating tests and counterexamples;
- allocating attention, time, computation, and other scarce resources;
- deciding when to continue, change direction, or stop.

These are not optional decorations on an otherwise complete account of learning. They are dispositions that govern the learner's future access to evidence and its ability to turn evidence into understanding. They therefore belong inside the retained state in the consolidated definition.

The stronger interpretation is:

> **Learning changes both what a learner can bring to an inquiry and how it conducts inquiry.**

A learner may improve its object-level model while its search procedure remains fixed. It may also improve its search and reasoning methods before it has acquired much new domain knowledge. Rich learning couples these two changes.

## 2. Two coupled state components

Represent the learner's retained state as
[
m_t=(x_t,\eta_t),
]
where:
- (x_t) is its object-level informational state: beliefs, concepts, examples, models, skills, records, and domain-specific representations;
- (eta_t) is its epistemic-method state: search policies, source-evaluation rules, relational structures, hypothesis-generation procedures, stopping rules, test-design strategies, and resource-allocation policies.

This is a functional distinction, not a claim that the components must be stored separately. In a neural network, biological learner, or distributed system, the two may be deeply entangled. The split is useful because it asks two different questions: *what has the learner come to represent?* and *what has it learned to do in order to find out more?*

An inquiry step can be represented as
[
a_tsimmu_{eta_t}(cdotmid x_t,c_t),qquad
e_{t+1}sim K(cdotmid h_t,a_t),
]
[
(x_{t+1},eta_{t+1})
sim Q(cdotmid x_t,eta_t,a_t,e_{t+1}).
]
Here (a_t) may be a search query, source choice, experiment, comparison, attempted proof, request for help, hypothesis test, or decision to stop. The experience (e_{t+1}) includes not only positive findings but also null results, failed searches, contradictions, tool errors, and the cost of obtaining evidence.

The method state (eta_t) influences which experience is encountered; the experience then changes both (x_t) and (eta_t). Thus the learner partly shapes the data from which it learns how to learn. This policy-dependent feedback is central, not a nuisance to be abstracted away.

## 3. A functional decomposition of epistemic method

For analysis, decompose (eta) into interacting capabilities. They need not be independent modules.

### 3.1 Search and acquisition

A search method maps the current question, state, and resource budget to a distribution over information-acquisition actions. It should learn:
- how to translate an unclear question into searchable subquestions;
- which sources or tools are likely to contain relevant evidence;
- which query reformulations broaden, narrow, or redirect a search;
- when independent sources are needed;
- how to notice that the current search channel has low expected yield.

Search skill is not simply issuing more queries. It is selecting queries whose possible outcomes are expected to change the learner's beliefs, plans, or next inquiry in useful ways.

### 3.2 Linking and integration

A linking method constructs and revises relations among pieces of information. Relations may include implication, analogy, causal dependence, shared mechanism, contradiction, specialization, generalization, common source, or mere correlation.

The learner should not collapse all associations into evidence. A useful relational representation records:
- what is connected;
- the type and direction of the connection;
- the evidence or derivation supporting it;
- assumptions and scope conditions;
- confidence and provenance;
- known counterexamples or competing links.

The method itself improves when experience teaches the learner which kinds of links are productive, invalid, or too weak to support a conclusion.

### 3.3 Dead-end recognition and stopping

A failed attempt is informative only if the learner can update what it should do next. Dead-end recognition includes distinguishing:
- a locally failed tactic from a globally impossible goal;
- an unproductive query from evidence that the target is absent;
- a blocked proof route from a false theorem;
- a low-yield path from a path that needs one missing lemma;
- a genuinely exhausted search space from an inadequately explored one.

A rationalized stopping rule can compare the expected value of continuing with its marginal cost:
[
\operatorname{EVSI}(a\mid h)
=\mathbb E[U\mid h,\text{result of }a]-U\mid h,
]
with the continuation decision depending on expected value of sample information, resource cost, opportunity cost, and the value of preserving alternative routes. This is a modelling template, not a claim that all learners explicitly calculate EVSI.

A crucial safeguard: *failure to find* is not *proof of nonexistence*. Dead-end detection must learn calibrated reasons for stopping, not merely become quicker to abandon difficult questions.

### 3.4 Idea and hypothesis generation

New ideas can arise through operations such as:
- recombining known components;
- transferring a structure from one domain to another;
- changing representation or level of abstraction;
- relaxing, strengthening, or replacing an assumption;
- searching for invariants and symmetries;
- constructing an extreme case or counterexample;
- asking what observation would distinguish competing explanations;
- identifying a missing intermediate object or lemma.

Generation and validation are distinct. A method that produces many conjectures but cannot rank or test them may reduce inquiry quality. A useful idea-generation policy proposes candidates; a companion evaluation policy tests consistency, explanatory reach, novelty relative to the current model, and resource cost.

The theory should not define creativity as unexplained novelty. It can model the production of candidate structures and their subsequent evaluation while leaving open whether that captures every sense of creativity.

### 3.5 Evaluation, calibration, and resource allocation

The learner needs methods for estimating:
- source reliability and dependence;
- evidential strength;
- uncertainty in its own conclusions;
- probability that a proposed test will discriminate hypotheses;
- expected progress and cost of competing routes;
- whether an apparent success is robust or benchmark-specific.

These methods can themselves be miscalibrated and must be subject to experience and external checks. A learner can become more efficient at pursuing the wrong objective; method improvement is not automatically epistemic virtue.

## 4. Recursive structure: methods are themselves learned objects

The object/method split can be iterated. The learner may learn how to improve its search policy, and may then learn how to evaluate the process by which it improves search. A hierarchy is possible:
[
x^{(0)}=\text{domain representations},quad
x^{(1)}=\text{methods for changing }x^{(0)},quad
x^{(2)}=\text{methods for changing }x^{(1)},\ldots
]
But this hierarchy is a description of functional dependence, not a requirement for an infinite stack of explicit meta-learners. All levels may be encoded in one augmented state and one update process.

A finite program can implement an unbounded sequence of meta-level changes; conversely, naming infinitely many levels does not establish that the learner has useful recursive improvement. The substantive question is whether experience changes a method that changes the distribution of future inquiries and their outcomes.

## 5. The right test family must include future inquiry

The consolidated definition tests whether an experience-conditioned state change alters possible future interactions. For this extension, the test family must include not only task responses but also future inquiry behavior.

A test may observe:
- which query or experiment is selected;
- which source is trusted or rejected;
- which facts are linked and with what justification;
- whether a contradiction is detected;
- whether a failed route is abandoned, repaired, or revisited;
- which hypotheses are generated;
- which counterexample or experiment is designed;
- how resources are allocated;
- what the learner concludes after the resulting evidence.

Let (\mathcal T_{\mathrm{inq}}) denote such inquiry protocols. Two method states are equivalent only if they induce the same observable inquiry-trace laws under the declared tests (or, for a task-specific quotient, the same explicitly selected evaluation laws). A change in internal method that cannot affect any admissible future inquiry is not behaviorally effective under that test family.

This sharpens an earlier point: future-interaction distinguishability must include *the process of seeking and creating evidence*, not only the learner's final answer.

## 6. What should count as improvement in learning methods?

There is no task-free scalar called “better at learning.” Evaluate a method profile across a declared family of inquiry problems and resource budgets. Candidate dimensions include:
- expected information gain or uncertainty reduction, where appropriate;
- discovery rate of relevant, independently validated information;
- quality and calibration of source selection;
- correctness and usefulness of cross-information links;
- rate of detecting contradictions and invalid inferences;
- false-abandonment and wasted-continuation rates;
- quality, diversity, and testability of generated hypotheses;
- expected time, computation, queries, and external assistance;
- transfer to new domains and robustness to misleading evidence.

These metrics can conflict. Faster stopping may reduce waste but increase false abandonment. More exploratory search may discover rare insights but consume more resources. More aggressive analogy may generate useful hypotheses and more false leads. Report a vector or Pareto frontier before selecting a scalar objective.

The evaluation protocol must guard against adaptive overfitting: if the learner repeatedly chooses queries or hypotheses based on a benchmark, evaluating on that same reused benchmark can reward exploitation of the evaluator rather than transferable inquiry skill. Use fresh tasks, held-out environments, or explicit sequential-testing corrections as appropriate.

## 7. Minimal examples

1. **More facts, same method:** experience adds a correct fact to (x_t), but search, integration, and stopping policies remain fixed. This is object-level learning, not demonstrated learning-to-learn.
2. **Better search, same domain answer:** a failed search teaches the learner to use a more discriminating query on future problems. The current domain conclusion may not change, but (eta_t) does and future inquiry traces differ. This is method-level learning.
3. **Linking improvement:** a counterexample teaches the learner to distinguish implication from correlation. Future reasoning avoids a class of invalid inferences.
4. **Dead-end calibration:** repeated independent evidence shows a particular route has low yield. The learner reallocates resources, but preserves the route if a specific missing condition could make it productive.
5. **Idea generation:** a structural analogy suggests a conjecture. It becomes a useful discovery only after tests support it; the analogy alone is not evidence.
6. **Bad meta-learning:** a learner becomes very good at finding patterns in a repeatedly reused benchmark, then fails on fresh tasks. Its method changed and thus it learned, but the change was not robust improvement.

## 8. Revised consolidated interpretation

The original core remains useful, but “dispositions” should be read broadly enough to include inquiry methods. A more explicit statement is:

> **Learning is a causally experience-dependent change in a learner's retained informational and epistemic-method dispositions that changes how it can interpret, seek, connect, test, generate, and use information in future interactions.**

This does not require every learner to possess every listed capability at every stage. It says that the *capacity to acquire and refine such capabilities* is part of the richer target theory of learning. Passive acquisition remains possible; active search and self-directed inquiry are additional dimensions. Learning may still be mistaken, harmful, or locally inefficient.

## 9. Research consequences and next tests

1. **Causal separation:** construct paired models in which experience changes object knowledge but not inquiry policy, and models in which it changes inquiry policy but not the current answer. Identify interventions that separate both effects.
2. **Search-policy learning:** use a finite hidden-information environment where query costs and informativeness vary; compare fixed, experience-adaptive, and meta-adaptive search policies.
3. **Dead-end calibration:** create environments with traps, temporarily blocked routes, and genuinely impossible branches. Measure false abandonment separately from wasted continuation.
4. **Relational learning:** use a finite fact graph with typed relations, noisy candidate edges, and held-out inference tasks. Test whether experience improves both edge selection and calibrated use of links.
5. **Idea generation:** specify a bounded hypothesis grammar and a verifier; compare proposal diversity, validation rate, and resource cost without treating raw novelty as success.
6. **Recursive control:** study when updating the method policy improves future inquiry over a declared task distribution, and when policy-dependent data or evaluator reuse reverses the result.

**Immediate priority:** build one exact finite inquiry environment that jointly exposes query selection, relational integration, hypothesis generation, dead-end detection, and resource allocation. Keep object-level state and method-level state separately observable in the model so the effects can be identified rather than inferred from a single aggregate score.

## 10. Scope and cautions

This extension is a research direction, not a completed theory of intelligence, creativity, understanding, or scientific discovery. The capability list is intentionally open-ended. The invariant is not that every learner uses the same search algorithm or idea-generation heuristic. It is that a sufficiently rich learner can retain and refine methods that govern its own future information-seeking and reasoning, and that these changes can be tested through their future inquiry consequences.

Do not equate:
- search activity with useful information acquisition;
- association with justified linkage;
- failure with proof of impossibility;
- novelty with truth or value;
- speed with efficiency unless quality is held fixed;
- benchmark performance with transferable inquiry skill;
- recursive method change with guaranteed self-improvement.


## 11. Evidence-process memory: learning to evaluate one's own inquiry

The exact inquiry studies show that search-method learning is vulnerable to a self-reference problem: the current method determines which evidence the learner sees, and that selected evidence is then used to update the method. If the learner forgets how it selected observations, it may mistake its own sampling pattern for a property of the world.

A robust epistemic-method state should therefore include (or be paired with) an auditable evidence-process record. Depending on the setting, this may be a compressed sufficient statistic rather than a literal transcript. Useful fields include:
- decision-time context and available queries;
- selected query and its selection propensity;
- observed result, including null, blocked, exhausted, contradictory, and unresolved outcomes;
- source provenance and the reasoning path used to connect information;
- explicit distinction between a deliberate stop, a failed search, an unobserved outcome, and external censoring;
- costs, time/resource use, and the policy version that selected the query.

This record is not merely administrative. It is part of the information needed to tell whether a method change actually improved inquiry.

### 11.1 Why policy propensities matter

The finite two-stratum counterexample gives a population route prevalence (1/2) but a selected-sample prevalence (41/50). A learner that pools its selected observations can choose the wrong global search method. With known positive randomized propensities, inverse-propensity weighting recovers the population prevalence in expectation; with zero propensity in a stratum, that stratum's rate is not identified from selected observations.

For sequential methods, the target/behavior likelihood ratio is a product over history-dependent actions:
[
W_H=\prod_{t=1}^{H}\frac{\pi_t(A_t\mid H_t)}{b_t(A_t\mid H_t)}.
]
This standard identity requires consistency, sequential exchangeability, positivity, an appropriate invariant environment kernel, and correctly logged or estimated behavior probabilities. It is not automatically valid if histories omit confounders or if the learner changes the task-generating process in unmodelled ways.

### 11.2 Stopping, failure, and censoring must be represented separately

The learner's method state should not use a single generic "no result" label. At minimum, distinguish:
- `STOP`: the policy intentionally ended the inquiry;
- `BLOCKED`: the route may work after a prerequisite;
- `EXHAUSTED`: the route is believed impossible within a declared search space;
- `FAILED`: the attempt did not produce the intended evidence, but the reason may be unresolved;
- `CENSORED`: an outcome/record was not observed;
- `UNRESOLVED`: available evidence does not justify a stronger classification.

A deliberate stop is an action and belongs in the policy path. Censoring requires a separate observation model. Under known conditionally independent observation probability (g(H,A)>0), inverse-observation weighting can recover an outcome mean in expectation. With informative unlogged censoring, different latent outcome distributions can produce the same observed data; the quantity is not identified without further assumptions or design.

### 11.3 Updated layered capability profile

The method-learning profile should include at least:
1. **Search competence:** expected relevance/information per resource unit.
2. **Integration competence:** justified links, provenance preservation, contradiction handling.
3. **Hypothesis competence:** candidate generation, diversity, testability, and calibration.
4. **Stopping competence:** false abandonment, wasted continuation, and uncertainty calibration.
5. **Evaluation competence:** ability to assess alternative inquiry policies under selection and missingness.
6. **Record/audit competence:** ability to preserve the information needed for valid future self-evaluation.
7. **Transfer competence:** stability under new task strata, shifted distributions, and changed query costs.

This remains a vector-valued profile. No universal scalar weighting is assumed.

## 12. Revised research target

The next useful benchmark should make the learner choose queries sequentially, with its state updated after every result. It should log propensities, stopping actions, typed failures, censoring indicators, provenance, and costs. Evaluation should include a randomized exploration arm or another defensible identification strategy, plus held-out task strata.

The key test is not merely whether the learner chooses a better next query. It is whether it can explain, with valid evidence, why the query policy is better, detect when its own sampling invalidates its estimate, and preserve the distinctions needed to revise the method again.
