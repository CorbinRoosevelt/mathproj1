#!/usr/bin/env python3
"""Exact arithmetic audit for the elementary exclusion of 13/86.

For a cuboid edge/body-diagonal ratio 13/86, the opposite face diagonal
would satisfy f^2 = (86^2 - 13^2) k^2 = 3^2*11*73*k^2.
Its 11-adic valuation is odd, contradicting that f^2 is a square.
Only the Python standard library is used.
"""

from math import prod


def valuation(n: int, p: int) -> int:
    assert n > 0 and p > 1
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def main() -> None:
    gap = 86**2 - 13**2
    factors = (3, 3, 11, 73)
    assert gap == 7227 == prod(factors)
    assert valuation(gap, 11) == 1

    # Regression checks over several scales. The symbolic proof is
    # v_11(f^2) = 1 + 2*v_11(k), which is odd for every k >= 1.
    for k in range(1, 1001):
        required_square = gap * k * k
        assert valuation(required_square, 11) == 1 + 2 * valuation(k, 11)
        assert valuation(required_square, 11) % 2 == 1

    print("86^2 - 13^2 = 7227 = 3^2 * 11 * 73")
    print("For every tested k, v_11(7227*k^2) is odd.")
    print("PASS: the required opposite-face diagonal cannot be an integer.")


if __name__ == "__main__":
    main()
