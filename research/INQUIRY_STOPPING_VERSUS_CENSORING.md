# Inquiry stopping versus censoring: exact identification boundary

**Status:** exact finite counterexample and weighting calculation, 2026-12-21.  
**Artifact:** `research/scripts/inquiry_stopping_vs_censoring.py`.  
**Claim level:** exact missing-data calculations under stated assumptions.

## 1. The distinction

A learner can stop because its policy chooses to stop, or the record of its inquiry can disappear because an observation is censored. These are not interchangeable.

- **Policy stopping:** (	exttt{STOP}) is an action selected by the learner. It is part of the observed trajectory and has a policy probability.
- **Censoring:** the learner or evaluator fails to observe an outcome that would otherwise belong to the trajectory. The censoring indicator and its mechanism must be modelled.

If (	exttt{STOP}) is an action, it belongs in the sequential action likelihood ratio. If an outcome is censored, the action likelihood ratio alone does not recover it.

## 2. Known conditionally independent censoring

Let (Yin{0,1}) be an outcome and (Cin{0,1}) indicate whether it is observed. Suppose
[
P(C=1mid Y,H,A)=g(H,A)>0,
]
so censoring is independent of (Y) conditional on recorded history and action, and (g) is known. Then
[
mathbb Eleft[rac{CY}{g(H,A)}middle|H,Aight]
=mathbb E[Ymid H,A].
]
In the exact example (P(Y=1)=1/2) and (g=1/2), so the observed joint mass (P(C=1,Y=1)=1/4) divided by (g) recovers the mean (1/2).

For a sequential trajectory, the relevant observation probability is generally a product of conditional observation probabilities along the path. The inverse observation weight must be combined with the action-policy likelihood ratio when both action selection and outcome observation are selective. This requires sequential conditional independence and positive observation probability at every target-relevant history.

## 3. Informative unlogged censoring: non-identification

Here are two exact worlds with identical observed-data distributions.

**World 1**
[
P(Y=1)=	frac12,qquad P(C=1mid Y=1)=P(C=1mid Y=0)=	frac12.
]

**World 2**
[
P(Y=1)=	frac14,qquad
P(C=1mid Y=1)=1,quad
P(C=1mid Y=0)=	frac13.
]

In both worlds:
[
P(C=1,Y=1)=	frac14,quad
P(C=1,Y=0)=	frac14,quad
P(C=0)=	frac12.
]
Thus every observed record—observed positive, observed negative, or missing—has the same probability. But the latent outcome means differ:
[
mathbb E_1[Y]=	frac12,qquad mathbb E_2[Y]=	frac14.
]
No estimator based only on the observed data can distinguish these worlds. Without a censoring model, observed covariates sufficient to justify conditional independent censoring, an instrument/other identifying design, or sensitivity assumptions, the outcome mean is not identified.

## 4. Policy stopping as an observed action

For example, suppose a learner chooses (	exttt{STOP}) with probability (1/3) and (	exttt{QUERY}) with probability (2/3). Both outcomes are recorded as actions. When evaluating a different stopping policy, the stopping/action probabilities enter the sequential likelihood ratio exactly as query probabilities do. No missing-outcome correction is needed merely because the learner intentionally stopped; the target trajectory terminates there.

If the evaluator silently drops trajectories after a stopping decision, however, that is no longer fully logged policy stopping. It is censoring of the post-stop record and requires an explicit estimand and observation model.

## 5. Combined action and observation weights

For a finite horizon with action policy (mu_t) and observation indicator (C_t), one possible factorization under sequential conditional independence is
[
W_H^{m combined}
=
prod_{t=1}^{H}
rac{pi_t(A_tmid H_t)}{b_t(A_tmid H_t)}
cdot
rac{g_t^{m target}(C_tmid H_t,A_t)}
     {g_t^{m behavior}(C_tmid H_t,A_t)}.
]
For ordinary inverse-probability-of-observation correction where the target estimand requires complete outcomes, the relevant factor may be (C_t/g_t(H_t,A_t)). The precise weight depends on the estimand and observation design; there is no universal censoring multiplier that can be appended without specifying them.

## 6. Reproducibility and scope

Run:
```bash
python research/scripts/inquiry_stopping_vs_censoring.py
```

The exact-rational script checks the independent-censoring recovery, the two observationally identical informative-censoring worlds with distinct latent means, and the explicit (	exttt{STOP})/(	exttt{QUERY}) action distribution. Its core calculations were independently executed in-session and passed.

The key lesson for epistemic-method learning is that a learner must distinguish:
- choosing not to investigate further;
- failing to obtain an answer;
- obtaining an answer but failing to record it;
- losing access to an outcome through an external observation process.

A method that treats all four as the same kind of "dead end" will mislearn both the environment and its own inquiry competence.
