#!/usr/bin/env python3
"""Exact bounded regression for M-44's E1 Brahmagupta gcd factorization."""
from math import gcd, isqrt


def admissible(a, b, m, n):
    return (
        a > b > 0 and m > n > 0
        and gcd(a, b) == gcd(m, n) == 1
        and (a - b) % 2 == 1 and (m - n) % 2 == 1
    )


def check(a, b, m, n):
    U1, V1, W1 = a*a-b*b, 2*a*b, a*a+b*b
    U2, V2, W2 = m*m-n*n, 2*m*n, m*m+n*n
    g = gcd(U1, U2)
    A, B, C = U1*U2//g, V1*U2//g, U1*V2//g
    E, F = W1*U2//g, U1*W2//g
    qB, qC = gcd(F, B), gcd(E, C)

    Pp, Qp = a*m+b*n, a*n+b*m
    Pm, Qm = a*m-b*n, a*n-b*m
    R, L = Pp*Pp+Qp*Qp, Pm*Pm+Qm*Qm
    f1 = (W1*U2)**2 + (U1*V2)**2
    H = qB*qC

    assert R == W1*W2 + V1*V2
    assert L == W1*W2 - V1*V2
    assert f1 == R*L
    assert qB == gcd(W2, V1)
    assert qC == gcd(W1, V2)
    assert gcd(R, L) == H
    assert gcd(R//H, L//H) == 1
    assert R % H == L % H == 0

    # Check the exact square-equivalence predicate, not just the gcd identity.
    f1_square = isqrt(f1)**2 == f1
    split_squares = (
        isqrt(R//H)**2 == R//H
        and isqrt(L//H)**2 == L//H
    )
    assert f1_square == split_squares
    return True


def main():
    tested = 0
    for a in range(2, 61):
        for b in range(1, a):
            for m in range(2, 61):
                for n in range(1, m):
                    if admissible(a, b, m, n):
                        check(a, b, m, n)
                        tested += 1
    for example in ((13, 2, 32, 13), (72, 23, 94, 39)):
        check(*example)
    print(f"M-44 PASS: {tested} admissible tuples and both M-38 controls.")


if __name__ == "__main__":
    main()
