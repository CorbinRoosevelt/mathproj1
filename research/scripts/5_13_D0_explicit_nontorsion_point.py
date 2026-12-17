#!/usr/bin/env python3
"""Explicit non-torsion rational point on the 5/13 auxiliary quartic D0.

D0: z0^2=(rho^2-1024)(rho^2-26244).
The rank-one descent script proves rank(Jac(D0))=1. This script
constructs a non-torsion point explicitly from the d=97 dual-descent
covering point on E', maps it through the dual 2-isogeny to E, and
checks the resulting D0 point exactly. It also certifies non-torsion
using good reductions at 41, 43, 47.
"""
from fractions import Fraction as F
from math import isqrt

# The d=97 covering representative from the dual descent on E'.
a = 13634
bp = 6305**2
d, M, e, N = 97, 487, 113, 10656754
assert N**2 == d*M**4 + a*M*M*e*e + (bp//d)*e**4

# Corresponding point on E': y'^2=x'^3+13634*x'^2+6305^2*x'.
xp = F(d*M*M, e*e)
yp = F(d*M*N, e**3)
assert yp**2 == xp**3 + a*xp**2 + bp*xp

# Dual 2-isogeny E' -> E, where E: y^2=x^3-6817*x^2+1296^2*x.
b = 1296**2
x = yp**2/(4*xp**2)
y = yp*(bp-xp**2)/(8*xp**2)
A = -6817
assert y**2 == x**3 + A*x**2 + b*x

# Convert to E_D: Y^2=X(X-1024)(X-26244), then lift to D0.
X, Y = 4*x, 8*y
rho = F(10656754, 55031)
z0 = F(61364718669408, 3028410961)
assert rho*rho == X
assert Y == rho*z0
assert z0*z0 == (rho*rho-1024)*(rho*rho-26244)
assert rho > 32  # This point is outside the required 0<rho<32 interval.

def add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 == -y2:
        return None
    if P != Q:
        lam = (y2-y1)/(x2-x1)
    else:
        if y1 == 0:
            return None
        lam = (3*x1*x1+2*A*x1+b)/(2*y1)
    x3 = lam*lam-A-x1-x2
    y3 = -y1+lam*(x1-x3)
    return x3, y3

P = (x, y)
P2 = add(P, P)
P4 = add(P2, P2)
P8 = add(P4, P4)
assert P8 is not None  # [8]P is not the identity.

def curve_order_mod(p):
    ap, bp0 = A % p, b % p
    disc = 16*bp0*bp0*(ap*ap-4*bp0) % p
    assert disc != 0
    return 1 + sum(
        1
        for xx in range(p)
        for yy in range(p)
        if (yy*yy-(xx**3+ap*xx*xx+bp0*xx)) % p == 0
    )

orders = {p: curve_order_mod(p) for p in (41, 43, 47)}
assert orders == {41: 48, 43: 40, 47: 48}

# Birationally identify D0 with its own Weierstrass/Jacobian model.
# Set u=1/(rho-32), v=z0/(rho-32)^2. Then
# v^2=(1+64u)(1-130u)(1+194u).
# With x=-403520*u, y=-201760*v:
# G: y^2=(x-6305)(x+3104)(x-2080).
xG = -403520/(rho-32)
yG = -201760*z0/(rho-32)**2
assert yG**2 == (xG-6305)*(xG+3104)*(xG-2080)
assert xG == F(-11103054560, 4447881)
assert yG == F(-1467632247361280, 9380581029)
assert rho == 32-403520/xG
assert z0 == -807040*yG/(xG*xG)

# The target interval 0<rho<32 is exactly xG>12610.
assert (0 < rho < 32) == (xG > 12610)

# The boundary point (rho,z0)=(0,5184) is (12610,-1021410) on G.
# It has order four: its double is (6305,0), a nontrivial 2-torsion point.
AG, BG = -5281, -12912640
def add_G(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 == -y2:
        return None
    if P != Q:
        lam = (y2-y1)/(x2-x1)
    else:
        if y1 == 0:
            return None
        lam = (3*x1*x1+2*AG*x1+BG)/(2*y1)
    x3 = lam*lam-AG-x1-x2
    y3 = -y1+lam*(x1-x3)
    return x3, y3

T4 = (F(12610), F(-1021410))
assert add_G(T4, T4) == (F(6305), F(0))
assert add_G(add_G(T4, T4), add_G(T4, T4)) is None

# The non-torsion point has a multiple on the target interval.
# Its double on G corresponds to 0<rho<32, but fails the D condition
# already modulo 43. This is a concrete check of the simultaneous sieve.
Q2 = add_G((xG, yG), (xG, yG))
rho2 = 32-403520/Q2[0]
z02 = -807040*Q2[1]/(Q2[0]*Q2[0])
assert rho2 == F(101199560239709978450161696, 8015100558232677473468417)
assert z02*z02 == (rho2*rho2-1024)*(rho2*rho2-26244)
assert 0 < rho2 < 32
D2 = (rho2*rho2-5184)**4 + 18720**2*rho2**4
assert D2.denominator % 43 != 0
D2_mod_43 = D2.numerator * pow(D2.denominator, -1, 43) % 43
assert D2_mod_43 == 29 and pow(D2_mod_43, 21, 43) == 42

# For each prime ell, choose good reduction primes p != ell.
# These three group orders force every rational torsion order to divide 8:
# no odd prime can divide all applicable orders, and v_2 is at most 3.
# Since [8]P != O, P is non-torsion.
print("PASS: D0 point (rho,z0) is rational and satisfies the quartic.")
print(f"      Jac(D0) model G: (xG,yG)=({xG},{yG}); target interval iff xG>12610.")
print("      Boundary rho=0 gives a point of order 4 on G.")
print(f"      2P gives rho={rho2} in (0,32), but D is nonsquare mod 43 (residue 29).")
print(f"rho={rho}; z0={z0}; reduction orders={orders}; [8]P != O.")
print("Therefore Jac(D0)(Q) has an explicit non-torsion point.")
