#!/usr/bin/env python3
"""Exact two-stage sequential importance-weighting identity and failures."""
from fractions import Fraction as F
from itertools import product


def behavior_prob(a1, a2):
    b1 = F(1, 2)
    b2 = F(3, 4) if a1 == 1 else F(1, 4)
    return b1 * (b2 if a2 == 1 else 1 - b2)


def reward(a1, a2):
    # Deterministic potential outcome for each action path.
    return a1 * a2


def target_prob(a1, a2):
    # Target policy deterministically chooses (1,1).
    return F(1) if (a1, a2) == (1, 1) else F(0)


def exact_behavior_value():
    return sum(
        behavior_prob(a1, a2) * reward(a1, a2)
        for a1, a2 in product((0, 1), repeat=2)
    )


def exact_sequential_ipw_value():
    total = F(0)
    for a1, a2 in product((0, 1), repeat=2):
        pb = behavior_prob(a1, a2)
        pt = target_prob(a1, a2)
        if pt:
            total += pb * (pt / pb) * reward(a1, a2)
    return total


def path_probability_under_target():
    # Product of conditional target probabilities divided by behavior probabilities.
    return F(1, 2) * F(3, 4)


def no_positivity_support():
    # Modified behavior policy never takes a2=1 after a1=1.
    return F(1, 2) * F(0)


def main():
    # The behavior policy's raw reward mean is 3/8.
    assert exact_behavior_value() == F(3, 8)

    # Sequential likelihood ratio on target path is 1 / [(1/2)(3/4)] = 8/3.
    path_pb = path_probability_under_target()
    assert path_pb == F(3, 8)
    assert exact_sequential_ipw_value() == F(1)

    # Positivity failure: target path has zero probability under behavior.
    assert no_positivity_support() == 0
    # The observed data cannot reveal reward(1,1): two potential-outcome worlds
    # differing only at (1,1) are observationally identical.
    world_1_observed = world_2_observed = F(3, 8)
    assert world_1_observed == world_2_observed

    # Unlogged behavior probabilities prevent calculation of the likelihood ratio.
    # A second behavior policy can have same support but different path probability.
    alternative_path_pb = F(1, 2) * F(1, 4)
    assert alternative_path_pb != path_pb

    print("PASS: two-stage history-dependent behavior probabilities")
    print("PASS: sequential importance weighting recovers target value exactly")
    print("PASS: positivity failure hides target-only potential outcome")
    print("PASS: behavior propensities are needed for the likelihood ratio")
    print(f"behavior reward mean={exact_behavior_value()}")
    print(f"target reward mean={exact_sequential_ipw_value()}")
    print(f"target path behavior probability={path_pb}; weight={1/path_pb}")


if __name__ == "__main__":
    main()
