#!/usr/bin/env python3
"""Finite regression audit for the valuation-leader star theorem.

This checks all nonnegative valuation quadruples up to BOUND whose support
has size one or two and whose total valuation is odd. It is corroborative;
the universal theorem is the symbolic calculation in the companion note.
"""

from itertools import product

BOUND = 8
STARS = {
    0: (1, 0, 0, 1, 0, 1),  # A
    1: (0, 1, 1, 0, 0, 1),  # B
    2: (0, 1, 0, 1, 1, 0),  # C
    3: (1, 0, 1, 0, 1, 0),  # D
}


def normalized_leg_valuations(a, b, c, d):
    raw = (a + d, b + c, b + d, a + c, c + d, a + b)
    minima = (min(raw[0], raw[1]), min(raw[2], raw[3]), min(raw[4], raw[5]))
    return tuple(raw[2 * i + j] - minima[i]
                 for i in range(3) for j in range(2))


def main():
    checked = 0
    for vals in product(range(BOUND + 1), repeat=4):
        support = [i for i, x in enumerate(vals) if x]
        if len(support) not in (1, 2) or sum(vals) % 2 == 0:
            continue

        largest = max(vals)
        leaders = [i for i, x in enumerate(vals) if x == largest]
        assert len(leaders) == 1, (vals, leaders)
        leader = leaders[0]

        legs = normalized_leg_valuations(*vals)
        got = tuple(int(x > 0) for x in legs)
        assert got == STARS[leader], (vals, got, STARS[leader])
        # First-leg selectors have odd Hamming weight: 100, 010, 001, or 111.
        assert sum(got[2 * i] for i in range(3)) % 2 == 1, (vals, got)
        for i in range(3):
            assert (legs[2 * i] > 0) != (legs[2 * i + 1] > 0), (vals, legs)
        checked += 1

    print(f"PASS: {checked} valuation vectors checked (bound={BOUND}).")


if __name__ == "__main__":
    main()
