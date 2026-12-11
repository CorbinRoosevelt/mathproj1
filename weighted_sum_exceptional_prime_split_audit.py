#!/usr/bin/env python3
"""Bounded audit for the exceptional weighted-sum prime-support lemma.

The universal proof is in M-92. This script checks that every odd prime
dividing V^2-U^2 for primitive Euclid triples has residue 1 or 7 mod 8,
and therefore never equals 5. It also checks the support alternative
for the product (V^2-U^2) B^2 for several B values.
"""
from math import gcd


def prime_factors(n: int) -> set[int]:
    n = abs(n)
    out: set[int] = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.add(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out


def primitive_euclid_triples(limit: int):
    for m in range(2, limit + 1):
        for n in range(1, m):
            if gcd(m, n) != 1 or (m - n) % 2 == 0:
                continue
            U, V, W = m * m - n * n, 2 * m * n, m * m + n * n
            if U > 0 and V > 0:
                assert gcd(U, V) == 1
                assert U * U + V * V == W * W
                yield U, V, W


def main() -> None:
    triples = 0
    tested_prime_divisors = 0
    for U, V, W in primitive_euclid_triples(150):
        triples += 1
        exceptional = abs(V * V - U * U)
        for p in prime_factors(exceptional):
            if p == 2:
                continue
            tested_prime_divisors += 1
            assert p % 8 in (1, 7), (U, V, W, p)
            assert pow(2, (p - 1) // 2, p) == 1
            assert p != 5

        for B in range(1, 31):
            for p in prime_factors(exceptional * B * B):
                if p == 2:
                    continue
                assert p % 8 in (1, 7) or B % p == 0, (U, V, B, p)
                if p == 5:
                    assert B % 5 == 0, (U, V, B)

    print({
        "primitive_triples_checked": triples,
        "exceptional_odd_prime_divisors_checked": tested_prime_divisors,
        "B_values_per_triple": 30,
        "result": "PASS",
    })


if __name__ == "__main__":
    main()
