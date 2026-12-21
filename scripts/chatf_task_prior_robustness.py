#!/usr/bin/env python3
"""Exact task-prior reversal and total-variation robustness certificate.

Two task types e1,e2 and policies:
  A solves e1 and fails e2;
  B solves e2 and fails e1.

For q=P(e1), risks are R_q(A)=1-q and R_q(B)=q.
The checker reproduces the train/test reversal and verifies the exact
robustness radius: if the test task prior is within total variation epsilon
of the training prior, a training improvement margin Delta is preserved
whenever 2*epsilon < Delta (for losses in [0,1]).

All probabilities and inequalities are exact Fractions.
"""

from __future__ import annotations

from fractions import Fraction


def risk_a(q: Fraction) -> Fraction:
    return 1 - q


def risk_b(q: Fraction) -> Fraction:
    return q


def total_variation_bernoulli(p: Fraction, q: Fraction) -> Fraction:
    return abs(p - q)


def training_improvement_margin(q_train: Fraction) -> Fraction:
    """Positive when B improves over A on the training prior."""
    return risk_a(q_train) - risk_b(q_train)


def test_gap_b_minus_a(q_test: Fraction) -> Fraction:
    """Negative means B is better; positive means B is worse."""
    return risk_b(q_test) - risk_a(q_test)


def robust_upper_bound(delta_train: Fraction, epsilon: Fraction) -> Fraction:
    """If both risks shift by at most epsilon, bound the test risk gap."""
    return -delta_train + 2 * epsilon


def main() -> None:
    q_train = Fraction(1, 4)
    q_test = Fraction(3, 4)
    margin = training_improvement_margin(q_train)
    shift = total_variation_bernoulli(q_train, q_test)

    assert margin == Fraction(1, 2)
    assert risk_a(q_train) == Fraction(3, 4)
    assert risk_b(q_train) == Fraction(1, 4)
    assert risk_a(q_test) == Fraction(1, 4)
    assert risk_b(q_test) == Fraction(3, 4)
    assert shift == Fraction(1, 2)
    assert test_gap_b_minus_a(q_test) == Fraction(1, 2)

    radius = margin / 2
    assert radius == Fraction(1, 4)

    # Exhaustively check a 1/16-spaced test-prior grid around q_train.
    grid = [Fraction(k, 16) for k in range(17)]
    for q in grid:
        epsilon = total_variation_bernoulli(q_train, q)
        gap = test_gap_b_minus_a(q)
        bound = robust_upper_bound(margin, epsilon)
        if 2 * epsilon < margin:
            assert gap < 0
            assert bound < 0
        if 2 * epsilon == margin:
            assert bound == 0
        if q > Fraction(1, 2):
            assert gap > 0
        elif q < Fraction(1, 2):
            assert gap < 0
        else:
            assert gap == 0

    print("TRAIN_PRIOR_P_E1:", q_train)
    print("TEST_PRIOR_P_E1:", q_test)
    print("TRAIN_RISKS_A_B:", risk_a(q_train), risk_b(q_train))
    print("TEST_RISKS_A_B:", risk_a(q_test), risk_b(q_test))
    print("TRAIN_IMPROVEMENT_MARGIN:", margin)
    print("TOTAL_VARIATION_SHIFT:", shift)
    print("ROBUST_RADIUS_MARGIN_OVER_2:", radius)
    print("TRAINING_CHOICE_B_REMAINS_STRICTLY_BETTER_IF_TV_LT:", radius)
    print("SHIFTED_TEST_GAP_B_MINUS_A:", test_gap_b_minus_a(q_test))
    print("EXACT_GRID_CHECKS:", len(grid))
    print("ALL TASK-PRIOR ROBUSTNESS TESTS PASS")


if __name__ == "__main__":
    main()
