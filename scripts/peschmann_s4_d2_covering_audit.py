#!/usr/bin/env python3
"""Exact audit of the d=2 quartic covering in the Peschmann s=4 project.

The script verifies the algebraic factorisation, the mod-23 obstruction to
23 dividing either factor for primitive (U,V), and a bounded primitive
integer-point search.  The search is evidence only; the gcd/squareclass
reduction is the proved part.
"""
from math import gcd, isqrt

# The d=2 covering:
# N^2 = 2 (U^2 - 960 V^2)(U^2 + 98 V^2)
#
# The two factors differ by 1058 V^2 = 2 * 23^2 * V^2.

assert 960 + 98 == 1058
assert 1058 == 2 * 23**2
assert (pow(17, 11, 23)) == 22  # 17 = -6 mod 23 is a nonsquare.

# Modulo 23, both X and Y reduce to U^2 + 6 V^2.
# If this vanishes and V != 0, (U/V)^2 = -6 = 17 mod 23,
# impossible. If V == 0, then U == 0. Thus primitive (U,V)
# implies 23 divides neither X nor Y.

def covering_value(d: int, U: int, V: int) -> int:
    assert d in (2, 3, 5)
    return d * U**4 - 1724 * U**2 * V**2 - (376320 // d) * V**4

def verify_factorisation() -> None:
    for d in (2, 3, 5):
        for U in range(-4, 5):
            for V in range(-4, 5):
                lhs = covering_value(d, U, V)
                rhs = ((d * U**2 - 1920 * V**2)
                       * (d * U**2 + 196 * V**2)) // d
                assert d != 0 and lhs == rhs

def primitive_search(bound: int = 1000):
    hits = {d: [] for d in (2, 3, 5)}
    for d in (2, 3, 5):
        c = 376320 // d
        for V in range(1, bound + 1):
            V2 = V * V
            for U in range(0, bound + 1):
                if gcd(U, V) != 1:
                    continue
                value = d * U**4 - 1724 * U**2 * V2 - c * V2**2
                if value >= 0:
                    n = isqrt(value)
                    if n * n == value:
                        hits[d].append((U, V, n))
    return hits

def main() -> None:
    verify_factorisation()
    print("Exact factorisation: verified for test grid.")
    print("Legendre symbol (17/23):", pow(17, 11, 23))
    print("Hence 23 divides neither X nor Y for primitive (U,V).")
    hits = primitive_search(1000)
    for d, points in hits.items():
        print(f"d={d}: primitive integer solutions with 0<=U,V<=1000: {points}")
    print("WARNING: bounded search is not a proof of global insolubility.")

if __name__ == "__main__":
    main()
