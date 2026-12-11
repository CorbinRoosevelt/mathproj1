#!/usr/bin/env python3
"""Reproduce the finite-field point-order checks in docs/26 §2.31.

At mu=2 the quadratic twist E_d has model
    Y^2 = X^3 - 50 X^2 + 400 X.
The script checks the reductions of Q1 and Q2 at the indicated split primes.
"""

def add(P, Q, p, a2, a4):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P != Q:
        slope = (y2 - y1) * pow((x2 - x1) % p, -1, p)
    else:
        slope = (3 * x1 * x1 + 2 * a2 * x1 + a4) * pow((2 * y1) % p, -1, p)
    slope %= p
    x3 = (slope * slope - a2 - x1 - x2) % p
    y3 = (-y1 + slope * (x1 - x3)) % p
    return x3, y3


def point_order(P, p, a2=-50, a4=400):
    Q = None
    for n in range(1, 1000):
        Q = add(Q, P, p, a2, a4)
        if Q is None:
            return n
    raise RuntimeError("order search bound exceeded")


def check(p, P, expected):
    assert (P[1] * P[1] - (P[0] ** 3 - 50 * P[0] ** 2 + 400 * P[0])) % p == 0
    got = point_order(P, p)
    assert got == expected, (p, P, got, expected)
    print(f"p={p}: P={P}, order={got}")


if __name__ == "__main__":
    # Q1 = (-10, 100 i), with i^2 = -1 in the residue field.
    check(17, (7, 9), 10)       # i = 4 mod 17
    check(29, (19, 11), 18)    # i = 12 mod 29

    # Q2 = (8, 16 sqrt(2)), with (sqrt(2))^2 = 2 in the residue field.
    check(17, (8, 11), 5)       # sqrt(2) = 6 mod 17
    check(41, (8, 26), 6)       # sqrt(2) = 17 mod 41
