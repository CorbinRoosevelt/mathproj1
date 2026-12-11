#!/usr/bin/env python3
"""Exact modular root sieve for Sharipov's third perfect-cuboid polynomial.

No third-party packages are required. For each prime p, this counts the triples
(a,b,c) in F_p^3 for which the even degree-12 polynomial P_{a,b,c}(X)
has at least one root in F_p. A rational root over Q must survive every
one of these local tests.

Run: python3 THIRD_POLYNOMIAL_LINEAR_ROOT_SIEVE.py
"""
from fractions import Fraction

PRIMES = [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
]


def local_root_count(p: int) -> int:
    """Count (a,b,c) in F_p^3 for which P_{a,b,c}(X) has a root in F_p."""
    square_classes = sorted({x * x % p for x in range(p)})
    square_multiplicity = {
        A: sum(1 for x in range(p) if x * x % p == A)
        for A in square_classes
    }

    allowed = 0
    for A in square_classes:
        A2 = A * A % p
        for B in square_classes:
            B2 = B * B % p
            for C in square_classes:
                C2 = C * C % p

                # P_{a,b,c}(X) = f_{A,B,C}(X^2), where A=a^2, B=b^2, C=c^2.
                k5 = (6 * C - 2 * A - 2 * B) % p
                k4 = (
                    C2 + B2 + A2 + 4 * A * C + 4 * B * C - 12 * A * B
                ) % p
                k3 = (
                    6 * A2 * C + 6 * C * B2 - 8 * A * B * C
                    - 2 * C2 * A - 2 * C2 * B - 2 * A2 * B - 2 * B2 * A
                ) % p
                k2 = (
                    4 * C * B2 * A + 4 * A2 * C * B - 12 * C2 * A * B
                    + C2 * A2 + C2 * B2 + A2 * B2
                ) % p
                k1 = (6 * A2 * C * B2 - 2 * C2 * A2 * B - 2 * C2 * A * B2) % p
                k0 = C2 * A2 * B2 % p

                has_root = False
                for x in range(p):
                    y = x * x % p
                    value = 1
                    for coefficient in (k5, k4, k3, k2, k1, k0):
                        value = (value * y + coefficient) % p
                    if value == 0:
                        has_root = True
                        break

                if has_root:
                    allowed += (
                        square_multiplicity[A]
                        * square_multiplicity[B]
                        * square_multiplicity[C]
                    )

    return allowed


def main() -> None:
    density = Fraction(1)
    print("p, triples_with_a_root, all_triples, local_fraction")
    for p in PRIMES:
        allowed = local_root_count(p)
        total = p ** 3
        density *= Fraction(allowed, total)
        print(f"{p}, {allowed}, {total}, {Fraction(allowed, total)}")

    print()
    print("CRT surviving density:")
    print(density)
    print(float(density))
    print("Percent excluded:")
    print(float((1 - density) * 100))


if __name__ == "__main__":
    main()
