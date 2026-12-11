#!/usr/bin/env python3
"""Bounded audit for M-96; hand proof is in the companion note.

Enumerates primitive Pythagorean triples with odd leg O and even leg T.
Checks:
  O^2-T^2 == 1 (mod 8),
  every odd prime divisor is 1 or 7 (mod 8),
  the 7 (mod 8) prime valuations have even total parity;
and checks the reversed A-C orientation T^2-O^2 has odd 7-mod-8
valuation parity. This is a regression audit, not the proof.
"""

from math import gcd, isqrt


def factor(n: int) -> dict[int, int]:
    n = abs(n)
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def primitive_triples(limit: int):
    for m in range(2, isqrt(limit) + 2):
        for n in range(1, m):
            if (m - n) % 2 == 0 or gcd(m, n) != 1:
                continue
            x, y = m * m - n * n, 2 * m * n
            h = m * m + n * n
            if h <= limit:
                yield (x, y, h)


def check(limit: int = 5000):
    count = 0
    inert_odd_orientation = 0
    for x, y, h in primitive_triples(limit):
        O, T = (x, y) if x % 2 else (y, x)
        assert O % 2 == 1 and T % 4 == 0
        delta = O * O - T * T
        assert delta % 8 == 1
        fac = factor(delta)
        assert all(p % 2 == 1 and p % 8 in (1, 7) for p in fac)
        parity_7 = sum(e for p, e in fac.items() if p % 8 == 7) % 2
        assert parity_7 == 0

        # Cuboid orientation on the A-C face: U=O, V=T.
        exceptional = T * T - O * O
        assert exceptional % 8 == 7
        efac = factor(exceptional)
        assert all(p % 8 in (1, 7) for p in efac)
        parity_7_exceptional = sum(
            e for p, e in efac.items() if p % 8 == 7
        ) % 2
        assert parity_7_exceptional == 1
        assert any(p % 8 == 7 and e % 2 for p, e in efac.items())
        count += 1
        inert_odd_orientation += 1

    return {
        "primitive_triples_checked": count,
        "exceptional_orientation_cases_checked": inert_odd_orientation,
        "all_assertions_passed": True,
        "bound": limit,
    }


if __name__ == "__main__":
    print(check())
