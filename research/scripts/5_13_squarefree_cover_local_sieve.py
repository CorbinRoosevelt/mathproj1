#!/usr/bin/env python3
"""Finite local sieve for the 5/13 squarefree Gaussian coverings.

For each squarefree pair (d,e) with d,e | 65 and gcd(d,e)=1, and each
sign/case, test the two diagonal quadrics modulo 2^5 and 97^2.
A rational p-adic point would yield a primitive projective solution; because
d,e are squarefree, r,u cannot both be divisible by p, so the charts r=1
and u=1 cover every possible local point.

This is a finite local obstruction only. It does not eliminate all 5/13
branches or prove global nonexistence.
"""

from math import gcd

SQUAREFREE_DIVISORS_65 = (1, 5, 13, 65)
PAIRS = tuple(
    (d, e)
    for d in SQUAREFREE_DIVISORS_65
    for e in SQUAREFREE_DIVISORS_65
    if gcd(d, e) == 1
)


def local_point(case, d, e, delta, p, exponent):
    modulus = p**exponent
    squares = {(z * z) % modulus for z in range(modulus)}
    d_squares = {(d * z) % modulus for z in squares}
    e_squares = {(e * z) % modulus for z in squares}

    if case == 1:
        alpha, beta = 81, 64
    else:
        alpha, beta = 1, 5184

    # Projective chart r=1, u=t.
    for t in range(modulus):
        rhs_s = (alpha * d + delta * 65 * e * t * t) % modulus
        rhs_v = (beta * e * t * t - delta * 65 * d) % modulus
        if rhs_s in d_squares and rhs_v in e_squares:
            return True

    # Projective chart u=1, r=t.
    for t in range(modulus):
        rhs_s = (alpha * d * t * t + delta * 65 * e) % modulus
        rhs_v = (beta * e - delta * 65 * d * t * t) % modulus
        if rhs_s in d_squares and rhs_v in e_squares:
            return True

    return False


EXPECTED_SURVIVORS = ((1, 1), (1, 65), (5, 13), (13, 5), (65, 1))
for case in (1, 2):
    for delta in (1, -1):
        survivors = []
        for d, e in PAIRS:
            at_2 = local_point(case, d, e, delta, 2, 5)
            at_97 = local_point(case, d, e, delta, 97, 2)
            if (d, e) in EXPECTED_SURVIVORS:
                assert at_2 and at_97, (case, delta, d, e, at_2, at_97)
            else:
                assert not at_2 and not at_97, (case, delta, d, e, at_2, at_97)
            if at_2 and at_97:
                survivors.append((d, e))
        assert tuple(survivors) == EXPECTED_SURVIVORS, (
            case, delta, survivors
        )
        print(f"case={case}, sign={delta}: survivors={survivors}")

def primes_up_to(limit):
    sieve = [True] * (limit + 1)
    sieve[0:2] = [False, False]
    for p in range(2, int(limit**0.5) + 1):
        if sieve[p]:
            for multiple in range(p*p, limit + 1, p):
                sieve[multiple] = False
    return [p for p, is_prime in enumerate(sieve) if is_prime]


# No additional projective obstruction occurs modulo any prime <= 500.
for case in (1, 2):
    for delta in (1, -1):
        for d, e in EXPECTED_SURVIVORS:
            for p in primes_up_to(500):
                assert local_point(case, d, e, delta, p, 1), (
                    "unexpected prime-modulus obstruction",
                    case, delta, d, e, p
                )

# The remaining five pairs also have projective solutions at these
# additional finite moduli. This is not a proof of p-adic solubility.
EXTRA_MODULI = ((2, 6), (2, 7), (3, 3), (3, 4), (5, 3), (13, 3), (97, 3))
for case in (1, 2):
    for delta in (1, -1):
        for d, e in EXPECTED_SURVIVORS:
            for p, exponent in EXTRA_MODULI:
                assert local_point(case, d, e, delta, p, exponent), (
                    "unexpected higher-modulus obstruction",
                    case, delta, d, e, p, exponent
                )

print("The four pairs (1,5), (1,13), (5,1), (13,1) are excluded")
print("for both cases and both signs by failure modulo 2^5 and 97^2.")
print("The five survivors pass all prime moduli <=500 and the listed higher prime powers; no p-adic conclusion is inferred.")
