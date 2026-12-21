#!/usr/bin/env python3
"""Exact one-bit adaptive-holdout reuse counterexample.

Two fixed policies predict a fair Bernoulli target:
  phi0 always predicts 0;
  phi1 always predicts 1.

The learner sees one evaluation bit y, selects phi_y, and reports the
accuracy on that same bit. The reported score is always 1. But either
selected policy has accuracy exactly 1/2 on fresh independent tasks.

All probabilities are Fraction and all state spaces are exhaustively listed.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


def predict(policy: int) -> int:
    if policy not in (0, 1):
        raise ValueError(policy)
    return policy


def empirical_accuracy(policy: int, sample: tuple[int, ...]) -> Fraction:
    return Fraction(
        sum(predict(policy) == target for target in sample),
        len(sample),
    )


def adaptive_policy(validation_bit: int) -> int:
    """Choose the constant predictor that matches the reused validation bit."""
    return validation_bit


def fresh_accuracy(policy: int) -> Fraction:
    """Exact expected accuracy on a fresh independent fair target."""
    return sum(
        Fraction(1, 2) * int(predict(policy) == target)
        for target in (0, 1)
    )


def main() -> None:
    validation = (0, 1)
    rows = []
    for y in validation:
        selected = adaptive_policy(y)
        before = empirical_accuracy(0, (y,))
        after = empirical_accuracy(selected, (y,))
        external = fresh_accuracy(selected)
        assert before == Fraction(int(y == 0), 1)
        assert after == 1
        assert external == Fraction(1, 2)
        rows.append((y, selected, before, after, external))

    # Average internal score before and after the adaptive update.
    before_average = sum(row[2] for row in rows) / 2
    after_average = sum(row[3] for row in rows) / 2
    external_average = sum(row[4] for row in rows) / 2
    assert before_average == Fraction(1, 2)
    assert after_average == 1
    assert external_average == Fraction(1, 2)

    # The two fixed candidates have equal true risk; no positive margin Delta
    # exists, so the finite-class improvement theorem's margin premise fails.
    risks = tuple(1 - fresh_accuracy(policy) for policy in (0, 1))
    assert risks == (Fraction(1, 2), Fraction(1, 2))

    print("VALIDATION_OUTCOME, SELECTED_POLICY, BEFORE, AFTER, FRESH_ACCURACY:")
    for row in rows:
        print(" ", row)
    print("AVERAGE_REUSED_VALIDATION_SCORE_BEFORE:", before_average)
    print("AVERAGE_REUSED_VALIDATION_SCORE_AFTER:", after_average)
    print("AVERAGE_FRESH_TASK_ACCURACY:", external_average)
    print("TRUE_POLICY_RISKS:", risks)
    print("TRUE_IMPROVEMENT_MARGIN_EXISTS:", False)
    print("ALL HOLDOUT-REUSE TESTS PASS")


if __name__ == "__main__":
    main()
