#!/usr/bin/env python3
"""Exact invariant and local-root-number-ratio checks for E_A'' vs E_A'.

The two models are
  E_A':  y^2 = x^3 + 431*x^2 - 23520*x
  E_A'': y^2 = x^3 - 578*x^2 + 25921*x.

This script verifies the integral invariant identities and the local
quadratic-twist root-number ratio used in the rank-parity argument.
It does not run a general Tate algorithm or a general Selmer computation.
"""
from math import prod

def invariants(A, B):
    c4 = 16 * (A*A - 3*B)
    c6 = -64*A**3 + 288*A*B
    delta = 16 * B*B * (A*A - 4*B)
    return c4, c6, delta

def valuation(n, p):
    n = abs(n)
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v

def legendre_minus_one(p):
    return 1 if p % 4 == 1 else -1

Eprime = (431, -23520)
Edouble = (-578, 25921)
I1 = invariants(*Eprime)
I2 = invariants(*Edouble)

assert I1[0] == I2[0] == 4101136
assert I1[1] == -I2[1] == -8043521984
assert I1[2] == I2[2] == 2476885675622400

bad_odd = [3, 5, 7, 23]
assert all(valuation(I1[0], p) == 0 for p in bad_odd)
assert [valuation(I1[2], p) for p in bad_odd] == [2, 2, 4, 4]
assert valuation(I1[0], 2) == 4
assert valuation(I1[1], 2) == 6
assert valuation(I1[2], 2) == 14

odd_ratio = prod(legendre_minus_one(p) for p in bad_odd)
u = abs(I1[1]) // 2**6
assert u == 125680031
assert u % 4 == 3
assert (-u) % 4 == 1
# w_2(E) = (-1, -c6(E))_Q2. For an odd unit u,
# (-1, 2^6*u)_2 = (-1)^((u-1)/2).
w2_prime = (-1)**((u - 1)//2)        # -c6(E') has unit +u
w2_double = (-1)**(((-u) - 1)//2)   # -c6(E'') has unit -u
two_ratio = w2_double * w2_prime

assert odd_ratio == -1
assert w2_prime == -1 and w2_double == 1
assert two_ratio == -1
assert odd_ratio * two_ratio == 1

print("c4, c6, Delta(E_A'):", I1)
print("c4, c6, Delta(E_A''):", I2)
print("odd bad-prime root-number ratio:", odd_ratio)
print("2-adic local root numbers:", w2_prime, w2_double)
print("global root-number ratio:", odd_ratio * two_ratio)
print("PASS")
