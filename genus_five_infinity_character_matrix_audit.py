#!/usr/bin/env python3
"""Audit the genus-five infinity divisor/character matrix."""
from itertools import product

signs = list(product((1, -1), repeat=3))
chars = [
    lambda u, v, w: 1,
    lambda u, v, w: u,
    lambda u, v, w: v,
    lambda u, v, w: w,
    lambda u, v, w: u * v,
    lambda u, v, w: u * w,
    lambda u, v, w: v * w,
    lambda u, v, w: u * v * w,
]
H = [[chi(*eps) for chi in chars] for eps in signs]
for i in range(8):
    for j in range(8):
        dot = sum(H[r][i] * H[r][j] for r in range(8))
        assert dot == (8 if i == j else 0), (i, j, dot)

# Divisor orders: ord(L_i)=-epsilon_i; ord(S_ij)=-epsilon_i epsilon_j.
for u, v, w in signs:
    orders = [-u, -v, -w, -u*v, -u*w, -v*w]
    expected = [-chars[k](u, v, w) for k in range(1, 7)]
    assert orders == expected

# The six second-K4 edge labels are the six nonzero weight-1/2 vectors.
vertices = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
edges = set()
for i in range(4):
    for j in range(i + 1, 4):
        edges.add(tuple(a ^ b for a, b in zip(vertices[i], vertices[j])))
expected_edges = {
    (1, 0, 0), (0, 1, 0), (0, 0, 1),
    (1, 1, 0), (1, 0, 1), (0, 1, 1),
}
assert edges == expected_edges
assert (1, 1, 1) not in edges

print("PASS: 8x8 character matrix is Hadamard; six divisor columns and second-K4 edges are weight 1/2; triple character is the unique missing vector.")
