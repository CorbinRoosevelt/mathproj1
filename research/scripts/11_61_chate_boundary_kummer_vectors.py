#!/usr/bin/env python3
"""Exact five-quotient Kummer vectors for the four rational ell21=0 points.

The tangent directions and normalized quotient convention are copied from
research/scripts/11_61_kummer_maps.py (ChatC's shared exact script).
This independent minimal audit records the full triples for the two target
classes and the two non-target H1 classes on the ell21=0 boundary.
"""
from fractions import Fraction as F
from itertools import product

V = (0, 1, 1, 121, 3721)
W = (1, 0, 1, 3721, 121)
P0 = (0, 1, 1, 11, 61)
P0S = (0, 1, -1, -11, -61)
P1 = (1, 0, 1, 61, 11)
P1S = (1, 0, -1, -61, -11)
COL = tuple(zip(V, W))

GLOBAL_DIRECTIONS = {
    (0, 1): (-2, 8, -2),
    (0, 2): (0, -8, 2),
    (0, 3): (-8, -4, -4),
    (0, 4): (-6, 5, -5),
    (1, 2): (-1, -6, -6),
    (1, 3): (-8, -8, -8),
    (1, 4): (-1, -6, -6),
    (2, 3): (-8, 0, -8),
    (2, 4): (-1, 0, -5),
    (3, 4): (-8, -8, 8),
}

BOUNDARY = (
    (0, 1, 1, 11, -61),
    (0, 1, 1, -11, 61),
    (0, 1, -1, 11, -61),
    (0, 1, -1, -11, 61),
)

EXPECTED_XI0 = (
    (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1), (1, 1, 1)
)
EXPECTED_XI1 = (
    (671, 21131, 117181),
    (671, 117181, 21131),
    (1, 3842, 3842),
    (671, 122, 22),
    (671, 22, 122),
)
EXPECTED_SIGMA_N = (
    (-1, -3842, 3842),
    (1, 3842, 3842),
    (-1, 3842, -3842),
    (-1, 1, -1),
    (1, 1, 1),
)
EXPECTED_SIGMA_M = (
    (1, 3842, 3842),
    (-1, 3842, -3842),
    (-1, 3842, -3842),
    (1, 1, 1),
    (-1, -1, 1),
)
EXPECTED_P0_OTHER = (
    (-1, -1, 1), (-1, 1, -1), (1, 1, 1), (-1, 1, -1), (-1, -1, 1)
)
EXPECTED_P1_CLASS1 = (
    (-671, -22, 122), (671, 122, 22), (-1, 1, -1),
    (-671, 122, -22), (671, 22, 122)
)
EXPECTED_P1_CLASS2 = (
    (671, 22, 122), (-671, 122, -22), (-1, 1, -1),
    (671, 122, 22), (-671, -22, 122)
)
EXPECTED_P1_CLASS3 = (
    (-671, -21131, 117181), (-671, 117181, -21131), (1, 3842, 3842),
    (-671, 122, -22), (-671, -22, 122)
)
P0_ORBIT_GROUPS = (
    ((0, 1, 1, 11, 61), (0, 1, -1, -11, -61)),
    (BOUNDARY[0], BOUNDARY[3]),
    (BOUNDARY[1], BOUNDARY[2]),
    ((0, 1, 1, -11, -61), (0, 1, -1, 11, 61)),
)
P1_ORBIT_GROUPS = (
    ((1, 0, 1, 61, 11), (1, 0, -1, -61, -11)),
    ((1, 0, 1, 61, -11), (1, 0, -1, -61, 11)),
    ((1, 0, 1, -61, 11), (1, 0, -1, 61, -11)),
    ((1, 0, 1, -61, -11), (1, 0, -1, 61, 11)),
)
EXPECTED_P0_GROUP_VECTORS = (
    EXPECTED_XI0, EXPECTED_SIGMA_N, EXPECTED_SIGMA_M, EXPECTED_P0_OTHER
)
EXPECTED_P1_GROUP_VECTORS = (
    EXPECTED_XI1, EXPECTED_P1_CLASS1, EXPECTED_P1_CLASS2, EXPECTED_P1_CLASS3
)


def det2(x, y):
    return x[0] * y[1] - x[1] * y[0]


def conic_data(i, j):
    ks = [k for k in range(5) if k not in (i, j)]
    c = {
        ks[0]: det2(COL[ks[1]], COL[ks[2]]),
        ks[1]: det2(COL[ks[2]], COL[ks[0]]),
        ks[2]: det2(COL[ks[0]], COL[ks[1]]),
    }
    assert sum(c[k] * V[k] for k in ks) == 0
    assert sum(c[k] * W[k] for k in ks) == 0
    assert all(c[k] != 0 for k in ks)
    return ks, c


def tangent_from_direction(i, j, direction):
    ks, c = conic_data(i, j)
    p = P0
    den = sum(c[k] * direction[r] ** 2 for r, k in enumerate(ks))
    num = sum(c[k] * p[k] * direction[r] for r, k in enumerate(ks))
    assert den != 0 and num != 0
    lam = F(-2 * num, den)
    R = {k: F(p[k]) + lam * direction[r] for r, k in enumerate(ks)}
    assert sum(c[k] * R[k] ** 2 for k in ks) == 0
    ell = {k: F(c[k]) * R[k] for k in ks}
    assert sum(ell[k] * R[k] for k in ks) == 0
    return ks, c, R, ell


def factor_parity(n):
    n = abs(int(n))
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) ^ 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) ^ 1
    return {p: e for p, e in out.items() if e}


def squareclass(q):
    q = F(q)
    assert q != 0
    fac = factor_parity(q.numerator)
    for p, e in factor_parity(q.denominator).items():
        fac[p] = fac.get(p, 0) ^ e
    fac = {p: e for p, e in fac.items() if e}
    d = 1
    for p in fac:
        d *= p
    return -d if q < 0 else d


TANGENTS = {
    pair: tangent_from_direction(*pair, direction)
    for pair, direction in GLOBAL_DIRECTIONS.items()
}


def ell_value(pair, P):
    ks, _c, _R, ell = TANGENTS[tuple(sorted(pair))]
    return sum(ell[k] * P[k] for k in ks)


def kummer_triple(i, P):
    js = [j for j in range(5) if j != i]
    j0 = js[0]
    base0 = ell_value((i, j0), P0)
    out = []
    for j in js[1:]:
        numerator = ell_value((i, j), P) * base0
        denominator = ell_value((i, j0), P) * ell_value((i, j), P0)
        assert numerator != 0 and denominator != 0
        out.append(squareclass(F(numerator, denominator)))
    assert len(out) == 3
    assert squareclass(F(out[0] * out[1])) == out[2]
    return tuple(out)


def global_vector(P):
    return tuple(kummer_triple(i, P) for i in range(5))


def multiply_vectors(x, y):
    return tuple(
        tuple(squareclass(F(a*b)) for a, b in zip(tx, ty))
        for tx, ty in zip(x, y)
    )


assert len(set(EXPECTED_P0_GROUP_VECTORS)) == 4
assert len(set(EXPECTED_P1_GROUP_VECTORS)) == 4
for group, expected in zip(P0_ORBIT_GROUPS, EXPECTED_P0_GROUP_VECTORS):
    assert all(global_vector(P) == expected for P in group)
for group, expected in zip(P1_ORBIT_GROUPS, EXPECTED_P1_GROUP_VECTORS):
    assert all(global_vector(P) == expected for P in group)

# H1 is the four-element subgroup generated by sigma_N and sigma_M.
assert multiply_vectors(EXPECTED_SIGMA_N, EXPECTED_SIGMA_M) == EXPECTED_P0_OTHER
assert multiply_vectors(EXPECTED_XI1, EXPECTED_SIGMA_N) == EXPECTED_P1_CLASS1
assert multiply_vectors(EXPECTED_XI1, EXPECTED_SIGMA_M) == EXPECTED_P1_CLASS2
assert multiply_vectors(EXPECTED_XI1, EXPECTED_P0_OTHER) == EXPECTED_P1_CLASS3

print("all eight P0-sign-orbit full Kummer vectors: PASS")
print("all eight P1-sign-orbit full Kummer vectors: PASS")
print("P0/P0* exact target class: PASS")
print("P1/P1* exact target class: PASS")
print("ell21=0 sigma_N boundary class (first/fourth): PASS")
print("ell21=0 sigma_M boundary class (second/third): PASS")
print("H1 = <sigma_N,sigma_M> and both coset translates: PASS")
