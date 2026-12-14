#!/usr/bin/env python3
"""Finite-field certificates for the two-rotation genus-five note.

Only the standard library is required. The symbolic identities and
elliptic-surface fiber calculations are proved in the accompanying note;
this script audits the finite-field group orders and point orders used there.
"""

def add(P, Q, p, a2, a4):
    """Add points on y^2 = x^3 + a2*x^2 + a4*x over F_p."""
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        den = (2 * y1) % p
        if den == 0:
            return None
        slope = ((3 * x1 * x1 + 2 * a2 * x1 + a4) * pow(den, -1, p)) % p
    else:
        den = (x2 - x1) % p
        slope = ((y2 - y1) * pow(den, -1, p)) % p
    x3 = (slope * slope - a2 - x1 - x2) % p
    y3 = (-y1 + slope * (x1 - x3)) % p
    return x3, y3


def order(P, p, lam):
    a2 = (-(1 + lam)) % p
    a4 = lam % p
    Q = None
    for n in range(1, 1000):
        Q = add(Q, P, p, a2, a4)
        if Q is None:
            return n
    raise ArithmeticError("point order search bound exceeded")


def curve_order(p, lam):
    total = 1  # point at infinity
    for x in range(p):
        rhs = (x * (x - 1) * (x - lam)) % p
        if rhs == 0:
            total += 1
        elif pow(rhs, (p - 1) // 2, p) == 1:
            total += 2
    return total


def main():
    # Torsion bound for E_lambda at r=1/2: lambda=25/9.
    counts = []
    for p in (7, 11):
        lam = (25 * pow(9, -1, p)) % p
        counts.append((p, lam, curve_order(p, lam)))
    assert counts == [(7, 2, 8), (11, 4, 16)]
    print("E_(25/9) reductions:", counts)

    # For E_(z^2), specialize z=2, hence lambda=4.
    # The field choices give sqrt(-10)=1 mod 11 and 20 mod 41;
    # h=sqrt(5)=4 mod 11 and 13 mod 41.
    P_orders = []
    R_orders = []
    for p, yP, yR in ((11, 1, 8), (41, 20, 26)):
        P_orders.append((p, order((p - 1, yP), p, 4)))
        R_orders.append((p, order((5, yR), p, 4)))
    assert P_orders == [(11, 8), (41, 12)]
    assert R_orders == [(11, 4), (41, 3)]
    print("P=(-1,sqrt(-10)) reduction orders:", P_orders)
    print("R=(5,2sqrt(5)) reduction orders:", R_orders)


if __name__ == "__main__":
    main()
