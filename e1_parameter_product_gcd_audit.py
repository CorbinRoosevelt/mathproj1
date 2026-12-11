#!/usr/bin/env python3
"""Exact regression audit for the E1 parameter-product gcd law.

This script checks identities on bounded primitive opposite-parity Euclid pairs.
The universal implication is proved in E1_PARAMETER_PRODUCT_GCD_CONSTRAINT_2026-12-10.md.
"""
from math import gcd, isqrt


def euclid(a: int, b: int):
    return a*a - b*b, 2*a*b, a*a + b*b


def run(bound: int = 30):
    checked = master_hits = e1_squares = simultaneous = 0
    for a in range(2, bound + 1):
        for b in range(1, a):
            if gcd(a, b) != 1 or (a - b) % 2 == 0:
                continue
            U1, V1, W1 = euclid(a, b)
            for m in range(2, bound + 1):
                for n in range(1, m):
                    if gcd(m, n) != 1 or (m - n) % 2 == 0:
                        continue
                    U2, V2, W2 = euclid(m, n)

                    qB = gcd(W2, V1)
                    qC = gcd(W1, V2)
                    H = gcd(W1 * W2, V1 * V2)

                    assert gcd(W1, V1) == 1
                    assert gcd(W2, V2) == 1
                    assert gcd(qB, qC) == 1
                    assert H == qB * qC
                    assert (a * b * m * n) % H == 0

                    f1 = (W1 * U2)**2 + (U1 * V2)**2
                    assert f1 == (W1 * W2)**2 - (V1 * V2)**2

                    M = (V1 * U2)**2 + (U1 * V2)**2
                    T = isqrt(M)
                    is_master = T * T == M
                    if is_master:
                        master_hits += 1

                    S = isqrt(f1)
                    if S * S == f1:
                        e1_squares += 1
                        assert gcd(S, V1 * V2) == H
                        assert gcd(S, W1 * W2) == H
                        assert gcd(S, a * b * m * n) == H
                        if is_master:
                            g = gcd(U1, U2)
                            h = gcd(T, U1 * U2)
                            assert h % g == 0
                            qA = h // g
                            assert gcd(g * qA, H) == 1
                            assert gcd(S, U1 * U2) == g * qA
                            assert gcd(S, U1 * U2 * V1 * V2) == g * qA * H
                            simultaneous += 1
                    checked += 1

    print(f"bound={bound}")
    print(f"admissible Euclid-pair quadruples checked={checked}")
    print(f"master-square tuples={master_hits}")
    print(f"f1-square tuples (not necessarily master hits)={e1_squares}")
    print(f"simultaneous master/E1-square tuples={simultaneous}")
    print("all exact assertions passed")


if __name__ == "__main__":
    run()
