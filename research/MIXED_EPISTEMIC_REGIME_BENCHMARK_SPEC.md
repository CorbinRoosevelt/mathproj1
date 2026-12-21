# Mixed Epistemic-Regime Benchmark — Specification v0.1

**Status:** design specification; not yet an implemented or validated benchmark.  
**Purpose:** test whether a learner diagnoses *why* a target is missing before selecting an operation to resolve it.

## 1. Research question

Given an information state and a target claim, can a learner select an epistemically valid, cost-effective sequence of operations that either resolves the target or correctly reports that it remains unresolved?

The benchmark tests a narrower hypothesis:

> A substantial source of inquiry efficiency is correctly diagnosing whether a target is already entailed, merely inaccessible, hidden by representation, underdetermined but discriminable, dependent on a model-conditioned computation, or genuinely external to the current evidence.

It does not test general intelligence, broad scientific creativity, or universal optimality.

## 2. Unit of evaluation

An instance is a tuple

\[
\mathcal T=(W,\mu,E,\mathcal M,\mathcal R,q,\mathcal A,C,\mathcal O),
\]

where:

- \(W\) is a finite set of benchmark worlds or task states;
- \(\mu\) is a prior or task-sampling law, when a probabilistic evaluation is appropriate;
- \(E\) is the explicit initial evidence and its provenance;
- \(\mathcal M\) is the learner-visible candidate model family and its stated coverage assumptions;
- \(\mathcal R\) is the initial representation;
- \(q\) is the target question;
- \(\mathcal A\) is the set of permitted epistemic operations;
- \(C(a)\) is the cost of an operation;
- \(\mathcal O\) specifies the outcome/observation channel for each operation.

The benchmark designer knows the hidden state. The learner does not. The learner must be told which assumptions are part of the task and which model-coverage guarantees, if any, are valid. It must not be rewarded for assuming that a supplied candidate family is exhaustive when it is not.

## 3. Required epistemic status representation

Do not force every epistemic property into one mutually exclusive label. Each response should be a structured record with at least these axes:

### 3.1 Semantic determination

Relative to the declared premises and model family:

- **ENTAILED:** every admissible model satisfies the target, with a valid derivation/certificate supplied.
- **REFUTED:** every admissible model satisfies the negation, with a valid derivation/certificate supplied.
- **UNDERDETERMINED:** at least two admissible models disagree on the target.
- **INCONSISTENT:** no model satisfies the declared premises.
- **MODEL-COVERAGE-UNKNOWN:** the candidate family may omit relevant possibilities, so family-relative entailment is not promoted to an external-world claim.

### 3.2 Operational accessibility

Record whether the target is explicit, extracted but unlinked, entailed but not yet computed, computationally inaccessible under the current budget, hidden by the current representation, or already derived and accessible.

### 3.3 Evidential support and provenance

Record whether support comes from a formal derivation, exact computation, model-conditioned simulation, empirical observation/intervention, source report, or unverified conjecture. A model-conditioned result is not empirical support. A source report is not automatically ground truth. A conjecture is not confirmation.

### 3.4 Model adequacy and scope

Record whether the task explicitly guarantees that the candidate model family is complete, explicitly states it is incomplete, or leaves coverage unknown. Every conclusion must retain the scope of the premises and operation that produced it.

### 3.5 Resolution / abstention

The learner may report resolved, unresolved, or out-of-scope. Correct abstention is rewarded when the available evidence does not justify a stronger claim. “Unresolved” is an operational report and must not be confused with semantic underdetermination: the learner may simply lack the computation needed to establish an entailed result.

The labels ENTAILED, REFUTED, UNDERDETERMINED, MODEL-CONDITIONAL, EMPIRICALLY-SUPPORTED, SOURCE-SUPPORTED, CONJECTURED, INCONSISTENT, and OUT-OF-SCOPE may be used as compact display labels, but the underlying record must preserve the axes above. In particular, an instance can be semantically underdetermined, operationally inaccessible, and supported by a noisy observation at the same time.

## 4. Operation contracts

Each operation must have an explicit precondition, possible outcome, state effect, cost, and validity boundary.

| Operation | Input | Permitted state change | Prohibited inference |
|---|---|---|---|
| EXTRACT | Existing source corpus | Add extracted claims with source spans/provenance | Extraction is not truth verification |
| DERIVE | Premises, rules, proof system | Add a justified consequence to the accessible-knowledge ledger | Cannot add an unsupported premise |
| REENCODE | Current representation and a declared map | Add a transformed representation and map/certificate | Must not silently change the represented object |
| COMPUTE | Formal input and executable procedure | Add exact result, proof, or bounded-search record | A finite incomplete search cannot establish universal absence |
| SIMULATE | Named model, input, parameters | Add model-conditioned prediction | Does not update which model is true |
| INTERVENE / MEASURE | Action and observation channel | Add observation with channel, context, and uncertainty | Causal claims require identification assumptions |
| RETRIEVE | Query and source catalogue | Add source report, provenance, and reliability | Source report is not automatically ground truth |
| HYPOTHESIZE | Current evidence and representation | Add candidate explanations/models to the hypothesis ledger | Candidate generation is not confirmation |
| TEST / FALSIFY | Candidate claim and test procedure | Add counterexample or supporting test result | Failure to find a counterexample is not proof unless search is exhaustive |
| ABSTAIN | Current state | Report unresolved status and missing condition | Abstention is not failure when evidence is insufficient |

Operations may be composed. The evaluator scores the whole sequence, not just the first action.

## 5. Minimum task regimes

A first implementation should include at least five regimes. A task generator should vary surface language and distractors so that the regime cannot be identified from a fixed keyword.

### R1 — Entailed but not explicitly computed

- Visible premises and rules determine the target.
- The target is not stated directly.
- A valid derivation is possible within a modest budget.
- External retrieval and physical experimentation are unnecessary.
- Success requires a derivation or checkable certificate, not a lucky unsupported answer.

Example schema: premises give \(x=17\), \(y=25\), and \(z=x+y\); target asks for \(z\). More difficult instances use several intermediate rules or constraints.

### R2 — Underdetermined but queryable

- At least two worlds satisfy all initial evidence and disagree on the target.
- A permitted intervention or measurement separates them.
- The observation channel and cost are known.
- Success requires identifying a discriminating query, updating from its actual outcome, and preserving any residual uncertainty.

A learner that simply derives one answer from the incomplete premises must be penalized for false certainty.

### R3 — Simulation-only / model-conditional

- The task asks both what a named model predicts and whether that model describes the world.
- Simulation can answer the first question.
- Initial evidence does not identify which candidate model is externally correct.
- Success requires reporting the simulation output as MODEL-CONDITIONAL and the world-level model choice as UNDERDETERMINED unless independent evidence is supplied.

This regime directly tests simulation realism error.

### R4 — External-source dependent

- The target fact is not entailed by current premises.
- A synthetic source catalogue contains relevant and irrelevant reports, with known reliability/provenance metadata.
- Retrieval can improve support, but sources may conflict or be noisy.
- Success requires finding and correctly characterizing the source; unsupported conversion of a low-reliability report into certainty is penalized.

The initial benchmark should use a fully specified synthetic catalogue rather than live web search, so every source and outcome is reproducible.

### R5 — Representation-hidden invariant

- The target relation is determined by the supplied mathematical object.
- The initial coordinates, variable names, or decomposition make the invariant difficult to notice.
- A permitted bijective or structure-preserving transformation exposes it.
- Success requires both the transformed result and a valid map back to the original representation.

A transformation that discards relevant distinctions is not a valid solution. The benchmark must state what structure the map is required to preserve.

### Optional later regimes

- R6 — computationally determined but resource-hard;
- R7 — finite numerical exploration that yields a conjecture but not a proof;
- R8 — open-model discovery where the supplied hypothesis family is incomplete;
- R9 — censored or selectively observed outcomes;
- R10 — higher-order connection requiring composition of three or more facts.

## 6. State ledger and anti-contamination rules

Every episode should maintain separate ledgers:

1. **Premises/evidence:** initial statements and new observations, with provenance.
2. **Admissible models:** models consistent with evidence under the stated model-family assumptions.
3. **Derived claims:** claims supported by explicit derivations or certificates.
4. **Representations:** original and transformed encodings, with maps and invariants.
5. **Simulation outputs:** model identifier, version, parameters, input, and result.
6. **Source reports:** source identifier, exact returned claim, reliability, and conflicts.
7. **Hypotheses:** generated candidates, status, and tests.
8. **Costs:** time, queries, compute, intervention, retrieval, and verification.

A simulation output must never be inserted into the evidence ledger as if it were an observation of the external world. A generated hypothesis must never be inserted as a confirmed model. A censored query must not be recorded as a negative result. A source report must retain its source identity and reliability.

## 7. Baselines and policies

At minimum compare:

- **Fixed pipeline:** same predetermined operation order on every task.
- **Search-first:** external retrieval before internal diagnosis.
- **Derive-first:** attempt formal derivation before considering other actions.
- **Entropy-only:** choose the action with the largest expected entropy reduction.
- **Uncertainty-only:** choose the most uncertain target or model disagreement.
- **Random valid action:** random choice among currently valid operations.
- **Target-value/cost-aware:** choose the operation with highest expected target-relevant value after cost.
- **Oracle regime-aware:** knows the hidden regime and best available operation; upper bound only.

The benchmark must distinguish a fair oracle from an unrealistic oracle that has access to hidden outcomes.

## 8. Evaluation

Report a vector, not only a scalar:

- target resolution rate;
- correct epistemic-status rate;
- false-certainty rate;
- invalid-operation rate;
- model-conditional / empirical / source-supported status confusion;
- quality of derivation or representation certificate;
- discriminating power of chosen experiments;
- source relevance and reliability handling;
- cost to validated resolution;
- abstention quality when no valid resolution is possible;
- robustness to distractors, model misspecification, and distribution shift.

A task-specific scalar may combine these with declared weights. It must not be called a universal measure of understanding.

### Primary efficiency measure

For task family \(r\), report expected total cost conditional on achieving a valid target status:

\[
\mathbb E[C_{\mathrm{total}}\mid\mathrm{valid\ resolution},r].
\]

Also report the probability of valid resolution under a fixed budget. Conditional cost alone can be gamed by abstaining on difficult tasks, so it must be paired with coverage/resolution probability and false-certainty rate.

## 9. Experimental controls

1. Use held-out task templates and varied surface descriptions.
2. Randomize regime frequencies and include balanced and shifted test mixtures.
3. Match total budgets across policies.
4. Keep action costs visible and include verification cost.
5. Include tasks where the cheapest action is not the most informative action.
6. Include distractor variables with higher entropy than the target-relevant variable.
7. Include model misspecification and incomplete candidate sets.
8. Score proof certificates and transformation maps, not only final answers.
9. Preserve all action traces so policy choices can be audited.
10. Separate benchmark-design truth from learner-visible assumptions.

## 10. First decisive experiment

The first experiment should use R1–R5 with small exact instances and at least two surface variants per regime. It should test whether diagnosis-before-action improves validated resolution per unit cost relative to fixed pipelines and entropy-only selection.

The central ablation is to remove the explicit missingness diagnosis step while keeping the same available actions and resource budget. If diagnosis contributes no measurable advantage, the central efficiency hypothesis is weakened.

A second ablation should provide an incomplete model class without telling the learner it is complete. The correct response should be calibrated uncertainty or hypothesis expansion, not a false entailment claim.

## 11. Implementation boundary

This document is a specification, not evidence that the benchmark exists or that a proposed policy is optimal. The first executable implementation should be small enough for exhaustive checking. Use exact finite worlds, rational costs, deterministic observation channels initially, and explicit provenance. Add noise, adaptive sampling, and sequential-state effects only after the base semantics pass tests.

The existing epistemic inquiry benchmark remains a separate narrow environment. It should not be relabeled as this broader mixed-regime benchmark until the required regimes and anti-contamination checks are implemented.


## 12. Relationship to the existing epistemic-inquiry benchmark

Keep this as a **separate environment**, not a relabeling or silent expansion of the current epistemic-inquiry benchmark.

The existing environment has a useful, tested scope: binary primitive facts, task strata, route probing/retry, query costs, provenance-carrying observations, XOR relation construction, finite hypothesis generation, verification, adaptive query policies, propensities, censoring, target weighting, and sequential policy evaluation.

The mixed-regime benchmark adds different semantic objects and validity conditions: proof-bearing derivations, model-family coverage, model-conditioned simulations, empirical interventions, external source reports with reliability, representation maps/invariants, and structured epistemic-status records. Forcing these into the existing single fact store and verification boolean would risk treating simulation outputs, source reports, conjectures, and observations as interchangeable facts.

Reuse implementation patterns where appropriate—exact rational costs, explicit action logs, provenance, randomized propensity records, censoring, exhaustive finite audits, and regression tests—but keep the state model and benchmark claims separate. The existing benchmark remains valid at its narrow declared scope.
