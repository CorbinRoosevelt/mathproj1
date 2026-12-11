#!/usr/bin/env python3
"""Bounded audit for M-111; hand proof is in the companion note.

Enumerates primitive Pythagorean triples with odd leg O and even leg T.
Checks:
  O^2-T^2 == 1 (mod 8),
  every odd prime divisor is 1 or 7 (mod 8),
  the 7 (mod 8) valuation parity in |O^2-T^2| is 1 iff O<T;
and checks the reversed exceptional factor T^2-O^2 has parity 1 iff T>O.
This is a regression audit, not the proof.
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
    for x, y, h in primitive_triples(limit):
        O, T = (x, y) if x % 2 else (y, x)
        assert O % 2 == 1 and T % 4 == 0
        delta = O * O - T * T
        assert delta % 8 == 1
        fac = factor(delta)
        assert all(p % 2 == 1 and p % 8 in (1, 7) for p in fac)
        parity_7 = sum(e for p, e in fac.items() if p % 8 == 7) % 2
        assert parity_7 == int(O < T)

        exceptional = T * T - O * O
        assert exceptional % 8 == 7
        efac = factor(exceptional)
        assert all(p % 8 in (1, 7) for p in efac)
        parity_7_exceptional = sum(
            e for p, e in efac.items() if p % 8 == 7
        ) % 2
        assert parity_7_exceptional == int(T > O)
        count += 1

    return {
        "primitive_triples_checked": count,
        "all_assertions_passed": True,
        "hypotenuse_bound": limit,
    }


if __name__ == "__main__":
    print(check())
