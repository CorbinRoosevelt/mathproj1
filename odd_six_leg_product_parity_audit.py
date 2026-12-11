#!/usr/bin/env python3
"""Bounded regression audit for M-107: odd total valuation of six matching legs."""

from itertools import combinations


def leg_valuations(v):
    a, b, c, d = v
    return (
        max(a + d - b - c, 0),  # AD/K_A
        max(b + c - a - d, 0),  # BC/K_A
        max(b + d - a - c, 0),  # BD/K_B
        max(a + c - b - d, 0),  # AC/K_B
        max(c + d - a - b, 0),  # CD/K_C
        max(a + b - c - d, 0),  # AB/K_C
    )


def run(bound=12):
    checked = 0
    for i in range(4):
        for r in range(1, bound + 1, 2):
            v = [0] * 4
            v[i] = r
            ell = leg_valuations(v)
            assert sum(x > 0 for x in ell) == 3
            assert sorted(x for x in ell if x > 0) == [r, r, r]
            assert sum(ell) % 2 == 1
            checked += 1

    for i, j in combinations(range(4), 2):
        for r in range(1, bound + 1):
            for s in range(1, bound + 1):
                if (r + s) % 2 == 0:
                    continue
                v = [0] * 4
                v[i], v[j] = r, s
                ell = leg_valuations(v)
                assert sum(x > 0 for x in ell) == 3
                leader = i if r > s else j
                # Positive normalized legs are exactly the three edges at leader.
                edge_order = ((0, 3), (1, 2), (1, 3), (0, 2), (2, 3), (0, 1))
                occupied = {edge for edge, x in zip(edge_order, ell) if x > 0}
                star = {edge for edge in edge_order if leader in edge}
                assert occupied == star
                weights = sorted(x for x in ell if x > 0)
                assert weights == sorted((r + s, abs(r - s), abs(r - s)))
                assert sum(ell) % 2 == 1
                assert sum(ell) == 3 * max(r, s) - min(r, s)
                checked += 1
    return checked


if __name__ == "__main__":
    print(f"M-107 passed: {run()} valuation patterns")
