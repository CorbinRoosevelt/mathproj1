#!/usr/bin/env python3
"""Exact regression audit for the local genus-one torsor in M-196."""

from math import prod

A, B, C = 2, -1724, -188160
disc_inner = B*B - 4*A*C
assert disc_inner == 4477456 == 2116**2
disc = 16*A*C*disc_inner**2
assert disc == -(2**21)*(3)*(5)*(7**2)*(23**8)

# Jacobian y^2 = x^3 - 2B*x^2 + (B^2-4AC)*x.
jac_a2 = -2*B
jac_a4 = disc_inner
assert (jac_a2, jac_a4) == (3448, 4477456)

def F(u: int, v: int) -> int:
    return 2*(u*u-960*v*v)*(u*u+98*v*v)

# Real and 2-adic point.
assert F(32, 1) == 2**8 * 561
assert 561 % 8 == 1

# 3-adic point.
assert F(1, 1) == 9 * (-21098)
assert (-21098) % 3 == 1

# 5-adic point.
assert F(1, 2) == 2 * (-3839) * 393
assert F(1, 2) % 5 == 1

# 7-adic and 23-adic points.
assert F(1, 0) == 2
assert 3**2 % 7 == 2
assert 5**2 % 23 == 2

# The discriminant has no odd prime factors beyond 3,5,7,23.
assert set([3, 5, 7, 23]) == {p for p in (3,5,7,23) if disc % p == 0}

print("M-196 local evaluation and Jacobian audit: PASS")