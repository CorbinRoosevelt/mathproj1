#!/usr/bin/env python3
"""Finite regression audit for the M-82 primitive-triangle valuation lemma.

For a primitive Pythagorean triple x^2+y^2=z^2 and an odd prime p dividing
a common scale s, the p-valuations of (z+x)/s and (z-x)/s are {0, 2*v_p(y)}.
This checks the local valuation mechanism used after identifying s with the
q_B/q_C part of the product-triangle normalizer. It is not a proof about
cuboids or the universal gcd identifications.
"""
from math import gcd

PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def vp(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("valuation of zero is not used in this audit")
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def primitive_triples(limit: int):
    for m in range(2, limit + 1):
        for n in range(1, m):
            if gcd(m, n) != 1 or (m - n) % 2 == 0:
                continue
            yield m * m - n * n, 2 * m * n, m * m + n * n


def main() -> None:
    checked = 0
    for x, y, z in primitive_triples(79):
        assert x * x + y * y == z * z
        assert gcd(gcd(x, y), z) == 1
        for scale in range(1, 30):
            X, Y, Z = scale * x, scale * y, scale * z
            for p in PRIMES:
                h = vp(scale, p)
                if h == 0:
                    continue
                residual = sorted((vp(Z + X, p) - h, vp(Z - X, p) - h))
                expected = sorted((0, 2 * vp(y, p)))
                assert residual == expected, (
                    x, y, z, scale, p, residual, expected
                )
                checked += 1
    print(f"PASS: {checked} scaled primitive-triangle prime incidences")


if __name__ == "__main__":
    main()
