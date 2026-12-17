#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact 2-descent/rank audit for E_671 and the (C,B) auxiliary Jacobian.

The 2-Selmer upper bound is computed directly from the local-kernel conditions
in Monsky's appendix to Heath-Brown, "The size of Selmer groups for the
congruent number problem, II". No CAS or external package is used.
"""

from fractions import Fraction as F
from math import gcd, log2


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def bit_symbol(a, p):
    s = legendre(a, p)
    assert s in (-1, 1)
    return 0 if s == 1 else 1


def phi_p(a, b, p, D):
    """Monsky local map, with +1 mapped to 0 and -1 mapped to 1."""
    ap = (a % p == 0)
    bp = (b % p == 0)
    if not ap and not bp:
        values = (legendre(a, p), legendre(b, p))
    elif ap and not bp:
        values = (legendre(2 * (D // a), p), legendre(2 * b, p))
    elif not ap and bp:
        values = (legendre(2 * a, p), legendre(-2 * (D // b), p))
    else:
        values = (legendre(D // a, p), legendre(-D // b, p))
    assert all(v in (-1, 1) for v in values)
    return tuple(0 if v == 1 else 1 for v in values)


def rank_f2(matrix):
    A = [row[:] for row in matrix]
    rows, cols = len(A), len(A[0])
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if A[i][c]), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        for i in range(rows):
            if i != r and A[i][c]:
                A[i] = [x ^ y for x, y in zip(A[i], A[r])]
        r += 1
    return r


def point_count(n, p):
    # E_n: y^2 = x^3 - n^2*x. p must be a good prime.
    total = 1  # point at infinity
    for x in range(p):
        rhs = (x**3 - n*n*x) % p
        if rhs == 0:
            total += 1
        elif pow(rhs, (p - 1) // 2, p) == 1:
            total += 2
    return total


# Monsky/Heath-Brown local-kernel calculation for D=671=11*61.
D = 671
divisors = [1, 11, 61, 671]
primes = [11, 61]

kernel_pairs = []
for a in divisors:
    for b in divisors:
        if all(phi_p(a, b, p, D) == (0, 0) for p in primes):
            kernel_pairs.append((a, b))
assert kernel_pairs == [(1, 1), (11, 61)]
selmer_rank = int(log2(len(kernel_pairs)))
assert selmer_rank == 1

# Matrix of the combined local map in basis
# (a=11,b=1), (a=61,b=1), (a=1,b=11), (a=1,b=61).
basis = [(11, 1), (61, 1), (1, 11), (1, 61)]
columns = [phi_p(a, b, 11, D) + phi_p(a, b, 61, D)
           for a, b in basis]
local_matrix = [[columns[j][i] for j in range(4)] for i in range(4)]
assert local_matrix == [[0, 1, 1, 0],
                        [1, 0, 1, 1],
                        [1, 0, 0, 1],
                        [0, 1, 1, 0]]
assert rank_f2(local_matrix) == 3
assert 4 - rank_f2(local_matrix) == selmer_rank

# Euclid triple m=36,n=25: legs 671,1800, hypotenuse 1921.
a = F(671, 30)
b = F(60, 1)
c = F(1921, 30)
assert a*a + b*b == c*c
assert a*b/2 == 671

# Congruent-number map: (a,b,c) -> (x,y).
xP = F(24156, 25)
yP = F(6 * 671**2, 125)
assert yP*yP == xP**3 - 671**2*xP
assert yP != 0

# Good reduction at 7 and 13; the torsion order divides their gcd.
N7 = point_count(671, 7)
N13 = point_count(671, 13)
assert N7 == 8 and N13 == 20 and gcd(N7, N13) == 4
# E_671 has all four rational 2-torsion points, so its torsion is exactly 4.
# The displayed point with y != 0 is therefore non-torsion.
rank_E671 = 1  # lower bound from P; upper bound from the 2-Selmer rank.
assert rank_E671 <= selmer_rank and rank_E671 >= 1

# c = 64800/671 = 1342*(180/671)^2.
c_coeff = F(64800, 671)
r = F(180, 671)
assert c_coeff == 1342 * r*r

# E_A: y^2=x^3+c_coeff^2*x is Q-isomorphic to y^2=x^3+1342^2*x.
# The latter is 2-isogenous to E_2684: y^2=x^3-2684^2*x.
# Since 2684=4*671, E_2684 is Q-isomorphic to E_671 via x=4X,y=8Y.
rank_EA_Q = rank_E671
rank_EA_Qi = rank_EA_Q + rank_EA_Q  # its -1 twist is the same j=1728 model.
assert rank_EA_Qi == 2

print("kernel pairs =", kernel_pairs)
print("local map matrix =", local_matrix)
print("rank_F2(local map) =", rank_f2(local_matrix),
      "2-Selmer rank bound =", selmer_rank)
print("E_671 point =", (xP, yP), "torsion order =", gcd(N7, N13))
print("#E(F_7) =", N7, "#E(F_13) =", N13)
print("rank E_671(Q) = 1")
print("rank E_A(Q(i)) = 2")
print("This sign quotient is not a Chabauty quotient for delta=1.")
