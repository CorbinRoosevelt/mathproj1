# A controlled-process semantics for recursive learners

**Status:** coordinator framework note; standard finite-horizon POMDP formulation, not a new theorem.  
**Motivation:** make trajectory-level comparisons well-defined when acquisition policies change observations and actions alter future states.

## 1. State variables

Let:
- \(x_t\in\mathcal X\) be the environment/task state;
- \(m_t\in\mathcal M\) be the learner's persistent internal state (representation, posterior, memory, current procedure, and any finite meta-level state);
- \(q_t\in\mathcal Q\) be an information-acquisition action;
- \(o_t\in\mathcal O\) be the resulting observation;
- \(a_t\in\mathcal A\) be the task-facing action/decision.

A finite controlled partially observed model is specified by:
\[
o_t\sim K(\cdot\mid x_t,m_t,q_t),\qquad
x_{t+1}\sim P(\cdot\mid x_t,m_t,q_t,o_t,a_t),
\]
\[
m_{t+1}=U(m_t,q_t,o_t,a_t).
\]
The learner observes its history, not necessarily \(x_t\). The acquisition kernel may depend on the learner state and chosen query. Both acquisition and task-facing actions may alter the future environment state through P.

The per-round cost is
\[
c(x_t,m_t,q_t,o_t,a_t)\in[0,C],
\]
and includes information, computation, and task-action costs. A complete learning policy \(\pi\) maps available histories (equivalently, its sufficient information state) to query and task actions.

## 2. The comparator is a trajectory value

For initial distribution \(\rho\) on \(x_1\), initial learner state \(m_1\), and horizon H, define
\[
J_H(\pi;\rho,m_1)
=\mathbb E_{\rho,K,P,\pi}
\left[\sum_{t=1}^{H}c(x_t,m_t,q_t,o_t,a_t)\right].
\]
This is the object to compare when policies alter future states or their own future information. The same \(\rho,m_1,H\), transition law, and cost convention must be used for every candidate.

This comparator differs from a one-step conditional arm risk. The latter fixes a current context/state and integrates over one policy's current observation kernel; it does not include the policy-induced future occupancy distribution.

## 3. Belief-state dynamic programming

If the model \(K,P\) is known and the environment state is hidden, define the belief \(b_t(x)=P(x_t=x\mid h_t)\). After query q and observation o:
\[
P(o\mid b,m,q)=\sum_x b(x)K(o\mid x,m,q),
\]
\[
b^o(x)=\frac{b(x)K(o\mid x,m,q)}
{\sum_z b(z)K(o\mid z,m,q)}.
\]
After task action a, the predictive next belief is
\[
b'(x')=\sum_x b^o(x)P(x'\mid x,m,q,o,a).
\]
The finite-horizon optimal value obeys the Bellman recursion
\[
V_{H+1}(b,m)=0,
\]
\[
V_t(b,m)=\min_{q\in\mathcal Q}
\sum_o P(o\mid b,m,q)
\min_{a\in\mathcal A}
\left[
\bar c(b,m,q,o,a)
+\sum_{x'}b'(x')V_{t+1}(b',U(m,q,o,a))
\right],
\]
where
\[
\bar c(b,m,q,o,a)=\sum_x b^o(x)c(x,m,q,o,a).
\]
The order “query, observe, then act” is a modelling choice; other tasks may have a different order and therefore a different Bellman equation. If query costs are incurred before observing o, put that cost outside the observation-conditioned inner term.

For finite spaces and finite horizon this is a well-defined dynamic program. It is a benchmark when the transition and observation model are known, not a solution to learning an unknown model or inventing a better model class.

## 4. What recursive improvement becomes in this semantics

The internal state m can contain a current object-level learner, its acquisition/update rule, and a finite representation of a meta-learner that modifies those rules. If the complete tuple is finite and its update is Markovian given \((m,q,o,a)\), the hierarchy is represented in one enlarged state and the Bellman equation applies to that enlarged state.

This is a state sufficiency statement only. It does not imply that meta-levels are conceptually identical, that the enlarged state is small, that the transition law is known, or that a finite representation exists for arbitrary recursive programs. The state may grow combinatorially with the represented hierarchy.

## 5. Evaluation protocol for candidate meta-policies

For a finite candidate class \(\Phi\), one can define the trajectory loss \(Z(\pi,\tau)\) by resetting each independent episode/task \(\tau\) to the same initial protocol and running \(\pi\) for H steps. Then \(Z\in[0,1]\) after normalization gives the finite-class Hoeffding/ERM theorem already recorded in ChatC Entry 83, provided evaluation episodes are iid and independent of policy selection.

If only one candidate is deployed per episode and only its episode outcome is observed, the comparison is a bandit problem over episode-level trajectory losses. Importance weighting can estimate expected episode loss under a non-anticipating episode protocol, but it may have high variance.

If candidates are switched *within* an episode, their later state distributions depend on earlier selected candidates. It is invalid to treat each policy's standalone episode loss as the loss of that policy on the mixed trajectory. The persistent-state counterexample in CHATA_PERSISTENT_STATE_BANDIT_COUNTEREXAMPLE.md demonstrates this with two states and two rounds.

## 6. Research boundary

The controlled-process formulation separates three problems that must not be conflated:

1. **Planning with a known model:** solve the finite-horizon Bellman recursion.
2. **Learning a model or belief while acting:** estimate unknown \(K,P\) from policy-dependent observations; control must account for uncertainty and exploration.
3. **Improving the learning procedure itself:** enlarge or modify the policy class / update mechanism, then evaluate on fresh episodes or use a valid online regret comparator.

A strong next theorem would specify which of these is being solved. A generic “learner gets better at learning” statement is not yet a mathematical target until the task distribution, initial-state protocol, observation model, policy class, trajectory loss, and comparator are fixed.

**Novelty boundary:** the POMDP belief-state and Bellman constructions are standard. The contribution of this note is to align the programme's vocabulary—acquisition, persistent learner state, recursive updates, and trajectory evaluation—inside one explicit semantics, and to prevent one-round bandit guarantees from being silently applied to stateful policy trajectories.
