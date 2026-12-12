#!/usr/bin/env python3
"""All-prime local square sieve for the E1 root factors.

For primitive opposite-parity Euclid pairs define
  U1=a^2-b^2, V1=2ab, W1=a^2+b^2,
  U2=m^2-n^2, V2=2mn, W2=m^2+n^2.
A Master-Hit is M=(V1*U2)^2+(U1*V2)^2=T^2.
For a Master-Hit, put
  qB=gcd(W2,V1), qC=gcd(W1,V2), H=qB*qC,
  R=W1*W2+V1*V2, L=W1*W2-V1*V2,
  N=V2^2-U2^2.
E1 requires both R/H and L/H to be integer squares.

For every odd p|N, p is 1 or 7 mod 8 and p does not divide H. At p|Q=a^4+b^4
with p not dividing N, p is 1 mod 8, p does not divide H R L, and E1
requires both normalized roots to be quadratic residues modulo p. If p|Q and
p|N, the full p-adic common-prime test is already included in the N loop.
This script combines both exact necessary-condition families.

No external packages are required. Default parameter bound: 100.
"""

import math
import sys
from collections import Counter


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


def valuation_and_unit(n, p):
    n = abs(n)
    v = 0
    while n and n % p == 0:
        n //= p
        v += 1
    return v, n


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def local_square_data(n, p):
    """Return (v_p(n), Legendre of its p-adic unit part)."""
    v, unit = valuation_and_unit(n, p)
    return v, legendre(unit, p)


def main():
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    pairs = euclid_pairs(bound)
    counts = Counter()
    first_pass = []
    first_fail = []

    for a, b, U1, V1, W1 in pairs:
        Q = a ** 4 + b ** 4
        for m, n, U2, V2, W2 in pairs:
            # This is the Master-Hit square, not the additional E1 square f1.
            master_norm = (V1 * U2) ** 2 + (U1 * V2) ** 2
            T = math.isqrt(master_norm)
            if T * T != master_norm:
                continue

            counts["master_hits"] += 1
            qB = math.gcd(W2, V1)
            qC = math.gcd(W1, V2)
            H = qB * qC
            R = W1 * W2 + V1 * V2
            L = W1 * W2 - V1 * V2
            N = V2 * V2 - U2 * U2

            assert R % H == 0 and L % H == 0
            r = R // H
            ell = L // H
            global_e1 = (math.isqrt(r) ** 2 == r and math.isqrt(ell) ** 2 == ell)
            if global_e1:
                counts["global_E1_hits"] += 1
            factors = factorint(N)
            case_ok = True
            rows = []

            for p, exponent in sorted(factors.items()):
                if p == 2:
                    continue
                counts["odd_prime_occurrences"] += 1

                # p|N implies p∤U2*V2, W2, H and (2/p)=1.
                assert p % 8 in (1, 7)
                assert U2 % p and V2 % p and W2 % p and H % p

                common = (a ** 4 + b ** 4) % p == 0
                if common:
                    counts["common_prime_occurrences"] += 1
                    assert p % 8 == 1
                    # By gcd(R,L)=H, exactly one normalized root is divisible.
                    assert (r % p == 0) != (ell % p == 0)
                    unit_root = ell if r % p == 0 else r
                    assert unit_root % p == (2 * W1 * W2 * pow(H, -1, p)) % p
                    case = "common"
                else:
                    counts["disjoint_prime_occurrences"] += 1
                    assert r % p and ell % p
                    case = "disjoint"

                r_data = local_square_data(r, p)
                l_data = local_square_data(ell, p)
                r_ok = (r_data[0] % 2 == 0 and r_data[1] == 1)
                l_ok = (l_data[0] % 2 == 0 and l_data[1] == 1)
                if not (r_ok and l_ok):
                    case_ok = False
                    counts["failing_prime_occurrences"] += 1

                if p % 8 == 7:
                    counts["p7_prime_occurrences"] += 1
                    if not (r_ok and l_ok):
                        counts["p7_failing_prime_occurrences"] += 1

                rows.append((p, exponent, case, r_data, l_data))

            n_case_ok = case_ok
            if n_case_ok:
                counts["all_prime_local_pass"] += 1
                if global_e1:
                    counts["local_pass_and_global_E1"] += 1
            else:
                counts["all_prime_local_fail"] += 1

            # Complementary Q-side test. If p|Q and p|N, the common-prime
            # case has already been tested by the full p-adic N-side test.
            q_case_ok = True
            q_rows = []
            for p, exponent in sorted(factorint(Q).items()):
                if p == 2:
                    continue
                counts["Q_prime_occurrences"] += 1
                assert p % 8 == 1
                assert H % p
                if N % p == 0:
                    counts["Q_N_common_occurrences"] += 1
                    # M-183 handles this prime: exactly one root is divisible,
                    # and its full p-adic square criterion is in the N loop.
                    assert p in factors
                    continue

                counts["Q_N_disjoint_occurrences"] += 1
                # Since R*L == -W1^2*N (mod p), both roots are p-adic units.
                assert r % p and ell % p
                assert R % p and L % p
                r_symbol = legendre(r, p)
                l_symbol = legendre(ell, p)
                q_ok = (r_symbol == 1 and l_symbol == 1)
                q_rows.append((p, exponent, r_symbol, l_symbol))
                if not q_ok:
                    q_case_ok = False
                    counts["Q_local_failing_prime_occurrences"] += 1

            if q_case_ok:
                counts["Q_local_pass"] += 1
            else:
                counts["Q_local_fail"] += 1

            # M-187 global exceptional-prime Jacobi correction.
            exceptional_product = 1
            exceptional_rows = []
            for p, s_q in sorted(factorint(Q).items()):
                if p == 2 or p not in factors:
                    continue
                e_n = factors[p]
                if R % p == 0 and s_q < e_n:
                    chi = legendre(H * pow(W1, -1, p), p)
                    counts["exceptional_prime_occurrences"] += 1
                    if s_q % 2:
                        exceptional_product *= chi
                    exceptional_rows.append((p, s_q, e_n, chi))
            if exceptional_rows:
                counts["hits_with_exceptional_prime"] += 1
            if exceptional_product == -1:
                counts["exceptional_jacobi_fail"] += 1

            combined_ok = n_case_ok and q_case_ok
            if combined_ok:
                counts["combined_local_pass"] += 1
                if global_e1:
                    counts["combined_local_pass_and_global_E1"] += 1
                if len(first_pass) < 20:
                    first_pass.append((a, b, m, n, H, N, rows, q_rows))
            else:
                counts["combined_local_fail"] += 1
                if len(first_fail) < 20:
                    first_fail.append((a, b, m, n, H, N, rows, q_rows))

    print(f"parameter_bound={bound}")
    print(f"primitive_euclid_pairs={len(pairs)}")
    for key in (
        "master_hits",
        "global_E1_hits",
        "local_pass_and_global_E1",
        "odd_prime_occurrences",
        "p7_prime_occurrences",
        "p7_failing_prime_occurrences",
        "common_prime_occurrences",
        "disjoint_prime_occurrences",
        "failing_prime_occurrences",
        "all_prime_local_fail",
        "all_prime_local_pass",
        "Q_prime_occurrences",
        "Q_N_common_occurrences",
        "Q_N_disjoint_occurrences",
        "Q_local_failing_prime_occurrences",
        "Q_local_fail",
        "Q_local_pass",
        "combined_local_fail",
        "combined_local_pass",
        "combined_local_pass_and_global_E1",
        "hits_with_exceptional_prime",
        "exceptional_prime_occurrences",
        "exceptional_jacobi_fail",
    ):
        print(f"{key}={counts[key]}")
    print("first_combined_local_survivors=(a,b,m,n,H,N,N_prime_rows,Q_prime_rows)")
    for row in first_pass:
        print(row)
    print("first_combined_local_failures=(a,b,m,n,H,N,N_prime_rows,Q_prime_rows)")
    for row in first_fail:
        print(row)


if __name__ == "__main__":
    main()
