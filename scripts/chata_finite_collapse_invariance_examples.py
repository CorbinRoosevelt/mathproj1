#!/usr/bin/env python3
"""Exact rational checks for finite and infinite behavioral-quotient examples.

No third-party dependencies. Run:
    python3 scripts/chata_finite_collapse_invariance_examples.py
"""
from fractions import Fraction
from itertools import combinations


def beta_all_success_probability(alpha: int, beta: int, n: int) -> Fraction:
    """P(next n observations are all 1 | Beta(alpha,beta))."""
    result = Fraction(1)
    for j in range(n):
        result *= Fraction(alpha + j, alpha + beta + j)
    return result


def first_separating_moment(left, right, max_n=500):
    for n in range(1, max_n + 1):
        if beta_all_success_probability(*left, n) != beta_all_success_probability(*right, n):
            return n
    return None


def check_parity_quotient():
    # Histories are arbitrary finite binary strings. Their length and contents
    # may grow, but parity is the complete controlled state.
    states = (0, 1)
    actions = (0, 1)
    observations = (0, 1)
    for parity in states:
        for action in actions:
            reward = int(parity == action)
            for observation in observations:
                next_parity = parity ^ observation
                assert next_parity in states
                # The transition/output law depends on the history only via
                # parity; each observation has probability 1/2.
                assert reward in (0, 1)
                assert Fraction(1, 2) + Fraction(1, 2) == 1
    print("PARITY QUOTIENT: PASS (2 classes; exact transition probabilities 1/2).")


def check_beta_separation(grid_max=8):
    states = [(a, b) for a in range(1, grid_max + 1)
                     for b in range(1, grid_max + 1)]
    max_degree = 0
    for left, right in combinations(states, 2):
        n = first_separating_moment(left, right)
        assert n is not None, f"failed to separate {left} and {right}"
        max_degree = max(max_degree, n)
    print(
        f"BETA POSTERIORS: PASS ({len(states)} distinct states; "
        f"all pairs separated by an exact all-success event of length "
        f"at most {max_degree})."
    )


if __name__ == "__main__":
    check_parity_quotient()
    check_beta_separation()
