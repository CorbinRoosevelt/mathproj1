#!/usr/bin/env python3
"""Verify the universal finite-prime counterexample for Sharipov's polynomial.

For any supplied finite set S of primes, choose
    N = 5 * product(S),  (a,b,c,t) = (N,N+3,N+4,2N).
The construction satisfies Sharipov's elementary side conditions and
P_{a,b,c}(t) == 0 modulo every p in S, while P_{a,b,c}(t) > 0 over Z.

This is a reproducibility check for the exact construction in
FINITE_PRIME_ROOT_SIEVE_LIMITATION_2026-12-09.md; it is not a cuboid search.
Run:
    python3 verify_finite_prime_root_sieve_limitation.py 2 3 5 7 11
With no arguments, a short default prime set is used.
"""

from math import gcd, prod
import sys


def is_prime(n: int) -> bool:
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


def third_polynomial_value(a: int, b: int, c: int, t: int) -> int:
    """Evaluate P_{a,b,c}(t) exactly using P=f(t^2), with A=a^2 etc."""
    A, B, C = a * a, b * b, c * c
    A2, B2, C2 = A * A, B * B, C * C
    Y = t * t
    coefficients = (
        6 * C - 2 * A - 2 * B,
        C2 + B2 + A2 + 4 * A * C + 4 * B * C - 12 * A * B,
        6 * A2 * C + 6 * C * B2 - 8 * A * B * C
        - 2 * C2 * A - 2 * C2 * B - 2 * A2 * B - 2 * B2 * A,
        4 * C * B2 * A + 4 * A2 * C * B - 12 * C2 * A * B
        + C2 * A2 + C2 * B2 + A2 * B2,
        6 * A2 * C * B2 - 2 * C2 * A2 * B - 2 * C2 * A * B2,
        C2 * A2 * B2,
    )
    value = 1
    for coefficient in coefficients:
        value = value * Y + coefficient
    return value


def closed_form_value(N: int) -> int:
    """The positive factorization of P_{N,N+3,N+4}(2N)."""
    factor = (
        5625 * N**8 + 43500 * N**7 + 152750 * N**6
        + 195980 * N**5 + 207041 * N**4 + 118992 * N**3
        + 299232 * N**2 + 435456 * N + 186624
    )
    return N**4 * factor


def verify(primes: list[int]) -> tuple[int, int]:
    if any(not is_prime(p) for p in primes):
        raise ValueError("Every argument must be prime.")
    if len(set(primes)) != len(primes):
        raise ValueError("Please supply each prime only once.")

    # The factor 5 guarantees N > 4 even for an empty/small prime set.
    N = 5 * prod(primes)
    a, b, c, t = N, N + 3, N + 4, 2 * N

    assert N > 4
    assert gcd(gcd(a, b), c) == 1
    assert len({a, b, c}) == 3
    assert t > a and t > b and t > c
    assert (a + t) * (b + t) - 2 * t * t == N * N + 9 * N > 0
    assert b * c - a * a == 7 * N + 12 != 0
    assert a * c - b * b == -2 * N - 9 != 0

    value = third_polynomial_value(a, b, c, t)
    assert value == closed_form_value(N)
    assert value > 0

    for p in primes:
        assert N % p == 0
        assert (a % p, b % p, c % p, t % p) == (0, 3 % p, 4 % p, 0)
        assert value % p == 0

    return N, value


def main() -> None:
    primes = [int(arg) for arg in sys.argv[1:]] if len(sys.argv) > 1 else [
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 127
    ]
    N, value = verify(primes)
    print(f"verified primes: {primes}")
    print(f"N = {N}")
    print(f"(a,b,c,t) = ({N}, {N + 3}, {N + 4}, {2 * N})")
    print(f"P(a,b,c;t) > 0: {value}")
    print("all supplied root-mod-p tests pass")


if __name__ == "__main__":
    main()
