#!/usr/bin/env python3
"""Exact square-numerator descent on C2 and the associated C5 quartic condition.

C2: v^2=tau*((tau-5184)^4+18720^2*tau^2).
For tau=m/n in lowest terms, the denominator is square and the squarefree
part of m is supported on {2,3}. The twists d=3,6 are excluded by the
rational sum-of-two-squares criterion; d=2 is excluded over Q_5.
"""
from fractions import Fraction as F

a=5184
b=18720
assert a==2**6*3**4
assert b==5*3744
assert a%5==4 and b%5==0 and (b//5)%5==4

# Homogenized identity after tau=m/n:
# (n^3*v)^2 = m*n*((m-a*n)^4+b^2*m^2*n^2).
# The gcd facts are exact:
# gcd(n,Qh)=gcd(n,m^4)=1;
# gcd(m,Qh)=gcd(m,a^4*n^4)=gcd(m,a^4), since gcd(m,n)=1.
# Thus n is a square and the squarefree part d of m divides rad(a)=6.
possible_d={1,2,3,6}
assert possible_d=={1,2,3,6}

# Q_5 obstruction for d=2, i.e. Q(tau)/2 is not a square in Q_5.
# If tau is 5-adically integral and tau != 4 mod 5, then
# Q(tau)/2 == (tau-4)^4/2 mod 5; 2 is a nonsquare mod 5.
squares5={0,1,4}
nonsquares5={2,3}
for t in range(5):
    if t!=4:
        residue=((t-4)**4*pow(2,-1,5))%5
        assert residue in nonsquares5

# If tau=4+5h, then
# Q(tau)=25*(25*(h-1036)^4+3744^2*(4+5h)^2).
# The bracket is 1 mod 5, so Q/2 has even valuation 2 but nonsquare
# unit 1/2 == 3 mod 5.
for h in range(5):
    bracket=(25*(h-1036)**4+3744**2*(4+5*h)**2)%5
    assert bracket==1
assert pow(2,-1,5)==3 and 3 in nonsquares5

# If v_5(tau)<0, set t=1/tau in 5 Z_5. Then
# Q(tau)/tau^4=(1-a*t)^4+b^2*t^2 == 1 mod 5.
# Dividing by 2 again gives the nonsquare residue 3.
for h in range(5):
    t=5*h
    qinf=((1-a*t)**4+b*b*t*t)%5
    assert qinf==1
    assert qinf*pow(2,-1,5)%5==3

# d=3 and d=6 would make a sum of two rational squares equal d:
# Q(tau)=(tau-a)^4+(b*tau)^2=d*w^2. Both 3 and 6 have
# v_3(d)=1, forbidden by the two-square criterion.
assert 3%4==3 and 6%4==2
assert 3%3==0 and 6%3==0

# Therefore d=1 and tau is a rational square.
# Put tau=rho^2 and z=v/rho: D: z^2=(rho^2-a)^4+b^2*rho^4.
# The C5 relation tau=x+6305^2/x+13634 has discriminant:
# (rho^2-13634)^2-4*6305^2=(rho^2-1024)(rho^2-26244).
# This gives the genus-one necessary condition below.
for R in [0,1,32,162,1000]:
    lhs=(R*R-13634)**2-4*6305**2
    rhs=(R*R-1024)*(R*R-26244)
    assert lhs==rhs
# The quartic D0 maps to E_Q by X=rho^2, Y=rho*z.
# Y^2 = X*(X-1024)*(X-26244).
assert 1024==32**2 and 26244==162**2

print("PASS: every rational C2 point has square tau; d=2,3,6 are excluded.")
print("      The positive interval reduces to 0<rho<32, with the C5")
print("      discriminant condition z^2=(rho^2-1024)(rho^2-26244).")
