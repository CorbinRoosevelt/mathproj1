#!/usr/bin/env python3
"""Exact regression checks for M-207's elliptic quotient descent.

This audit checks the displayed 2-isogenous model, good-reduction point
counts, and the order-six generator by exact rational arithmetic.  The
2-isogeny descent argument itself is proved in the accompanying note.
"""
from fractions import Fraction


def rhs(x):
    return x**3 + x**2 - x


def add(P, Q):
    """Group law on y^2 = x^3 + x^2 - x; None denotes O."""
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 == -y2:
        return None
    if P == Q:
        if y1 == 0:
            return None
        slope = (3*x1*x1 + 2*x1 - 1) / (2*y1)
    else:
        slope = (y2-y1) / (x2-x1)
    x3 = slope*slope - 1 - x1 - x2
    y3 = -y1 + slope*(x1-x3)
    R = (x3, y3)
    assert y3*y3 == rhs(x3)
    return R


def count_mod(p):
    total = 1  # point at infinity
    for x in range(p):
        value = (x**3 + x**2 - x) % p
        total += sum(1 for y in range(p) if (y*y-value) % p == 0)
    return total


def main():
    # E': y^2 = x^3 - 2x^2 + 5x; a'=-2, b'=5.
    assert -2 == -2*1
    assert 5 == 1*1 - 4*(-1)

    # Discriminant 16*b^2*(a^2-4b) = 80; p=3,7 are good.
    discriminant = 16 * (-1)**2 * (1**2 - 4*(-1))
    assert discriminant == 80
    assert discriminant % 3 != 0 and discriminant % 7 != 0

    assert count_mod(3) == 6
    assert count_mod(7) == 6

    Q = (Fraction(-1), Fraction(1))
    twoQ = add(Q, Q)
    threeQ = add(twoQ, Q)
    fourQ = add(threeQ, Q)
    fiveQ = add(fourQ, Q)
    sixQ = add(fiveQ, Q)
    assert twoQ == (Fraction(1), Fraction(-1))
    assert threeQ == (Fraction(0), Fraction(0))
    assert fourQ == (Fraction(1), Fraction(1))
    assert fiveQ == (Fraction(-1), Fraction(-1))
    assert sixQ is None

    # The six listed rational points are the multiples 0Q,...,5Q.
    points = [None, Q, twoQ, threeQ, fourQ, fiveQ]
    assert len({repr(P) for P in points}) == 6
    print("M-207 exact elliptic-quotient audit: PASS")
    print("discriminant=80; #E(F3)=#E(F7)=6; Q=(-1,1) has order 6")


if __name__ == "__main__":
    main()
