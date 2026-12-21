#!/usr/bin/env python3
"""Exact stress tests for the Bayesian meta-query policy.

Two limitations are quantified:
1. Calibration cost can erase the stationary expected-accuracy gain.
2. A regime shift after calibration can make the learned query policy worse
   than a fixed policy.

All computations use Fraction; no simulation or floating-point arithmetic.
"""

from __future__ import annotations

from fractions import Fraction


def policy_after_two_A_outcomes(successes: int) -> str:
    # Under the prior and channel model in chatf_meta_query_policy.py:
    # P(H_A|k=0)=1/17, k=1=3/11, k=2=9/13.
    posterior = {
        0: Fraction(1, 17),
        1: Fraction(3, 11),
        2: Fraction(9, 13),
    }[successes]
    # Posterior accuracy difference A minus B is (3/10)*(2p-1).
    return "A" if posterior > Fraction(1, 2) else "B"


def stationary_expected_gain() -> Fraction:
    # Recompute the exact policy probabilities under the uniform prior.
    # P(k=0,1,2) = 17/200, 66/200, 117/200.
    # Conditional held-out expected accuracies are 15/17, 9/11, 21/26.
    return (
        Fraction(17, 200) * Fraction(15, 17)
        + Fraction(66, 200) * Fraction(9, 11)
        + Fraction(117, 200) * Fraction(21, 26)
        - Fraction(3, 4)
    )


def calibration_cost_threshold() -> tuple[Fraction, Fraction]:
    gain = stationary_expected_gain()
    # Two calibration actions each cost c in accuracy-equivalent utility.
    break_even = gain / 2
    sample_cost = Fraction(1, 20)
    net_advantage_at_sample_cost = gain - 2 * sample_cost
    return break_even, net_advantage_at_sample_cost


def shifted_expected_accuracy() -> tuple[Fraction, Fraction]:
    # Calibration takes place under H_A: A succeeds with probability 9/10.
    # Two successes occur with probability 81/100, causing the policy to
    # choose A. Under the shifted H_B test environment, A is only 3/5 accurate.
    p_two_successes = Fraction(9, 10) ** 2
    p_other = 1 - p_two_successes
    adaptive = (
        p_two_successes * Fraction(3, 5)
        + p_other * Fraction(9, 10)
    )
    fixed_b = Fraction(9, 10)
    return adaptive, fixed_b


def main() -> None:
    assert [policy_after_two_A_outcomes(k) for k in range(3)] == ["B", "B", "A"]

    gain = stationary_expected_gain()
    threshold, net_at_cost = calibration_cost_threshold()
    assert gain == Fraction(27, 400)
    assert threshold == Fraction(27, 800)
    assert net_at_cost == Fraction(-13, 400)

    adaptive_shifted, fixed_b_shifted = shifted_expected_accuracy()
    assert adaptive_shifted == Fraction(657, 1000)
    assert fixed_b_shifted == Fraction(9, 10)
    assert adaptive_shifted < fixed_b_shifted

    print("STATIONARY_GAIN_BEFORE_COST:", gain)
    print("BREAK_EVEN_COST_PER_CALIBRATION:", threshold)
    print("NET_ADVANTAGE_AT_COST_1_20:", net_at_cost)
    print("SHIFTED_ADAPTIVE_HELDOUT_ACCURACY:", adaptive_shifted)
    print("SHIFTED_FIXED_B_HELDOUT_ACCURACY:", fixed_b_shifted)
    print("SHIFTED_ADAPTIVE_GAP:", adaptive_shifted - fixed_b_shifted)
    print("ALL META-QUERY STRESS TESTS PASS")


if __name__ == "__main__":
    main()
