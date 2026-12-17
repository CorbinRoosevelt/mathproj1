#!/usr/bin/env python3
"""Finite local sieve for 2-isogeny descent on the three 11/61 quotient Jacobians.

This does NOT compute the actual descent images or ranks. It produces
supersets for the two alpha-images by checking necessary projective
solubility modulo p^2 for every prime p <= 199. The resulting rank bounds are
therefore upper bounds, using the standard 2-isogeny rank formula.

For E: y^2 = x^3 + A*x^2 + B*x, the descent covering for a squareclass d
is N^2 = d*U^4 + A*U^2*V^2 + (B/d)*V^4.
"""

from math import isqrt, prod


def primes_upto(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            for k in range(p * p, n + 1, p):
                sieve[k] = False
    return [p for p in range(2, n + 1) if sieve[p]]


def signed_squarefree_divisors(prime_support):
    values = []
    for mask in range(1 << len(prime_support)):
        d = prod(p for i, p in enumerate(prime_support) if (mask >> i) & 1)
        values.extend((d, -d))
    return values


def projective_local_solubility(d, A, B, p):
    """Necessary mod-p test on P^1(F_p), using V=1 or (U:V)=(1:0)."""
    squares = {y * y % p for y in range(p)}
    b_over_d = B // d
    for t in range(p):  # V=1, U=t
        rhs = (d * pow(t, 4, p) + A * pow(t, 2, p) + b_over_d) % p
        if rhs in squares:
            return True
    # V=0 forces U != 0; scale U=1.
    return d % p in squares


def projective_local_solubility_prime_power(d, A, B, p, exponent=2):
    """Necessary test on P^1(Z/p^e), using primitive projective pairs.

    If V is a unit, scale to (U:V)=(u:1). Otherwise U is a unit,
    scale to (1:p*s). These two charts cover every primitive pair.
    """
    modulus = p ** exponent
    squares = {n * n % modulus for n in range(modulus)}
    b_over_d = B // d

    # V is a unit: normalize V=1.
    for u in range(modulus):
        rhs = (
            d * pow(u, 4, modulus)
            + A * pow(u, 2, modulus)
            + b_over_d
        ) % modulus
        if rhs in squares:
            return True

    # V is divisible by p, so primitivity forces U to be a unit.
    # Normalize U=1 and write V=p*s, with s modulo p^(e-1).
    for s in range(p ** (exponent - 1)):
        v = p * s
        rhs = (d + A * v * v + b_over_d * pow(v, 4, modulus)) % modulus
        if rhs in squares:
            return True
    return False


def surviving_classes(A, B, support, positive_only=False):
    candidates = signed_squarefree_divisors(support)
    if positive_only:
        # For E', the quadratic factor has discriminant 16*B < 0,
        # so every real point has x >= 0.
        candidates = [d for d in candidates if d > 0]
    ps = primes_upto(199)
    return [
        d for d in candidates
        if all(projective_local_solubility_prime_power(d, A, B, p, 2)
               for p in ps)
    ]


CURVES = {
    "E_ab": {
        "E": (3600, -450241, [11, 61]),
        "E_prime": (-7200, 14760964, [2, 17, 113]),
    },
    "E_MN": {
        "E": (3479, -435600, [2, 3, 5, 11]),
        "E_prime": (-6958, 13845841, [61]),
    },
    "E_H": {
        "E": (13816559, -202502599200, [2, 3, 5, 11, 17, 113]),
        "E_prime": (-27633118, 191707312997281, [61]),
    },
}


def main():
    for name, data in CURVES.items():
        A, B, support = data["E"]
        alpha_superset = surviving_classes(A, B, support)

        Ap, Bp, support_p = data["E_prime"]
        alpha_prime_superset = surviving_classes(
            Ap, Bp, support_p, positive_only=True
        )

        product_bound = len(alpha_superset) * len(alpha_prime_superset)
        assert product_bound & (product_bound - 1) == 0
        rank_upper = product_bound.bit_length() - 1 - 2

        print(name)
        print("  alpha(E) survivor superset:", alpha_superset)
        print("  alpha(E') survivor superset:", alpha_prime_superset)
        print("  rank upper bound:", rank_upper)


if __name__ == "__main__":
    main()
