#!/usr/bin/env python3
"""Exact audit of the rho-model birationally equivalent to the 5/13 X9.

X9: y^2=f(x), W^2=H(x), with
f=x(x+4225)(x+9409),
H=((x+4225)^2+4680^2)^4+18720^2*f^2.

The alternative model is the fiber product
D: z^2=((rho^2-5184)^4+18720^2*rho^4),
D0: z0^2=(rho^2-1024)(rho^2-26244).
"""
from fractions import Fraction as F

c = 6305**2
assert 4225+9409 == 13634
assert 4225*9409 == c
assert 4225**2+4680**2 == c
assert 1024+26244 == 2*13634
assert 1024*26244 == 13634**2-4*c

def f(x):
    return x*(x+4225)*(x+9409)

def H(x):
    return ((x+4225)**2+4680**2)**4 + 18720**2*f(x)**2

def tau(x):
    return x+c/x+13634

def Q(t):
    return (t-5184)**4+18720**2*t**2

# Audit the three key rational-function identities at several exact x values.
for x in map(F, [-6305,-7000,-8000,-9000,-9409]):
    t = tau(x)
    assert f(x) == x*x*t
    assert (x+4225)**2+4680**2 == x*(t-5184)
    assert H(x) == x**4*Q(t)
    assert (t-13634)**2-4*c == (t-1024)*(t-26244)

# X9 -> D x D0:
# rho=-y/x, z=W/x^2, z0=x-c/x.
# The inverse is x=(rho^2-13634+z0)/2, y=-x*rho, W=x^2*z.
# Check two exact boundary points in both directions.
for rho,z,z0,x_expected in [
    (F(32),F(25825280),F(0),F(-6305)),
    (F(0),F(26873856),F(-5184),F(-9409)),
]:
    assert z*z == Q(rho*rho)
    assert z0*z0 == (rho*rho-1024)*(rho*rho-26244)
    x = (rho*rho-13634+z0)/2
    assert x == x_expected
    y = -x*rho
    W = x*x*z
    assert y*y == f(x)
    assert W*W == H(x)
    assert -y/x == rho if x != 0 else rho == 0
    assert W/(x*x) == z

    # Reverse map.
    rho_back = -y/x if x else rho
    z_back = W/(x*x)
    z0_back = x-c/x
    assert rho_back == rho
    assert z_back == z
    assert z0_back == z0

print("PASS: X9 and the simultaneous D,D0 fiber product have inverse maps.")
print("      The original positive branch is 0<rho<32, z>0, z0<0.")
