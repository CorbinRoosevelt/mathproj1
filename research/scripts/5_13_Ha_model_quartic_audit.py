#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact audit of the (H,a) diagonal presentation over Q(sqrt(3842)).

This constructs the first non-Q factorization candidate from the ten-model
search, verifies the conic parametrization and both monic quartic
factorizations, and recomputes all four auxiliary binary-quartic Jacobians.
Only the Python standard library is used.
"""

from fractions import Fraction as F


def k(a=0, b=0):
    return (F(a), F(b))  # a + b*sqrt(3842)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    return (x[0]*y[0] + 3842*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])


def scale(c, x):
    return (F(c)*x[0], F(c)*x[1])


def pmul(P, Q):
    out = [k() for _ in range(len(P) + len(Q) - 1)]
    for i, a in enumerate(P):
        for j, b in enumerate(Q):
            out[i+j] = add(out[i+j], mul(a, b))
    return out


def padd(P, Q):
    return [add(a, b) for a, b in zip(P, Q)]


def psub(P, Q):
    return [sub(a, b) for a, b in zip(P, Q)]


def pscale(c, P):
    return [scale(c, a) for a in P]


def r(n, d=1):
    return k(F(n, d), 0)


def invs(poly):
    assert len(poly) == 5
    e, d, c, b, a = poly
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


# Reduced matrix for free coordinates (H,a), pivot coordinates (M,N,b):
# M^2=121 H^2+3600 a^2,
# N^2=3721 H^2-3600 a^2,
# b^2=H^2-a^2.
R = [
    [F(121), F(3600)],
    [F(3721), F(-3600)],
    [F(1), F(-1)],
]
P0 = (F(1), F(0), F(11), F(61), F(1))  # (H,a,M,N,b)
assert P0[2]**2 == 121*P0[0]**2 + 3600*P0[1]**2
assert P0[3]**2 == 3721*P0[0]**2 - 3600*P0[1]**2
assert P0[4]**2 == P0[0]**2 - P0[1]**2

# Parametrize 121 H^2 + 3600 a^2 = M^2 through (H,a,M)=(1,0,11).
# The parameter t gives H=3600t^2-121, a=-242t, M=11(3600t^2+121).
# Verify the conic identity as a polynomial.
H = [r(-121), k(), r(3600)]  # ascending in t
a = [k(), r(-242), k()]
M = [r(1331), k(), r(39600)]
# 121*H^2 + 3600*a^2 = M^2
lhs = [k() for _ in range(5)]
for i in range(3):
    for j in range(3):
        lhs[i+j] = add(lhs[i+j],
                       add(scale(121, mul(H[i], H[j])),
                           scale(3600, mul(a[i], a[j]))))
rhs = pmul(M, M)
assert lhs == rhs

# The other two square coordinates yield quartics p3=N(t)^2 and p4=b(t)^2.
p3_from_conic = psub(pscale(3721, pmul(H, H)),
                     pscale(3600, pmul(a, a)))
p4_from_conic = psub(pmul(H, H), pmul(a, a))
p3_monic = pscale(F(1, 219600**2), p3_from_conic)
p4_monic = pscale(F(1, 3600**2), p4_from_conic)

# Rational factorization of p3 and p4, used as independent checks.
q3a = [r(-7381, 219600), r(-14520, 219600), r(1)]
q3b = [r(-7381, 219600), r(14520, 219600), r(1)]
q4a = [r(-121, 2500), k(), r(1)]
q4b = [r(-121, 5184), k(), r(1)]
assert pmul(q3a, q3b) == p3_monic
assert pmul(q4a, q4b) == p4_monic

# Non-rational pairing of p3 over Q(sqrt(3842)).
q3_plus = [r(7381, 219600), k(0, F(-11, 1830)), r(1)]
q3_minus = [r(7381, 219600), k(0, F(11, 1830)), r(1)]
assert pmul(q3_plus, q3_minus) == p3_monic

expected = {
    "++": (
        r(F(25724837281, 30140100000000)),
        r(F(-67623581830189, 1356304500000000000)),
    ),
    "+-": (
        r(F(25724837281, 62498511360000)),
        r(F(67623581830189, 4049903536128000000)),
    ),
    "-+": (
        r(F(25724837281, 30140100000000)),
        r(F(-67623581830189, 1356304500000000000)),
    ),
    "--": (
        r(F(25724837281, 62498511360000)),
        r(F(67623581830189, 4049903536128000000)),
    ),
}
pairs = {
    "++": (q3_plus, q4a),
    "+-": (q3_plus, q4b),
    "-+": (q3_minus, q4a),
    "--": (q3_minus, q4b),
}

models = {}
for name, (f3, f4) in pairs.items():
    I, J = invs(pmul(f3, f4))
    assert (I, J) == expected[name], (name, I, J)
    A = scale(-27, I)
    B = scale(-27, J)
    assert A[1] == 0 and B[1] == 0
    models[name] = (A[0], B[0])
    print(name, "I =", I, "J =", J,
          "Jacobian: y^2 = x^3 +", A[0], "x +", B[0])

A1, B1 = models["++"]
A2, B2 = models["+-"]
twist = F(-25, 36)
assert A2 == twist**2 * A1
assert B2 == twist**3 * B1

# The ++ Jacobian has the exact rational cubic factorization shown here.
xroots = (F(1331, 15000), F(158389, 1830000), F(-320771, 1830000))
# Expand (x-r1)(x-r2)(x-r3) and compare the short Weierstrass coefficients.
s1 = sum(xroots, F(0))
s2 = sum((xroots[i]*xroots[j]
          for i in range(3) for j in range(i+1, 3)), F(0))
s3 = xroots[0]*xroots[1]*xroots[2]
assert s1 == 0
assert -s2 == A1
assert -s3 == B1

print("K = Q(sqrt(3842)); all four quartic invariants verified exactly.")
print("The two distinct auxiliary Jacobians are Q-defined and are -1 twists.")
print("This is a rank/Selmer candidate only; no rank bound is asserted.")
