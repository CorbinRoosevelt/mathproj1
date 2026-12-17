#!/usr/bin/env python3
"""Exact sign audit for the 5/13 Gaussian coordinate-product identity.

The proof of 72 | A*B is algebraic and is written in
FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md.  This script independently checks
the finite unit/conjugate sign table and the corresponding integer formulas.
No search result is used as a universal proof.
"""


def mul(z, w):
    a, b = z
    c, d = w
    return (a * c - b * d, a * d + b * c)


def coordinate_product(z):
    return z[0] * z[1]


for A in range(1, 40, 2):
    for B in range(4, 60, 4):
        zplus = (36 * (A * A - B * B) + 65 * A * B)
        zminus = (-36 * (A * A - B * B) + 65 * A * B)
        expected = {zplus, -zplus, zminus, -zminus}
        actual = set()
        for c in (4, -4):
            base = mul((9, c), (A, B))
            for eps in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                actual.add(coordinate_product(mul(eps, base)))
        assert actual == expected

# Check the two exact square-expression templates after 72 | A*B.
for a in range(1, 30, 2):
    for b in range(1, 30):
        # Type I: A=9a, B=8b.
        A, B = 9 * a, 8 * b
        assert (65 * A * B) % 72 == 0
        T = 65 * A * B // 72
        assert T == 65 * a * b
        # Type II: A=a, B=72b.
        A, B = a, 72 * b
        assert (65 * A * B) % 72 == 0
        T = 65 * A * B // 72
        assert T == 65 * a * b

print("All Gaussian unit/conjugate coordinate-product identities passed.")
print("Both 72-divisibility normal forms passed.")
