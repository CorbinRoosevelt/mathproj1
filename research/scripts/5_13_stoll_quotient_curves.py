#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact five elliptic quotients for the 5/13 diagonal genus-five curve.

Original model:
  H^2 = a^2+b^2
  M^2 = 3721*a^2+121*b^2
  N^2 = 121*a^2+3721*b^2

This implements the standard five quotient-curve formulas for a diagonal
intersection of three quadrics. All coefficients, discriminants and
j-invariants are exact fractions; no CAS is used.
"""

from fractions import Fraction as F
from itertools import combinations


a, b, c, d, e, f = map(F, (1, 1, 3721, 121, 121, 3721))

# Each tuple is the three rational roots of y^2=(x-r1)(x-r2)(x-r3).
roots = {
    "E0": (F(0), -c*(a*f-e*b), -e*(a*d-c*b)),
    "E1": (F(0), d*(a*f-e*b), f*(a*d-c*b)),
    "E2": (F(0), -c*f, -e*d),
    "E3": (F(0), -a*f, -e*b),
    "E4": (F(0), -a*d, -c*b),
}


def cubic_coefficients(rs):
    r1, r2, r3 = rs
    A2 = -(r1+r2+r3)
    A4 = r1*r2+r1*r3+r2*r3
    A6 = -r1*r2*r3
    return A2, A4, A6


def invariants(rs):
    A2, A4, A6 = cubic_coefficients(rs)
    c4 = 16*(A2*A2-3*A4)
    disc = 16*prod((rs[i]-rs[j])**2
                   for i, j in combinations(range(3), 2))
    j = c4**3/disc
    return c4, disc, j


def prod(values):
    out = F(1)
    for value in values:
        out *= value
    return out


assert set(roots["E0"]) == set(roots["E1"])
assert set(roots["E3"]) == set(roots["E4"])

expected = {
    "E0": (F(0), F(-13395600), F(435600)),
    "E1": (F(0), F(435600), F(-13395600)),
    "E2": (F(0), F(-3721**2), F(-121**2)),
    "E3": (F(0), F(-3721), F(-121)),
    "E4": (F(0), F(-121), F(-3721)),
}
assert roots == expected

for name in ("E0", "E1", "E2", "E3", "E4"):
    rs = roots[name]
    c4, disc, j = invariants(rs)
    A2, A4, A6 = cubic_coefficients(rs)
    assert A6 == 0
    print(name, "roots =", rs)
    print("  y^2 = x^3 +", A2, "x^2 +", A4, "x")
    print("  c4 =", c4, "Delta =", disc, "j =", j)
    print("  full rational 2-torsion: yes")

# The ten 3x3 pivot minors are all nonzero, so all ten rank-3
# presentations are available (the separate ten-model script enumerates them).
M = [
    [F(1), F(0), F(0), F(-1), F(-1)],
    [F(0), F(1), F(0), F(-3721), F(-121)],
    [F(0), F(0), F(1), F(-121), F(-3721)],
]
for cols in combinations(range(5), 3):
    mat = [[M[i][j] for j in cols] for i in range(3)]
    # determinant of 3x3 matrix
    det = (mat[0][0]*(mat[1][1]*mat[2][2]-mat[1][2]*mat[2][1])
           -mat[0][1]*(mat[1][0]*mat[2][2]-mat[1][2]*mat[2][0])
           +mat[0][2]*(mat[1][0]*mat[2][1]-mat[1][1]*mat[2][0]))
    assert det != 0

print("All five quotient curves and all ten nonzero pivot minors verified.")
