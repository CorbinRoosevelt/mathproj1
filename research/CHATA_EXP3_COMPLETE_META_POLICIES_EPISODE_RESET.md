# EXP3 over complete learning procedures with episode resets

**Status:** standard finite-armed adversarial-bandit guarantee applied to complete stateful learners; proof included to pin down the feedback contract.  
**Question:** what guarantee survives when only one candidate learner's entire trajectory is observed per episode?

## 1. Episode-level bandit model

Let \(K\ge2\) and \(\Phi=\{\phi_1,\ldots,\phi_K\}\) be a finite class of complete meta-policies (the case K=1 has zero regret trivially). Each episode starts from a common reset distribution and fresh learner memory. One policy \(I_t\) is selected at the episode boundary and controls the entire episode. Its full trajectory loss \(L_t(I_t)\in[0,1]\) includes all query, computation, and decision costs, and all policy-specific observations and within-episode updates.

Assume the sequence of potential episode-loss vectors
\[
\ell_t=(L_t(1),\ldots,L_t(K))\in[0,1]^K
\]
is oblivious: it is fixed in advance, or sampled independently of all arm-selection randomization. The clean stochastic case is iid reset episodes with exogenous tasks and arm-specific observation randomness sampled independently of the learner's arm draws. Only \(L_t(I_t)\) is observed. This assumption rules out environments that react to the current or previous arm-selection randomization by changing the potential-loss process.

The comparator is the best fixed complete meta-policy across episodes:
\[
\min_{i\in[K]}\mathbb E\left[\sum_{t=1}^T L_t(i)\right].
\]

## 2. Algorithm

Initialize weights \(w_{1,i}=1\). At episode t, define
\[
q_t(i)=\frac{w_{t,i}}{\sum_jw_{t,j}},\qquad
p_t(i)=(1-\gamma)q_t(i)+\frac{\gamma}{K},
\]
where \(0<\gamma<1\). Sample \(I_t\sim p_t\), observe \(L_t(I_t)\), and form the importance-weighted estimate
\[
\widehat\ell_t(i)=
\frac{\mathbf 1\{I_t=i\}L_t(I_t)}{p_t(i)}.
\]
Update
\[
w_{t+1,i}=w_{t,i}\exp(-\eta\widehat\ell_t(i)).
\]
Assume \(0<\eta\le\gamma/K\). Since \(p_t(i)\ge\gamma/K\) and \(L_t(i)\le1\), this ensures \(0\le\eta\widehat\ell_t(i)\le1\).

## 3. Expected regret theorem

For every oblivious potential loss sequence (deterministic or random but independent of the learner's arm-selection randomization), the algorithm satisfies
\[
\boxed{
\mathbb E\left[\sum_{t=1}^T L_t(I_t)\right]
-\min_{i\in[K]}\mathbb E\left[\sum_{t=1}^T L_t(i)\right]
\le
\frac{\log K}{\eta}
+\frac{\eta K T}{2(1-\gamma)}
+\gamma T.
}
\]
The expectation includes the algorithm's randomization and the episode outcome randomness. The comparator is the fixed index minimizing expected cumulative potential loss, not a sample-dependent arm selected after observing the realized sequence. For \(T\) sufficiently large relative to K, choosing \(\gamma\) of order \(\sqrt{K\log K/T}\) and \(\eta\) of order \(\sqrt{\log K/(KT)}\) (so \(\eta\le\gamma/K\)) gives the usual \(O(\sqrt{KT\log K})\) expected regret. For small T, the trivial T bound can be used.

### Proof

Let \(W_t=\sum_iw_{t,i}\). For \(x\in[0,1]\), \(e^{-x}\le1-x+x^2/2\), so
\[
\log\frac{W_{t+1}}{W_t}
\le-\eta\sum_iq_t(i)\widehat\ell_t(i)
+\frac{\eta^2}{2}\sum_iq_t(i)\widehat\ell_t(i)^2.
\]
Summing and using \(W_1=K\), while \(W_{T+1}\ge w_{T+1,j}\) for every fixed j, gives
\[
\sum_t\sum_iq_t(i)\widehat\ell_t(i)
-\sum_t\widehat\ell_t(j)
\le\frac{\log K}{\eta}
+\frac{\eta}{2}\sum_t\sum_iq_t(i)\widehat\ell_t(i)^2.
\]
Condition on the loss vector and the pre-draw history. Importance weighting gives
\[
\mathbb E[\widehat\ell_t(i)]=L_t(i),
\]
and
\[
\mathbb E\left[\sum_iq_t(i)\widehat\ell_t(i)^2\right]
=\sum_i\frac{q_t(i)L_t(i)^2}{p_t(i)}
\le\sum_i\frac{q_t(i)}{(1-\gamma)q_t(i)}
=\frac{K}{1-\gamma}.
\]
Choose a deterministic index \(j^*\) minimizing \(\mathbb E\sum_tL_t(j)\), which exists because K is finite. Applying the potential inequality to this fixed comparator and taking expectations therefore bounds the q-weighted loss gap by
\[
\frac{\log K}{\eta}+\frac{\eta K T}{2(1-\gamma)}.
\]
Finally, the actual sampling distribution is \(p_t=(1-\gamma)q_t+\gamma\,\mathrm{Unif}\). Since losses lie in [0,1], replacing q by p adds at most \(\gamma\) per episode. This yields the stated bound. \(\square\)

## 4. Why this applies to stateful learners

Each arm is a *complete learning process*, not a one-step action. Its episode loss integrates its own:
- acquisition policy and observation kernel;
- internal learner-state updates;
- task decisions;
- query and computation costs;
- within-episode state transitions.

The arm's internal state may evolve arbitrarily during its episode. The reduction only requires that the episode ends with a genuine reset before the next arm is selected. This is exactly the reset-episode case described in CHATA_EPISODE_RESET_BANDIT_REDUCTION.md.

## 5. Failure boundary

The theorem does not apply as stated when:
- candidate policies are switched within an episode and inherit one another's changed state;
- learner memory, environment resources, or evaluator state persist across episodes;
- the environment reacts to the current random arm draw in a way that changes the potential loss vector;
- losses are unbounded or resource costs are omitted;
- the comparator is an unrestricted time-varying/history-dependent policy rather than the best fixed complete candidate.

In those cases the loss vector is not an exogenous episode-level arm vector. A controlled Markov/POMDP or stateful online-control model is required, and the comparator must be defined on induced trajectories.

## 6. Novelty boundary and next step

EXP3 and its proof are standard. The specific modeling lesson is that *policy-dependent information acquisition is compatible with bandit regret when the complete stateful learner is encapsulated in a reset episode*. The unresolved case is persistent state across candidate switches, where the meta-learner's action changes future occupancy and the comparator is trajectory-dependent.
