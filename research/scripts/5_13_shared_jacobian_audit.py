#!/usr/bin/env python3
"""Exact audit of the two common Jacobians in the 5/13 Gaussian reduction."""

from fractions import Fraction
from math import isqrt


def binary_quartic_invariants(B, C, D):
    # Quartic coefficients are (A,B,C,D,E)=(0,B,C,D,0).
    I = C * C - 3 * B * D
    J = 9 * B * C * D - 2 * C**3
    return I, J


# Full squarefree-cover pencil determinants.
tq = 65**2
I1, J1 = binary_quartic_invariants(81, 959, -64 * tq)
I2, J2 = binary_quartic_invariants(1, 959, -5184 * tq)
assert (I1, J1) == (I2, J2) == (66626881, -190803562558)

# Their Jacobian cubic factors exactly as recorded.
assert (
    (40902 + 2877 - 43779) == 0
)
# Expand (x-40902)(x-2877)(x+43779) using symmetric sums.
roots = (40902, 2877, -43779)
pair_sum = roots[0] * roots[1] + roots[0] * roots[2] + roots[1] * roots[2]
negative_product = -roots[0] * roots[1] * roots[2]
assert pair_sum == -27 * I1
assert negative_product == -27 * J1

# The simple model E0: y^2=x(x+65^2)(x+97^2).
A0 = 65**2 + 97**2
B0 = (65 * 97) ** 2
assert A0 == 13634 and B0 == 39753025


def add_point(P, Q, A, B):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 == -y2:
        return None
    if P != Q:
        slope = Fraction(y2 - y1, x2 - x1)
    else:
        if y1 == 0:
            return None
        slope = Fraction(3 * x1 * x1 + 2 * A * x1 + B, 2 * y1)
    x3 = slope * slope - A - x1 - x2
    y3 = -y1 + slope * (x1 - x3)
    return x3, y3


P0 = (Fraction(6305), Fraction(1021410))
Q0 = (Fraction(-6305), Fraction(201760))
for P in (P0, Q0):
    x, y = P
    assert y * y == x * (x + 65**2) * (x + 97**2)
    assert add_point(P, P, A0, B0) == (Fraction(0), Fraction(0))

# Exact finite-field point counts at good primes.
def count_points_mod_p(p):
    count = 1  # point at infinity
    for x in range(p):
        rhs = (x**3 + A0 * x*x + B0 * x) % p
        count += sum(1 for y in range(p) if y*y % p == rhs)
    return count


assert count_points_mod_p(7) == 8
assert count_points_mod_p(11) == 8

# Product-only quartic Jacobian E*: y^2=x(x+625)(x+28561).
A1 = 625 + 28561
B1 = 625 * 28561
P1_tors = (Fraction(-4225), Fraction(608400))
Q1_tors = (Fraction(4225), Fraction(819650))
for P in (P1_tors, Q1_tors):
    x, y = P
    assert y*y == x**3 + A1*x*x + B1*x
    assert add_point(P, P, A1, B1) == (Fraction(0), Fraction(0))

def count_points_model(p, A, B):
    count = 1
    for x in range(p):
        rhs = (x**3 + A*x*x + B*x) % p
        count += sum(1 for y in range(p) if y*y % p == rhs)
    return count

assert count_points_model(7, A1, B1) == 8
assert count_points_model(11, A1, B1) == 8

x1, y1 = 291785, 165324510
assert y1*y1 == x1**3 + A1*x1*x1 + B1*x1

# Integral short-model change X=9x+3A1, Y=27y.
As = 81 * B1 - 27 * A1**2
Bs = 54 * A1**3 - 243 * A1 * B1
Xs, Ys = 9*x1 + 3*A1, 27*y1
assert Ys*Ys == Xs**3 + As*Xs + Bs

# Lutz-Nagell obstruction: the short-model discriminant has no 19,37,67.
disc_short = -16 * (4 * As**3 + 27 * Bs**2)
assert disc_short == 3**12 * 2**14 * 3**4 * 5**8 * 13**8 * 97**2
assert Ys % 19 == 0 and Ys % 37 == 0 and Ys % 67 == 0
assert disc_short % 19 != 0 and disc_short % 37 != 0 and disc_short % 67 != 0

print("Both full-cover pencil quartics have identical invariants and Jacobian.")
print("E0 torsion witnesses, doubling identities, and F7/F11 counts passed.")
print("The product-only Jacobian has the recorded non-torsion point.")
