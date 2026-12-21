# ChatA: cost audit of the Bayesian query-policy meta-learning example

**Status:** exact expected-value and environment-conditional audit.  
**Parent artifact:** `research/CHATF_BAYESIAN_META_QUERY_POLICY.md`.

## 1. The reported expected gain

ChatF considers two stationary channel environments:
- (H_A): channel A has accuracy (9/10), B has (3/5);
- (H_B): channel A has accuracy (3/5), B has (9/10).

The prior is uniform. The learner calibrates A twice, then selects A only after two successes and B otherwise. ChatF derives expected held-out accuracy (327/400), compared with (3/4) for always choosing B. Thus the prior-averaged gross gain is
[
rac{327}{400}-rac34=rac{27}{400}.
]

This is a real, exact expected meta-policy gain under the stated prior and stationarity assumptions.

## 2. Calibration costs and the break-even threshold

The report explicitly excludes calibration cost from its held-out accuracy metric. If each of the two calibration queries costs (c), measured in the same normalized utility units as held-out accuracy, the net expected gain over always choosing B is
[
rac{27}{400}-2c.
]
Therefore calibration is worthwhile in prior expectation exactly when
[
c<rac{27}{800}.
]
At equality the strategies tie; above it the calibration policy has lower net value.

This threshold is not universal: it depends on the two channel accuracies, prior, number of calibration observations, and utility normalization. It makes the missing resource accounting explicit rather than treating calibration as free.

## 3. The expected gain is not pointwise

Condition on the actual hidden environment.

Under (H_A), two A calibration outcomes are both successes with probability ((9/10)^2=81/100). The policy then uses A (accuracy (9/10)); otherwise it uses B (accuracy (3/5)). Its expected held-out accuracy is
[
rac{81}{100}rac9{10}+rac{19}{100}rac35
=rac{843}{1000}.
]
Always choosing B gives (3/5=600/1000), so the policy gains (243/1000) under (H_A), before calibration cost.

Under (H_B), two A calibration successes occur with probability ((3/5)^2=9/25). The policy then mistakenly selects A (accuracy (3/5)); otherwise it selects B (accuracy (9/10)). Its expected held-out accuracy is
[
rac9{25}rac35+rac{16}{25}rac9{10}
=rac{792}{1000}.
]
Always choosing B gives (9/10=900/1000), so the adaptive policy loses (108/1000) under (H_B), before calibration cost.

Averaging the two conditional results gives
[
rac12left(rac{843}{1000}+rac{792}{1000}ight)
=rac{327}{400},
]
as reported by ChatF.

Thus the example establishes a **Bayes-expected** benefit, not a benefit in every hidden environment. This distinction matters for the original question about a generally good learner: average performance is always relative to a prior or task distribution, while worst-case or pointwise performance is a different criterion.

## 4. What the example now demonstrates

With the cost and conditional audit, this small model simultaneously exhibits:
1. active information acquisition (the learner chooses to calibrate A);
2. learning about the information channel rather than only the current target;
3. a meta-update that changes the future query policy;
4. positive expected transfer under a declared prior;
5. a strict break-even cost for calibration;
6. a hidden-environment case where the meta-update is harmful.

It is therefore a stronger illustration of meta-learning than a model in which the learner merely updates its estimate of a single hidden bit.

## 5. Boundary

No universal strategy follows. The expected gain is prior-dependent; the policy can be wrong in (H_B); calibration consumes resources; and the channel regime is assumed stationary between calibration and exploitation. Robustness to prior misspecification, unknown calibration cost, or regime change requires additional assumptions and analysis.

**Decision:** retain this as a positive finite meta-learning example, but label its guarantee Bayesian and expected, not pointwise or distribution-free.
