#!/usr/bin/env python3
"""Exact invariant and local-root-number checks for E_A'' vs E_A'.

Models:
  E_A':  y^2 = x^3 + 431*x^2 - 23520*x
  E_A'': y^2 = x^3 - 578*x^2 + 25921*x

This verifies the invariant identities, odd-prime split tests for E_A',
the 2-adic Hilbert-symbol root numbers, and the global root-number ratio.
It does not compute a Mordell-Weil rank or prove finiteness of Sha.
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

def is_square_mod(a, p):
    return any((x*x - a) % p == 0 for x in range(p))

def legendre_minus_one(p):
    return 1 if p % 4 == 1 else -1

Eprime = (431, -23520)
Edouble = (-578, 25921)
I1 = invariants(*Eprime)
I2 = invariants(*Edouble)

assert I1 == (4101136, -8043521984, 2476885675622400)
assert I2 == (4101136, 8043521984, 2476885675622400)
bad_odd = [3, 5, 7, 23]
assert all(valuation(I1[0], p) == 0 for p in bad_odd)
assert [valuation(I1[2], p) for p in bad_odd] == [2, 2, 4, 4]
assert [valuation(I1[i], 2) for i in range(3)] == [4, 6, 14]

# For E_A': y^2 = x(x-480)(x-529), the tangent-cone coefficients
# at the singular points are -529, -529, 4, -480, respectively.
tangent_coefficients = {3: -529, 5: -529, 7: 4, 23: -480}
split = {p: is_square_mod(c, p) for p, c in tangent_coefficients.items()}
assert split == {3: False, 5: True, 7: True, 23: True}
odd_local = {p: (-1 if split[p] else 1) for p in bad_odd}
assert odd_local == {3: 1, 5: -1, 7: -1, 23: -1}
odd_product_prime = prod(odd_local.values())
assert odd_product_prime == -1

# At 2, v_2(j) = 3*4 - 14 = -2, so reduction is additive
# potentially multiplicative and w_2(E)=(-1,-c6(E))_Q2.
u = abs(I1[1]) // 2**6
assert u == 125680031 and u % 4 == 3 and (-u) % 4 == 1
w2_prime = (-1)**((u - 1)//2)
w2_double = (-1)**(((-u) - 1)//2)
assert w2_prime == -1 and w2_double == 1

# The -1 twist is unramified at each odd bad prime and multiplies
# the local root number by (-1/p).
odd_ratio = prod(legendre_minus_one(p) for p in bad_odd)
assert odd_ratio == -1
two_ratio = w2_double * w2_prime
assert two_ratio == -1
global_ratio = odd_ratio * two_ratio
assert global_ratio == 1

# Archimedean sign is -1 for both; hence both global root numbers are -1.
W_prime = (-1) * w2_prime * odd_product_prime
W_double = W_prime * global_ratio
assert W_prime == W_double == -1

print("invariants E_A':", I1)
print("invariants E_A'':", I2)
print("E_A' odd local root numbers:", odd_local)
print("2-adic local root numbers:", w2_prime, w2_double)
print("global root numbers:", W_prime, W_double)
print("global root-number ratio:", global_ratio)
print("PASS")
