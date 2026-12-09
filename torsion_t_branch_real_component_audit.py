"""Exact symbolic audit for the real-component obstruction.

The proof is in TORSION_T_BRANCH_REAL_COMPONENT_SPECIALIZATION_OBSTRUCTION_2026-12-09.md.
This script verifies polynomial identities and the mod-7 halving obstruction;
the interval/sign argument is proved in the note.
"""
import sympy as sp

r, k, x, z, y = sp.symbols("r k x z y")
X = sp.symbols("X")

D = sp.expand(4*r**4 - 4*(2-k)*r**3 + 4*r**2 - k*(4-k))
L = 4-k-2*r-2*r**2

g = (
    X**3
    + (4+12*k)*X**2
    + (32*k**2+96*k)*X
    + 16*k**2*(k**2-8*k+36)
)

# Quartic-to-Weierstrass abscissa.
Xmap = 2*k*(y+k+6*(r-1))/(r-1)**2

# Identity controlling the sign of X+4k.
assert sp.factor(L**2-D-4*(4-k)*(1-r)**2*(1+r)) == 0
assert sp.factor(Xmap+4*k - 2*k*(y-L)/(1-r)**2) == 0

# The shifted cubic is strictly positive for z >= 0 and 0 < k < k_* < 2/25.
assert sp.factor(
    g.subs(X, z-4*k)
    - (z**3 + 4*z**2 + 16*k*(4-k)*z + 16*k**2*(4-k)**2)
) == 0

# Derive the necessary quartic for a rational half of Q_k.
a2 = 4+12*k
a4 = 32*k**2+96*k
qx = 32-12*k
H = sp.expand(
    (3*x**2+2*a2*x+a4)**2
    - 4*g.subs(X, x)*(qx+a2+2*x)
)
expected_H = (
    x**4
    + (48*k-128)*x**3
    + (512*k**2-1536*k-512)*x**2
    + (-128*k**4+2560*k**3-4096*k**2-12288*k)*x
    - 1280*k**4+24576*k**3-73728*k**2
)
assert sp.expand(H-expected_H) == 0

# At k=1, the halving quartic has no root modulo 7.
H1 = sp.Poly(expected_H.subs(k, 1), x)
assert H1.as_expr() == (
    x**4 - 80*x**3 - 1536*x**2 - 13952*x - 50432
)
values_mod_7 = [int(H1.eval(x0)) % 7 for x0 in range(7)]
assert values_mod_7 == [3, 4, 2, 1, 1, 5, 5]
assert all(value != 0 for value in values_mod_7)

# The specialization k=1 is nonsingular and Q_1 lies on it.
g1 = sp.expand(g.subs(k, 1))
Q1x, Q1y = 20, -132
assert Q1y**2 == g1.subs(X, Q1x)
disc1 = 16*sp.discriminant(g1, X)  # elliptic discriminant is 16 times cubic discriminant
assert sp.factorint(abs(int(disc1))) == {2: 12, 3: 3, 73: 1}

# The admissible interval endpoint is below 2/25, and the discriminant
# factor is positive on 0 < k < k_*.
kstar = 2-10*sp.sqrt(3)/9
assert sp.simplify(27*kstar**2-108*kstar+8) == 0
assert sp.simplify(sp.Rational(2,25)-kstar) > 0

print("All exact polynomial identities passed.")
print("H_1 mod 7 values:", values_mod_7)
print("The k=1 fiber is nonsingular; Q_1 has no rational half.")
