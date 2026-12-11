#!/usr/bin/env python3
"""Exact symbolic audit of M-27: Kummer factors of Cipollini's pairwise halves."""
import sympy as sp

t, yi, yj = sp.symbols("t yi yj")
x = (t + yi) * (t + yj)
# Use d_i^2 = y_i^2-t^2 and d_j^2 = y_j^2-t^2.
assert sp.expand(x + (yi**2 - t**2) - (t + yi) * (yi + yj)) == 0
assert sp.expand(x + (yj**2 - t**2) - (t + yj) * (yi + yj)) == 0

A, B, D, E, G, U = sp.symbols("A B D E G U", nonzero=True)
t_phys = U * B / A
yu, yv, yw = U * E / A, U * G / A, U * D / A

def physical_kummer(y1, y2):
    xx = sp.factor((t_phys + y1) * (t_phys + y2))
    return (xx,
            sp.factor(xx + y1**2 - t_phys**2),
            sp.factor(xx + y2**2 - t_phys**2))

expected = [
    (U**2 * (B + E) * (B + G) / A**2,
     U**2 * (B + E) * (E + G) / A**2,
     U**2 * (B + G) * (E + G) / A**2),
    (U**2 * (B + E) * (B + D) / A**2,
     U**2 * (B + E) * (E + D) / A**2,
     U**2 * (B + D) * (E + D) / A**2),
    (U**2 * (B + G) * (B + D) / A**2,
     U**2 * (B + G) * (G + D) / A**2,
     U**2 * (B + D) * (G + D) / A**2),
]
actual = [physical_kummer(yu, yv), physical_kummer(yu, yw),
          physical_kummer(yv, yw)]
for got, want in zip(actual, expected):
    for lhs, rhs in zip(got, want):
        assert sp.factor(lhs - rhs) == 0, (lhs, rhs)

# Rank over F_2, using explicit row reduction (not SymPy's Q-rank).
H = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
def rank_f2(matrix):
    a = [row[:] for row in matrix]
    r, m, n = 0, len(a), len(a[0])
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(m):
            if i != r and a[i][c]:
                a[i] = [u ^ v for u, v in zip(a[i], a[r])]
        r += 1
    return r
assert rank_f2(H) == 2
assert all(sum(row) % 2 == 0 for row in H)
print("M-27 symbolic identities: PASS")
print("three physical quotient Kummer vectors: PASS")
print("pairwise-product matrix F2 rank/kernel check: PASS")
