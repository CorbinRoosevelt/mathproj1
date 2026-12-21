# Latent Discovery and Epistemic Action Selection

**Status:** coordinator research synthesis and testable framework. These distinctions are working hypotheses, not a universal theorem about the fastest learner.

## 1. The two questions, with the nesting made explicit

The primary question is:

> Given a body of information, how can a learner discover important relationships, consequences, and explanatory structure within it as efficiently as possible?

The companion question is:

> When the current body of information is insufficient, what is the most effective way to extend or interrogate it?

The second question is not simply “where should I search for another fact?” Information may be absent from the learner's *explicit representation* while already being implicit in the system described. A numerical experiment, symbolic calculation, proof search, simulation, or change of representation can expose such a consequence. In that case the learner has expanded what it can explicitly use without adding a new premise about the world.

The questions overlap, but are not identical. The first concerns discovery of structure and consequences; the second concerns choosing operations that make a relevant consequence accessible or supply genuinely missing evidence. External acquisition is one branch of the second question, not its whole meaning.

A useful umbrella is **epistemic expansion**: a change that improves what a learner can validly represent, derive, distinguish, explain, or do. It can occur without new world evidence, through new evidence, or through a better method for finding and testing relations.

## 2. Do not collapse different meanings of “missing”

At minimum, distinguish:

1. **Unnoticed or unrepresented:** information is already explicit in sources, but has not been extracted, normalized, indexed, or linked.
2. **Implicit but not yet derived:** a claim follows from current premises and rules, but the learner has not found or computed the consequence.
3. **Computationally inaccessible:** the consequence is determined by the current formal state, but the available method, representation, or resource budget has not made it feasible to obtain.
4. **Underdetermined by current evidence:** multiple admissible possibilities remain; no sound derivation from current information can choose among them.
5. **Outside the current model or vocabulary:** the current hypothesis space or representation omits a relevant possibility, variable, mechanism, or relation type.
6. **External to the current evidence:** the answer depends on an observation, source, measurement, or fact not yet acquired.
7. **Ill-posed or inconsistent:** the target is ambiguous, assumptions conflict, or current constraints have no model.

These categories can overlap. A question may be underdetermined *and* the current model may be incomplete. A fact can be implicit in a source but inaccessible because the source is unstructured. A target may look underdetermined only because a useful invariant has not yet been represented.

### 2.1 Prefer orthogonal diagnostic axes to one forced label

The list above is a catalogue of failure/gap modes, not a mutually exclusive partition. A more rigorous diagnostic records several axes separately:

- **Semantic determination:** entailed, refuted, underdetermined, or inconsistent relative to the declared premises and model family.
- **Operational accessibility:** explicit, unextracted, uncomputed, computationally inaccessible under the current budget, or hidden by the current representation.
- **Evidence provenance:** premise/source, formal derivation, exact computation, model simulation, empirical observation/intervention, or unverified conjecture.
- **Model adequacy:** stipulated complete for the task, known incomplete, or unknown/inadequately justified.
- **Decision relevance:** whether resolving the target can change a declared downstream decision or capability objective.

For example, a proposition can be *underdetermined* semantically, *hidden by representation* operationally, and supported only by a *noisy observation* evidentially. Keeping these axes separate prevents the learner from treating “not yet derived” as “not yet observed,” or “simulated” as “empirically supported.”

The diagnostic question is not merely “what information should I add?” but:

> What prevents this target from being established: extraction, derivation, computational access, representation, model coverage, evidence, or a coherent question?

## 3. Separate semantic determination from the learner's access to it

Let \(E\) denote explicit evidence and assumptions, and let \(\mathcal M(E)\) be the models admitted by them. For a proposition \(q\):

- **Entailed relative to the model class:** every \(m\in\mathcal M(E)\) satisfies \(q\).
- **Refuted relative to the model class:** every admissible \(m\) satisfies \(\neg q\).
- **Underdetermined:** some admissible models satisfy \(q\), and others satisfy \(\neg q\).
- **Inconsistent:** \(\mathcal M(E)=\varnothing\).

This is always relative to declared assumptions and model class. If \(\mathcal M(E)\) omits the true mechanism, entailment inside that class does not establish truth about the external system. A closed candidate set is a substantive assumption, not a harmless implementation detail.

Now distinguish semantic status from operational state. The learner may not have derived an entailed proposition; may have generated an unverified candidate; may have simulated a consequence under one model; or may have received a noisy report. These are different statuses and must not be recorded as interchangeable “known facts.”

A useful state decomposition is:

- \(E\): evidence and premises, with provenance and scope;
- \(\mathcal M\): currently considered models consistent with \(E\);
- \(K\): propositions and derivations the learner can currently access and justify;
- \(R\): representations, abstractions, variables, and relation vocabularies;
- \(P\): model-conditioned predictions and simulation results;
- \(H\): conjectures and candidate explanations, including rejected candidates;
- \(B\): remaining time, computation, money, query, and intervention budget.

The distinction between \(\mathcal M\) and \(K\) is central. A computation can change \(K\) while leaving \(E\) and \(\mathcal M\) unchanged. A real observation can change \(E\) and therefore shrink or reweight \(\mathcal M\). Hypothesis generation can enlarge \(H\) or the considered model family without providing evidence for the new candidates.

## 4. A taxonomy of epistemic operations

| Operation | What it can validly do | What it does not establish by itself |
|---|---|---|
| Extraction and normalization | Make explicit source content accessible and comparable | That extracted claims are true |
| Deduction / symbolic derivation | Derive consequences entailed by premises and rules | That the premises or model describe the world correctly |
| Proof search / model checking | Find a proof, counterexample, or exhaustive finite certificate within a formal system | A result outside the formal system's assumptions or checked scope |
| Representation change | Expose invariants, symmetries, decompositions, coordinates, or relations hidden by the current encoding | New empirical evidence; an abstracting or lossy map must record what it discards |
| Exact computation / enumeration | Calculate finite consequences or find finite counterexamples | A general theorem from finite search unless completeness is proved |
| Numerical exploration | Reveal patterns, candidate laws, sensitive regimes, and counterexamples in a specified model | A proof, or validation of the model against the real system |
| Simulation | Calculate what a specified model predicts under chosen conditions | Which model is true, unless paired with independent evidence |
| Hypothesis generation / abduction | Propose mechanisms or explanations compatible with observations | That the proposed explanation is true or uniquely supported |
| Measurement / intervention | Acquire observations about the system; under suitable designs, discriminate causal models | Causality without identification assumptions, controls, and measurement validity |
| External retrieval / literature search | Acquire reports, definitions, data, prior results, and provenance from outside current evidence | Reliability, completeness, relevance, or correctness of the source |
| Adversarial testing | Seek counterexamples, alternative explanations, scope failures, and falsifying observations | That failure to find a counterexample proves universal validity |
| Meta-reasoning | Choose the next operation, allocate resources, and decide when to stop | Optimality without a specified action space, cost model, and objective |

### 4.1 Simulation is not intervention

A simulation computes consequences *inside* a chosen model. If two candidate models predict different outputs, running both simulations tells us what they predict; it does not tell us which model governs the external system. An intervention or measurement can discriminate them if the observation process is sufficiently reliable and the hypotheses make different predictions for the chosen intervention.

### 4.2 Numerical discovery is not mathematical proof

Numerical exploration can locate likely invariants, suggest conjectures, identify parameter regimes, and produce counterexamples. A finite numerical search can prove a finite statement when the search is exhaustive and exact. It does not prove an unrestricted universal claim merely because many cases were checked.

### 4.3 External search is not the default for every unknown

A web search is appropriate when the target depends on external literature, current facts, source provenance, or data not entailed by current premises. It is wasteful when the answer is already derivable, and it can mislead when the true need is a discriminating experiment, a better representation, or a precise definition of the question.

## 5. Diagnose before acquiring

A proposed operational loop:

1. **State the target.** Define the proposition, relation, explanation, or capability to be improved. Specify scope and downstream use.
2. **Audit the current state.** Identify premises, assumptions, provenance, model coverage, representation, known consequences, and unresolved claims.
3. **Classify the gap.** Is the target explicit-but-unnoticed, entailed-but-undiagnosed, computationally inaccessible, representation-hidden, underdetermined, outside the model, external, or ill-posed?
4. **Generate competing possibilities.** Where underdetermined, state at least two models or explanations that fit current evidence. Do not confuse one imagined explanation with the full hypothesis space.
5. **Find a discriminating operation.** Ask what derivation, representation, calculation, simulation, intervention, or source query would separate the live possibilities or expose the latent consequence.
6. **Choose the least costly valid operation.** Prefer an operation that can resolve the diagnosed gap, not merely one that is easy or returns much irrelevant information.
7. **Execute with provenance.** Record assumptions, code/version, query, observation process, source, uncertainty, cost, and scope.
8. **Update the right state component.** A derivation updates accessible justified knowledge \(K\); an experiment updates evidence \(E\); a simulation updates model-conditioned predictions \(P\); a conjecture enters \(H\); a representation change updates \(R\).
9. **Validate and revise.** Seek independent consequences, counterexamples, model misspecification, and alternative explanations. Revisit the classification if the result exposes an omitted variable or model.
10. **Stop or continue deliberately.** Stop when the target is resolved to the required standard, when no available operation has sufficient expected value under budget, or when remaining uncertainty is explicitly irreducible under current evidence and model.

The loop is recursive: a new representation can reveal a new connection; a connection can expose an underdetermined premise; an experiment can invalidate the representation; a counterexample can generate a better hypothesis.

## 6. What should “fastest” mean?

There is no universal fastest operation. Speed depends on target, model class, tools, error costs, resource constraints, and what counts as success.

For decision problems, rational metareasoning offers a natural starting point. Let \(V(S)\) be the value of the best available downstream decision from state \(S\), and let an epistemic action \(a\) have possible outcomes \(y\), cost \(c(a)\), and updated state \(S_{a,y}\). A one-step value-of-computation/information expression is

\[
\operatorname{VOC}(a\mid S)
=
\mathbb E_{y\mid S,a}[V(S_{a,y})]
-
V(S)
-
c(a).
\]

This is useful when downstream utility and the action set are explicit. It is not a complete measure of intellectual discovery: a new concept, theorem, explanation, or transfer may be valuable before a concrete decision is available.

For a finite remaining budget \(b\), a sequential policy can be represented by the Bellman recursion

\[
V_b(S)=\max\left\{
U_{\mathrm{stop}}(S),\
\max_{\substack{a\in\mathcal A(S)\\c(a)\le b}}
\sum_y \Pr(y\mid S,a)\,
V_{b-c(a)}\!\left(T(S,a,y)\right)
\right\},
\]

where \(T\) is the action-specific state update and the stop value records the value of acting or reporting the current unresolved status. The boundary condition is \(V_0(S)=U_{\mathrm{stop}}(S)\); if no operation is feasible within the remaining budget, the policy stops. This is a restricted dynamic-programming formulation, not a universal theory of discovery. It requires a sufficiently Markov state, a specified outcome model, and a declared terminal utility. Computation actions, simulations, interventions, and retrieval must use different transition/update contracts. If the outcome model or objective is itself uncertain, that uncertainty must be represented rather than silently treated as known.

The recursion makes a key limitation of one-step VOC explicit: an action can be valuable because it enables a later, more discriminating operation, even when its immediate expected gain is small or zero. Conversely, a high-information action can be wasteful if it does not improve any future operation or target.

For open-ended discovery, retain a vector of outcomes rather than forcing one scalar:

- validated important relations discovered;
- novel consequences derived;
- explanatory coverage and compression without lost exceptions;
- uncertainty correctly resolved or correctly preserved;
- new hypotheses that survive discriminating tests;
- transfer to new domains or representations;
- practical diagnosis and intervention value;
- calibration, provenance, and robustness;
- resource use and opportunity cost.

A scalar objective may be introduced for a specific experiment or application, with weights declared in advance. It must not be mistaken for a universal definition of understanding.

The operational optimization is often better stated as a constrained problem:

\[
\min_{\pi}\ \mathbb E[\operatorname{Cost}(\pi)]
\quad\text{subject to}\quad
\Pr(\text{validated target achieved by }\pi)\ge 1-\delta,
\]

or as maximizing a declared capability profile under a fixed budget. The policy \(\pi\) may be adaptive: the next operation depends on the result of the previous one.

The value of an action also depends on future actions it enables. A cheap computation may have little immediate value but make a later experiment much more discriminating. Therefore a myopic “largest immediate information gain per second” rule is not generally optimal.

## 7. Why raw information gain is not enough

Entropy reduction is one useful statistic, not a universal objective. A query can reveal many bits about a nuisance variable and have no bearing on the target relation or decision. Another query can reveal one bit that completely resolves the consequential uncertainty.

An exact counterexample is implemented in research/epistemic_action_selection.py:

- The hidden state is \((\theta,z)\), with \(\theta\) a fair decision-relevant bit and \(z\) an independent uniform four-valued nuisance variable.
- The downstream decision is to guess \(\theta\), with reward 1 for a correct guess and 0 otherwise.
- Query A reveals \(\theta\): one bit of information and a gross decision-value gain of \(1/2\).
- Query B reveals \(z\): two bits of information and zero decision-value gain.
- With costs \(c_A=1/5\) and \(c_B=1/100\), A has net value \(3/10\), while B has net value \(-1/100\).

Thus maximizing raw information gain selects B, while maximizing cost-adjusted decision value selects A. This is a small counterexample, not a general query-selection theorem. It shows why information gain must be conditioned on the target, not treated as the target itself.

## 8. A benchmark programme that separates the operations

The first controlled design is specified in research/MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md. It is a specification only; implementation and empirical validation remain outstanding.

The existing finite epistemic-inquiry benchmark is a useful narrow environment for query costs, route probing, relation verification, provenance, policy adaptation, and censoring. It does **not** yet measure broad conceptual reframing, proof discovery, simulation-versus-world distinctions, or external retrieval. A broader benchmark should add controlled task families without pretending that one finite suite captures all intellectual ability.

| Task family | Hidden structure / challenge | Valid success condition |
|---|---|---|
| Extraction | Important claim is present but unindexed or fragmented across sources | Correctly extract it with provenance and scope |
| Latent deduction | Target follows from current premises | Derive it with a valid proof or checkable certificate, without adding evidence |
| Representation search | A useful invariant or relation is obscured by supplied coordinates/categories | Find a structure-preserving representation and verify the mapping |
| Exact computational discovery | Finite search can reveal a conjecture or counterexample | Return exact result and establish search completeness where claimed |
| Numerical exploration | A model has a hidden regularity or boundary regime | Generate a conjecture with tested scope; do not label it proved |
| Simulation audit | Several models make different conditional predictions | Report model-conditioned outputs without claiming the simulation validates a model |
| Active experiment | Candidate models disagree on interventions or observations | Choose a discriminating action and update only from its valid observation |
| External retrieval | A necessary premise or source is outside current evidence | Retrieve the correct item, verify source quality, and preserve provenance |
| Abductive generation | Observations admit several possible explanations | Generate nonredundant candidates and distinguish plausibility from confirmation |
| Adversarial validation | A proposed relation may fail at a boundary or under a rival mechanism | Find counterexamples or establish the tested scope |
| Mixed adaptive inquiry | The right next operation changes after each result | Reach a validated target at lower total cost without epistemic-status errors |

### Baselines

Compare exhaustive pairwise comparison, lexical/semantic similarity retrieval, typed relational indexing, fixed operation order, random operation selection, uncertainty-only query selection, raw information-gain selection, target/value-of-information selection, cost-aware adaptive metareasoning, and an oracle policy that knows the task's hidden structure (upper bound only).

### Metrics

Report more than one score:

- time/cost to first important validated connection;
- precision and recall of validated relations;
- number and quality of novel consequences;
- false-link and false-certainty rates;
- correct distinction among entailed, refuted, underdetermined, simulated, conjectured, and externally supported claims;
- counterexample discovery and scope accuracy;
- transfer to held-out representations/domains;
- provenance completeness and source reliability;
- total resource use and opportunity cost;
- performance under misspecified models, irrelevant high-entropy facts, censoring, and distribution shift.

Use exact finite ground truth where possible, and separate the benchmark designer's hidden truth from the learner's admitted model class. A learner should receive credit for correctly saying “underdetermined” when the benchmark does not supply enough evidence.

## 9. Failure modes to test explicitly

1. **Premature closure:** the learner treats its current hypothesis set as exhaustive without justification.
2. **Simulation realism error:** it treats a model's output as evidence that the real system behaves that way.
3. **Numerical overclaim:** it promotes finite numerical agreement to a universal theorem.
4. **Search substitution:** it browses for a result that is already derivable, or performs internal derivation when an external fact is necessary.
5. **Abductive overconfidence:** it mistakes a coherent explanation for a uniquely supported explanation.
6. **Entropy distraction:** it maximizes uncertainty reduction about variables irrelevant to the target.
7. **Representation lock-in:** it searches only within the supplied vocabulary or coordinate system.
8. **False negative from censoring:** it treats an unobserved result as a negative observation.
9. **Unlogged selection:** it ignores that the policy choosing observations changes which evidence becomes visible.
10. **Cost omission:** it reports a method as better while hiding query, compute, verification, or delay costs.
11. **Metric capture:** it optimizes a benchmark or self-score that does not represent the target capability.
12. **No stopping rule:** it continues acquiring information after the target is resolved or the marginal value is negative.

## 10. Relationship to established work and novelty boundary

This framework connects mature areas rather than claiming to invent them:

- **Rational metareasoning** studies how a bounded reasoner should choose computations by their expected effect on downstream action and their cost. Russell and Wefald's *Principles of Metareasoning* (1991) is foundational.
- **Value of information / experimental design** studies the value of acquiring observations before acting. It is relevant to measurement and intervention, but internal computation and representational change need separate treatment.
- **Active learning** studies how to choose data/query points to improve learning efficiency under a specified task, oracle, and cost model. It is a special case of the wider operation-selection problem.
- **Abductive reasoning** studies the generation and evaluation of explanatory hypotheses. It is crucial for discovering candidate mechanisms but must be separated from evidential confirmation.
- **Scientific discovery and computational discovery** study the generation of hypotheses, laws, invariants, and experiments. Their evaluation must distinguish conjecture generation from proof and empirical support.
- **Representation learning and structural mathematics** study how a change of variables, abstraction, invariant, or formal language can expose relations difficult to see in the original encoding.

The proposed synthesis is to place deduction, representation search, computation, simulation, intervention, retrieval, abduction, and adversarial validation inside one **typed adaptive action space**, while preserving the different validity conditions of each action. The claim that this unified view yields a more efficient general learner is a research hypothesis. It needs controlled comparisons and may fail to admit a single useful objective.

Selected references:

1. Stuart Russell and Eric Wefald, “Principles of metareasoning,” *Artificial Intelligence* 49 (1991), 361–395. DOI: [10.1016/0004-3702(91)90015-C](https://doi.org/10.1016/0004-3702(91)90015-C).
2. Alaa Tharwat and Wolfram Schenck, “A Survey on Active Learning: State-of-the-Art, Practical Challenges and Research Directions,” *Mathematics* 11(4) (2023), 820. DOI: [10.3390/math11040820](https://doi.org/10.3390/math11040820).
3. Finnur Dellsén, *Abductive Reasoning in Science*, Cambridge Elements in the Philosophy of Science (published online 2024). [Cambridge University Press](https://www.cambridge.org/core/elements/abductive-reasoning-in-science/A380186A1C38650BB9842AF9536D235D).
4. Michael Farmer, “Abduction Without a Body? Representational Grounding and the Abduction Loop for Scientific Hypothesis Generation” (2026 preprint). [arXiv:2608.02505](https://arxiv.org/abs/2608.02505). Treat as a recent proposal and motivating architecture, not settled consensus or a general capability result.

## 11. Current research decisions

- **GO:** formalize epistemic status separately from operation choice; build controlled tasks that require different valid operations.
- **GO:** compare target-value and cost-aware action selection against entropy-only, uncertainty-only, and fixed-pipeline baselines.
- **NARROW:** use expected value of computation as a decision-theoretic component, not as a complete scalar measure of understanding or discovery.
- **NARROW:** treat simulation and numerical exploration as model-relative evidence; require independent empirical validation for claims about external systems.
- **REJECT:** equating information acquisition with web search; equating more information with better understanding; equating model outputs with observations; equating hypothesis generation with confirmation.
- **PARK:** any claim that one operation ordering is universally fastest until task families, costs, validity conditions, and success criteria are specified.

### Next decisive experiment

Construct a benchmark in which the same surface question is drawn from several hidden epistemic regimes: (a) entailed but not explicitly represented, (b) entailed but computationally hard, (c) underdetermined but cheaply discriminable by intervention, (d) dependent on an external source, and (e) apparently underdetermined only because a representation change exposes an invariant. Compare whether a learner diagnoses the regime before choosing its operation. Score validated resolution, correct abstention, false certainty, and total cost. This is the cleanest first test of the thesis that **diagnosis of the kind of missingness** is a major source of efficiency.
