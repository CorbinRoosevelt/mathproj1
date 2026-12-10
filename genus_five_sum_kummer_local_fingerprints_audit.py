#!/usr/bin/env python3
"""Exact algebraic/matrix audit for M-28.

Checks the six sum-difference identities and the linear map from the six
sum square classes to the three pairwise elliptic-half Kummer vectors.
It does NOT prove the atom-stratum valuation table or a cuboid obstruction.
"""
from itertools import product
import sympy as sp

A, B, C, E, G, D, F = sp.symbols("A B C E G D F")
relations = [
    sp.expand((B + E) * (E - B) - A**2),
    sp.expand((B + G) * (G - B) - C**2),
    sp.expand((B + D) * (D - B) - F**2),
    sp.expand((E + G) * (E - G) - (A**2 - C**2)),
    sp.expand((E + D) * (D - E) - C**2),
    sp.expand((G + D) * (D - G) - A**2),
]
expected = [
    E**2 - A**2 - B**2,
    G**2 - B**2 - C**2,
    D**2 - B**2 - F**2,
    E**2 - G**2 - A**2 + C**2,
    D**2 - E**2 - C**2,
    D**2 - G**2 - A**2,
]
assert relations == expected

# Input order: BE, BG, BD, EG, ED, GD.
# Output order: UV's 3 coordinates, UW's 3, VW's 3.
M = [
    [1, 1, 0, 0, 0, 0],
    [1, 0, 0, 1, 0, 0],
    [0, 1, 0, 1, 0, 0],
    [1, 0, 1, 0, 0, 0],
    [1, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 1, 0],
    [0, 1, 1, 0, 0, 0],
    [0, 1, 0, 0, 0, 1],
    [0, 0, 1, 0, 0, 1],
]

def mat_vec(bits):
    return tuple(sum(row[j] * bits[j] for j in range(6)) % 2 for row in M)

def rref_f2(rows):
    rows = [list(map(int, r)) for r in rows]
    r = 0
    pivots = []
    for c in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                rows[i] = [x ^ y for x, y in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    return r, pivots, rows

rank, pivots, _ = rref_f2(M)
assert rank == 5
assert mat_vec((1, 1, 1, 1, 1, 1)) == (0,) * 9

# The kernel has exactly two elements: zero and the common all-one twist.
kernel = [bits for bits in product((0, 1), repeat=6) if mat_vec(bits) == (0,) * 9]
assert kernel == [(0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 1)]

for bits in product((0, 1), repeat=6):
    out = mat_vec(bits)
    uv, uw, vw = out[:3], out[3:6], out[6:]
    assert uv == (bits[0] ^ bits[1], bits[0] ^ bits[3], bits[1] ^ bits[3])
    assert uw == (bits[0] ^ bits[2], bits[0] ^ bits[4], bits[2] ^ bits[4])
    assert vw == (bits[1] ^ bits[2], bits[1] ^ bits[5], bits[2] ^ bits[5])

print("M-28 sum-difference identities: PASS")
print("M-28 Kummer incidence matrix rank over F2: 5")
print("M-28 kernel: {000000, 111111}")
print("M-28 exhaustive six-bit matrix audit: PASS (64 inputs)")
print("Scope: identities and linear map only; valuation-stratum proof is by hand.")
