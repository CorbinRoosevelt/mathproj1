#!/usr/bin/env python3
"""Exact audit of the 5/13 genus-five fiber-product transformation.

Uses only the Python standard library. Gaussian rationals are represented by
pairs (real, imaginary), each a fractions.Fraction. This verifies the two
quartic factorizations over Q(i) and the binary-quartic Jacobian invariants
for the four auxiliary genus-one curves.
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


def padd(P, Q):
    n = max(len(P), len(Q))
    out = [g() for _ in range(n)]
    for j in range(n):
        out[j] = add(P[j] if j < len(P) else g(),
                     Q[j] if j < len(Q) else g())
    while len(out) > 1 and out[-1] == g():
        out.pop()
    return out


def pmul(P, Q):
    out = [g() for _ in range(len(P) + len(Q) - 1)]
    for i, a in enumerate(P):
        for j, b in enumerate(Q):
            out[i + j] = add(out[i + j], mul(a, b))
    return out


def q(*coeffs):
    return [g(a, b) if isinstance((a, b), tuple) else g(a, 0)
            for a, b in coeffs]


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


def rational(n):
    return g(n, 0)


# Quartic coefficients are in ascending order.
p1 = [rational(121), g(), rational(14642), g(), rational(121)]
p2 = [rational(3721), g(), rational(-6958), g(), rational(3721)]

p1_plus = [rational(-11), g(0, 122), rational(11)]
p1_minus = [rational(-11), g(0, -122), rational(11)]
p2_plus = [rational(-61), g(0, 22), rational(61)]
p2_minus = [rational(-61), g(0, -22), rational(61)]

assert pmul(p1_plus, p1_minus) == p1
assert pmul(p2_plus, p2_minus) == p2

expected = {
    "++": (rational(-155520000), rational(0)),
    "+-": (rational(-148316144), rational(2543164379008)),
    "-+": (rational(-148316144), rational(2543164379008)),
    "--": (rational(-155520000), rational(0)),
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

print("Exact 5/13 fiber-product and quartic-invariant audit passed.")
