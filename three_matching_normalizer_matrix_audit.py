#!/usr/bin/env python3
"""Exact audit for the K4 perfect-matching normalizer matrix.

This checks algebraic consequences of the six pairwise-coprime atom model.
It does not prove the underlying cuboid gcd formulas.
"""
from itertools import product
from math import gcd

# Atom order: u, v, e, q_A, q_B, q_C.
PHYSICAL = (
    (1, 1, 0, 1, 0, 0),  # A
    (0, 1, 1, 0, 1, 0),  # B
    (1, 0, 1, 0, 0, 1),  # C
)
NORMALIZERS = (
    (1, 1, 0, 0, 1, 1),  # K_A = u v q_B q_C; omit matching (e,q_A)
    (0, 1, 1, 1, 0, 1),  # K_B = v e q_A q_C; omit matching (u,q_B)
    (1, 0, 1, 1, 1, 0),  # K_C = u e q_A q_B; omit matching (v,q_C)
)

def xor_rows(x, y):
    return tuple(a ^ b for a, b in zip(x, y))

def rank_f2(rows):
    a = [list(row) for row in rows]
    piv = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(piv, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[piv], a[pivot] = a[pivot], a[piv]
        for i in range(len(a)):
            if i != piv and a[i][col]:
                a[i] = [x ^ y for x, y in zip(a[i], a[piv])]
        piv += 1
    return piv

a, b, c = PHYSICAL
k_a, k_b, k_c = NORMALIZERS
assert k_a == xor_rows(b, c)
assert k_b == xor_rows(a, c)
assert k_c == xor_rows(a, b)
assert xor_rows(xor_rows(k_a, k_b), k_c) == (0, 0, 0, 0, 0, 0)
assert rank_f2(NORMALIZERS) == 2
assert rank_f2(PHYSICAL + NORMALIZERS) == rank_f2(PHYSICAL) == 3

# Six distinct primes make the six atom values pairwise coprime.
primes = (2, 3, 5, 7, 11, 13)
checked = 0
for exponents in product(range(3), repeat=6):
    atoms = tuple(p ** e for p, e in zip(primes, exponents))
    u, v, e, q_a, q_b, q_c = atoms
    K_A = u * v * q_b * q_c
    K_B = v * e * q_a * q_c
    K_C = u * e * q_a * q_b
    K0 = u * v * e * q_a * q_b * q_c
    assert gcd(K_A, K_B) == v * q_c
    assert gcd(K_A, K_C) == u * q_b
    assert gcd(K_B, K_C) == e * q_a
    assert K_A * K_B * K_C == K0 * K0
    checked += 1

print("PASS: F2 normalizer rows are pairwise sums of physical rows.")
print("PASS: normalizer rank is 2; adding them contributes zero rank.")
print(f"PASS: exact pairwise gcds and square product in {checked} pairwise-coprime exponent patterns.")
