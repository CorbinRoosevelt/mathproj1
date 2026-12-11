"""Exact identification of E': Y^2 = (X-2)(X^3-4X^2-3X-2) with a curve in Cremona's class 50b (rank 0 there).
Transformation: X = 2 + 1/z, V = Y z^2 gives V^2 = -16 z^3 - 7 z^2 + 2 z + 1; z = -u/16, y = 16 V gives
y^2 = u^3 - 7u^2 - 32u + 256. Then compare (c4, c6) up to Q*-scaling (u^4, u^6) with Cremona's 50b1..b4."""
import sympy as sp
X, z, u, V = sp.symbols('X z u V')
q = (X - 2)*(X**3 - 4*X**2 - 3*X - 2)
# check transformation
lhs = sp.expand(q.subs(X, 2 + 1/z) * z**4)
assert sp.expand(lhs - (-16*z**3 - 7*z**2 + 2*z + 1)) == 0
cub = sp.expand(256*(-16*z**3 - 7*z**2 + 2*z + 1).subs(z, -u/16))
print("Weierstrass model: y^2 =", cub)
def invariants(a1, a2, a3, a4, a6):
    b2 = a1*a1 + 4*a2; b4 = 2*a4 + a1*a3; b6 = a3*a3 + 4*a6
    b8 = a1*a1*a6 + 4*a2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
    c4 = b2*b2 - 24*b4; c6 = -b2**3 + 36*b2*b4 - 216*b6
    D = -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6
    return sp.Integer(c4), sp.Integer(c6), sp.Integer(D)
P = sp.Poly(cub, u).all_coeffs()       # [1, a2, a4, a6]
E1 = invariants(0, P[1], 0, P[2], P[3])
print("E': c4, c6, disc =", E1, " j =", sp.Rational(E1[0]**3, E1[2]))
cremona = {"50b1": (1,1,1,-3,1), "50b2": (1,1,1,22,-9), "50b3": (1,1,1,-13,-219), "50b4": (1,1,1,-3138,-68969),
           "50a1": (1,0,1,-1,-2), "50a2": (1,0,1,-126,-552), "50a3": (1,0,1,-76,298), "50a4": (1,0,1,549,-2202)}
for name, a in cremona.items():
    c4, c6, D = invariants(*a)
    # isomorphic over Q iff c4' = w^4 c4 and c6' = w^6 c6 for some w in Q*
    iso = False
    if c4 != 0 and c6 != 0:
        w2 = sp.Rational(E1[1], 1) * c4 / (E1[0] * c6)      # w^2 = (c6'/c6)/(c4'/c4)
        if w2 > 0 and sp.sqrt(w2).is_rational:
            w = sp.sqrt(w2)
            iso = (E1[0] == w**4 * c4) and (E1[1] == w**6 * c6)
    print(f"{name}: j = {sp.Rational(c4**3, D)}  isomorphic to E': {iso}")
