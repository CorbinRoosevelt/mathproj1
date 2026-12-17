#!/usr/bin/env python3
"""Exact 2-isogeny descent and explicit rank-one point for the 5/13 Jacobian."""

from math import gcd
from fractions import Fraction

A = 65**2 + 97**2
B = (65 * 97) ** 2
assert (A, B) == (13634, 39753025)

# The 2-isogenous curve is y^2=x(x^2-2Ax+(A^2-4B)).
A_dual = -2 * A
B_dual = A*A - 4*B
assert A_dual == -27268
assert B_dual == 5184**2
assert B_dual == 1024 * 26244

def has_projective_quartic_solution(Ac, Bc, d, p, exponent):
    """Necessary local test for N^2=d*u^4+Ac*u^2*v^2+(Bc/d)*v^4."""
    modulus = p**exponent
    squares = {(z*z) % modulus for z in range(modulus)}
    bd = Bc // d
    # Primitive projective pair: either u is a unit (u=1) or v is (v=1).
    for t in range(modulus):
        if (d + Ac*t*t + bd*pow(t, 4, modulus)) % modulus in squares:
            return True
        if (d*pow(t, 4, modulus) + Ac*t*t + bd) % modulus in squares:
            return True
    return False


# E: d ranges over signed squarefree divisors of B=6305^2.
positive = (1, 5, 13, 65, 97, 485, 1261, 6305)
candidates_E = tuple(x for d in positive for x in (d, -d))
excluded_positive = (5, 13, 485, 1261)
excluded_negative = (-5, -13, -485, -1261)
for d in excluded_positive:
    assert not has_projective_quartic_solution(A, B, d, 2, 5)
for d in excluded_negative:
    assert not has_projective_quartic_solution(A, B, d, 2, 6)
survivors_E = tuple(
    d for d in candidates_E
    if has_projective_quartic_solution(A, B, d, 2, 6)
)
assert set(survivors_E) == {
    1, -1, 65, -65, 97, -97, 6305, -6305
}

# E': real points have x>=0, so only d=1,2,3,6 are possible.
# The d=2,3 quartics have no projective square value modulo 5;
# the d=6 quartic has none modulo 13.
assert not has_projective_quartic_solution(A_dual, B_dual, 2, 5, 1)
assert not has_projective_quartic_solution(A_dual, B_dual, 3, 5, 1)
assert not has_projective_quartic_solution(A_dual, B_dual, 6, 13, 1)
alpha_dual_upper = 1
alpha_E_upper = len(survivors_E)
assert alpha_E_upper == 8
# Standard 2-isogeny formula: 2^rank = |alpha_E||alpha_E'|/4.
assert alpha_E_upper * alpha_dual_upper // 4 == 2

# Explicit quartic point for d=65.
m, n, N = 2212, 67, 43219737
assert gcd(m, n) == 1
assert 65*m**4 + A*m*m*n*n + (B//65)*n**4 == N*N

# It maps to P=(x,y) on E by x=d(m/n)^2, y=d*m*N/n^3.
x_num = 65*m*m
x_den = n*n
y_num = 65*m*N
y_den = n**3
assert (x_num, x_den, y_num, y_den) == (
    318041360, 4489, 6214133785860, 300763
)
x = Fraction(x_num, x_den)
y = Fraction(y_num, y_den)
assert y*y == x*(x+65**2)*(x+97**2)
# Its x-coordinate is not any of the rational torsion x-coordinates.
assert x_num * 1 != 0
assert x_num != 6305*x_den and x_num != -6305*x_den
assert x_num != -4225*x_den and x_num != -9409*x_den

print("2-isogeny descent gives rank(E0) <= 1.")
print("The explicit d=65 quartic point gives a non-torsion point on E0.")
print("Therefore rank(E0)=1.")
