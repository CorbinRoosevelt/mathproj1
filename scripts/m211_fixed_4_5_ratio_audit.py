#!/usr/bin/env python3
"""Exact finite arithmetic audit for the fixed 4/5 cuboid-ratio proof.

This script checks the finite modular enumerations and finite-field point
counts appearing in the hand proof. It does not replace the descent proof.
"""

def covering_residues(modulus, prime, a, b, d):
    """RHS residues of N^2=dU^4+aU^2V^2+(b/d)V^4."""
    assert b % d == 0
    values = set()
    for u in range(modulus):
        for v in range(modulus):
            if u % prime == 0 and v % prime == 0:
                continue
            rhs = d * u**4 + a * u**2 * v**2 + (b // d) * v**4
            values.add(rhs % modulus)
    return values


def square_residues(modulus):
    return {x * x % modulus for x in range(modulus)}


# E: y^2=x^3-28x^2-2304x.
E_tests = [
    (25, 5, -28, -2304, 2,
     {2, 3, 7, 8, 12, 13, 17, 18, 22, 23}),
    (25, 5, -28, -2304, -2,
     {2, 3, 7, 8, 12, 13, 17, 18, 22, 23}),
    (9, 3, -28, -2304, 3, {2, 3, 5, 6, 8}),
    (9, 3, -28, -2304, -3, {2, 3, 5, 6, 8}),
    (9, 3, -28, -2304, 6, {2, 3, 5, 6, 8}),
    (9, 3, -28, -2304, -6, {2, 3, 5, 6, 8}),
]
for modulus, prime, a, b, d, expected in E_tests:
    actual = covering_residues(modulus, prime, a, b, d)
    assert actual == expected, (modulus, d, actual)
    assert actual.isdisjoint(square_residues(modulus)), (modulus, d)
    print(f"E covering d={d}: residues {sorted(actual)}; no square residue")

# E': y^2=x^3+56x^2+10000x.
Eprime_tests = [
    (16, 2, 56, 10000, 2, {2, 8}),
    (16, 2, 56, 10000, 10, {8, 10}),
]
for modulus, prime, a, b, d, expected in Eprime_tests:
    actual = covering_residues(modulus, prime, a, b, d)
    assert actual == expected, (modulus, d, actual)
    assert actual.isdisjoint(square_residues(modulus)), (modulus, d)
    print(f"E' covering d={d}: residues {sorted(actual)}; no square residue")

# The d=5 covering on E' has the explicit solution (U,V,N)=(2,1,48).
assert 5 * 2**4 + 56 * 2**2 + (10000 // 5) == 48**2

# Exact finite-field point counts for E: y^2=x(x-64)(x+36).
def curve_order(prime):
    total = 1  # point at infinity
    for x in range(prime):
        rhs = (x * (x - 64) * (x + 36)) % prime
        total += sum(1 for y in range(prime) if (y * y) % prime == rhs)
    return total


assert curve_order(7) == 8
assert curve_order(11) == 16
print("E(F_7) has 8 points; E(F_11) has 16 points")

# Check the seven listed affine rational points exactly.
points = [
    (0, 0), (64, 0), (-36, 0),
    (144, 1440), (144, -1440),
    (-16, 160), (-16, -160),
]
for x, y in points:
    assert y * y == x * (x - 64) * (x + 36), (x, y)
assert len(set(points)) == 7
print("Seven listed affine rational points lie on E; together with O: eight points")

print("M-211 fixed 4/5 ratio arithmetic audit: PASS")
