# Partial-feedback meta-learning with policy-dependent acquisition

**Status:** coordinator research note; finite-policy model and exact estimator identity.  
**Scope:** this is a deliberately narrow stochastic/adaptive bandit abstraction. It is not a universal model of learning, and the result below is not a new bandit theorem.

## 1. Why full-information regret does not directly apply

A meta-policy is not merely a prediction rule. It may choose a query, incur a query cost, receive an observation from a policy-specific channel, update its object-level state, and then act. If two meta-policies choose different queries, their observation histories differ. The loss that policy B *would have incurred* after policy A's query is generally not observed, and may not even be defined on the realized history without a counterfactual convention.

Thus the full-information update
\[
Q_{t+1}(i)\propto Q_t(i)e^{-\eta\ell_t(i)}
\]
cannot be implemented merely from the deployed trajectory when only one policy's outcome is seen.

## 2. A minimal finite-policy model

Let there be N complete meta-policies, called arms, indexed by i. At round t:

1. The environment/task state \(\theta_t\) is drawn or selected.
2. The meta-learner chooses arm \(I_t\) with conditional probabilities \(p_t(i)\).
3. Arm i chooses its own acquisition action, receives an observation from its own kernel \(K_i(\cdot\mid\theta_t)\), performs its own update/decision, and incurs total loss \(L_t(i)\in[0,1]\). This loss includes query, computation, and decision costs.
4. Only \(L_t(I_t)\) is observed.

For the cleanest theorem, assume each arm has a well-defined conditional expected loss
\[
\mu_t(i)=\mathbb E[L_t(i)\mid\mathcal F_{t-1},\theta_t],
\]
where the expectation integrates over that arm's own observation and internal randomization. The task/context and loss mechanism may be adaptive to the past, but must be fixed before the current arm draw; it cannot react to the current random choice. This is a non-anticipation condition.

This formulation does **not** require the arms to share observations. It compares their conditional expected round costs under the same task/context, each under its own acquisition channel. If the task itself is only partially observed, or if deploying one arm changes future task states, then this is not yet the right comparator model; the environment state and induced dynamics must be included.

## 3. Importance weighting is unbiased

For a chosen distribution p_t with p_t(i)>0, define
\[
\widehat\mu_t(i)=
\frac{\mathbf 1\{I_t=i\}L_t(I_t)}{p_t(i)}.
\]
Conditioning on the past and the current task/context,
\[
\mathbb E[\widehat\mu_t(i)\mid\mathcal F_{t-1},\theta_t]
=\frac{p_t(i)\mu_t(i)}{p_t(i)}
=\mu_t(i).
\]
So the unobserved arm losses need not be imputed: the importance-weighted estimate is unbiased for each arm's conditional expected loss. The price is variance, which becomes large when p_t(i) is small. Explicit exploration (a positive lower bound on p_t(i)) controls this variance at the cost of sometimes deploying a currently inferior policy.

The identity is elementary, but it identifies the exact information requirement: the selected arm's loss must be observed, the selection probability must be known and positive, and the loss must be bounded (or have separately controlled tails).

## 4. Exact two-arm example

Suppose there are two query policies:

- A queries a diagnostic channel costing 0.08 and then has expected decision error 0.10, so total expected loss is 0.18.
- B uses a cheap channel costing 0.01 and has expected decision error 0.25, so total expected loss is 0.26.

If the meta-learner selects A with probability 1/4 and B with probability 3/4, then the importance-weighted estimates have expectations
\[
\mathbb E[\widehat\mu(A)]=(1/4)(0.18)/(1/4)=0.18,
\qquad
\mathbb E[\widehat\mu(B)]=(3/4)(0.26)/(3/4)=0.26.
\]
On any one round, one estimate is zero and the selected estimate is inflated; the estimate is not a low-variance pointwise reconstruction of both policies' losses. Repetition is what makes the averages informative.

If the learner never selects B, then p(B)=0 and no unbiased estimator of B's loss can be formed from its own data. This is not a technical nuisance: a policy whose acquisition action is never tried supplies no empirical evidence about its channel.

## 5. What is and is not being compared

There are at least three distinct objects:

- **Realized trajectory loss:** the actual random loss under the one policy deployed.
- **Conditional arm risk:** \(\mu_t(i)\), integrating over that arm's own observation and randomization on the current task/context.
- **Counterfactual trajectory value:** the long-run outcome if a different policy had been deployed, potentially changing later states, observations, and tasks.

The importance-weighted identity estimates the second object. It does not identify the third in a stateful environment with policy-dependent future dynamics. Treating these as interchangeable would silently assume away the central acquisition problem.

## 6. A bounded next theorem target

A standard adversarial-bandit algorithm can combine the estimates above to obtain expected regret against the best fixed arm, under the non-anticipating bounded-loss model. The standard rate is of order \(\sqrt{TN\log N}\) (with constants and algorithm depending on the chosen EXP3 variant). I have not promoted that rate here as a proved new result; it is a standard theorem to import only after fixing the exact sampling/update convention.

The harder research target is not the finite-arm bandit reduction. It is to relax the fixed-arm abstraction while retaining a meaningful comparator when:
- the candidate policy set can be expanded by the learner;
- an arm's internal state persists and its observations alter later behavior;
- actions change the future information available to every candidate;
- query/computation budgets are path-dependent;
- the task distribution itself may shift in response to the deployed learner.

A plausible route is to model each complete learner as a policy in a controlled partially observed process, then compare policies by value in a common initial-state distribution. But regret bounds then depend on horizon, state, mixing/occupancy, and feedback assumptions; they do not follow from the one-step bandit identity alone.

## 7. Falsification checklist

Any claimed extension should answer all of the following explicitly:

1. What is the per-round loss random variable, and does it include acquisition and computation?
2. Is each candidate's loss defined under its own observation kernel?
3. What is observed after deploying candidate i?
4. Are selection probabilities known and strictly positive?
5. Is the environment non-anticipating, or can it react to the current random choice?
6. Is the comparator a fixed arm, a changing sequence, or a full counterfactual policy trajectory?
7. Does a policy's action alter future states or only its own within-round observation?
8. Are costs bounded, and what exploration/variance price follows?

**Conclusion:** partial feedback does not destroy mathematical comparison, but it changes the object being compared. The unbiased estimator is valid for conditional one-round arm risk. It is not a licence to infer unobserved counterfactual histories. This distinction should govern any attempt to unify recursive learning with active information acquisition.


## 8. Exact variance cost of exploration

The same conditioning gives a precise second-moment identity:
[
\mathbb E[\widehat\mu_t(i)^2\mid\mathcal F_{t-1},\theta_t]
=\frac{\mathbb E[L_t(i)^2\mid\mathcal F_{t-1},\theta_t]}{p_t(i)}.
]
Consequently,
[
\operatorname{Var}(\widehat\mu_t(i)\mid\mathcal F_{t-1},\theta_t)
=\frac{\mathbb E[L_t(i)^2\mid\cdots]}{p_t(i)}-\mu_t(i)^2
\le \frac{1}{p_t(i)},
]
using 0≤L≤1. Thus a uniform exploration floor p_t(i)≥γ/N bounds this conditional variance by N/γ. The bound is crude but explicit: decreasing the probability of trying an arm increases the worst-case uncertainty of its estimate.

In the deterministic two-arm example above:
- A has estimate 0.72 with probability 1/4 and 0 otherwise, so variance is 0.0972.
- B has estimate 0.26/(3/4)=0.346666… with probability 3/4 and 0 otherwise, so variance is 0.022533… .

These are variances of one-round estimates, not of the underlying arm losses. They show why unbiasedness alone is not a complete learning guarantee: a policy can be unbiased yet statistically unusable over a short horizon if its sampling probability is too small.
