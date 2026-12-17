#!/usr/bin/env python3
"""Finite local-residue screen for the exact 5/13 simultaneous-square system.

This is a bounded congruence audit only. It does not prove local solubility at
all primes or exclude rational/integer solutions.
"""

from math import prod


def primes_up_to(n):
    out = []
    for candidate in range(2, n + 1):
        if all(candidate % d for d in range(2, int(candidate**0.5) + 1)):
            out.append(candidate)
    return out


forced_leg_primes = []
for p in primes_up_to(500):
    squares = {x * x % p for x in range(p)}
    unit_pairs = []
    all_pairs = []
    for U in range(p):
        for V in range(p):
            if U == 0 and V == 0:
                continue
            values = (
                U * U + V * V,
                169 * U * U + 25 * V * V,
                25 * U * U + 169 * V * V,
            )
            if all(value % p in squares for value in values):
                all_pairs.append((U, V))
                if U and V:
                    unit_pairs.append((U, V))
    # Both coordinate axes always give local solutions.
    assert (1, 0) in all_pairs and (0, 1) in all_pairs
    if not unit_pairs:
        forced_leg_primes.append(p)

assert forced_leg_primes == [3, 7, 11, 19, 43, 59]
support_product = prod(forced_leg_primes)
assert support_product == 11134893
print("Primes <= 500 forcing p | U*V:", forced_leg_primes)
print("Necessary support product:", support_product)
print("At every other tested prime, a residue pair with both coordinates units survives.")
print("Finite local screen complete; no global nonexistence conclusion.")
