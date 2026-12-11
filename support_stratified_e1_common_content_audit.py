#!/usr/bin/env python3
"""Finite regression audit for M-48; proof is in the companion markdown note.

Checks the exact Brahmagupta gcd H=q_B*q_C, the exclusion of q_B/q_C
primes from both Gaussian gcd channels, and the leading-unit cancellation
description of the residual side. This is a bounded regression, not proof.
"""
from math import gcd


def vp(n: int, p: int) -> int:
    n = abs(n)
    e = 0
    while n and n % p == 0:
        n //= p
        e += 1
    return e


def prime_divisors(n: int):
    n = abs(n)
    p = 2
    while p * p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def primitive_pair(x: int, y: int) -> bool:
    return gcd(x, y) == 1 and (x - y) % 2 == 1


def audit(bound: int = 28) -> int:
    tuples = 0
    q_common_prime_cases = 0
    for a in range(2, bound):
        for b in range(1, a):
            if not primitive_pair(a, b):
                continue
            U1, V1, W1 = a*a-b*b, 2*a*b, a*a+b*b
            for m in range(2, bound):
                for n in range(1, m):
                    if not primitive_pair(m, n):
                        continue
                    U2, V2, W2 = m*m-n*n, 2*m*n, m*m+n*n
                    Pp, Qp = a*m+b*n, a*n+b*m
                    Pm, Qm = a*m-b*n, a*n-b*m
                    Gp, Gm = gcd(Pp, Qp), gcd(Pm, Qm)
                    R = Pp*Pp + Qp*Qp
                    L = Pm*Pm + Qm*Qm
                    H = gcd(W2, V1) * gcd(W1, V2)
                    qB, qC = gcd(W2, V1), gcd(W1, V2)

                    assert gcd(R, L) == H == qB*qC
                    X, Y = W1*W2, V1*V2

                    for p in prime_divisors(H):
                        q_common_prime_cases += 1
                        assert Pp % p and Qp % p and Pm % p and Qm % p
                        assert p % 4 == 1
                        assert Gp % p and Gm % p

                        h = vp(H, p)
                        r_exp, l_exp = vp(R, p), vp(L, p)
                        assert min(r_exp, l_exp) == h
                        assert min(r_exp-h, l_exp-h) == 0

                        x_exp, y_exp = vp(X, p), vp(Y, p)
                        assert x_exp >= h and y_exp >= h
                        if x_exp != y_exp:
                            assert r_exp == h and l_exp == h
                        else:
                            xu, yu = (X // p**h) % p, (Y // p**h) % p
                            plus_zero = (xu + yu) % p == 0
                            minus_zero = (xu - yu) % p == 0
                            assert not (plus_zero and minus_zero)
                            if plus_zero:
                                assert r_exp > h and l_exp == h
                            elif minus_zero:
                                assert l_exp > h and r_exp == h
                            else:
                                assert r_exp == h and l_exp == h
                    tuples += 1
    print(f"M-48 audit passed: {tuples} admissible tuples, "
          f"{q_common_prime_cases} common-content prime incidences")
    return tuples


if __name__ == "__main__":
    audit()
