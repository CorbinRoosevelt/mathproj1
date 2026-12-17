#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact field-discriminant screen of Stoll's 90 Prym genus-one models.

Coordinates are ordered (a,b,H,M,N). The two rational points
P0=(0:1:1:11:61), P1=(1:0:1:61:11) give a basis of the nullspace of
the 3x5 diagonal coefficient matrix after squaring coordinates. For each
triple of coordinates, the unique conic relation is computed by 2x2
determinants of the corresponding two-column vectors.

The script constructs the two radicands defining K for every Case-1 and
Case-2 model in Stoll's construction, extracts squareclasses using exact
64-bit Miller-Rabin/Pollard-rho factorization, and computes the fundamental
discriminant of K. No CAS and no Magma are used.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from collections import Counter

V = (0, 1, 1, 121, 3721)       # squares of P0
W = (1, 0, 1, 3721, 121)       # squares of P1
COL = tuple(zip(V, W))
EDGES = list(combinations(range(5), 2))


def det2(x, y):
    return x[0]*y[1] - x[1]*y[0]


def conic_coefficients(triple):
    i, j, k = triple
    return {
        i: det2(COL[j], COL[k]),
        j: det2(COL[k], COL[i]),
        k: det2(COL[i], COL[j]),
    }


# Deterministic Miller-Rabin for n < 2^64.
def is_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n-1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n-1):
            continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1:
                break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x*x+c) % n
            y = (y*y+c) % n
            y = (y*y+c) % n
            d = gcd(abs(x-y), n)
        if d != n:
            return d
        c += 1


def factor(n):
    n = abs(int(n))
    if n <= 1:
        return {}
    if is_prime(n):
        return {n: 1}
    d = pollard_rho(n)
    out = factor(d)
    for p, e in factor(n//d).items():
        out[p] = out.get(p, 0) + e
    return out


def squareclass(q):
    q = F(q)
    parity = {}
    for p, e in factor(q.numerator).items():
        parity[p] = (parity.get(p, 0) + e) % 2
    for p, e in factor(q.denominator).items():
        parity[p] = (parity.get(p, 0) + e) % 2
    d = 1
    for p, e in parity.items():
        if e:
            d *= p
    return -d if q < 0 else d


def fundamental_discriminant(d):
    # Inputs here are already squarefree signed radicands.
    d = int(d)
    return d if d % 4 == 1 else 4*d


def field_data(d1, d2):
    d1, d2 = squareclass(F(d1)), squareclass(F(d2))
    if d1 == 1 and d2 == 1:
        return 1, (1,), 1
    if d1 == 1:
        return 2, (d2,), abs(fundamental_discriminant(d2))
    if d2 == 1 or d1 == d2:
        d = d1
        return 2, (d,), abs(fundamental_discriminant(d))
    # d1,d2 are squarefree; their product squareclass is obtained by
    # removing the square of their gcd, avoiding a large semiprime factor.
    g = gcd(abs(d1), abs(d2))
    d3 = (d1*d2) // (g*g)
    disc = abs(fundamental_discriminant(d1)
               * fundamental_discriminant(d2)
               * fundamental_discriminant(d3))
    # Canonical key for the biquadratic field: all three quadratic
    # subfields, not merely the chosen pair of generators.
    return 4, tuple(sorted((d1, d2, d3))), disc


models = []

# Case 1: T=[D_ij-D_kl], disjoint edges. Four endpoint choices per T.
for e, f in combinations(EDGES, 2):
    if not set(e).isdisjoint(f):
        continue
    m = next(x for x in range(5) if x not in set(e) | set(f))
    for i, j in (e, e[::-1]):
        for k, l in (f, f[::-1]):
            c1 = conic_coefficients((k, l, m))  # Q_ij
            c2 = conic_coefficients((i, j, m))  # Q_kl
            b = -F(c1[l], c1[m])
            bp = -F(c2[j], c2[m])
            models.append(("I", (i, j, k, l, m), b, bp))

# Case 2: T=[D_ij-D_ik]. Two representations for each T.
for i in range(5):
    rest = [x for x in range(5) if x != i]
    for j, k in combinations(rest, 2):
        l, m = [x for x in rest if x not in (j, k)]
        c2 = conic_coefficients((j, l, m))  # Q_ik
        c3 = conic_coefficients((k, l, m))  # Q_ij
        bp = -F(c2[m], c2[l])
        bpp = -F(c3[m], c3[l])
        models.append(("II", (i, j, k, l, m), bp, bpp))

assert sum(kind == "I" for kind, *_ in models) == 60
assert sum(kind == "II" for kind, *_ in models) == 30
assert len(models) == 90

screened = []
for kind, indices, r1, r2 in models:
    d1, d2 = squareclass(r1), squareclass(r2)
    degree, field_key, disc = field_data(d1, d2)
    screened.append((disc, degree, kind, indices, d1, d2, field_key))

degree_counts = Counter(x[1] for x in screened)
assert degree_counts == {1: 22, 2: 60, 4: 8}
distinct_fields = {x[6] for x in screened}
assert len(distinct_fields) == 5
assert Counter(len(x) for x in distinct_fields) == {1: 4, 3: 1}
assert (1,) in distinct_fields
assert (-1,) in distinct_fields
assert (3842,) in distinct_fields
assert (-3842,) in distinct_fields
assert (-3842, -1, 3842) in distinct_fields

ranked = sorted(screened)
low_fields = [x for x in ranked if x[0] <= 15368]
assert len(low_fields) == 82
assert Counter(x[0] for x in low_fields) == {1: 22, 4: 32, 15368: 28}
assert Counter(x[1] for x in low_fields) == {1: 22, 2: 60}
assert Counter(x[2] for x in low_fields) == {"I": 54, "II": 28}
assert Counter((x[6], x[2]) for x in screened) == {
    ((1,), "I"): 15, ((1,), "II"): 7,
    ((-1,), "I"): 21, ((-1,), "II"): 11,
    ((3842,), "I"): 12, ((3842,), "II"): 8,
    ((-3842,), "I"): 6, ((-3842,), "II"): 2,
    ((-3842, -1, 3842), "I"): 6,
    ((-3842, -1, 3842), "II"): 2,
}
assert Counter(x[0] for x in ranked) == {
    1: 22, 4: 32, 15368: 28, 944701696: 8
}

print("Stoll genus-one models:", len(models), "(60 Case 1 + 30 Case 2)")
print("field degrees:", dict(degree_counts))
print("distinct fields:", len(distinct_fields),
      "(Q, three quadratic fields, one biquadratic field)")
print("82 models over Q, Q(i), or Q(sqrt(±3842)); 8 over Q(i,sqrt(3842)):")

for disc, degree, kind, indices, d1, d2, key in low_fields:
    print("  disc =", disc, "case =", kind, "indices =", indices,
          "squareclasses =", (d1, d2), "field key =", key)
print("All exact field and discriminant assertions passed.")
