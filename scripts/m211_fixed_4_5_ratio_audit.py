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


# Exact squarefree-branch bookkeeping for the repaired cuboid reduction.
# x,y have opposite parity, so x^2+y^2 is in this set mod 16;
# u,v are odd, so u^2+v^2 is in this set mod 16.
D = (1, 3, 5, 15)
SXY = (1, 5, 9, 13)
SUV = (2, 10)
branches_mod16 = {
    (d, dp)
    for d in D for dp in D
    if any((2*d*sxy - dp*suv) % 16 == 0
           for sxy in SXY for suv in SUV)
}
assert branches_mod16 == {
    (1, 1), (1, 5), (3, 3), (3, 15),
    (5, 1), (5, 5), (15, 3), (15, 15),
}
# If both d,d' contain 5, both primitive legs are divisible by 5.
branches_primitive = branches_mod16 - {(5, 5), (15, 15)}
assert branches_primitive == {
    (1, 1), (1, 5), (3, 3), (3, 15), (5, 1), (15, 3),
}
# The (1,1) branch is excluded by the mod-3 two-sum comparison.
# Every branch with 3|d forces 3|H in 5H=d(x^2+y^2), impossible
# for a primitive Pythagorean triple a^2+b^2=H^2.
branches_final = branches_primitive - {(1, 1), (3, 3), (3, 15), (15, 3)}
assert branches_final == {(1, 5), (5, 1)}
assert (2*2) % 5 == 4  # -1 is a square mod 5: 2^2 = -1 mod 5.
assert 2 not in {x*x % 3 for x in range(3)}  # -1 = 2 is a nonsquare mod 3.
print("4/5 squarefree branch audit: only (d,d')=(1,5),(5,1) survive")
