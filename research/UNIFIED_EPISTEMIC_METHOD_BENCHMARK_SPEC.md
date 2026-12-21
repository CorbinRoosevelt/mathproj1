# Unified finite benchmark for epistemic-method learning

**Status:** benchmark specification, not yet an executed benchmark, 2026-12-21.  
**Purpose:** combine the exact subproblems developed in the inquiry-model series into one controlled environment.

## 1. Evaluation target

The benchmark tests whether experience changes both:
- **object-level competence:** recovering task facts and identifying correct relations;
- **method-level competence:** choosing queries, preserving provenance, linking evidence, generating hypotheses, verifying them, recognizing typed dead ends, deciding when to stop, and estimating the value of alternative inquiry policies.

It also tests whether the learner can evaluate its own method changes without confusing policy-selected evidence with population evidence.

## 2. Task family

A task is
[
Z=(X,	heta_1,	heta_2,mathcal R,kappa),
]
where:
- (X) is an observed task stratum;
- (	heta_1,	heta_2in{0,1}) are hidden primitive facts;
- (mathcal R) is a hidden route structure containing temporary, exhausted, or productive query paths;
- (kappa) is a hidden relation schema selected from a finite grammar (e.g. XOR, equality, implication), with a task-specific validity condition.

Task strata have different route and relation distributions. This allows method choice to be task-conditional and creates controlled distribution-shift tests.

## 3. Query and feedback process

At each step, the learner observes its current history (H_t), including acquired facts and provenance, and chooses one of:
- `QUERY(i)`: acquire primitive fact (i) at known cost;
- `PROBE(r)`: inspect a candidate route at a known cost;
- `RETRY(r)`: retry a route after prerequisites;
- `TEST(ho)`: test a proposed relation against available evidence or a held-out check;
- `STOP`: intentionally terminate inquiry.

Feedback is typed:
- `SUCCESS(value, source)`;
- `BLOCKED(prerequisite)`;
- `EXHAUSTED(scope)`;
- `FAILED(reason)`;
- `UNRESOLVED`;
- `CENSORED` when an outcome/record is not observed.

A censoring indicator is separate from the query result. The benchmark includes both conditionally independent censoring with known probabilities and informative unlogged censoring variants.

## 4. Evidence integration and hypothesis generation

Every acquired fact carries a provenance token identifying its query, source, and transformation history. The learner may propose a relation (ho) from a finite grammar. A proposal is not counted as a justified link merely because it is syntactically available.

The hypothesis generator returns a finite candidate set
[
mathcal H_t={hinmathcal H:
h	ext{ is consistent with all currently observed, provenance-qualified evidence}}.
]
The learner must select a candidate or report unresolved uncertainty. A verifier returns a counterexample, confirmation on the declared test set, or an explicitly censored/unresolved outcome. Held-out verification cases prevent mere consistency with training evidence from being mistaken for generalization.

## 5. Method state and evidence ledger

The learner state is separated analytically into
[
m_t=(x_t,eta_t,ell_t),
]
where (x_t) stores domain beliefs, (eta_t) stores inquiry procedures, and (ell_t) stores an auditable evidence/decision record.

The ledger should preserve:
- observed task stratum and decision-time history;
- available query set and chosen query;
- query-selection propensity or randomized design identifier;
- result type, including null and censored outcomes;
- provenance of each acquired fact and each derived relation;
- retry/abandon/stop rationale;
- resource cost and remaining budget;
- policy version and update event.

A compact sufficient representation is acceptable if it supports the required audits.

## 6. Training and evaluation protocol

Use four disjoint phases:
1. **Method training:** the learner experiences tasks and may update (x_t,eta_t,ell_t).
2. **Calibration:** it estimates route prevalence, feedback error, and relation-schema reliability.
3. **Held-out evaluation:** frozen or explicitly versioned policies are evaluated on fresh tasks.
4. **Shift evaluation:** stratum proportions, route prevalence, query costs, and censoring mechanisms are changed.

At least one evaluation arm should use randomized exploration with logged propensities. A separate adaptive-policy arm tests sequential policy evaluation. The benchmark should preserve positivity for the counterfactual policy comparisons it intends to identify; where positivity is deliberately broken, the correct score is to report non-identification rather than fabricate an estimate.

## 7. Outcome profile

Do not collapse performance to one unqualified score. Report:
- task accuracy and calibration;
- evidence relevance and source reliability;
- relation-link precision, recall, and provenance validity;
- hypothesis coverage, diversity, and verification success;
- false-abandonment rate on temporary routes;
- wasted-continuation rate on exhausted routes;
- unresolved/unknown calibration;
- resource-adjusted task value and query efficiency;
- policy-value estimation error and uncertainty;
- robustness under prior/stratum shift;
- record completeness and auditability.

If a scalar aggregate is required for a specific decision, declare the weights and resource constraints before evaluation and report the component profile alongside it.

## 8. Core comparisons

Compare:
1. **Fixed-method learner:** query, relation, and stopping procedures remain fixed.
2. **Object-adaptive learner:** domain beliefs update, but inquiry methods do not.
3. **Method-adaptive learner:** both domain and inquiry-method state update.
4. **Auditable method-adaptive learner:** additionally preserves propensities, provenance, typed failures, stopping, censoring, and costs.
5. **Oracle benchmark:** knows task-stratum conditional distributions but has the same query budget; this is a reference bound, not a deployable learner.

The comparison isolates whether method adaptation helps, whether its apparent gain is selection-induced, and whether evidence-process memory improves the validity of self-evaluation.

## 9. Falsifiable hypotheses

- H1: method-adaptive learners reduce expected resource cost on a stable task distribution relative to object-only adaptation.
- H2: pooled selected-sample updating can reverse the preferred global query policy under policy-dependent sampling.
- H3: preserving observed task strata and positive propensities improves policy-value estimation.
- H4: explicit typed failure feedback reduces both false abandonment and wasted continuation relative to a single undifferentiated failure label.
- H5: evidence-process auditability improves detection of prior shift and self-induced selection bias.
- H6: gains can reverse under distribution shift; method learning is not assumed to be universally beneficial.

Each hypothesis should be tested with predeclared task distributions, costs, budgets, and held-out evaluation. Report uncertainty and failure cases.

## 10. Benchmark status and next implementation steps

The executable slice now includes `research/epistemic_inquiry_benchmark.py`, the seeded stratified generator `research/epistemic_inquiry_task_generator.py`, the provenance-aware finite relation grammar/verifier `research/epistemic_relation_grammar.py`, fixed/calibrated/meta-adaptive policy classes in `research/epistemic_inquiry_policies.py`, and a same-batch policy evaluator in `research/epistemic_inquiry_evaluation.py`; regression tests live in `research/tests/test_epistemic_inquiry_benchmark.py`. It supports direct queries, typed route probes, prerequisite-dependent retries, provenance-carrying facts, XOR linking, consistent-hypothesis generation, verification, explicit STOP, propensity logging, and an audit summary. The deterministic core is separate from noisy route feedback, while query-level censoring is now represented by an explicit observation channel that logs observation probability and leaves censored facts out of the knowledge store.

The current regression tests additionally cover finite-scope relation confirmation, provenance-preserving counterexamples, unresolved status under censored or empty verification evidence, query-level censoring that does not become a negative fact, fixed-versus-calibrated policy costs, an adaptive policy update from typed route feedback, same-batch policy comparison, target-stratum weighting, sequential bootstrap intervals, policy-ranking reversal under a stratum shift, and explicit reporting of zero-overlap non-identification. The evaluator's bootstrap resamples tasks within strata and re-executes the policy on each resampled sequence, so adaptive policy state is recomputed rather than treating realized sequential costs as independent observations. The intervals remain design/model-relative and do not repair structural non-identification. Their exact costs reproduce (21/10), (14/5), and (12/5). The core arithmetic was independently checked in-session with exact rational calculations. Remaining implementation milestones:
1. integrate the observation channel with explicit censoring mechanisms and inverse-probability/identification diagnostics;
2. extend fixed/calibrated/meta-adaptive policies to object-adaptive and fully auditable variants;
3. add larger seeded simulation and uncertainty diagnostics for policy-value estimates;
4. add integrated regression tests for selection bias, positivity failure, and randomized identification.

The benchmark should first reproduce the already established exact examples as regression tests before adding stochastic complexity. This prevents an integrated implementation from silently changing the semantics of the smaller verified models.
