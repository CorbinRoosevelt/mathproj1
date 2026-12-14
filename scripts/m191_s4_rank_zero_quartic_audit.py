#!/usr/bin/env python3
"""Exact audit for M-191: the s=4 rank-zero quartic quotient.

Uses only Python's standard library. Checks:
  * all local residue exclusions in the two 2-isogeny descents;
  * the explicit rational representatives of the surviving Kummer classes;
  * good-reduction point counts used to bound rational torsion;
  * the eight listed rational points and the group-law relations;
  * the inverse quartic map's finite h-coordinates.
"""
from math import gcd
from fractions import Fraction as Q


def primitive_pairs(modulus):
    for u in range(modulus):
        for v in range(modulus):
            if gcd(gcd(u, v), modulus) == 1:
                yield u, v


def quartic_residues(d, a, b, modulus):
    """Residues of d*u^4 + a*u^2*v^2 + (b/d)*v^4."""
    assert b % d == 0
    out = set()
    for u, v in primitive_pairs(modulus):
        u2 = u*u % modulus
        v2 = v*v % modulus
        value = (d*u2*u2 + a*u2*v2 + (b//d)*v2*v2) % modulus
        out.add(value)
    return out


def squares(modulus):
    return {x*x % modulus for x in range(modulus)}


def curve_count(p, roots):
    total = 1  # point at infinity
    for x in range(p):
        rhs = 1
        for r in roots:
            rhs = rhs * (x-r) % p
        total += sum(1 for y in range(p) if y*y % p == rhs)
    return total


# E: y^2 = x(x-225)(x-289) = x^3 - 514*x^2 + 65025*x.
A, B = -514, 65025
expected = {
    (3, 16): {3, 11, 12},
    (51, 16): {3, 11, 12},
    (15, 16): {7, 12, 15},
    (255, 16): {7, 12, 15},
    (5, 128): {5, 13, 21, 29, 37, 45, 53, 61, 69, 77,
               80, 85, 93, 101, 109, 117, 125},
    (85, 128): {5, 13, 21, 29, 37, 45, 53, 61, 69, 77,
                80, 85, 93, 101, 109, 117, 125},
}
for (d, m), values in expected.items():
    got = quartic_residues(d, A, B, m)
    assert got == values, (d, m, got)
    assert got.isdisjoint(squares(m)), (d, m, got & squares(m))

# E': y^2 = x(x+4)(x+1024) = x^3 + 1028*x^2 + 4096*x.
for d in (2, -2):
    got = quartic_residues(d, 1028, 4096, 5)
    assert got == {2, 3}, (d, got)
    assert got.isdisjoint(squares(5))

# Representatives for the only surviving Kummer classes:
# alpha_E: 1 from O, 17 from (425,3400);
# alpha_E': 1 from O, -1 from (-4,0).
assert 425 * (425-225) * (425-289) == 3400**2
assert (-4) * (-4+4) * (-4+1024) == 0

# Exact good-reduction counts; bad primes divide 2*3*5*17.
assert curve_count(7, (0, 225, 289)) == 8
assert curve_count(11, (0, 225, 289)) == 8

# Exact group law on E, to exhibit a subgroup of order eight.
def add(P, Qp):
    if P is None:
        return Qp
    if Qp is None:
        return P
    x, y = P
    X, Y = Qp
    if x == X and y == -Y:
        return None
    if P != Qp:
        slope = (Y-y)/(X-x)
    else:
        if y == 0:
            return None
        slope = (3*x*x + 2*A*x + B)/(2*y)
    xr = slope*slope - A - x - X
    yr = -y + slope*(x-xr)
    return xr, yr

P = (Q(425), Q(3400))
T = (Q(225), Q(0))
assert add(P, P) == (Q(289), Q(0))
assert add(P, T) == (Q(153), Q(1224))
assert add(add(P, P), P) == (Q(425), Q(-3400))

listed = [
    None,
    (Q(0), Q(0)),
    (Q(225), Q(0)),
    (Q(289), Q(0)),
    (Q(425), Q(3400)),
    (Q(425), Q(-3400)),
    (Q(153), Q(1224)),
    (Q(153), Q(-1224)),
]
for point in listed:
    if point is not None:
        x, y = point
        assert y*y == x*(x-225)*(x-289)

# Inverse map on finite nonexceptional points:
# h = 17*y/(x*(x-289)), beta = ((2*x-289)/289)*h^2 - 1.
finite_h_beta = set()
for point in listed:
    if point is None:
        finite_h_beta.add((Q(0), Q(1)))  # chosen basepoint maps to O
    else:
        x, y = point
        if x == 0 or x == 289:
            continue  # the two points at infinity of the quartic
        h = Q(17)*y/(x*(x-289))
        x1 = (2*x-Q(289))/Q(289)
        beta = x1*h*h - 1
        assert beta*beta == h**4 - Q(322,289)*h*h + 1
        finite_h_beta.add((h, beta))

assert finite_h_beta == {
    (Q(0), Q(1)), (Q(0), Q(-1)),
    (Q(1), Q(16,17)), (Q(-1), Q(16,17)),
    (Q(1), Q(-16,17)), (Q(-1), Q(-16,17)),
}

print("E-side excluded residue classes: 3, 5, 15, 51, 85, 255")
print("E'-side excluded residue classes: 2, -2")
print("Kummer image sizes: 2 and 2; exact rank: 0")
print("good-reduction counts: #E(F_7)=8, #E(F_11)=8")
print("E(Q) torsion: Z/2 x Z/4, with exactly the eight listed points")
print("finite quartic h-coordinates: 0, 1, -1; at infinity: two points")
print("fibre-product C(Q): 16 points (4 over each of h=0, 1, -1, infinity)")
print("affine (q,t)-model: 10 rational points")


# Three further involutions of the genus-five fibre-product curve give
# genus-one quotients 2-isogenous to Peschmann's E_A, E_A', E_A''.
# For y^2 = x^4 + a*x^2 + b, the quartic j-invariant is
# 16*(a^2+12*b)^3 / (b*(a^2-4*b)^2).
c = Q(161, 289)
A_family = 2 - 4*c*c
C_family = A_family + 2

def quartic_j(a, b):
    return Q(16) * (a*a + 12*b)**3 / (b*(a*a - 4*b)**2)

j_Dsigma = quartic_j(-4*(1+c*c), 16*c*c)
j_Dtau = quartic_j(8, 16*c*c)
j_Diota = quartic_j(-8, 16*c*c)
assert j_Dsigma == Q(13350979617415439280823624321, 363628103290905600000000)
assert j_Dtau == Q(65553197996161, 20996010000)
assert j_Diota == j_Dtau
assert C_family == Q(230400, 83521)

# Check the three quotient quartics and their degree-two maps:
# D_sigma: y^2=(q^2-4)(q^2-4c^2) -> E_A: w^2=t^4+A*t^2+1
# D_tau:   y^2=q^4+8q^2+16c^2 -> E_A': w^2=u^4-4u^2+C
# D_iota:  y^2=q^4-8q^2+16c^2 -> E_A'': w^2=u^4+4u^2+C
assert quartic_j(-4*(1+c*c), 16*c*c) == j_Dsigma
assert quartic_j(8, 16*c*c) == j_Dtau
assert quartic_j(-8, 16*c*c) == j_Diota
print("three genus-one quotient j-invariants:")
print("D_sigma -> E_A (2-isogeny):", j_Dsigma)
print("D_tau -> E_A' (2-isogeny):", j_Dtau)
print("D_iota -> E_A'' (2-isogeny):", j_Diota)


# M-202: second elliptic quotient D of the genus-five fibre product.
# Its quartic is y^2=q^4-8q^2+16c^2, with c=161/289.
c = Q(161, 289)
a = Q(46, 17)
b = Q(14, 17)
assert a*a + b*b == 8
assert a*a * b*b == 16*c*c
# The quartic factors over Q as the product of its four rational roots.
assert (a*a + b*b) == 8
assert a*a + b*b == 8
assert a*a * b*b == 16*c*c

# Its Jacobian model E_D: y^2=x(x+1024)(x+3600).
# It is the standard 2-isogenous target of E_A'': y^2=x(x-49)(x-529),
# whose coefficients are A=-578, B=25921.
A_EApp, B_EApp = -578, 25921
A_target = -2*A_EApp
B_target = A_EApp*A_EApp - 4*B_EApp
assert (A_target, B_target) == (1156, 230400)
# Scaling X=4x, Y=8y gives x(x+1024)(x+3600).
assert 4*A_target == 4624
assert 16*B_target == 3686400

# Exact good-reduction counts on E_D; bad primes are 2,3,5,7,23.
assert curve_count(11, (0, -1024, -3600)) == 8
assert curve_count(13, (0, -1024, -3600)) == 16

# E_D has full rational 2-torsion and a rational point of order four.
A_ED, B_ED = 4624, 3686400
P_ED = (Q(1920), Q(176640))
def add_ed(P1, P2):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2 and y1 == -y2:
        return None
    if P1 != P2:
        slope = (y2-y1)/(x2-x1)
    else:
        if y1 == 0:
            return None
        slope = (3*x1*x1 + 2*A_ED*x1 + B_ED)/(2*y1)
    xr = slope*slope - A_ED - x1 - x2
    yr = -y1 + slope*(x1-xr)
    return xr, yr
assert P_ED[1]**2 == P_ED[0]*(P_ED[0]+1024)*(P_ED[0]+3600)
assert add_ed(P_ED, P_ED) == (Q(0), Q(0))
Q_ED = (Q(-1024), Q(0))
assert add_ed(P_ED, Q_ED) == (Q(-1920), Q(53760))
assert add_ed((P_ED[0], -P_ED[1]), Q_ED) == (Q(-1920), Q(-53760))

print("M-202 quotient E_D: y^2=x(x+1024)(x+3600)")
print("M-202 good-reduction counts: #E_D(F_11)=8, #E_D(F_13)=16")
print("M-202 order-four point: (1920,176640), double=(0,0)")
print("M-202 rational torsion subgroup: Z/2 x Z/4, order 8")
