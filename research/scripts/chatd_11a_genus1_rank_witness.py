#!/usr/bin/env python3
"""Exact arithmetic checks for ChatD's genus-one boundary calculation.

This script checks a rational point on the quartic and its Weierstrass model,
small finite-field group orders, and reduction orders. The mathematical
argument that these imply a non-torsion point is written in ChatD.md.
"""
from fractions import Fraction
from math import gcd

A = 58568
B = 234256


def point_count(p):
    count = 1  # point at infinity
    for x in range(p):
        rhs = (x**3 + A*x*x + B*x) % p
        count += sum(1 for y in range(p) if y*y % p == rhs)
    return count


def add_mod(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P != Q:
        slope = ((y2-y1) * pow((x2-x1) % p, -1, p)) % p
    else:
        if y1 % p == 0:
            return None
        slope = ((3*x1*x1 + 2*A*x1 + B) * pow((2*y1) % p, -1, p)) % p
    x3 = (slope*slope - A - x1 - x2) % p
    y3 = (-y1 + slope*(x1-x3)) % p
    return x3, y3


def order_mod(P, p):
    Q = None
    for k in range(1, 1000):
        Q = add_mod(Q, P, p)
        if Q is None:
            return k
    raise AssertionError("order search bound too small")


def main():
    # E: Y^2 = X(X+4)(X+58564) = X^3 + 58568 X^2 + 234256 X.
    X, Y = 841, 205465
    assert Y*Y == X*(X+4)*(X+58564)
    P = (X, Y)

    counts = {p: point_count(p) for p in (7, 13, 17, 19)}
    assert counts == {7: 8, 13: 16, 17: 16, 19: 24}
    orders = {p: order_mod((X % p, Y % p), p) for p in (7, 13)}
    assert orders == {7: 4, 13: 2}

    lam = Fraction(3146, 3161)
    w = Fraction(22948013, 9991921)
    quartic_rhs = 14641*lam**4 - 29278*lam**2 + 14641
    assert w*w == quartic_rhs

    m, n, r, s = 94605, 1808092, 19889237, 2086183
    assert Fraction(r-m, 11*n) == lam
    assert Fraction(2*lam*s, n) == w
    assert r*r == m*m + 121*n*n
    assert s*s == 121*m*m + n*n
    assert gcd(m, n) == 1
    assert m % 2 == 1 and n % 2 == 0
    assert n % 11 == 0 and m % 11 != 0

    print("E point verified:", P)
    print("finite-field group orders:", counts)
    print("reduction orders of P:", orders)
    print("quartic point verified:", lam, w)
    print("simultaneous-square integer point:", (m, n, r, s))


if __name__ == "__main__":
    main()
