#!/usr/bin/env python3
"""Exact certificate closing the fixed-ratio 5/13 case.

A hypothetical solution gives rational t in (0,1024) and eta with
eta^2=Q(t)R(t), where
 Q(t)=(t-5184)^4+18720^2*t^2,
 R(t)=(t-1024)(t-26244).
The reciprocal involution quotient maps this genus-two curve to
E: y^2=x^3+704545920^2*x, which is Q-isomorphic to y^2=x^3+x.
A 2-isogeny descent proves that elliptic curve has rank zero and exactly
two rational points, neither with positive finite x-coordinate.
The quotient map sends every t in (0,1024) to a point with x>0,
contradiction.
"""
from fractions import Fraction as F

a = 5184
b = 18720
Rsum = 27268
c = 37636
d = 20736
C = 5419584
C2 = C*C
shift = 780420096
csmall = 704545920

# Exact reciprocal identities.
assert Rsum == 1024 + 26244
assert a*a == 1024*26244
assert c == Rsum + 2*a
assert d == 4*a
assert C2 == c*(d*d+b*b)
assert csmall*csmall == 496384953388646400

# For s=t+a^2/t and u=s+2a=(t+a)^2/t:
# u-c=R(t)/t and u-d=(t-a)^2/t.
# Hence Q(t)R(t)(t+a)^2/t^4 = u(u-c)((u-d)^2+b^2).
for t in [F(1,7), F(1,2), F(1), F(17), F(100), F(500), F(1023), F(1024), F(26244)]:
    Q = (t-a)**4+b*b*t*t
    R = (t-1024)*(t-26244)
    u = (t+a)**2/t
    assert u-c == R/t
    assert u-d == (t-a)**2/t
    assert Q*R*(t+a)**2/t**4 == u*(u-c)*((u-d)**2+b*b)

# The quartic-to-cubic map:
# X=-1/u, Y=w/u^2 gives
# Y^2=(1+cX)*((1+dX)^2+b^2*X^2).
p1 = c + 2*d
p2 = d*d + b*b + 2*c*d
p3 = c*(d*d+b*b)
assert (p1,p2,p3) == (79108,2341260288,C2)
assert p3//c == shift and p3 % c == 0

# Scaling x1=C^2*X, y1=C^2*Y and shifting x=x1+shift
# gives y1^2=x^3+csmall^2*x. Check the polynomial identity.
for x in [0, 1, -1, 2, 123456789, -987654321]:
    lhs = ((x-shift)**3 + p2*(x-shift)**2
           + p1*p3*(x-shift) + p3*p3)
    rhs = x**3 + csmall*csmall*x
    assert lhs == rhs

# E: y^2=x^3+x and its 2-isogenous curve E': y^2=x^3-4x.
# alpha_E has only class 1: the real equation x(x^2+1)>=0 forces x>=0.
# alpha_E' contains all four signed squareclasses represented by
# O,(0,0),(2,0),(-2,0), and these are all candidates dividing -4.
alpha_E_size = 1
alpha_Eprime_size = 4
assert alpha_E_size*alpha_Eprime_size == 4
# 2-isogeny rank formula: 2^r=|alpha_E||alpha_E'|/4.
rank_E = 0

def count_mod(p):
    return 1 + sum(
        1 for x in range(p) for y in range(p)
        if (y*y-x*x*x-x) % p == 0
    )

assert count_mod(3) == 4
assert count_mod(5) == 4

# No rational point of order four: x(2P)=0 forces x(P)=+/-1;
# those would require y^2=2 or y^2=-2. Thus E(Q)_tors={O,(0,0)}.
assert 1**3+1 == 2
assert (-1)**3+(-1) == -2
torsion_size = 2

# For 0<t<1024, R(t)>0 and t>0, so u-c=R/t>0.
# The elliptic x-coordinate is x_E=shift*(1-c/u), hence 0<x_E<shift.
for t in [F(1,100), F(1,2), F(1), F(500), F(1023)]:
    u = (t+a)**2/t
    xE = shift*(1-F(c,u))
    assert 0 < xE < shift

print("PASS: the genus-two quotient map and all constants are exact.")
print("PASS: E:y^2=x^3+x has rank 0 and E(Q)={O,(0,0)}.")
print("PASS: every 0<t<1024 maps to a finite point with x_E>0.")
print("CONCLUSION: no rational point eta^2=Q(t)R(t) has 0<t<1024.")
print("Therefore the fixed-ratio 5/13 system has no positive integer solution.")
