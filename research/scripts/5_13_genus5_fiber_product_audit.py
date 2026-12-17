#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact audit of the normalized 5/13 genus-five fiber-product model.

Uses only the Python standard library. Gaussian rationals are represented by
pairs (real, imaginary), each a fractions.Fraction. The quartics are made
monic before factoring, because the GJ covering construction uses monic
quartics. This verifies the two factorizations over Q(i) and the associated
binary-quartic Jacobian invariants.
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


# Monic factors of p1/121 and p2/3721.
p1_plus = [r(-1), g(0, F(122, 11)), r(1)]
p1_minus = [r(-1), g(0, F(-122, 11)), r(1)]
p2_plus = [r(-1), g(0, F(22, 61)), r(1)]
p2_minus = [r(-1), g(0, F(-22, 61)), r(1)]

p1_monic = [r(1), g(), r(F(14642, 121)), g(), r(1)]
p2_monic = [r(1), g(), r(F(-6958, 3721)), g(), r(1)]

assert pmul(p1_plus, p1_minus) == p1_monic
assert pmul(p2_plus, p2_minus) == p2_monic

expected = {
    "++": (r(F(-155520000, 671**2)), r(0)),
    "+-": (r(F(-148316144, 671**2)),
           r(F(3790110848, 671**2))),
    "-+": (r(F(-148316144, 671**2)),
           r(F(3790110848, 671**2))),
    "--": (r(F(-155520000, 671**2)), r(0)),
}
pairs = {
    "++": (p1_plus, p2_plus),
    "+-": (p1_plus, p2_minus),
    "-+": (p1_minus, p2_plus),
    "--": (p1_minus, p2_minus),
}

for name, (f1, f2) in pairs.items():
    quartic = pmul(f1, f2)
    assert len(quartic) == 5
    actual = invs(quartic)
    assert actual == expected[name], (name, actual, expected[name])
    I, J = actual
    A = scale(-27, I)
    B = scale(-27, J)
    assert A[1] == 0 and B[1] == 0
    print(name, "I =", I, "J =", J,
          "Jacobian: y^2 = x^3 +", A[0], "x +", B[0])

print("Normalized exact 5/13 fiber-product and quartic-invariant audit passed.")
