#!/usr/bin/env python3
"""Adaptive inert-prime local sieve for the E1 square condition.

For each Master-Hit (a,b,m,n), let
    U1=a^2-b^2, V1=2ab, W1=a^2+b^2,
    U2=m^2-n^2, V2=2mn, W2=m^2+n^2,
    H=gcd(W2,V1)*gcd(W1,V2),
    R=W1*W2+V1*V2, L=W1*W2-V1*V2.
If E1 holds, R/H and L/H are integer squares. For every p == 7 (mod 8)
dividing V2^2-U2^2, both are p-adic units, so both Legendre symbols
must be +1. This script audits that necessary condition.

No external packages are required. Default parameter bound: 100.
"""

import math
import sys


def euclid_pairs(bound):
    out = []
    for x in range(2, bound + 1):
        for y in range(1, x):
            if math.gcd(x, y) == 1 and ((x - y) & 1):
                out.append((x, y, x * x - y * y, 2 * x * y, x * x + y * y))
    return out


def factorint(n):
    n = abs(n)
    factors = {}
    while n and n % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        n //= 2
    p = 3
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def main():
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    pairs = euclid_pairs(bound)

    master_hits = 0
    no_inert_support = 0
    with_inert_support = 0
    weak_fail = 0
    weak_pass = 0
    full_fail = 0
    full_pass = 0
    full_fail_after_weak_pass = 0
    first_survivors = []

    for a, b, U1, V1, W1 in pairs:
        for m, n, U2, V2, W2 in pairs:
            master_norm = (V1 * U2) ** 2 + (U1 * V2) ** 2
            T = math.isqrt(master_norm)
            if T * T != master_norm:
                continue

            master_hits += 1
            qB = math.gcd(W2, V1)
            qC = math.gcd(W1, V2)
            H = qB * qC
            R = W1 * W2 + V1 * V2
            L = W1 * W2 - V1 * V2
            N = V2 * V2 - U2 * U2

            inert_primes = [p for p in factorint(N) if p % 8 == 7]
            if not inert_primes:
                no_inert_support += 1
                continue

            with_inert_support += 1
            weak_ok = True
            full_ok = True
            local_rows = []

            for p in inert_primes:
                # These are exact consequences of gcd(U2,V2)=1 and p=7 mod 8.
                assert U2 % p != 0 and V2 % p != 0
                assert H % p != 0 and R % p != 0 and L % p != 0

                chi_product = legendre(2 * U1 * U1 + V1 * V1, p)
                chi_R = legendre(R * pow(H, -1, p), p)
                chi_L = legendre(L * pow(H, -1, p), p)

                if chi_product != 1:
                    weak_ok = False
                if chi_R != 1 or chi_L != 1:
                    full_ok = False

                local_rows.append((p, chi_product, chi_R, chi_L))

            if weak_ok:
                weak_pass += 1
            else:
                weak_fail += 1

            if full_ok:
                full_pass += 1
                if len(first_survivors) < 20:
                    first_survivors.append((a, b, m, n, H, N, local_rows))
            else:
                full_fail += 1
                if weak_ok:
                    full_fail_after_weak_pass += 1

    print(f"parameter_bound={bound}")
    print(f"primitive_euclid_pairs={len(pairs)}")
    print(f"master_hits={master_hits}")
    print(f"master_hits_without_p_7_support={no_inert_support}")
    print(f"master_hits_with_p_7_support={with_inert_support}")
    print(f"weak_product_condition_fail={weak_fail}")
    print(f"weak_product_condition_pass={weak_pass}")
    print(f"full_two_root_residue_fail={full_fail}")
    print(f"full_two_root_residue_pass={full_pass}")
    print(f"full_fail_after_weak_pass={full_fail_after_weak_pass}")
    print("first_full_residue_survivors=(a,b,m,n,H,N,[(p,chi_product,chi_R,chi_L),...])")
    for row in first_survivors:
        print(row)


if __name__ == "__main__":
    main()
