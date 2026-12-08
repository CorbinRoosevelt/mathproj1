#!/usr/bin/env python3
"""Finite-field certificates for the two non-torsion sections in docs/26 §2.35.

At kappa=2:
  d_- = 1-kappa twist: Y^2 = X(X+1)(X-2),
      P = (-2, 2*sqrt(-2)); reductions have orders 8 mod 11 and 6 mod 17.
  d_0 = 1-kappa^2 twist: Y^2 = X(X+3)(X-6),
      P = (-6, 6*sqrt(-6)); reductions have orders 4 mod 5 and 3 mod 7.

The selected primes split in the indicated quadratic fields and are primes of
good reduction. The reduction orders, together with the point not being
2-torsion in the first case, rule out torsion.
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


def point_order(P, p, a2, a4):
    Q = None
    for n in range(1, 1000):
        Q = add(Q, P, p, a2, a4)
        if Q is None:
            return n
    raise RuntimeError("order search bound exceeded")


def check(p, P, a2, a4, expected):
    rhs = (P[0] ** 3 + a2 * P[0] ** 2 + a4 * P[0]) % p
    assert (P[1] * P[1] - rhs) % p == 0
    got = point_order(P, p, a2, a4)
    assert got == expected, (p, P, got, expected)
    print(f"p={p}: P={P}, order={got}")


if __name__ == "__main__":
    # d_- twist: X^3 - X^2 - 2X; sqrt(-2) = 3 mod 11, 7 mod 17.
    check(11, (9, 6), -1, -2, 8)
    check(17, (15, 14), -1, -2, 6)

    # d_0 twist: X^3 - 3X^2 - 18X; sqrt(-6) = 2 mod 5, 1 mod 7.
    check(5, (4, 2), -3, -18, 4)
    check(7, (1, 6), -3, -18, 3)
