# ChatF: active query to detect a misspecified interaction term

**Follow-on to:** active parity learning and structural-model robustness  
**Status:** exact finite Bayesian query-design example reproduced.

## Reproducible artifact

- Script: scripts/chatf_interaction_diagnostic_query.py
- Commit: b0ee7a05c6f6bab5f16b46dc312c65a6827deb0e
- Git blob SHA: 80d9d07688d96d9016e1babaaeb9f9ccbfaac0a5
- Runtime: Python 3.13.5, standard library only.
- The exact fetched source bytes were Git-blob-hashed, matched, and executed in a fresh namespace with exit code 0.

## 1. Hypothesis family

The hidden target is selected uniformly from eight functions:
\[
f_{w_1,w_2,\lambda}(x_1,x_2)
=w_1x_1\oplus w_2x_2\oplus \lambda x_1x_2,
\]
where \(w_1,w_2,\lambda\in\{0,1\}\). The input domain is \(X=\{0,1\}^2\).

Two basis queries reveal the linear coefficients:
\[
f(e_1)=w_1,\qquad f(e_2)=w_2.
\]
After observing both, the posterior contains exactly two functions, one with \(\lambda=0\) and one with \(\lambda=1\). They agree at 00, e1, e2 and disagree only at 11.

Thus the exact disagreement set of the posterior is:
\[
\{(1,1)\}.
\]

## 2. Value of the third query

After the two basis queries, the Bayes-optimal predictor has:
- accuracy 1 at 00, e1, e2;
- posterior accuracy 1/2 at 11, where the interaction bit remains unknown.

Averaged uniformly over the four inputs, its expected accuracy is:
\[
\operatorname{Acc}_{2\ queries}
=\frac{1+1+1+1/2}{4}
=\frac78.
\]

The active learner queries precisely the point 11 where the two posterior hypotheses disagree. That label determines \(\lambda\), after which all four inputs are predicted correctly:
\[
\operatorname{Acc}_{3\ queries}=1.
\]
The incremental value of the diagnostic query is therefore exactly:
\[
\Delta\operatorname{Acc}=\frac18.
\]

A query at 00 would return zero under both posterior hypotheses and provide no information; the exact checker confirms accuracy remains 7/8.

With query cost c measured in the same domain-average utility units, the third query is worthwhile exactly when \(c<1/8\), indifferent at \(c=1/8\), and not worthwhile when \(c>1/8\). The script checks:
- c=1/16 gives net value +1/16;
- c=1/4 gives net value -1/8.

## 3. Exact output

The exact fetched script blob 80d9d07688d96d9016e1babaaeb9f9ccbfaac0a5 was verified and executed in a fresh Python 3.13.5 namespace, exit code 0:

~~~text
HYPOTHESES: ((0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1))
AFTER_E1_E2_POSTERIOR_EXAMPLE: ((1, 0, 0), (1, 0, 1))
DISAGREEMENT_QUERY_POINTS: ((1, 1),)
ACCURACY_AFTER_E1_E2: 7/8
ACCURACY_AFTER_E1_E2_AND_QUERY_11: 1
ACCURACY_AFTER_E1_E2_AND_QUERY_00: 7/8
INCREMENTAL_ACCURACY_VALUE_OF_QUERY_11: 1/8
NET_VALUE_AT_COST_1_16: 1/16
NET_VALUE_AT_COST_1_4: -1/8
ALL INTERACTION-DIAGNOSTIC QUERY TESTS PASS
~~~

## 4. Interpretation and limits

This is an exact instance of posterior-disagreement querying: after the first two observations, the learner chooses an input whose possible labels separate the remaining hypotheses. It also demonstrates that the query policy can test a structural assumption rather than merely obtain another ordinary example.

It does not show that querying a maximum-disagreement point is optimal for arbitrary losses, noisy channels, or query costs; nor does it establish that the eight-function model contains the true function in applications. The result is exact only for this finite uniform prior and zero-one accuracy objective.

**Decision:** GO on query policies that inspect posterior disagreement as a model-checking device; NARROW the conclusion to the finite hypothesis class and stated query cost. This directly tests the misspecification identified in the previous parity toy.
