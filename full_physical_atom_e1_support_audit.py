#!/usr/bin/env python3
"""Bounded regression audit for M-49's support-stratified E1 placement.

The hand proof is in FULL_PHYSICAL_ATOM_TO_E1_SUPPORT_STRATIFICATION_2026-12-10.md.
This script checks identities and prime-support assertions over a finite box only.
"""
from math import gcd


def primes(n):
    n = abs(n)
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def primitive(x, y):
    return gcd(x, y) == 1 and (x-y) % 2 == 1


def audit(bound=28):
    tuples = 0
    counts = {"g": 0, "u_out": 0, "v_out": 0, "e": 0,
              "qB": 0, "qC": 0}
    for a in range(2, bound):
        for b in range(1, a):
            if not primitive(a, b):
                continue
            U1, V1, W1 = a*a-b*b, 2*a*b, a*a+b*b
            for m in range(2, bound):
                for n in range(1, m):
                    if not primitive(m, n):
                        continue
                    U2, V2, W2 = m*m-n*n, 2*m*n, m*m+n*n
                    g = gcd(U1, U2)
                    u0, v0 = U1//g, U2//g
                    e = gcd(V1, V2)
                    qB, qC = gcd(W2, V1), gcd(W1, V2)

                    Pp, Qp = a*m+b*n, a*n+b*m
                    Pm, Qm = a*m-b*n, a*n-b*m
                    Gp, Gm = gcd(Pp, Qp), gcd(Pm, Qm)
                    R, L = Pp*Pp+Qp*Qp, Pm*Pm+Qm*Qm
                    H = qB*qC
                    assert gcd(R, L) == H
                    assert gcd(g, H) == 1
                    assert gcd(g, e) == 1

                    # Every odd g-prime lies in exactly one signed channel.
                    for p in primes(g):
                        counts["g"] += 1
                        assert p % 2 == 1
                        assert (Pp % p == 0 and Qp % p == 0) != (
                            Pm % p == 0 and Qm % p == 0)
                        assert not (Gp % p == 0 and Gm % p == 0)
                        # rho_1=(W1/V1)*(W2/V2), evaluated in F_p.
                        rho = (W1 * pow(V1, -1, p) *
                               W2 * pow(V2, -1, p)) % p
                        assert rho in (1, p-1)
                        if rho == 1:
                            assert Gm % p == 0 and Gp % p != 0
                            assert R % p != 0 and L % p == 0
                        else:
                            assert Gp % p == 0 and Gm % p != 0
                            assert R % p == 0 and L % p != 0

                    # Prime factors of u0/v0 outside g are invisible to R,L.
                    for p in primes(u0):
                        if g % p:
                            counts["u_out"] += 1
                            assert U2 % p != 0
                            assert (W1*U2)**2 + (U1*V2)**2 != 0
                            assert R % p and L % p
                    for p in primes(v0):
                        if g % p:
                            counts["v_out"] += 1
                            assert U1 % p != 0
                            assert (W1*U2)**2 + (U1*V2)**2 != 0
                            assert R % p and L % p

                    # e-primes are outside g and absent from R,L.
                    for p in primes(e):
                        counts["e"] += 1
                        assert g % p and W1 % p and W2 % p
                        assert R % p and L % p

                    # q_B/q_C primes are common-content primes, not G_± primes.
                    for p in primes(qB):
                        counts["qB"] += 1
                        assert p % 4 == 1
                        assert Gp % p and Gm % p
                        assert R % p == 0 and L % p == 0
                    for p in primes(qC):
                        counts["qC"] += 1
                        assert p % 4 == 1
                        assert Gp % p and Gm % p
                        assert R % p == 0 and L % p == 0
                    tuples += 1
    print(f"M-49 audit passed: {tuples} tuples; prime incidences {counts}")
    return tuples, counts


if __name__ == "__main__":
    audit()
