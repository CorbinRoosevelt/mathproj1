#!/usr/bin/env python3
"""Exact audit of the d=2 quartic covering in the Peschmann s=4 project.

The script checks the factorisations used in the gcd reductions and performs
bounded primitive searches. The searches are evidence only; the reductions
documented in the accompanying note are proved independently.
"""
from math import gcd, isqrt

# The d=2 covering:
# N^2 = 2 (U^2 - 960 V^2)(U^2 + 98 V^2)
assert 960 + 98 == 1058
assert 1058 == 2 * 23**2
assert pow(17, 11, 23) == 22  # (17/23) = -1.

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
                assert lhs == rhs

    # After the proved d=2 reduction and the first gcd squeeze:
    # s^2 = 8(5b^2 - 3a^2)^2 + 529 a^2 b^2
    #     = 72a^4 + 289a^2b^2 + 200b^4.
    for a in range(-4, 5):
        for b in range(-4, 5):
            lhs = 8 * (5*b*b - 3*a*a)**2 + 529*a*a*b*b
            rhs = 72*a**4 + 289*a*a*b*b + 200*b**4
            assert lhs == rhs

def primitive_cover_search(bound: int = 1000):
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

def reduced_ab_search(bound: int = 1000):
    """Search the necessary reduced quartic for odd coprime a,b."""
    hits = []
    for a in range(1, bound + 1, 2):
        if a % 3 == 0 or a % 5 == 0:
            continue
        for b in range(1, bound + 1, 2):
            if gcd(a, b) != 1 or b % 3 == 0 or b % 5 == 0:
                continue
            value = 72*a**4 + 289*a*a*b*b + 200*b**4
            s = isqrt(value)
            if s*s == value:
                hits.append((a, b, s))
    return hits

def main() -> None:
    verify_factorisation()
    print("Exact polynomial identities: verified.")
    print("(17/23) = -1, since 17^11 mod 23 =", pow(17, 11, 23))
    for d, points in primitive_cover_search(1000).items():
        print(f"d={d}: primitive integer solutions with 0<=U,V<=1000: {points}")
    print("Reduced d=2 quartic solutions with odd coprime a,b<=1000:",
          reduced_ab_search(1000))
    print("WARNING: bounded searches are not proofs of global insolubility.")

if __name__ == "__main__":
    main()
