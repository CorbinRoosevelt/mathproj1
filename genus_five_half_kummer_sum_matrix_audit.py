#!/usr/bin/env python3
"""Exact symbolic audit of M-27: Kummer factors of Cipollini's pairwise halves."""
import sympy as sp

t, yi, yj, di, dj = sp.symbols("t yi yj di dj")
x = (t + yi) * (t + yj)
# Reduce using di^2 = yi^2-t^2 and dj^2 = yj^2-t^2.
assert sp.expand(x + (yi**2 - t**2) - (t + yi) * (yi + yj)) == 0
assert sp.expand(x + (yj**2 - t**2) - (t + yj) * (yi + yj)) == 0

A, B, C, D, E, G, U = sp.symbols("A B C D E G U", nonzero=True)
t_phys = U * B / A
yu = U * E / A
yv = U * G / A
yw = U * D / A

def physical_kummer(y1, y2):
    xx = sp.factor((t_phys + y1) * (t_phys + y2))
    f1 = sp.factor(xx + y1**2 - t_phys**2)
    f2 = sp.factor(xx + y2**2 - t_phys**2)
    return xx, f1, f2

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
actual = [
    physical_kummer(yu, yv),
    physical_kummer(yu, yw),
    physical_kummer(yv, yw),
]
for got, want in zip(actual, expected):
    for lhs, rhs in zip(got, want):
        assert sp.factor(lhs - rhs) == 0, (lhs, rhs)

# The pairwise-product matrix has rank two and diagonal kernel over F_2.
H = sp.Matrix([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
assert H.rank() == 2
assert H * sp.Matrix([1, 1, 1]) == sp.zeros(3, 1)
assert H.nullspace() == [sp.Matrix([1, 1, 1])]

print("M-27 symbolic identities: PASS")
print("three physical quotient Kummer vectors: PASS")
print("pairwise-product matrix rank/kernel: PASS")
