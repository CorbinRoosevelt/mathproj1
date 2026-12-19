#!/usr/bin/env python3
"""Exact finite-field certificate that the first 13/85 elliptic factor has rank >= 1."""

A2, A4, A6 = 28562, -114244, -3263037128
P = (75478, 24345360)
PRIMES = (11, 19, 31)


def rhs(x, p):
    return (x**3 + A2*x*x + A4*x + A6) % p


def add(P1, P2, p):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P1 == P2:
        if y1 % p == 0:
            return None
        slope = ((3*x1*x1 + 2*A2*x1 + A4)
                 * pow(2*y1, -1, p)) % p
    else:
        slope = ((y2-y1) * pow((x2-x1) % p, -1, p)) % p
    x3 = (slope*slope - A2 - x1 - x2) % p
    y3 = (-y1 + slope*(x1-x3)) % p
    return x3, y3


def order(Q, p):
    R = None
    for n in range(1, 2*p + 5):
        R = add(R, Q, p)
        if R is None:
            return n
    raise AssertionError("point order search exceeded Hasse bound")


def point_count(p):
    count = 1  # point at infinity
    squares = {x*x % p for x in range(p)}
    for x in range(p):
        z = rhs(x, p)
        count += 1 if z == 0 else (2 if z in squares else 0)
    return count


def main():
    x, y = P
    assert y*y == x**3 + A2*x*x + A4*x + A6
    # Discriminant is 16*(28900*28224*676)^2.
    disc = 16 * (28900 * 28224 * 676) ** 2

    counts = {}
    for p in PRIMES:
        assert disc % p != 0, (p, "bad reduction")
        counts[p] = point_count(p)
    assert counts == {11: 16, 19: 24, 31: 40}, counts

    reduced = (x % 31, y % 31)
    assert reduced == (24, 6), reduced
    assert rhs(reduced[0], 31) == reduced[1]**2 % 31
    reduced_order = order(reduced, 31)
    assert reduced_order == 10, reduced_order

    # Mazur bounds #E(Q)_tors by 16, so it has no 19- or 31-primary part.
    # Reduction at 19 and 31 is therefore injective on all rational torsion.
    # Their group orders have gcd 8, so #E(Q)_tors divides 8. In particular,
    # reduction at 31 is injective and a torsion point cannot reduce to order 10.
    assert __import__("math").gcd(counts[19], counts[31]) == 8
    print("PASS: #E(F_11), #E(F_19), #E(F_31) = 16,24,40.")
    print("PASS: P mod 31 = (24,6) has exact order 10; E(Q)_tors has order dividing 8.")
    print("Therefore P is non-torsion and rank(E/Q) >= 1.")


if __name__ == "__main__":
    main()
