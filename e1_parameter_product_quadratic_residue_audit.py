#!/usr/bin/env python3
"""Exact bounded audit of E1 parameter-product residue sieves.

No third-party packages are required. The script enumerates primitive,
opposite-parity Euclid pairs with each larger parameter <= bound and tests
the master-square condition exactly. It then checks:
  (i) the necessary condition N is a square modulo M; and
  (ii) a fixed-prime screen on the two normalized Brahmagupta factors.
"""
import argparse
from math import gcd, isqrt


FIXED_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29)


def euclid_pairs(bound):
    pairs = []
    for a in range(2, bound + 1):
        for b in range(1, a):
            if gcd(a, b) == 1 and (a - b) % 2:
                pairs.append((a, b, a * a - b * b, 2 * a * b, a * a + b * b))
    return pairs


def factorint(n):
    """Trial-division factorization; sufficient for the bounded audit."""
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            factors.append((p, exponent))
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors.append((n, 1))
    return factors


def legendre_symbol(a, p):
    """Return +/-1 for a nonzero quadratic residue/nonresidue mod odd p."""
    value = pow(a % p, (p - 1) // 2, p)
    if value == 1:
        return 1
    if value == p - 1:
        return -1
    raise AssertionError("expected a nonzero residue class")


def audit(bound=100):
    pairs = euclid_pairs(bound)
    master_hits = mod8_pass = odd_residue_pass = combined_pass = 0
    fixed_prime_block_counts = {p: 0 for p in FIXED_PRIMES}
    fixed_prime_survivors = []

    for a, b, U1, V1, W1 in pairs:
        for m, n, U2, V2, W2 in pairs:
            master_norm = (V1 * U2) ** 2 + (U1 * V2) ** 2
            T = isqrt(master_norm)
            if T * T != master_norm:
                continue
            master_hits += 1

            qB = gcd(W2, V1)
            qC = gcd(W1, V2)
            H = qB * qC
            assert H == gcd(W1 * W2, V1 * V2)
            assert (2 * a * b * m * n) % H == 0

            N = (W1 * W2) // H
            M = (2 * a * b * m * n) // H
            assert gcd(N, M) == 1

            pass_mod8 = N % 8 == 1
            if pass_mod8:
                mod8_pass += 1

            pass_odd_residues = True
            for p, exponent in factorint(M):
                if p == 2:
                    continue
                if legendre_symbol(N, p) != 1:
                    pass_odd_residues = False
            if pass_odd_residues:
                odd_residue_pass += 1
            if pass_mod8 and pass_odd_residues:
                combined_pass += 1

            R0 = (W1 * W2 + V1 * V2) // H
            L0 = (W1 * W2 - V1 * V2) // H
            blocked = False
            for p in FIXED_PRIMES:
                p_blocks = False
                for value in (R0, L0):
                    if value % p and pow(value % p, (p - 1) // 2, p) == p - 1:
                        p_blocks = True
                        break
                if p_blocks:
                    fixed_prime_block_counts[p] += 1
                    blocked = True
            if not blocked:
                fixed_prime_survivors.append((a, b, m, n, H, R0, L0))

    print(f"bound={bound}")
    print(f"primitive opposite-parity Euclid pairs={len(pairs)}")
    print(f"master-square tuples={master_hits}")
    print(f"N == 1 (mod 8)={mod8_pass}")
    print(f"all odd p|M have (N/p)=+1={odd_residue_pass}")
    print(f"both N-square-mod-M local conditions pass={combined_pass}")
    print(f"fixed-prime set={FIXED_PRIMES}")
    print(f"fixed-prime block counts (overlap allowed)={fixed_prime_block_counts}")
    print(f"fixed-prime screen survivors={len(fixed_prime_survivors)}")
    print("first fixed-prime screen survivors:")
    for item in fixed_prime_survivors[:12]:
        print(item)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=100)
    audit(parser.parse_args().bound)
