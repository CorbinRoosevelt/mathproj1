#!/usr/bin/env python3
"""Exact finite audit of the four coefficient placements in ChatD's B3 branch.

This script verifies only the terminal arithmetic after the integer identities
and gcd normalization have been proved. It does not prove the existence of
g,h, the mod-64 exclusion of 61 ∤ Q, or the full Diophantine branch closure.
It uses only the Python standard library.
"""
from __future__ import annotations

from math import isqrt


PLACEMENTS: tuple[tuple[int, int, int, int], ...] = (
    (1, 11, 1, 61),
    (1, 11, 61, 1),
    (11, 1, 1, 61),
    (11, 1, 61, 1),
)


def is_prime(n: int) -> bool:
    """Return whether n is prime by exact trial division."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_factorization(n: int) -> dict[int, int]:
    """Return the prime factorization of a positive integer."""
    if n <= 0:
        raise ValueError("factorization requires a positive integer")
    factors: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def is_squarefree(n: int) -> bool:
    """Return whether n is positive and has no repeated prime factor."""
    return n > 0 and all(e == 1 for e in prime_factorization(n).values())


def main() -> None:
    expected = {
        (3722, 122),
        (2, 3842),
        (3842, 2),
        (122, 3722),
    }
    observed: set[tuple[int, int]] = set()

    for x, y, z, w in PLACEMENTS:
        if x * y != 11 or z * w != 61:
            raise AssertionError(f"bad coefficient placement {(x, y, z, w)}")
        lhs_small = x * x + w * w
        rhs_small = y * y + z * z
        if lhs_small == rhs_small:
            raise AssertionError("terminal equality unexpectedly holds")
        if not is_squarefree(lhs_small) or not is_squarefree(rhs_small):
            raise AssertionError("a terminal coefficient sum is not squarefree")
        observed.add((lhs_small, rhs_small))
        print(
            f"{(x, y, z, w)}: "
            f"x^2+w^2={lhs_small} {prime_factorization(lhs_small)}, "
            f"y^2+z^2={rhs_small} {prime_factorization(rhs_small)}"
        )

    if observed != expected:
        raise AssertionError(f"placement table mismatch: {observed!r}")

    for p in (2, 17, 61, 113, 1861):
        if not is_prime(p):
            raise AssertionError(f"expected prime factor {p} is composite")

    print("four placements: PASS")
    print("all eight coefficient sums squarefree: PASS")
    print("all listed nontrivial factors prime: PASS")
    print("scope: terminal finite implication only; upstream identities assumed")


if __name__ == "__main__":
    main()
