#!/usr/bin/env python3
"""Exact sign and local-residue audit for the 5/13 Gaussian reduction.

The universal divisibility and valuation arguments are in
FIXED_RATIO_5_13_GAUSSIAN_PRODUCT_AUDIT.md.  This script checks the finite
Gaussian unit/conjugate table and the stated residue implications modulo 16
and 9.  It is an audit aid, not a substitute for the hand proofs.
"""


def mul(z, w):
    a, b = z
    c, d = w
    return (a * c - b * d, a * d + b * c)


for A in range(1, 40, 2):
    for B in range(4, 60, 4):
        zplus = 36 * (A * A - B * B) + 65 * A * B
        zminus = -36 * (A * A - B * B) + 65 * A * B
        expected = {zplus, -zplus, zminus, -zminus}
        actual = set()
        for c in (4, -4):
            base = mul((9, c), (A, B))
            for eps in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                product = mul(eps, base)
                actual.add(product[0] * product[1])
        assert actual == expected

# The two exact normal forms have square products P=a*L1, Q=b*L2.
squares16 = {x * x % 16 for x in range(16)}
squares9 = {x * x % 9 for x in range(9)}
for case in (1, 2):
    for delta in (1, -1):
        for a in range(16):
            if a % 2 == 0:
                continue
            for b in range(16):
                if case == 1:
                    L1 = 81 * a + delta * 65 * b
                    L2 = 64 * b - delta * 65 * a
                else:
                    L1 = a + delta * 65 * b
                    L2 = 5184 * b - delta * 65 * a
                P, Q = a * L1, b * L2
                if P % 16 in squares16 and Q % 16 in squares16:
                    if b % 2 == 0:
                        assert b % 16 == 0
                    else:
                        assert L1 % 16 == 0

        for a in range(9):
            for b in range(9):
                if case == 1 and b % 3 == 0:
                    continue
                if case == 2 and a % 3 == 0:
                    continue
                if case == 1:
                    L1 = 81 * a + delta * 65 * b
                    L2 = 64 * b - delta * 65 * a
                else:
                    L1 = a + delta * 65 * b
                    L2 = 5184 * b - delta * 65 * a
                P, Q = a * L1, b * L2
                if P % 9 in squares9 and Q % 9 in squares9:
                    if case == 1:
                        if a % 3 == 0:
                            assert a % 9 == 0
                        else:
                            assert L2 % 9 == 0
                    else:
                        if b % 3 == 0:
                            assert b % 9 == 0
                        else:
                            assert L1 % 9 == 0

# Divisibility normal forms.
for a in range(1, 30, 2):
    for b in range(1, 30):
        assert (65 * (9 * a) * (8 * b)) % 72 == 0
        assert 65 * (9 * a) * (8 * b) // 72 == 65 * a * b
        assert (65 * a * (72 * b)) % 72 == 0
        assert 65 * a * (72 * b) // 72 == 65 * a * b

print("Gaussian unit/conjugate table, 2-adic residues, 3-adic residues,")
print("and both 72-divisibility normal forms passed.")
