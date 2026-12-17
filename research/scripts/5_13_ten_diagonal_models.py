#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact enumeration of the ten diagonal presentations of the 5/13 curve.

The five squared coordinates are ordered (H,M,N,a,b), so the initial matrix
is the 3x5 matrix of the three diagonal quadrics. Each choice of two free
columns gives one reduced 3x2 coefficient matrix R_C. The script computes
the three alpha_3 and alpha_4 squareclasses from Gonzalez-Jimenez's formulas,
then the degree of Q(alpha_3,alpha_4). All arithmetic is exact Fraction
arithmetic; integer factorization uses trial division. This is a field-degree
pre-screen only: it does not yet construct the associated quartics or Selmer
sets.
"""

from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter


LABELS = ("H", "M", "N", "a", "b")
MATRIX = [
    [F(1), F(0), F(0), F(-1), F(-1)],
    [F(0), F(1), F(0), F(-3721), F(-121)],
    [F(0), F(0), F(1), F(-121), F(-3721)],
]


def inverse(A):
    n = len(A)
    B = [list(map(F, row)) + [F(int(i == j)) for j in range(n)]
         for i, row in enumerate(A)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if B[i][j])
        B[j], B[pivot] = B[pivot], B[j]
        scale = B[j][j]
        B[j] = [x / scale for x in B[j]]
        for i in range(n):
            if i != j and B[i][j]:
                q = B[i][j]
                B[i] = [x - q*y for x, y in zip(B[i], B[j])]
    return [row[n:] for row in B]


def matmul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))),
                 F(0))
             for j in range(len(B[0]))]
            for i in range(len(A))]


def factor_parity(n):
    n = abs(int(n))
    out = {}
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out[p] = e % 2
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) ^ 1
    return {p for p, e in out.items() if e}


def squareclass(q):
    q = F(q)
    if q == 0:
        raise ValueError("zero radicand")
    sign = -1 if q < 0 else 1
    primes = factor_parity(q.numerator) ^ factor_parity(q.denominator)
    value = sign
    for p in sorted(primes):
        value *= p
    return value


def compositum_degree(u, v):
    if u == 1 and v == 1:
        return 1
    if u == 1 or v == 1 or u == v:
        return 2
    return 4


def alpha_classes(R):
    a, b = R[0]
    c, d = R[1]
    e, f = R[2]
    Delta3 = a*d - b*c
    Delta4 = a*f - b*e
    alpha3 = (-c*d, -c*Delta3, d*Delta3)
    alpha4 = (-e*f, -e*Delta4, f*Delta4)
    return ([squareclass(x) for x in alpha3],
            [squareclass(x) for x in alpha4])


records = []
for free in combinations(range(5), 2):
    piv = [j for j in range(5) if j not in free]
    P = [[MATRIX[i][j] for j in piv] for i in range(3)]
    Fmat = [[MATRIX[i][j] for j in free] for i in range(3)]
    Pinv = inverse(P)
    R = [[-x for x in row] for row in matmul(Pinv, Fmat)]
    alpha3, alpha4 = alpha_classes(R)
    degrees = [compositum_degree(u, v)
               for u, v in product(alpha3, alpha4)]
    records.append((free, piv, R, alpha3, alpha4, Counter(degrees)))

# Check the original presentation (free coordinates a,b).
original = next(row for row in records if row[0] == (3, 4))
assert original[2] == [
    [F(1), F(1)],
    [F(3721), F(121)],
    [F(121), F(3721)],
]
assert original[3] == [-1, 1, -1]
assert original[4] == [-1, -1, 1]

total = Counter()
field_classes = Counter()
for free, piv, R, alpha3, alpha4, degrees in records:
    total.update(degrees)
    for u, v in product(alpha3, alpha4):
        if u == 1 and v == 1:
            field = 1
        elif u == 1:
            field = v
        elif v == 1 or u == v:
            field = u
        else:
            field = (u, v)
        field_classes[field] += 1
    print("\\nfree =", tuple(LABELS[j] for j in free),
          "pivot =", tuple(LABELS[j] for j in piv))
    print("R_C =", R)
    print("alpha3 squareclasses =", alpha3)
    print("alpha4 squareclasses =", alpha4)
    print("field-degree counts =", dict(degrees))

assert total == Counter({1: 37, 2: 53})
assert field_classes == Counter({1: 37, 3842: 27, -1: 17, -3842: 9})
print("\\nTotal degree counts across 90 choices:", dict(total))
print("Quadratic field counts:", dict(field_classes))
print("All 10 reduced matrices and 90 field-degree choices verified.")
