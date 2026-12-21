# Finite-horizon stateful inquiry: pathwise change of measure

**Status:** exact three-step finite-state audit, 2026-12-21.  
**Artifact:** `research/scripts/finite_horizon_stateful_inquiry.py`.  
**Claim level:** elementary finite-horizon identity under explicit assumptions, with an exact enumerated example.

## 1. Model

Let (S_t) be the learner's inquiry state and (H_t) its observed history before action (A_t). The environment supplies an observation (O_{t+1}) and updates the state through a policy-invariant kernel
[
P(o_{t+1},s_{t+1}mid h_t,a_t).
]
The behavior policy (b_t(amid h_t)) generates logged data; the target inquiry policy (pi_t(amid h_t)) is the policy whose expected return is to be evaluated. The horizon is finite, (t=1,ldots,H), and a trajectory reward (R) is a measurable function of the complete trajectory.

Assume:
1. **Consistency:** the realized transition and reward equal the potential transition and reward under the realized action history.
2. **Sequential exchangeability:** conditional on logged history, action assignment under the behavior design is independent of future potential outcomes. Randomized action assignment conditional on history is sufficient.
3. **Sequential positivity:** whenever (pi_t(amid h)>0) at a history reachable under (pi), (b_t(amid h)>0).
4. **Invariant environment kernel:** conditional on history and action, the observation/state transition mechanism is the same under behavior and target policies.
5. **Correct propensities:** the conditional behavior probabilities are known or consistently estimated and logged at decision time.

## 2. Finite-horizon identity

For a trajectory generated under (b), define
[
W_H=prod_{t=1}^{H}
rac{pi_t(A_tmid H_t)}{b_t(A_tmid H_t)}.
]
Then, for any integrable trajectory functional (R),
[
oxed{mathbb E_b[W_HR]=mathbb E_pi[R].}
]

**Proof (finite path expansion).** For any complete trajectory (	au=(a_1,o_2,s_2,ldots,a_H,o_{H+1},s_{H+1})), its probability under policy (mu) factors as
[
P_mu(	au)=
prod_{t=1}^{H}
mu_t(a_tmid h_t)
P(o_{t+1},s_{t+1}mid h_t,a_t).
]
On trajectories with positive target probability, sequential positivity makes the ratio well-defined, and
[
P_b(	au)W_H(	au)
=
prod_{t=1}^{H}
pi_t(a_tmid h_t)
P(o_{t+1},s_{t+1}mid h_t,a_t)
=P_pi(	au).
]
Summing (R(	au)) over the finite trajectory space proves the identity. The same argument applies to countable spaces with the usual absolute-integrability conditions, but no such extension is needed for the finite model here. (square)

This is a change-of-measure identity, not a guarantee of low variance. Long products of likelihood ratios can be unstable even when the identity is valid.

## 3. Exact three-step stateful example

The script uses binary state (S_t), binary query action (A_t), and binary observation (O_{t+1}). The state update is
[
S_{t+1}=(S_t+A_t+O_{t+1})mod 2.
]
The observation kernel is common to both policies:
[
P(O_{t+1}=1mid s,a)=
egin{cases}
1/4,&s+a	ext{ even},\
3/4,&s+a	ext{ odd}.
end{cases}
]
The behavior policy chooses action one with probability (1/3) in state zero and (2/3) in state one. The target policy chooses action one in state zero and action zero in state one. Every target action has positive behavior probability at its reached state.

The trajectory reward is the fraction of the three queries that use action one:
[
R(	au)=rac{A_1+A_2+A_3}{3}.
]
Exact enumeration gives:
[
mathbb E_b[R]=	frac7{18},qquad
mathbb E_pi[R]=oxed{	frac56},qquad
mathbb E_b[W_3R]=oxed{	frac56}.
]
Thus the target value differs from the behavior value, and the pathwise weighting identity recovers it exactly in expectation. The script enumerates all positive-probability paths using `Fraction` arithmetic.

## 4. Adaptive stopping

A stopping decision can be represented as an additional action, (	exttt{STOP}), with an absorbing terminal state. If stopping probabilities differ between behavior and target policies, their ratio must be included in (W_H), just like any other action probability. If the data collection stops recording at a history-dependent point but the stopping event/probability is omitted, the observed path likelihood is incomplete and the change-of-measure calculation is not justified.

There is an important distinction:
- **Policy stopping:** the learner deliberately chooses (	exttt{STOP}); include it as an action in the trajectory.
- **Censoring:** observations become unavailable for reasons not represented as an action; identification requires a censoring model or assumptions such as conditional independent censoring and positive observation probability.

Treating these as the same event hides a source of selection bias.

## 5. Failure modes

- **Positivity failure:** if behavior assigns zero probability to an action that target policy needs at a reachable history, target trajectories are absent from behavior support. No finite weight can reconstruct them nonparametrically.
- **Unlogged propensities:** the likelihood ratio cannot be calculated from action labels alone when the behavior probabilities are unknown.
- **Unobserved confounding:** if the behavior action depends on hidden information predictive of future outcomes not included in (H_t), sequential exchangeability fails.
- **Policy-dependent environment:** if actions change the task population or transition mechanism in ways not included in the state/transition model, one cannot reuse a policy-invariant observation kernel without further causal modelling.
- **Extreme weights:** positivity may hold mathematically while tiny behavior probabilities make estimation practically unstable.

## 6. Reproducibility and scope

Run:
```bash
python research/scripts/finite_horizon_stateful_inquiry.py
```

The exact script was executed independently in-session. It checked that behavior and target path laws normalize, that the behavior return is (7/18), and that direct target evaluation equals the sequentially weighted behavior expectation (5/6).

The theorem is standard finite-horizon change of measure under its stated assumptions. Its relevance here is organizational: a learner that wants to improve its inquiry policy needs a state/history representation and evidence log rich enough to support valid counterfactual evaluation. It is not a proof that every learning system can or should use importance weighting.
