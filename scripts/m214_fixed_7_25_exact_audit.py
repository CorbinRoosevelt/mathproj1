#!/usr/bin/env python3
"""Independent exact-rational audit for M-214 (fixed ratio 7/25)."""
from fractions import Fraction as Q
from math import factorial
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(100000)

A2 = Q(576)
A4 = Q(-30625)


def add(P, R):
    if P is None:
        return R
    if R is None:
        return P
    x1, y1 = P
    x2, y2 = R
    if x1 == x2 and y1 == -y2:
        return None
    if P == R:
        if y1 == 0:
            return None
        slope = (3*x1*x1 + 2*A2*x1 + A4) / (2*y1)
    else:
        slope = (y2-y1)/(x2-x1)
    x3 = slope*slope - A2 - x1 - x2
    y3 = -y1 + slope*(x1-x3)
    return (x3, y3)


def neg(P):
    return None if P is None else (P[0], -P[1])


def mul(n, P):
    if n < 0:
        return mul(-n, neg(P))
    result = None
    while n:
        if n & 1:
            result = add(result, P)
        P = add(P, P)
        n >>= 1
    return result


def rhs(x):
    return x**3 + 576*x**2 - 30625*x


P = (Q(-175), Q(4200))
TORSION = [None, (Q(49), Q(0)), (Q(0), Q(0)), (Q(-625), Q(0))]
assert rhs(P[0]) == P[1]**2
assert all(T is None or rhs(T[0]) == T[1]**2 for T in TORSION)
assert len(set(TORSION)) == 4

D1 = 1575**2 - 4*8*(-245000)
D2 = (-5600)**2 - 4*9*(-275625)
assert D1 == 175**2 * 337
assert D2 == 4 * 175**2 * 337
assert 337 not in {n*n for n in range(19)}

# Exact rational proof exp(2.302)<10: bound the Taylor tail after term 20.
xlog10 = Q(2302, 1000)
partial20 = sum((xlog10**k) / factorial(k) for k in range(21))
first_omitted = xlog10**21 / factorial(21)
exp_upper = partial20 + first_omitted / (1 - xlog10/22)
assert exp_upper < 10

# Exact rational proof exp(10.336)>30800 from a Taylor partial sum.
xlog30800 = Q(10336, 1000)
partial25 = sum((xlog30800**k) / factorial(k) for k in range(26))
assert partial25 > 30800

P256 = mul(256, P)
assert P256 is not None
H256 = max(abs(P256[0].numerator), P256[0].denominator)
digits256 = len(str(H256))
assert digits256 == 45729, digits256

height_lower = (Q(45728)*Q(2302, 1000) - Q(8422, 1000)) / Q(65536)
assert height_lower > Q(1606, 1000)
assert (Q(10336, 1000) + Q(8422, 1000) + Q(6887, 1000)) / Q(1606, 1000) < 16

points = {(n, i): add(mul(n, P), T)
          for n in range(-8, 9) for i, T in enumerate(TORSION)}
cutoff = Q(2800, 9)
candidate_count = 0
equality_comparisons = 0
solutions = []
for n in range(-8, 9):
    for m in range(-8, 9):
        if abs(n) == abs(m):
            continue
        for i in range(4):
            for j in range(4):
                candidate_count += 1
                R, S = points[n, i], points[m, j]
                if R is None or S is None:
                    continue
                X = R[0]
                if X <= cutoff or X == 175:
                    continue
                equality_comparisons += 1
                target = -175*(X+175)/(X-175)
                if S[0] == target:
                    solutions.append((n, m, i, j, X, target))

assert candidate_count == 4096, candidate_count
assert equality_comparisons == 826, equality_comparisons
assert solutions == [], solutions

print("M-214 exact rational audit: PASS")
print("Bounded index/torsion configurations scanned: 4096")
print(f"Admissible finite-point x comparisons: {equality_comparisons}")
print("Solutions: 0")
print("Exact canonical-height lower bound: > 1.606")
print("Height index bound: |n^2-m^2| < 16")
print("x(256P) height maximum: 45,729 digits")
