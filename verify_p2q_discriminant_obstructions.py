#!/usr/bin/env python3
"""Exact checks for AMRAL p^2 q orbit discriminants and the rank-zero quartic map.

The hand proof is in AMRAL_P2Q_SEVEN_ORBIT_CLOSURES_2026-12-09.md.
This script checks algebraic identities and point counts; it does not replace
the written 2-isogeny descent proving rank(E)=0.
"""
import sympy as sp

x, y = sp.symbols("x y")
S = {
    "A": x**2 / (1 + x**2),
    "B": 4*x**2 / (1 + x**2)**2,
    "C": y**2 / (1 + y**2),
    "D": (x + y)**2 / ((1 + x**2) * (1 + y**2)),
    "E": (x - y)**2 / ((1 + x**2) * (1 + y**2)),
    "F": (2*x + (1 - x**2)*y)**2 / ((1 + x**2)**2 * (1 + y**2)),
    "G": (2*x - (1 - x**2)*y)**2 / ((1 + x**2)**2 * (1 + y**2)),
}


def reduced_relation(rel):
    lhs, rhs = rel.split("=")
    a, b = lhs.split("+")
    p = sp.factor(sp.together(S[a] + S[b] - S[rhs]).as_numer_denom()[0])
    # These factors are nonzero on x,y>0.
    if rel in ("A+C=F", "A+C=G", "A+F=C", "A+G=C"):
        p = sp.factor(p / x)
    elif rel == "B+F=G":
        p = sp.factor(p / (-4*x))
    elif rel == "B+G=F":
        p = sp.factor(p / (4*x))
    return p


expected_discriminants = {
    "A+C=F": 4*(4 - x**2)*(1 + x**2)**2,
    "A+C=G": 4*(4 - x**2)*(1 + x**2)**2,
    "A+F=C": 4*(4 - x**2)*(1 + x**2)**2,
    "A+G=C": 4*(4 - x**2)*(1 + x**2)**2,
    "B+F=G": 4*(x**4 - 3*x**2 + 1),
    "B+G=F": 4*(x**4 - 3*x**2 + 1),
    "E+G=D": 16*x**2*(3 - x**2)*(1 + x**2),
    "C+D=G": 16*x**2*(3 - x**2)*(1 + x**2),
    "C+E=F": 16*x**2*(3 - x**2)*(1 + x**2),
    "D+G=C": 16*x**2*(3*x**2 - 1)*(1 + x**2),
    "E+F=C": 16*x**2*(3*x**2 - 1)*(1 + x**2),
    "E+F=D": 16*x**2*(3*x**2 - 1)*(1 + x**2),
    "D+F=E": 16*x**2*(3 - x**2)*(1 + x**2),
    "D+G=E": 16*x**2*(3*x**2 - 1)*(1 + x**2),
}

for rel, expected in expected_discriminants.items():
    got = sp.factor(sp.discriminant(reduced_relation(rel), y))
    assert sp.factor(got - expected) == 0, (rel, got, expected)

# D^2-E^2 = sin^2(alpha+beta)-sin^2(alpha-beta) > 0 for x,y>0.
assert sp.factor((x + y)**2 - (x - y)**2 - 4*x*y) == 0

# Birational map from V^2=T^4-3T^2+1 to Y^2=X^3+6X^2+5X.
T, V = sp.symbols("T V")
U = (V + 1) / T**2
W = T*(U**2 - 1)
X = 2*U - 3
Y = 2*W
numerator = sp.together(Y**2 - (X**3 + 6*X**2 + 5*X)).as_numer_denom()[0]
remainder = sp.groebner(
    [V**2 - (T**4 - 3*T**2 + 1)], V, T, order="lex"
).reduce(numerator)[1]
assert sp.factor(remainder) == 0

# E: Y^2=X^3+6X^2+5X has #E(F_3)=#E(F_7)=4.
def point_count(p):
    count = 1  # point at infinity
    for xx in range(p):
        rhs = (xx**3 + 6*xx**2 + 5*xx) % p
        count += sum(1 for yy in range(p) if yy*yy % p == rhs)
    return count

assert point_count(3) == 4
assert point_count(7) == 4

print(
    "PASS: 14 exact discriminants; D>E identity; "
    "quartic-to-elliptic map; #E(F3)=#E(F7)=4"
)
