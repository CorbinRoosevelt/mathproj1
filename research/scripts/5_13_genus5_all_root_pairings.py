#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact enumeration of all 3x3 quadratic root pairings for the 5/13 model.

Only the Python standard library is used. Polynomials are ascending lists of
Gaussian rationals (Fraction(real), Fraction(imag)). For each of the three
partitions of the four roots of each monic quartic, this computes all four
binary-quartic invariant pairs (I,J) of the auxiliary genus-one quotients.
It is an invariant/factorization audit, not a rank computation.
"""

from fractions import Fraction as F


def g(a=0, b=0):
    return (F(a), F(b))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def scale(c, x):
    return (F(c) * x[0], F(c) * x[1])


def pmul(P, Q):
    out = [g() for _ in range(len(P) + len(Q) - 1)]
    for i, a in enumerate(P):
        for j, b in enumerate(Q):
            out[i + j] = add(out[i + j], mul(a, b))
    return out


def invs(poly_asc):
    assert len(poly_asc) == 5
    e, d, c, b, a = poly_asc
    I = add(sub(scale(12, mul(a, e)), scale(3, mul(b, d))),
            mul(c, c))
    J = add(
        sub(
            add(scale(72, mul(mul(a, c), e)),
                scale(9, mul(mul(b, c), d))),
            add(scale(27, mul(a, mul(d, d))),
                scale(27, mul(mul(b, b), e))),
        ),
        scale(-2, mul(mul(c, c), c)),
    )
    return I, J


def r(n, d=1):
    return g(F(n, d), 0)


def q(c0, c1, c2):
    return [c0, c1, c2]


# The three pairings of the four roots of p1=z^4+(14642/121)z^2+1.
P1 = (
    (q(r(121), g(), r(1)),
     q(r(F(1, 121)), g(), r(1))),
    (q(r(1), g(0, F(-120, 11)), r(1)),
     q(r(1), g(0, F(120, 11)), r(1))),
    (q(r(-1), g(0, F(-122, 11)), r(1)),
     q(r(-1), g(0, F(122, 11)), r(1))),
)

# The three pairings of the four roots of p2=z^4-(6958/3721)z^2+1.
P2 = (
    (q(r(1), g(F(-120, 61)), r(1)),
     q(r(1), g(F(120, 61)), r(1))),
    (q(r(-1), g(0, F(-22, 61)), r(1)),
     q(r(-1), g(0, F(22, 61)), r(1))),
    (q(g(-F(3479, 3721), -F(1320, 3721)), g(), r(1)),
     q(g(-F(3479, 3721), F(1320, 3721)), g(), r(1))),
)

P1_MONIC = [r(1), g(), r(F(14642, 121)), g(), r(1)]
P2_MONIC = [r(1), g(), r(F(-6958, 3721)), g(), r(1)]

for j, pairing in enumerate(P1):
    assert pmul(*pairing) == P1_MONIC, ("p1 factorization", j)
for j, pairing in enumerate(P2):
    assert pmul(*pairing) == P2_MONIC, ("p2 factorization", j)

# Exact summary independently replayed from all four sign choices.
EXPECTED = {
    (0, 0): (2, True),
    (0, 1): (2, True),
    (0, 2): (4, False),
    (1, 0): (2, False),
    (1, 1): (2, True),
    (1, 2): (2, False),
    (2, 0): (2, False),
    (2, 1): (2, True),
    (2, 2): (2, False),
}

for i, p1_pairing in enumerate(P1):
    for j, p2_pairing in enumerate(P2):
        values = []
        for f1 in p1_pairing:
            for f2 in p2_pairing:
                value = invs(pmul(f1, f2))
                if value not in values:
                    values.append(value)
        all_rational = all(I[1] == 0 and J[1] == 0 for I, J in values)
        assert (len(values), all_rational) == EXPECTED[(i, j)], (
            i, j, len(values), all_rational
        )
        print(f"pairing ({i},{j}): {len(values)} distinct (I,J) classes; "
              f"all descend to Q: {all_rational}")
        for I, J in values:
            print("  I =", I, "J =", J)

print("All nine root-pairing choices passed exact Gaussian-rational checks.")
