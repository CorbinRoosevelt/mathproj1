# Two-stage adaptive inquiry: sequential weighting and identification failures

**Status:** exact two-stage finite calculation, 2026-12-21.  
**Artifact:** `research/scripts/sequential_inquiry_importance_weighting.py`.  
**Claim level:** exact likelihood-ratio identity in a finite model, plus explicit positivity and logging limitations.

## 1. Sequential design

There are two binary inquiry decisions (A_1,A_2). The behavior (data-collection) policy is history-dependent:
[
b_1(1)=	frac12,
qquad
b_2(1mid A_1=1)=	frac34,
qquad
b_2(1mid A_1=0)=	frac14.
]
The target policy deterministically chooses ((A_1,A_2)=(1,1)). The potential reward for an action path is
[
Y(a_1,a_2)=a_1a_2.
]
Thus the target-policy value is exactly (V(pi)=1).

Under the behavior policy, the target path occurs with probability
[
P_b(A_1=1,A_2=1)=	frac12cdot	frac34=	frac38.
]
The raw behavior-policy expected reward is therefore (3/8), not the target value.

## 2. Sequential likelihood ratio

For a general target policy (pi) and behavior policy (b), define the pathwise likelihood ratio
[
W_2=prod_{t=1}^{2}
rac{pi_t(A_tmid H_t)}{b_t(A_tmid H_t)},
]
where (H_t) is the observed history immediately before decision (t). In this deterministic-target example, (W_2=8/3) on path ((1,1)) and zero on all other paths. Consequently
[
mathbb E_b[W_2Y]
=	frac38cdot	frac83cdot1
=oxed{1=V(pi)}.
]

The identity is a finite change-of-measure calculation. It requires:
- **Consistency:** the observed reward on the realized path equals the corresponding potential reward.
- **Sequential exchangeability:** conditional on logged history, action assignment does not depend on relevant unobserved potential outcomes. Randomized behavior policies satisfy this by design.
- **Sequential positivity:** every action path assigned positive probability by the target policy must have positive probability under the behavior policy at each history it reaches.
- **Correct logging:** the behavior probabilities (b_t(A_tmid H_t)) must be known or consistently estimated.

For a stochastic target policy, the same product uses its conditional action probabilities. For a deterministic target policy, the numerator is one on the target action at each step and zero otherwise.

## 3. Positivity failure

Modify the behavior policy so that
[
b_2(1mid A_1=1)=0.
]
The target path ((1,1)) is now impossible under the data-collection policy. Consider two potential-reward worlds that agree on every path except ((1,1)), where one has reward zero and the other reward one. Because the behavior policy never visits that path, both worlds induce exactly the same observed-data distribution, but their target-policy values differ.

No reweighting can identify the target value from these data. This is not a high-variance problem: the relevant counterfactual is absent from support.

## 4. Why logging propensities matters

Even with support, the likelihood ratio depends on the actual conditional behavior probabilities. In the model above, the target path probability is (3/8), giving weight (8/3). If instead (b_2(1mid A_1=1)=1/4), the same target path has probability (1/8), requiring weight (8). Without the behavior probabilities, the analyst cannot compute the correct pathwise change of measure from the observed action path alone.

Estimating propensities is possible only with additional assumptions and data; it is not equivalent to knowing them. A learner that does not record its own query-selection probabilities may permanently lose information needed to evaluate alternative inquiry policies.

## 5. Interpretation for learning how to learn

This result adds a methodological invariant to the learning framework:

> A learner that wants to evaluate alternative inquiry strategies must preserve enough information about how its evidence was selected to reconstruct, or validly estimate, the relevant counterfactual evidence law.

The learner's own history and acquisition policy are part of the statistical design. Search, exploration, and record-keeping cannot be treated as separate afterthoughts. In sequential settings, the learner should log at least:
- the decision-time history/features used to choose a query;
- the available query options;
- the probability assigned to the chosen query;
- the resulting observation, including failures and missingness;
- costs and stopping decisions;
- the version of the policy that generated the action.

These logs do not by themselves guarantee identification, but they make the assumptions auditable.

## 6. Reproducibility and scope

Run:
```bash
python research/scripts/sequential_inquiry_importance_weighting.py
```

The exact-rational script checks the behavior reward mean (3/8), target value one, target-path probability (3/8), likelihood ratio (8/3), and the zero-support/logging examples. The core arithmetic was independently executed in-session; all assertions passed.

This is a two-step finite demonstration, not a general theorem for arbitrary partially observed adaptive learners. Extending it requires careful treatment of state transitions, censoring, nonstationarity, and histories that themselves depend on prior actions.
