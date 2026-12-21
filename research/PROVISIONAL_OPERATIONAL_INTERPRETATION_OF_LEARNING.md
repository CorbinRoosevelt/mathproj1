# A provisional operational interpretation of learning

**Status:** working formalization; not a settled or universal definition.  
**Scope:** general interactive learners, including passive and active information acquisition.  
**Purpose:** provide a common mathematical object in which learning, information acquisition, learning success, and meta-learning can be distinguished without identifying them.

## 1. Core interpretation

A system learns when experience causes a change in its carried-forward internal state that changes how it will interpret, predict, distinguish, or act in at least one admissible future situation.

This is deliberately weaker than saying that the system becomes more accurate or more capable. Learning can be mistaken, maladaptive, task-specific, or costly. Whether learning is *good* is a separate evaluative question.

The definition is relational: a state change counts as learning only relative to a declared family of future tests or interactions. A purely internal change that can never affect any admissible future behavior is not operationally distinguishable from no change.

## 2. Interactive learner model

Let an environment/interaction process be described by a history-dependent kernel
\[
K(e_{t+1}\mid h_t,u_t),
\]
where \(h_t\) is the interaction history and \(u_t\) is the learner's chosen intervention. An intervention may be a query, experiment, request for instruction, information-gathering action, or task action. The next experience \(e_{t+1}\) may contain an observation, outcome, feedback, or resource cost.

A learner has:
- internal state \(m_t\in M\);
- an acquisition/interaction policy \(\mu(du\mid m_t)\);
- an update kernel \(U(dm'\mid m_t,u_t,e_{t+1})\);
- a future response policy \(\pi(dv\mid m_t,c)\), where \(c\) is an admissible future context or test.

The induced process is
\[
u_t\sim\mu(\cdot\mid m_t),\qquad
e_{t+1}\sim K(\cdot\mid h_t,u_t),\qquad
m_{t+1}\sim U(\cdot\mid m_t,u_t,e_{t+1}).
\]
The model is intentionally broad: deterministic updates are Dirac kernels; passive learning is the special case where \(u_t\) is fixed externally; a learner may also have a richer state that includes its own policy, evaluator, or update procedure.

## 3. Behavioral distinguishability

Fix a family \(\mathcal C\) of admissible future contexts and a family \(\mathcal T\) of admissible finite or infinite tests. A test may specify a future interaction protocol and observe the learner's outputs, predictions, decisions, or resource use.

Write
\[
m\equiv_{\mathcal C,\mathcal T}m'
\]
when every admissible test in \(\mathcal T\), started in every admissible context in \(\mathcal C\), induces the same law of observable future behavior from \(m\) and \(m'\).

An experience transition \(m\to m'\) is a **behaviorally effective learning event** (relative to \(\mathcal C,\mathcal T\)) iff
\[
m\not\equiv_{\mathcal C,\mathcal T}m'.
\]
It is an **operationally null update** if the two states are equivalent. This avoids counting inaccessible bookkeeping changes as learning, while making explicit that the answer depends on which future tests are considered relevant.

For stochastic updates, an experience channel is behaviorally learning-capable at \(m\) if there are two possible experience outcomes of positive conditional probability whose resulting update-state distributions are distinguishable by some admissible future test. A realized update is assessed by comparing the pre-update and post-update states (or distributions) under the same test family.

This criterion is about a change in future behavior, not necessarily a change in external action on every occasion. A changed predictive distribution may count even when a particular optimal action remains the same.

## 4. Information acquisition is a separate dimension

Information acquisition concerns the experience channel, not merely the internal update. The learner's policy \(\mu\) selects which evidence becomes available. A learner can:
1. passively receive a fixed stream;
2. actively choose among queries or experiments;
3. choose a teacher, tool, task, or environment;
4. learn to change the policy by which it acquires future information.

The quantity of information acquired is not identical to its usefulness. For example, an observation can have positive mutual information about an environment variable but be irrelevant to a specified task; conversely, a low-entropy bit can be decisive for a high-stakes decision.

One may quantify information relative to a declared latent variable \(\Theta\) and prior:
\[
I(\Theta;E_{t+1}\mid H_t,U_t).
\]
This is an optional measure, not part of the definition of learning. It presupposes a probabilistic model and a chosen target variable.

## 5. Successful learning and learning quality

To assess success, additionally specify:
- an evaluation distribution or environment class \(\mathcal D\);
- a future task protocol;
- a loss or utility \(\ell\);
- a resource accounting rule;
- a comparator or baseline.

For a state \(m\), define its future risk under a specified continuation policy \(\rho\) by
\[
R_{\mathcal D,\ell}(m;\rho)
=\mathbb E_{\mathcal D,\rho}[\ell(\text{future outputs},\text{outcomes})].
\]
A realized update is beneficial relative to a frozen-state counterfactual when
\[
R_{\mathcal D,\ell}(m';\rho')<
R_{\mathcal D,\ell}(m;\rho),
\]
with the policies, adaptation opportunities, and resource costs compared under an explicitly stated protocol. The comparison may instead be against another learner or an optimal benchmark, but the comparator must be named.

Thus:
- **learning**: experience-induced, behaviorally effective state change;
- **information acquisition**: selection and receipt of evidence;
- **successful learning**: learning that improves a declared performance criterion;
- **learning ability**: capacity to achieve such improvement across a declared task class and resource budget.

There is no task-independent scalar called “learning quality” supplied by this definition.

## 6. Meta-learning and recursive learning

Let the internal state be factored, when useful, as
\[
m_t=(w_t,\eta_t),
\]
where \(w_t\) is object-level task state and \(\eta_t\) parameterizes or encodes acquisition, update, representation, or evaluation procedures. A meta-learning event occurs when experience changes the future behavior of one of these procedures, not merely the current task answer.

This factorization is descriptive, not mandatory. A fully unified model can instead place all components in one state \(m_t\) and use one transition kernel \(U\). Higher-order learning is then a change in state components that govern other state transitions. No infinite tower of separate meta-agents is required by the formalism, though a finite or infinite hierarchy may be useful in particular models.

To claim recursive *improvement*, not merely recursive change, one must show improvement under a declared criterion over a declared class of future learning problems. A system changing its own update rule does not by itself establish that the new rule is better.

## 7. Boundary cases and what the definition says

| Case | Classification under this proposal |
|---|---|
| A table lookup is changed after feedback, affecting future answers | Learning, if the changed entries alter behavior on admissible future tests. |
| A register changes but no admissible future behavior can depend on it | Not operationally effective learning. |
| A Bayesian posterior changes and changes future predictive distributions | Learning, even if the resulting decision is unchanged. |
| A learner chooses an experiment and receives an observation | Information acquisition; it becomes learning when the update has a future behavioral effect. |
| A thermostat changes its control state in response to temperature | Adaptation/state feedback; it counts as learning only if the update changes carried-forward behavior beyond the immediate feedback response under the chosen test family. |
| A system memorizes a one-off answer | Learning if that memory changes future behavior; whether it generalizes is a separate quality question. |
| A learner changes its optimizer or query policy after experience | Meta-learning if the change affects future acquisition/update behavior. |
| A learner updates in a way that worsens future performance | Learning, but unsuccessful or harmful learning relative to the chosen criterion. |

The thermostat boundary is intentionally not settled by terminology. If its internal state is simply the current sensor reading and its response law is fixed, many researchers would call this feedback control rather than learning. If experience changes a carried-forward model or control law, the case is more naturally learning. The operational test makes the distinction explicit rather than relying on the device's label.

## 8. Counterexamples and limitations

1. **Test-relative boundary.** A state change may count under a broad test family and be null under a restricted one. There is no neutral choice of all possible future tests; the environment and observability assumptions matter.
2. **Behavior versus representation.** Two internal representations can differ while being behaviorally equivalent for all tests in scope. This account does not call that difference learning unless a broader future context can expose it.
3. **Latent understanding.** A representation may be useful in a future context not included in \(\mathcal C\). A narrow test family can therefore undercount learning.
4. **Causal attribution.** The transition model records experience-conditioned updates, but observational data alone may not establish that experience caused the change. Causal claims require an intervention or counterfactual design.
5. **Performance is criterion-relative.** A learner can improve on one distribution and worsen on another; no universal ranking follows without a task class and resource budget.
6. **Learning without explicit probabilities.** The stochastic formulation is convenient but not essential. Deterministic, set-valued, logical, and computational models can replace kernels.
7. **Non-behavioral conceptions.** Some accounts treat understanding, semantic knowledge, consciousness, or internal representational structure as intrinsically important even when no current test distinguishes them. This operational account does not settle those philosophical questions.

## 9. Propositions available immediately

These are structural observations, not deep new theorems.

**Proposition 1 (behavioral invariance).** If \(m\equiv_{\mathcal C,\mathcal T}m'\), then no evaluation procedure expressible as a test in \(\mathcal T\) and context in \(\mathcal C\) can distinguish the two states by observable future behavior.

*Reason.* This is exactly the definition of the equivalence relation. Its value is conceptual: it identifies the boundary of operationally meaningful internal change.

**Proposition 2 (success is not implied by learning).** Behavioral effectiveness alone implies no ordering of future risk.

*Reason.* The definition requires only a difference in at least one future behavioral law. The changed law can increase, decrease, or leave unchanged the selected risk functional.

**Proposition 3 (passive learning is a special case).** Any model with fixed, externally selected \(u_t\) is a special case of the interactive model.

*Reason.* Set \(\mu(\cdot\mid m_t)\) to the externally specified intervention distribution, independent of \(m_t\).

These propositions are nearly definitional. They are not presented as novel mathematical discoveries.

## 10. Research questions opened by this formalization

1. Can the test-relative behavioral criterion be strengthened with a principled, non-arbitrary notion of task relevance?
2. Which causal conditions distinguish learning from ordinary feedback control or transient adaptation?
3. Can learning quality be represented as a vector (generalization, calibration, transfer, sample efficiency, robustness, resource use) rather than a scalar?
4. Under what assumptions does information gain predict downstream learning value? When does it fail?
5. What is the weakest structure under which acquisition policy, update rule, representation, and evaluator can be treated as one dynamical system without losing explanatory distinctions?
6. Can recursive learning be characterized by a measurable improvement in the induced map from task distributions to post-learning performance?
7. What are the correct equivalence notions when internal representations matter even if current behavior does not expose them?

## 11. Position

Adopt this as a **working operational account**, not the final ontology of learning. It gives the project a common language while preserving competing possibilities. Its strongest claim is modest: for an interactive system, learning can be studied as experience-conditioned change in a carried-forward state, evaluated through its consequences for a declared family of future tests. Whether that change is informative, beneficial, general, robust, or recursive is then a set of further questions rather than hidden assumptions in the definition.
