# Episode-reset reduction: when stateful learners become bandit arms

**Status:** standard reduction with explicit reset and feedback assumptions; not a new bandit/PAC theorem.  
**Question:** under what conditions can complete stateful learners be treated as ordinary arms without confusing their internal trajectories?

## 1. Episode protocol

Fix a finite candidate set of complete meta-policies \(\Phi=\{\phi_1,\ldots,\phi_K\}\). An episode has horizon H and is initialized by:
- environment state \(X_0\sim\rho\);
- learner memory \(M_0=m_0\);
- fresh episode randomness independent of earlier episodes.

At the start of episode e, select one complete policy \(I_e\in\{1,\ldots,K\}\). Run that policy for the entire episode. Its acquisition choices, policy-specific observations, internal updates, and task decisions all occur within the episode. The total episode cost is \(Z_e(I_e)\in[0,1]\), after normalization. At episode end, discard the environment and learner state and reset to the common initialization.

The candidate's episode risk is
\[
R_i=\mathbb E[Z_e(i)].
\]
The expectation includes the candidate's own observation kernel and induced within-episode state trajectory. Thus policy-dependent observations are not a problem: they are part of the definition of each candidate's potential episode outcome.

## 2. Full-information evaluation across independent episodes

If all candidate outcomes can be evaluated on each sampled task/episode (for example, in a simulator, through independent parallel resets, or on a benchmark where the potential outcomes are available), and episodes are iid, then the finite-class Hoeffding/ERM theorem applies directly to \(Z_e(i)\). If a candidate has a true risk margin \(\Delta\) over a baseline, \(m>2\log(2K/\delta)/\Delta^2\) episodes suffice for empirical risk minimization to beat the baseline with probability at least \(1-\delta\).

The relevant random variable is the *whole resource-inclusive episode loss*, not a single time-step loss. Query costs, computation, and all within-episode state effects belong inside \(Z_e(i)\).

## 3. One selected policy outcome per episode

If only the selected policy's episode outcome is observed, and the conditional episode loss vector is fixed before the current arm draw (non-anticipation), then for selection probabilities \(p_e(i)>0\),
\[
\widehat Z_e(i)=\frac{\mathbf 1\{I_e=i\}Z_e(I_e)}{p_e(i)}
\]
is unbiased for the conditional expected episode loss of candidate i. This is the ordinary bandit reduction, now with each arm representing an entire stateful learner run from a reset.

The episode reset is essential. It makes each episode's initial conditions independent of which candidate was deployed in the previous episode. A candidate's within-episode learning remains fully stateful; it is simply encapsulated inside one arm outcome.

## 4. Exact reduction boundary

The reduction is valid when:
1. one candidate is selected for the **whole** episode;
2. every episode resets environment state and learner memory to a common protocol;
3. episodes are independent, or the episode-level loss process satisfies the chosen theorem's stated dependence assumptions;
4. the current episode's potential loss distribution is not changed in response to the current random arm draw;
5. the entire selected episode loss is observed and bounded;
6. the comparator is the best fixed complete candidate policy across episodes.

It does **not** justify switching candidates within an episode and treating the resulting costs as if each candidate had independently generated its own trajectory. Once a first candidate changes the within-episode state, the next candidate inherits that changed state. Nor does it compare against an unrestricted time-varying policy unless that richer comparator is explicitly included in the action space and theorem.

## 5. Contrast with persistent deployment

If the environment and learner memory persist across episode boundaries, the reset argument fails. The next episode's initial state may depend on prior selections, so the potential outcome \(Z_e(i)\) is no longer a fixed arm-loss distribution independent of the past. The correct model is then a controlled Markov process or another stateful online-control model, with regret defined against a trajectory-level comparator.

This gives a useful hierarchy:

- **Reset between rounds and episodes:** ordinary one-step/episodic bandit models may apply.
- **Reset between episodes, persistence within each episode:** complete learners can be bandit arms; their episode trajectory is the arm loss.
- **Persistence across candidate switches:** stateful control/Markovian bandit model; ordinary fixed-arm importance weighting is not sufficient.
- **Candidate class itself changes:** online model selection or program-generation problem in addition to control.

## 6. Proof boundary

The unbiasedness statement follows by conditioning on the pre-draw history:
\[
\mathbb E[\widehat Z_e(i)\mid\mathcal F_{e-1}]
=\frac{p_e(i)\mathbb E[Z_e(i)\mid\mathcal F_{e-1}]}{p_e(i)}.
\]
The finite-class ERM guarantee is Hoeffding plus a union bound over K bounded episode losses. Both are standard. The useful conceptual point is that *stateful within-episode learning is compatible with a bandit-arm abstraction if and only if the episode boundary genuinely resets the state relevant to future episodes and the comparator is fixed at the episode level.*

The reset condition is substantive, not bookkeeping. It must reset all state that affects later losses: environment state, learner memory, cached observations, resource depletion, and any persistent evaluator state. Resetting only the visible task label while retaining hidden memory does not meet the condition.
