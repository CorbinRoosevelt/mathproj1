# ChatA: sequential meta-learning with online PAC-Bayes regret

**Status:** deterministic full-information regret theorem for sequential selection among recursively structured learners.  
**Question:** what can be guaranteed when the meta-learner updates its distribution over learning procedures after every task, rather than selecting once from a batch?

## 1. Protocol and assumptions

Let \(\Phi\) be a countable class of candidate learning procedures and let \(P\) be a prior fixed before the sequence begins. At meta-round \(t=1,\ldots,T\), a task arrives and induces a loss function
\[
\ell_t:\Phi\to[0,1].
\]
The loss includes all task-level prediction error, information-acquisition cost, computation cost, and any other declared resource penalty. Assume **full information**: after round \(t\), the meta-learner can evaluate \(\ell_t(\phi)\) for every candidate \(\phi\), or has an equivalent counterfactual evaluation oracle. This assumption is strong and will be relaxed separately.

The learner maintains a distribution \(Q_t\) and deploys a candidate drawn from it (or uses its mixture when that is operationally meaningful). Define
\[
Q_1=P,\qquad
Q_{t+1}(\phi)=
\frac{Q_t(\phi)e^{-\eta\ell_t(\phi)}}
{\mathbb E_{\psi\sim Q_t}e^{-\eta\ell_t(\psi)}},
\]
where \(\eta>0\) is a learning rate.

For a comparator distribution \(Q\ll P\), its cumulative expected loss is
\[
L_T(Q)=\sum_{t=1}^T\mathbb E_{\phi\sim Q}\ell_t(\phi).
\]
The online learner's cumulative mixture loss is
\[
L_T^{\rm alg}=\sum_{t=1}^T\mathbb E_{\phi\sim Q_t}\ell_t(\phi).
\]

## 2. Online PAC-Bayes regret theorem

**Theorem.** For every sequence of loss functions \(\ell_1,\ldots,\ell_T\in[0,1]^\Phi\), every comparator distribution \(Q\ll P\), and every \(\eta>0\),
\[
\boxed{
L_T^{\rm alg}
\le L_T(Q)+\frac{\mathrm{KL}(Q\Vert P)}{\eta}
+\frac{\eta T}{8}.
}
\]
Consequently, optimizing \(\eta\) for a comparator with positive KL gives
\[
L_T^{\rm alg}-L_T(Q)
\le \sqrt{\frac{T\,\mathrm{KL}(Q\Vert P)}{2}}.
\]
For a point-mass comparator \(Q=\delta_\phi\), the complexity term is \(\log(1/P(\phi))\).

### Proof

Set
\[
Z_t=\mathbb E_{\phi\sim P}
\exp\left(-\eta\sum_{s=1}^t\ell_s(\phi)\right),
\qquad Z_0=1.
\]
The exponential-weights update gives
\[
\log\frac{Z_t}{Z_{t-1}}
=\log\mathbb E_{\phi\sim Q_t}e^{-\eta\ell_t(\phi)}.
\]
By Hoeffding's lemma for a random variable in [0,1],
\[
\log\mathbb E_{Q_t}e^{-\eta\ell_t}
\le -\eta\mathbb E_{Q_t}\ell_t+\frac{\eta^2}{8}.
\]
Summing over t,
\[
\log Z_T\le -\eta L_T^{\rm alg}+\frac{\eta^2T}{8}.
\]
On the other hand, the change-of-measure variational inequality gives
\[
\log Z_T
=\log\mathbb E_P e^{-\eta\sum_t\ell_t}
\ge -\eta L_T(Q)-\mathrm{KL}(Q\Vert P).
\]
Combining and rearranging proves the bound. Optimizing \(\mathrm{KL}/\eta+\eta T/8\) yields the square-root form. \(\square\)

## 3. Why this is a distinct result from batch PAC-Bayes

The batch theorem allows a posterior to be chosen after seeing a fixed sample and controls its population risk under an iid task distribution. The present theorem allows the meta-learner to update its policy distribution continually as tasks arrive. The loss sequence may be adversarial and need not be iid or stationary. The guarantee is regret against any fixed comparator distribution in the prior's support.

This is a meaningful robustness change: stationarity is no longer required for the regret statement. But the comparator is fixed across the horizon. The theorem does not promise that the learner tracks a comparator that changes arbitrarily over time.

## 4. Recursive-learning interpretation

Each \(\phi\) can encode a complete recursive learner: a base learner, its query strategy, a meta-rule that modifies the query strategy, and further internal adaptation. The outer exponential-weights state \(Q_t\) is itself a meta-learning mechanism that reallocates probability among these complete procedures after each task.

The theorem thus gives a two-level operational picture:
- inside each candidate \(\phi\), arbitrary specified learning and meta-learning dynamics occur;
- outside, the meta-learner adapts its distribution over those candidates using observed task losses.

The bound controls cumulative external performance of the outer adaptation relative to any fixed comparator distribution. It does not prove that the internal recursive hierarchy has collapsed, nor that the outer distribution is the unique or universally optimal meta-state.

## 5. Assumption audit: the feedback problem

The full-information condition is a substantial restriction. In many real learning settings, only the loss of the deployed candidate is observed. Evaluating every alternative procedure on the same task may be impossible because:
- the alternatives would have gathered different observations;
- their actions change the environment trajectory;
- counterfactual outcomes are not recorded;
- running every candidate may exceed the resource budget.

If only one sampled candidate's loss is revealed, the update above cannot be computed. One then needs a bandit-feedback algorithm, importance-weighted loss estimates, and exploration. If policies induce different query histories, the observation process itself is policy-dependent; unbiased counterfactual evaluation is not automatic. This is a central research boundary, not a technical footnote.

## 6. Next theorem target

The next step is a finite-policy bandit version where only the selected learning procedure's task loss is observed. A clean first model should assume:
1. a finite candidate set \(\Phi\);
2. losses in [0,1];
3. a task-level loss vector fixed before the meta-action on each round;
4. one selected candidate and its loss observed;
5. an explicit query/compute cost for exploration.

That model can establish what is possible under partial feedback. A second model should then allow candidate policies to induce different observation kernels, exposing the extra difficulty created when information acquisition changes what can be learned about alternatives.

**Novelty boundary:** this is the standard exponential-weights / online PAC-Bayes regret argument, not claimed as new. The research value is the explicit distinction between batch generalization, sequential regret, and policy-dependent partial feedback for recursive learning systems.
