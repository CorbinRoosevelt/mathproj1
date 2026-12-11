#!/usr/bin/env python3
"""Exact bounded audit of the E1 parameter-product quadratic-residue sieve.

No third-party packages are required.  The script enumerates primitive,
opposite-parity Euclid pairs with each larger parameter <= bound, tests the
master-square condition exactly, and checks the necessary local conditions
N is a square modulo M.
"""
from math import gcd, isqrt


def euclid_pairs(bound):
    pairs = []
    for a in range(2, bound + 1):
        for b in range(1, a):
            if gcd(a, b) == 1 and (a - b) % 2:
                pairs.append((a, b, a * a - b * b, 2 * a * b, a * a + b * b))
    return pairs


def factorint(n):
    """Trial-division factorization; sufficient for this bounded audit."""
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
    survivors = []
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

            local_symbols = []
            pass_odd_residues = True
            for p, exponent in factorint(M):
                if p == 2:
                    continue
                symbol = legendre_symbol(N, p)
                local_symbols.append((p, symbol))
                if symbol != 1:
                    pass_odd_residues = False
            if pass_odd_residues:
                odd_residue_pass += 1

            if pass_mod8 and pass_odd_residues:
                combined_pass += 1
                if len(survivors) < 20:
                    R0 = (W1 * W2 + V1 * V2) // H
                    L0 = (W1 * W2 - V1 * V2) // H
                    survivors.append({
                        "tuple": (a, b, m, n),
                        "H": H, "N": N, "M": M,
                        "odd_symbols": local_symbols,
                        "R0": R0, "L0": L0,
                        "R0_square": isqrt(R0) ** 2 == R0,
                        "L0_square": isqrt(L0) ** 2 == L0,
                    })

    print(f"bound={bound}")
    print(f"primitive opposite-parity Euclid pairs={len(pairs)}")
    print(f"master-square tuples={master_hits}")
    print(f"N == 1 (mod 8)={mod8_pass}")
    print(f"all odd p|M have (N/p)=+1={odd_residue_pass}")
    print(f"both local conditions pass={combined_pass}")
    print("first combined-pass tuples:")
    for item in survivors[:12]:
        print(item)


if __name__ == "__main__":
    audit()
