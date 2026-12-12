#!/usr/bin/env python3
"""Exact arithmetic inputs for the (38,29) p-integrality height bound.

This checks the curve-parameter factorizations, the odd-prime discriminant
valuations, the 2-adic c4/discriminant valuations, and the good ordinary
point counts at p=11,13.  It does NOT run Tate's algorithm or evaluate a
p-adic height; the component-group and height-normalization deductions are
recorded separately in docs/68.
"""

from __future__ import annotations


def valuation(n: int, p: int) -> int:
    n = abs(n)
    if n == 0:
        raise ValueError("valuation of zero")
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def point_count(A: int, B: int, p: int) -> int:
    return p + 1 + sum(
        legendre(x * (x + A * A) * (x + B * B), p)
        for x in range(p)
    )


def check_factorization(n: int, factors: dict[int, int]) -> None:
    product = 1
    for q, e in factors.items():
        product *= q**e
        # Trial-division primality check is cheap for these small factors.
        assert q >= 2
        assert all(q % d for d in range(2, int(q**0.5) + 1)), q
    assert product == n, (n, factors, product)


def check_curve(label: str, A: int, B: int, factors_A: dict[int, int],
                factors_B: dict[int, int], factors_diff: dict[int, int],
                factors_sum: dict[int, int]) -> None:
    check_factorization(A, factors_A)
    check_factorization(B, factors_B)
    check_factorization(abs(A - B), factors_diff)
    check_factorization(A + B, factors_sum)

    c4 = 16 * (A**4 - A**2 * B**2 + B**4)
    delta = 16 * A**4 * B**4 * (A**2 - B**2)**2
    assert valuation(c4, 2) == 4
    assert valuation(delta, 2) == 12

    odd_bad = set(factors_A) | set(factors_B) | set(factors_diff) | set(factors_sum)
    odd_bad.discard(2)
    assert 11 not in odd_bad and 13 not in odd_bad

    for q in odd_bad:
        n = valuation(delta, q)
        assert n in (2, 4, 8), (label, q, n)
    print(f"{label}: v2(c4)=4, v2(Delta)=12; odd bad primes={sorted(odd_bad)}")


def main() -> None:
    U, V, W = 603, 2204, 2285
    check_curve(
        "E_UV", U, V,
        {3: 2, 67: 1}, {2: 2, 19: 1, 29: 1},
        {1601: 1}, {7: 1, 401: 1},
    )
    check_curve(
        "E_UW", U, W,
        {3: 2, 67: 1}, {5: 1, 457: 1},
        {2: 1, 29: 2}, {2: 3, 19: 2},
    )

    expected = {
        (11, "E_UV"): 8,
        (11, "E_UW"): 16,
        (13, "E_UV"): 16,
        (13, "E_UW"): 16,
    }
    for p in (11, 13):
        for label, A, B in (("E_UV", U, V), ("E_UW", U, W)):
            n = point_count(A, B, p)
            assert n == expected[(p, label)], (p, label, n)
            assert n % p != 0
            trace = p + 1 - n
            assert trace % p != 0
            print(f"p={p} {label}: #E(F_p)={n}, trace={trace}, ordinary")


if __name__ == "__main__":
    main()
