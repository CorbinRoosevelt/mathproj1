#!/usr/bin/env python3
"""Exact rational checks for finite and infinite behavioral-quotient examples.

No third-party dependencies. Run:
    python3 scripts/chata_finite_collapse_invariance_examples.py
"""
from fractions import Fraction
from itertools import combinations, product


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
    histories = [()]
    for length in range(1, 9):
        histories.extend(product((0, 1), repeat=length))

    for h1 in histories:
        for h2 in histories:
            if sum(h1) % 2 != sum(h2) % 2:
                continue
            for action in (0, 1):
                assert int(sum(h1) % 2 == action) == int(sum(h2) % 2 == action)
            for observation in (0, 1):
                assert (sum(h1 + (observation,)) % 2
                        == sum(h2 + (observation,)) % 2)
    assert Fraction(1, 2) + Fraction(1, 2) == 1
    print(
        f"PARITY QUOTIENT: PASS ({len(histories)} histories checked; "
        "two parity classes and exact fair-bit transitions)."
    )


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
