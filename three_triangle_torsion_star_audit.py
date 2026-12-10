#!/usr/bin/env python3
"""Finite regression audit for the three-triangle torsion-index star code.

This checks valuation support patterns, not existence of cuboids.  The universal
claim is the hand proof in THREE_TRIANGLE_TORSION_STAR_CODE_2026-12-10.md.
"""

from itertools import product

LIMIT = 12
checked = 0
by_center = {"A": 0, "B": 0, "C": 0, "D": 0}

def classify(a, b, c, d):
    # Return (torsion index, star center) for permitted p|N support strata.
    if a > 0 and c > 0 and b == d == 0 and (a + c) % 2:
        return (1, "A") if a > c else (3, "C")
    if a > 0 and b > 0 and c == d == 0 and (a + b) % 2:
        return (1, "A") if a > b else (2, "B")
    if b > 0 and c > 0 and a == d == 0 and (b + c) % 2:
        return (2, "B") if b > c else (3, "C")
    if a > 0 and d > 0 and b == c == 0 and (a + d) % 2:
        return (1, "A") if a > d else (1, "D")
    # M-82 gives d=v_p(q_B) <= b and d=v_p(q_C) <= c.
    if b > 0 and d > 0 and a == c == 0 and d <= b and (b + d) % 2:
        return 2, "B"
    if c > 0 and d > 0 and a == b == 0 and d <= c and (c + d) % 2:
        return 3, "C"
    if a > 0 and b == c == d == 0 and a % 2:
        return 1, "A"
    if b > 0 and a == c == d == 0 and b % 2:
        return 2, "B"
    if c > 0 and a == b == d == 0 and c % 2:
        return 3, "C"
    return None

STAR = {
    "A": {(0, 0), (1, 1), (2, 1)},  # AD, AC, AB
    "D": {(0, 0), (1, 0), (2, 0)},  # AD, BD, CD
    "B": {(0, 1), (1, 0), (2, 1)},  # BC, BD, AB
    "C": {(0, 1), (1, 1), (2, 0)},  # BC, AC, CD
}

for a, b, c, d in product(range(LIMIT + 1), repeat=4):
    state = classify(a, b, c, d)
    if state is None:
        continue
    index, center = state
    raw = ((a + d, b + c), (b + d, a + c), (c + d, a + b))
    normalized = tuple(
        (x - min(x, y), y - min(x, y)) for x, y in raw
    )
    occupied = {
        (triangle, leg)
        for triangle, pair in enumerate(normalized)
        for leg, exponent in enumerate(pair)
        if exponent > 0
    }
    assert occupied == STAR[center], (
        (a, b, c, d), state, normalized, occupied, STAR[center]
    )
    checked += 1
    by_center[center] += 1

assert checked > 0
print(f"PASS: {checked} permitted valuation patterns checked (limit={LIMIT})")
print("patterns by star center:", by_center)
