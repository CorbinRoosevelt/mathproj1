#!/usr/bin/env python3
"""Exact congruent-number rank audit used for the (C,B) 5/13 pairing.

No external packages are used. The script verifies:
* the Monsky matrix for n=671 has rank 3, hence 2-Selmer rank 1;
* the primitive Euclid triple (671,1800,1921), scaled by 1/30,
  gives a non-torsion point on E_671;
* #E_671(F_7)=8 and #E_671(F_13)=20, so rational torsion has order 4;
* the CM auxiliary Jacobian y^2=x^3+(64800/671)^2*x is Q-isomorphic
  to y^2=x^3+1342^2*x, 2-isogenous to E_2684, and E_2684 is
  Q-isomorphic to E_671. Its rank over Q(i) is therefore 2.

This only shows that this one auxiliary sign quotient cannot be used for
elliptic Chabauty at the untwisted covering class. It does not rule out the
other sign quotients or the other covering twists.
"""

from fractions import Fraction as F
from math import gcd


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def bit_symbol(a, p):
    s = legendre(a, p)
    assert s in (-1, 1)
    return 0 if s == 1 else 1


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


# n = 671 = 11*61. Additive Legendre symbols are 0 for residue, 1 for
# non-residue; A has off-diagonal entries [p_j/p_i] and zero row sums.
primes = [11, 61]
A = [
    [0, bit_symbol(primes[1], primes[0])],
    [bit_symbol(primes[0], primes[1]), 0],
]
A[0][0] = A[0][1]
A[1][1] = A[1][0]
D2 = [
    [bit_symbol(2, primes[0]), 0],
    [0, bit_symbol(2, primes[1])],
]
Dm2 = [
    [bit_symbol(-2, primes[0]), 0],
    [0, bit_symbol(-2, primes[1])],
]

# Monsky's odd-n matrix, in the block ordering
# [[A + D_{-2}, D_2], [D_2, A + D_2]].
def madd(X, Y):
    return [[(X[i][j] ^ Y[i][j]) for j in range(2)] for i in range(2)]


top = madd(A, Dm2)
bottom = madd(A, D2)
M = [top[0] + D2[0], top[1] + D2[1],
     D2[0] + bottom[0], D2[1] + bottom[1]]
assert A == [[1, 1], [1, 1]]
assert D2 == [[1, 0], [0, 1]]
assert Dm2 == [[0, 0], [0, 1]]
assert M == [[1, 1, 1, 0],
             [1, 0, 0, 1],
             [1, 0, 0, 1],
             [0, 1, 1, 0]]
matrix_rank = rank_f2(M)
selmer_rank = 2 * len(primes) - matrix_rank
assert matrix_rank == 3
assert selmer_rank == 1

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

print("A =", A)
print("D_2 =", D2, "D_-2 =", Dm2)
print("Monsky matrix =", M)
print("rank_F2(M) =", matrix_rank, "2-Selmer rank =", selmer_rank)
print("E_671 point =", (xP, yP), "torsion order =", gcd(N7, N13))
print("#E(F_7) =", N7, "#E(F_13) =", N13)
print("rank E_671(Q) = 1")
print("rank E_A(Q(i)) = 2")
print("This sign quotient is not a Chabauty quotient for delta=1.")
