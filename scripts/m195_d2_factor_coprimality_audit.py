#!/usr/bin/env python3
"""Exact finite-field regression audit for M-195."""

from math import gcd

def P(a: int, b: int) -> int:
    return 9*a*a + 8*b*b

def Q(a: int, b: int) -> int:
    return 8*a*a + 25*b*b

# Verify the quartic factorization on a symmetric integer box.
for a in range(-8, 9):
    for b in range(-8, 9):
        assert P(a, b) * Q(a, b) == (
            72*a**4 + 289*a*a*b*b + 200*b**4
        )
        if gcd(a, b) == 1:
            g = gcd(P(a, b), Q(a, b))
            assert 161 % g == 0

# Exact projective finite-field check: neither factor vanishes
# at any nonzero pair modulo 7 or 23.
for p, expected_squares in (
    (7, {0, 1, 2, 4}),
    (23, {0, 1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18}),
):
    actual_squares = {x*x % p for x in range(p)}
    assert actual_squares == expected_squares
    for a in range(p):
        for b in range(p):
            if a == 0 and b == 0:
                continue
            assert P(a, b) % p != 0, (p, a, b, "P")
            assert Q(a, b) % p != 0, (p, a, b, "Q")
    print(f"mod {p}: P,Q nonzero on all nonzero projective pairs")

# The final mod-3 obstruction has two complementary cases. For every
# primitive pair modulo 3, at least one of P,Q is 2 mod 3.
for a in range(3):
    for b in range(3):
        if a == 0 and b == 0:
            continue
        assert gcd(a, b, 3) == 1
        if b % 3:
            assert P(a, b) % 3 == 2
        else:
            assert Q(a, b) % 3 == 2
assert {x*x % 3 for x in range(3)} == {0, 1}

print("M-195 factor-coprimality audit: PASS")