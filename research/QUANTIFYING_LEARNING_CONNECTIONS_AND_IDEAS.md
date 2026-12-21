# Quantifying learning, connections, ideas, and inquiry

**Status:** research framework and candidate operational definitions, 2026-12-21.  
**Role:** conceptual bridge between information theory, causal inference, scientific discovery, and the existing epistemic-method benchmark.  
**Claim level:** proposed measurement framework; no universal scalar measure is claimed.

## 1. The central problem

We want to quantify concepts such as:

- learning;
- finding a connection between facts, concepts, or models;
- generating an idea or hypothesis;
- recognizing that a line of inquiry is a dead end;
- deciding what to search for next;
- improving the method by which any of these activities is performed.

Entropy is relevant, but it cannot by itself quantify these concepts. Entropy measures uncertainty relative to a random variable and probability distribution. It does not, without additional structure, measure truth, meaning, causation, explanatory adequacy, novelty, usefulness, or the quality of an inquiry strategy.

The proposed direction is therefore **a family of operational measures tied together by counterfactual effects on an inquirer's future possibilities**. Different concepts need different observables and different reference classes. A scalar may be useful for a declared decision, but should not be treated as the universal quantity.

## 2. A common mathematical setting

Let:

- (W) denote the relevant world or task state;
- (H_t) denote the evidence and interaction history available at time (t);
- (M_t) denote the learner's retained internal state, including beliefs, representations, procedures, and records;
- (A_t) denote an inquiry action (search, query, experiment, derivation, test, or stop);
- (O_{t+1}) denote the resulting observation, including its source and whether it is missing or censored;
- (D_t) denote a candidate discovery: a relation, explanation, hypothesis, algorithm, or plan.

An inquiry policy chooses actions from the available history and retained method state:
[
A_t\sim\mu(\cdot\mid H_t,M_t).
]
The environment produces observations, and the learner updates:
[
O_{t+1}\sim K(\cdot\mid W,H_t,A_t),\qquad
M_{t+1}\sim Q(\cdot\mid M_t,H_t,A_t,O_{t+1}).
]

The framework should keep at least four objects distinct:

1. **World structure:** what is actually true, including causal and mathematical relations.
2. **Evidence:** what has been observed, with provenance, uncertainty, and missingness.
3. **Learner representation:** what relations and models the learner currently entertains.
4. **Inquiry procedure:** how the learner selects, tests, abandons, and revises candidate lines of thought.

A claim about a connection in the world is not the same as a claim that the learner represents a connection. A proposed idea is not the same as a verified discovery.

## 3. Entropy: useful, but not sufficient

For a discrete variable (X),
[
H(X)=-\sum_x p(x)\log p(x).
]
Conditional entropy and mutual information are:
[
H(X\mid Y),\qquad
I(X;Y)=H(X)-H(X\mid Y).
]
These quantify uncertainty and statistical dependence under a specified distribution.

They are useful for:
- measuring uncertainty over candidate explanations;
- estimating expected information gain from a query;
- identifying variables that statistically predict one another;
- measuring how observations change a posterior distribution.

But they do not alone answer:
- Is the association causal or confounded?
- Is the evidence reliable or selected?
- Is the relation stable under intervention or distribution shift?
- Does the relation explain anything beyond a compact encoding?
- Can the learner use it to solve a new problem?
- Was the hypothesis genuinely novel relative to a declared prior knowledge base?
- Did the information improve the learner's future inquiry method?

Even (I(X;Y)>0) is compatible with spurious association. A high mutual information score can arise from leakage, a common cause, selection effects, or a nonrepresentative sample. Conversely, a causal or structural relation can be useful even when its empirical mutual information is small in a restricted sample.

### Information gain for inquiry

For a candidate action (a), a conventional expected information gain is
[
\operatorname{EIG}(a)
=H(W\mid H_t)
-\mathbb E_{O\mid H_t,a}[H(W\mid H_t,a,O)].
]
This is a defensible measure of expected uncertainty reduction about a specified target (W). It is not automatically a measure of practical value.

A decision-relevant alternative is expected value of sample information:
[
\operatorname{EVSI}(a)
=\mathbb E_O\left[\max_d\mathbb E[U(d,W)\mid H_t,a,O]\right]
-\max_d\mathbb E[U(d,W)\mid H_t]
-c(a).
]
Here (d) is a downstream decision, (U) its declared utility, and (c(a)) the full cost of the inquiry action. EVSI can be low even when information gain is high, if the information cannot change any relevant decision. It can be high for a small amount of information if that information resolves a consequential uncertainty.

Neither measure is universal: the target variable, prior, action model, utility, and costs must be declared.

## 4. What is a connection?

The word *connection* bundles several mathematically different phenomena. We should not collapse them.

### 4.1 Statistical association

A relation between variables can first be measured by mutual information, conditional mutual information, correlation, or another dependence measure:
[
I(X;Y\mid Z).
]
This asks whether knowing (X) changes uncertainty about (Y), after accounting for (Z). It remains distribution-relative and does not establish causation.

### 4.2 Causal connection

A causal relation concerns changes under interventions, not merely observations. In a structural causal model, one possible target is
[
P(Y\mid \operatorname{do}(X=x))
]
compared across intervention values. Causal effect measures must specify the intervention, population, outcome, and identification assumptions. A statistical association is not a substitute.

### 4.3 Explanatory connection

A candidate relation is explanatory when it supports a model that accounts for observations and yields constrained predictions or counterfactuals. Candidate measures include:
- held-out predictive log score;
- calibration and residual structure;
- intervention or counterfactual prediction accuracy;
- reduction in unexplained dependence;
- minimum-description-length (MDL) or other complexity-penalized fit.

A simple MDL comparison is
[
\Delta L
=L(\text{data}\mid\text{baseline})
-L(\text{data},\text{model})
]
under a declared coding scheme. A proposed connection is not compelling merely because it compresses the observed sample: the comparison must penalize model complexity and be tested out of sample. Coding choices and model classes matter.

### 4.4 Structural or transferable connection

A deeper connection may map a relation in one domain to a relation in another. Measure this by the quality of a predeclared mapping and its transfer performance on held-out tasks:
[
\operatorname{TransferGain}
=\operatorname{Score}(\text{mapped method})
-\operatorname{Score}(\text{baseline})
]
with resource costs and uncertainty reported. This tests whether the connection carries usable structure, not merely shared vocabulary.

### 4.5 Connection quality is a profile

A candidate connection should therefore be described by a vector, for example:
[
C=(A,E,P,R,T,S),
]
where:
- (A): association strength;
- (E): evidential support and provenance quality;
- (P): causal/interventional support;
- (R): explanatory or compression gain;
- (T): transfer performance;
- (S): stability under plausible shifts and perturbations.

Not every component applies to every claim. Unknown or unmeasured components must remain unknown, not silently become zero. We should report the profile and its uncertainty, not an arbitrary weighted sum. A scalar can be introduced for a specific decision only after its weights and trade-offs are declared.

## 5. What is an idea?

An idea is not just a surprising association. For operational work, define an idea as a **candidate structured object that proposes a relation, explanation, transformation, experiment, algorithm, or action that can in principle be evaluated**.

Represent a candidate idea as
[
D=(\mathcal P,\mathcal R,\mathcal C,\mathcal T,\mathcal F),
]
where:
- \(\mathcal P\): premises and provenance;
- \(\mathcal R\): proposed relations or operations;
- \(\mathcal C\): scope and conditions;
- \(\mathcal T\): testable consequences or procedures;
- \(\mathcal F\): known failure modes or potential falsifiers.

This representation makes it possible to distinguish an evocative phrase from a testable proposal.

Candidate dimensions of idea quality:

1. **Validity:** does it survive tests appropriate to its claim?
2. **Novelty:** how far is it from a declared reference set of existing ideas?
3. **Usefulness:** does it improve a declared downstream task?
4. **Generativity:** does it yield further testable consequences, useful questions, or productive methods?
5. **Economy:** how much explanatory or procedural value does it provide per unit of complexity?
6. **Robustness:** does it survive perturbations, alternative datasets, and relevant distribution shifts?
7. **Feasibility:** can it be tested or implemented within stated resources?

Novelty is reference-class dependent. A distance in embedding space is only a proxy and can confuse wording difference with conceptual difference. A more meaningful novelty audit compares the proposed structure, predictions, and operations against a curated or explicitly sampled reference set.

Generativity can be operationalized by the number and quality of independently testable consequences produced under a fixed generation budget. Merely producing many descendants is not enough; descendants must be nonredundant and have evidential or task value.

Creativity should not be equated with surprise. Randomly generating an unusual but incoherent claim can score high on surprise and low on nearly every other dimension.

## 6. Quantifying a learning event

The consolidated learning interpretation defines learning as experience-dependent retained change that affects future interactions. This gives a natural counterfactual quantity.

Let (M^e) be the post-experience state under experience condition (e), and (M^{e'}) the state under a controlled alternative experience. Let (\mathcal T) be a declared family of future tests, and let (Z_T) be a future observable trace under test (T).

A basic behavioral effect is a distance between future trace laws:
[
L_T(e,e')
=d\big(\mathcal L(Z_T\mid e),\mathcal L(Z_T\mid e')\big).
]
Possible distances include total variation, Wasserstein distance, or a task-specific proper scoring-rule difference. The metric must fit the observable and its scale.

A learning profile is then
[
\mathbf L(e,e')=(L_T(e,e'))_{T\in\mathcal T}.
]
This is preferable to a single scalar because a change may help one future task and harm another. If an aggregate is needed, specify the test distribution and weights before evaluation:
[
L_{\nu}=\mathbb E_{T\sim\nu}[L_T].
]
This is a causal effect on future behavior under the chosen test distribution, not a universal measure of learning quality.

A separate **quality-of-learning** evaluation compares outcomes against a declared benchmark and accounts for training and evaluation costs. Learning can be large in this descriptive sense while harmful or mistaken.

## 7. Quantifying search and question choice

Search is a sequential decision problem under incomplete information and finite resources.

For each possible inquiry action (a), estimate:
- expected information gain about a specified target;
- expected decision value;
- probability of obtaining an interpretable observation;
- expected cost, delay, and opportunity cost;
- probability of opening useful follow-up branches;
- risk of selection bias, leakage, or unreliable provenance.

A general action score can be written
[
V(a\mid H_t,M_t)
=\mathbb E[U_{t+1}-U_t\mid H_t,M_t,a]-c(a),
]
where (U) must be explicitly defined. If no defensible common utility exists, retain a multi-objective vector and use constraints or Pareto comparisons.

Question quality can be evaluated by its **discriminative power** over live hypotheses. For a question (q), compare the predicted response distributions under competing hypotheses. A question is useful when plausible answers separate hypotheses that matter, are observable with adequate reliability, and can change a subsequent action or belief. EIG is one formalization when the target and probabilities are known; robust or minimax criteria may be more suitable when priors are unreliable.

Search breadth, depth, and stopping are coupled. The best next query depends on what has already been found, the remaining budget, and the expected value of future branches. A static query ranking need not be optimal for a sequential search policy.

## 8. Quantifying dead ends and stopping

A dead end is not simply a path that has not yet succeeded. It is a path whose expected future value is sufficiently low under a declared scope, resource budget, and alternative set.

For a line of inquiry (r), define a continuation value
[
Q(r\mid H_t)=
\sup_{\pi\in\Pi_r}
\mathbb E[\text{terminal value}-\text{remaining cost}\mid H_t,\pi].
]
Compare it with the best alternative action or stopping value. Continue only when its value justifies the opportunity cost under the chosen decision rule.

Important distinctions:
- **Logically impossible:** ruled out by a valid proof or exhaustive finite check within a precisely declared domain.
- **Empirically unsupported:** evidence is currently insufficient.
- **Unpromising:** estimated continuation value is low, but not zero.
- **Temporarily blocked:** a prerequisite is missing and may become available.
- **Censored/unobserved:** no valid outcome was observed; this is not negative evidence.
- **Resource-exhausted:** the current budget or search mechanism cannot continue; this does not prove the underlying problem impossible.

A useful dead-end detector should be evaluated by false-abandonment and wasted-continuation rates, calibration of its predicted continuation value, and resource-adjusted regret. False abandonment can be especially costly because a promising route may be discarded before decisive evidence arrives.

## 9. Quantifying a connection's effect on future inquiry

One promising unifying measure is not the amount of information stored, but the **change in the reachable and valuable future inquiry space**.

Let (\Pi(M)) be the set of inquiry policies available or constructible from learner state (M). Let (J(\pi;\mathcal D,B)) be the expected value of policy \(\pi\) on declared task distribution \(\mathcal D\) under resource budget (B).

The value of a newly learned connection (c) can be measured by
[
\Delta V(c)=
\sup_{\pi\in\Pi(M+c)}J(\pi;\mathcal D,B)
-
\sup_{\pi\in\Pi(M)}J(\pi;\mathcal D,B).
]
This measures the best achievable downstream improvement attributable to adding the connection, relative to the declared model, policy class, distribution, and budget. It requires controlled comparison or careful causal identification; otherwise it is only an association.

A connection may have little immediate predictive value but high **option value** if it opens new experiments, proof strategies, or transfer paths. This suggests measuring both immediate task value and the value of newly available future actions.

The measure also exposes an important caveat: a connection can enlarge the set of imaginable policies without improving the best attainable result. Increased possibility is not itself demonstrated benefit.

## 10. Synergy, composition, and the limits of pairwise information

A system's discoveries may arise from combinations of pieces that are individually uninformative. Pairwise mutual information can miss this.

For example, if independent fair bits (X,Y) define (Z=X\oplus Y), then (I(X;Z)=I(Y;Z)=0), while (I((X,Y);Z)=1) bit. The predictive information is in the combination.

This motivates measures of:
- joint information gain;
- conditional mutual information;
- interaction information or partial-information decompositions, with care about their competing definitions;
- performance gains from combinations of concepts or methods;
- compositional generalization to held-out combinations.

No single decomposition of information into unique, redundant, and synergistic parts is canonical in all settings. A research claim must state which definition is used and what operational question it answers.

For idea generation, test whether combinations yield genuinely new testable consequences or improved performance beyond the individual components. Use factorial or ablation designs where possible; beware that interaction effects depend on the chosen outcome scale.

## 11. A proposed measurement dashboard

| Object | Candidate measurement | What it does not establish |
|---|---|---|
| Uncertainty | Entropy, posterior spread, calibration | Truth or understanding |
| Information from a query | EIG, conditional MI | Decision usefulness or causal identification |
| Decision usefulness | EVSI, resource-adjusted regret | General value outside declared utility |
| Association | MI, conditional MI, dependence tests | Causation |
| Causal connection | Interventional effects under an identified model | Universal mechanism outside scope |
| Explanation | Held-out score, MDL, residual structure, counterfactual tests | Unique or final explanation |
| Transferable relation | Held-out transfer gain and robustness | Universal transfer |
| Idea | Validity, novelty, usefulness, generativity, economy, feasibility profile | One universal creativity score |
| Search policy | Task value, cost, calibration, exploration coverage | Optimality under other task distributions |
| Dead-end recognition | False-abandonment, wasted-continuation, regret | Logical impossibility unless proved |
| Learning | Counterfactual change in future trace laws | Improvement |
| Learning-to-learn | Change in future inquiry-policy value under controlled evaluation | Universal self-improvement |

Every reported metric should include its estimand, reference distribution, unit, uncertainty interval, data provenance, and identification assumptions.

## 12. Candidate common principles

The following principles may underlie the development of search, connection-finding, idea generation, verification, and self-improvement:

1. **Stateful retention:** experience changes a representation or procedure that persists into later inquiry.
2. **Discrimination:** useful observations separate live alternatives rather than merely adding volume.
3. **Compositionality:** relations among multiple pieces can carry information unavailable in isolated pieces.
4. **Provenance and traceability:** a conclusion remains linked to the evidence and transformations supporting it.
5. **Falsifiability and correction:** candidate structures expose consequences that can fail.
6. **Resource-aware exploration:** inquiry balances exploitation, exploration, cost, and option value.
7. **Uncertainty calibration:** confidence tracks the actual evidential status, including missingness and model uncertainty.
8. **Counterfactual evaluation:** the value of a method or connection is tested against a relevant alternative, not inferred from temporal sequence alone.
9. **Distribution awareness:** performance and method value are indexed to task populations and can reverse under shift.
10. **Recursive method revision:** evidence can change not only beliefs about the problem, but how the learner searches, links, tests, and stops.

These are candidate common principles, not a proven minimal axiom set. The research challenge is to determine which are necessary, which are derivable from others, and which apply only to particular classes of inquiry.

## 13. Falsifiable research programme

The next experiments should be small enough to audit exactly before scaling.

### Experiment A: same entropy, different structure

Construct two learner states with equal posterior entropy but different hypothesis geometry. Give them the same query budget. Test whether EIG, EVSI, and downstream task value rank candidate queries differently. This isolates the difference between uncertainty quantity and decision-relevant structure.

### Experiment B: association versus causal connection

Construct observationally associated variables under (i) a direct causal relation and (ii) a common-cause model. Compare observational MI with intervention-based tests. Include a selection mechanism that can induce or reverse association.

### Experiment C: synergy without pairwise signal

Use the XOR construction above. Test whether a learner that only tracks pairwise associations misses the relation, while a joint/compositional learner discovers it. Measure query cost, sample efficiency, and held-out generalization.

### Experiment D: idea quality beyond novelty

Generate candidates with controlled novelty and validity. Compare a surprise-only generator with a generator that receives falsification and downstream-use feedback. Measure valid novelty, generativity, and resource-adjusted task value separately.

### Experiment E: dead-end calibration

Create routes with temporary blocks, permanent exhaustion, noisy feedback, and censoring. Compare stopping policies on false-abandonment, wasted-continuation, calibration, and regret. Ensure censored outcomes are not treated as failures.

### Experiment F: learning-to-learn

Randomize exposure to method feedback while holding task families and budgets fixed. Evaluate the resulting inquiry policies on fresh tasks and under distribution shift. Measure whether experience changes the future policy and whether that change improves declared task value.

Each experiment should include exact finite cases, explicit causal estimands, held-out tests, negative controls, and counterexamples to the intended interpretation.

## 14. Open mathematical questions

1. Can a small set of axioms characterize information that is *useful for inquiry*, rather than merely statistically informative?
2. Is there a representation-invariant measure of a connection's explanatory or transfer value?
3. Can idea quality be modeled as a multi-objective order with meaningful Pareto structure, avoiding arbitrary scalar weights?
4. Under what assumptions can novelty be measured independently of representation or wording?
5. How should synergy be quantified when the decomposition itself is non-unique?
6. Can option value of a discovery be measured without assuming a fixed future task distribution?
7. What is the right counterfactual estimand for a connection that changes which evidence is subsequently collected?
8. Can dead-end recognition be given finite-sample guarantees under noisy, censored, and policy-dependent feedback?
9. Which candidate common principles are genuinely necessary, and which are artifacts of the proposed benchmark?
10. Is there a useful hierarchy of measures, from raw information to predictive structure, explanation, transfer, and improved inquiry?

## 15. Current conclusion

Entropy is a foundational measure of uncertainty, not a complete measure of learning, connection, or idea quality. A promising unification is to quantify each concept by its **declared, counterfactual effect on evidence, explanatory structure, future predictions, available inquiry actions, and downstream task value**, while retaining separate measures for truth, uncertainty, causation, novelty, utility, and cost.

The framework should resist two opposite errors:
- reducing every intellectual achievement to bits of information;
- treating concepts such as understanding or creativity as inherently unmeasurable.

The working hypothesis is that they can be studied through carefully specified operational profiles and controlled comparisons, even if no single scalar captures them all.
