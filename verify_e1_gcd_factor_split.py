#!/usr/bin/env python3
"""Exact finite regression for the master-tuple E1 gcd factor split.

The universal proof is in MASTER_TUPLE_E1_GCD_FACTOR_SPLIT_2026-12-09.md.
This script is only a consistency check on a deterministic bounded range.
"""
from math import gcd


def prime_factors(n: int) -> set[int]:
    out = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def check(a: int, b: int, m: int, n: int) -> None:
    assert a > b > 0 and gcd(a, b) == 1 and (a - b) % 2 == 1
    assert m > n > 0 and gcd(m, n) == 1 and (m - n) % 2 == 1

    u1, v1, w1 = a * a - b * b, 2 * a * b, a * a + b * b
    u2, v2, w2 = m * m - n * n, 2 * m * n, m * m + n * n

    delta = gcd(u1, u2)
    c = gcd(w1, v2)
    g0 = gcd(w1 * u2, u1 * v2)

    assert gcd(w1, u1) == 1
    assert gcd(u2, v2) == 1
    assert gcd(delta, c) == 1
    assert g0 == delta * c
    assert c == gcd(w1, m * n)

    xi = (w1 * u2) // g0
    eta = (u1 * v2) // g0
    assert xi == (w1 // c) * (u2 // delta)
    assert eta == (u1 // delta) * (v2 // c)
    assert gcd(xi, eta) == 1
    assert all(p % 4 == 1 for p in prime_factors(c))


def main() -> None:
    checked = 0
    for a in range(2, 100):
        for b in range(1, a):
            if gcd(a, b) != 1 or (a - b) % 2 == 0:
                continue
            for m in range(2, 60):
                for n in range(1, m):
                    if gcd(m, n) != 1 or (m - n) % 2 == 0:
                        continue
                    check(a, b, m, n)
                    checked += 1
    assert checked == 1_442_000
    print(f"PASS: {checked:,} admissible master tuples; gcd split and c-prime support")


if __name__ == "__main__":
    main()
