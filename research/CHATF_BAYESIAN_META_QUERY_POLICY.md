# ChatF: Bayesian meta-learning of a query-channel policy

**Assignment:** M-ChatA-LEARN-001  
**Status:** exact finite adaptive-policy model reproduced  
**Scope:** two possible stationary channel configurations, two calibration queries, exact held-out expected accuracy.

## Reproducible artifact

- Script: scripts/chatf_meta_query_policy.py
- Commit: 2fb74cf58635afbbe0d202a9896e2af80df56a00
- Git blob SHA: 92f8f0fe5b3cfdcd5395fae0c6931e7ca8feffb3
- Runtime: Python 3.13.5, standard library only.
- The exact fetched source bytes were hashed with the Git blob formula, matched the repository SHA, and were compiled/executed in a fresh namespace. Exit code: 0.

## 1. Hidden channel state and active calibration

There are two possible stationary environments:
- H_A: channel A has correctness probability 9/10; channel B has 3/5.
- H_B: channel A has correctness probability 3/5; channel B has 9/10.

The prior is uniform:
\[
P(H_A)=P(H_B)=\frac12.
\]

The learner chooses channel A for two labelled calibration experiments. Each outcome is one bit: 1 if the query's prediction was correct, 0 otherwise. Conditional on the hidden environment, the two outcomes are independent Bernoulli trials with A's corresponding correctness probability.

After observing both outcomes, the learner updates its posterior \(P(H_A\mid\text{data})\) exactly and chooses whichever channel has higher posterior expected held-out accuracy. This changes the query-selection policy itself, not merely an object-level prediction.

## 2. Every calibration history and exact Bayesian update

For an outcome sequence with k successes, the posterior is:

| A calibration outcomes | P(H_A | data) | Held-out policy |
|---|---:|---|
| (0,0) | 1/17 | B |
| (0,1) | 3/11 | B |
| (1,0) | 3/11 | B |
| (1,1) | 9/13 | A |

For example, after two successes, the likelihoods are:
\[
P(1,1\mid H_A)=\left(\frac9{10}\right)^2,\qquad
P(1,1\mid H_B)=\left(\frac35\right)^2.
\]
With equal prior odds this gives
\[
P(H_A\mid1,1)
=\frac{81/100}{81/100+36/100}
=\frac9{13}.
\]
The posterior expected accuracy of A is then
\[
\frac9{13}\frac9{10}+\frac4{13}\frac35
=\frac{21}{26},
\]
while that of B is
\[
\frac9{13}\frac35+\frac4{13}\frac9{10}
=\frac9{13}.
\]
So choosing A is strictly optimal after two successes.

For zero successes, the posterior is \(1/17\), so B is preferred; for one success, it is \(3/11\), so B is also preferred. The script enumerates all four ordered histories exactly.

The marginal probabilities of the histories are:
\[
P(0,0)=\frac{17}{200},\quad
P(0,1)=P(1,0)=\frac{33}{200},\quad
P(1,1)=\frac{117}{200}.
\]
They sum to one.

## 3. Held-out performance of the adaptive policy

For each calibration history, the script computes the posterior expected accuracy of the chosen channel. The conditional values are:
\[
\begin{array}{c|c|c}
\text{history}&\text{chosen channel}&
E[\text{held-out accuracy}\mid\text{history}]\\\hline
(0,0)&B&15/17\\
(0,1)&B&9/11\\
(1,0)&B&9/11\\
(1,1)&A&21/26
\end{array}
\]

Averaging over all calibration histories:
\[
\begin{aligned}
E[\text{accuracy}_{\rm adaptive}]
&=\frac{17}{200}\frac{15}{17}
+2\frac{33}{200}\frac9{11}
+\frac{117}{200}\frac{21}{26}\\
&=\frac{327}{400}.
\end{aligned}
\]

A fixed policy that always uses B has prior-averaged held-out accuracy
\[
E[\text{accuracy}_{B}]
=\frac12\frac35+\frac12\frac9{10}
=\frac34.
\]
Therefore the adaptive policy gains
\[
\frac{327}{400}-\frac34=\frac{27}{400}>0
\]
in expected held-out accuracy under this model.

The calibration episodes' own accuracy and their resource cost are not included in this held-out metric. This must not be presented as a free improvement.

## 4. Interpretation

This is a minimal model of meta-learning:
- object-level action: query a channel to predict the current labelled target;
- acquired information: correctness feedback from the selected channel;
- meta-state: posterior over which channel configuration is active;
- meta-update: Bayesian conditioning on the calibration outcomes;
- policy change: choose A or B based on posterior expected held-out accuracy;
- external criterion: expected accuracy on future tasks under the same stationary channel configuration.

The learner's information acquisition is active because it chooses A for calibration. The learned object is not the target bit alone; it also learns which query mechanism is more reliable and changes the query policy accordingly.

## 5. Limits and adversarial check

The positive expected gain is relative to the declared prior and stationary channel model. It does not imply improvement in every hidden environment or every calibration history. In particular, if H_B is true but the two A-calibration outcomes happen to be (1,1), the posterior still selects A; on that realised environment A's held-out accuracy is only 3/5, while B would achieve 9/10. Bayesian policy adaptation can make a wrong choice after misleading finite evidence.

Other limitations:
- The calibration labels are assumed available.
- The two channel accuracies are known conditional on H_A/H_B; only the configuration is unknown.
- Calibration uses A twice rather than optimizing an exploration action over a larger action set.
- The environment is stationary between calibration and held-out tasks.
- The resource cost of calibration is omitted from the reported held-out accuracy.

**Decision:** GO on this finite exact model as a concrete policy-adaptation example; NARROW all claims to the specified prior, channels, and held-out criterion. A useful next refinement would include calibration cost or a changing channel state and ask when adaptation ceases to help.
