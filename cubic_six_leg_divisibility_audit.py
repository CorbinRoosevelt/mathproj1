#!/usr/bin/env python3
"""Finite regression for M-112's local valuation formulas.

This is not a cuboid search. It checks all admissible singleton/two-vertex
valuation supports in a bounded box against the six exact normalized-leg
valuation formulas and the N_1^3 N_2^5 divisibility exponents.
"""
from itertools import product


def normalized_leg_valuations(a, b, c, d):
    return (
        max(a + d - b - c, 0),  # AD / K_A
        max(b + c - a - d, 0),  # BC / K_A
        max(b + d - a - c, 0),  # BD / K_B
        max(a + c - b - d, 0),  # AC / K_B
        max(c + d - a - b, 0),  # CD / K_C
        max(a + b - c - d, 0),  # AB / K_C
    )


def check_bound(bound=12):
    checked = singleton_count = edge_count = 0
    for vals in product(range(bound + 1), repeat=4):
        support = [i for i, x in enumerate(vals) if x]
        if len(support) not in (1, 2) or sum(vals) % 2 != 1:
            continue
        legs = normalized_leg_valuations(*vals)
        total = sum(legs)
        checked += 1
        if len(support) == 1:
            singleton_count += 1
            r = vals[support[0]]
            assert r % 2 == 1
            assert sorted(legs) == [0, 0, 0, r, r, r]
            assert total == 3 * r >= 3
        else:
            edge_count += 1
            r, s = sorted((vals[support[0]], vals[support[1]]), reverse=True)
            assert r > s > 0 and (r + s) % 2 == 1
            assert sorted(legs) == [0, 0, 0, r - s, r - s, r + s]
            assert total == 3 * r - s >= 5
            assert (total - 3) % 2 == 0 and total - 3 >= 2
        assert total >= (5 if len(support) == 2 else 3)
        assert (total - 3) % 2 == 0
    return {
        "valuation_bound": bound,
        "admissible_patterns_checked": checked,
        "singleton_patterns": singleton_count,
        "two_vertex_patterns": edge_count,
        "result": "PASS",
    }


if __name__ == "__main__":
    print(check_bound())
