# ChatF: exact adaptive holdout-reuse counterexample

**Purpose:** isolate the effect of selecting a policy using the same observation on which its improvement is reported.  
**Status:** exact finite counterexample reproduced.

## Reproducible artifact

- Script: scripts/chatf_adaptive_holdout_reuse.py
- Commit: ef20f1f80aae142aa464eb98a44ec81e9fb62d5c
- Git blob SHA: f32f46da041d134985517d4ca87f236f1754264c
- Runtime: Python 3.13.5, standard library only.
- The exact fetched source bytes were locally hashed with the Git blob formula, matched the repository SHA, and executed in a fresh namespace with exit code 0.

## Model

Each task is an independent fair bit \(Y\in\{0,1\}\). There are two fixed candidate policies:
- \(\phi_0\): always predict 0.
- \(\phi_1\): always predict 1.

The learner has one evaluation bit y. It uses that bit to select \(\phi_y\), then reports accuracy on the same bit. Therefore the reported reused-evaluation score after the update is exactly 1 for either outcome.

Before the update, the learner uses \(\phi_0\). Averaged over the fair evaluation bit, its score is 1/2. On a fresh independent task \(Y'\), either fixed candidate still has accuracy exactly 1/2. Hence:
\[
E[\text{reused score before}]=\frac12,\qquad
E[\text{reused score after}]=1,\qquad
E[\text{fresh-task accuracy after}]=\frac12.
\]

The candidate class is fixed in advance and has K=2. The two candidates have equal true risk 1/2, so there is no positive true improvement margin \(\Delta\). The finite-class theorem audited above correctly does not apply: its margin premise is absent. This example is not a counterexample to that theorem; it shows why the empirical score alone cannot establish that premise.

## Exact output

~~~text
VALIDATION_OUTCOME, SELECTED_POLICY, BEFORE, AFTER, FRESH_ACCURACY:
  (0, 0, Fraction(1, 1), Fraction(1, 1), Fraction(1, 2))
  (1, 1, Fraction(0, 1), Fraction(1, 1), Fraction(1, 2))
AVERAGE_REUSED_VALIDATION_SCORE_BEFORE: 1/2
AVERAGE_REUSED_VALIDATION_SCORE_AFTER: 1
AVERAGE_FRESH_TASK_ACCURACY: 1/2
TRUE_POLICY_RISKS: (Fraction(1, 2), Fraction(1, 2))
TRUE_IMPROVEMENT_MARGIN_EXISTS: False
ALL HOLDOUT-REUSE TESTS PASS
~~~

## Interpretation

The learner appears to improve from 1/2 to 1 on the reused evaluator, while its expected performance on new tasks does not change. This is selection on the evaluation observation, not learning a task-relevant regularity.

The example has only one reused bit and two fixed policies. It does not model a complex adaptive analyst or quantify a reusable-holdout mechanism. It demonstrates the minimal logical point: a score measured on the same data that selects the policy is not an independent generalization certificate.

**Decision:** REJECT a self-reported/reused evaluator score as evidence of external improvement without an independent or formally protected evaluation protocol. Keep the finite-class theorem's margin, fixed-class, bounded-loss and iid-task assumptions explicit.
