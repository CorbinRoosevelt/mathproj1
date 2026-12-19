#!/usr/bin/env python3
"""Exact arithmetic audit for the genus-one quotient in the 13/85 case.

Checks:
  * P=(1105,92820) lies on E: y^2=x(x-169)(x+7225);
  * E has good reduction at 31;
  * P mod 31 has exact order 20.

Since rational torsion on E/Q has order at most 16 (Mazur), and reduction
at 31 is injective on torsion, P is non-torsion. No external packages.
"""

P = 31
A = 7056
B = -169 * 7225
POINT = (1105, 92820)


def add_mod(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        denominator = (2 * y1) % P
        assert denominator != 0
        slope = ((3 * x1 * x1 + 2 * A * x1 + B)
                 * pow(denominator, -1, P)) % P
    else:
        denominator = (x2 - x1) % P
        slope = ((y2 - y1) * pow(denominator, -1, P)) % P
    x3 = (slope * slope - A - x1 - x2) % P
    y3 = (-y1 + slope * (x1 - x3)) % P
    return x3, y3


def main():
    x, y = POINT
    assert y * y == x * (x - 169) * (x + 7225)

    # For roots 0, 169, -7225, the discriminant is
    # 16*(169*7225*7394)^2.
    discriminant = 16 * (169 * 7225 * 7394) ** 2
    assert discriminant % P != 0

    reduced = (x % P, y % P)
    assert reduced == (20, 6)
    assert (reduced[1] ** 2
            - (reduced[0] ** 3 + A * reduced[0] ** 2
               + B * reduced[0])) % P == 0

    q = None
    order = None
    for n in range(1, 2 * P + 5):
        q = add_mod(q, reduced)
        if q is None:
            order = n
            break
    assert order == 20, order
    print("PASS: P lies on E; good reduction at 31; ord(P mod 31)=20.")
    print("By Mazur's torsion bound and injective good reduction, P is non-torsion.")


if __name__ == "__main__":
    main()
