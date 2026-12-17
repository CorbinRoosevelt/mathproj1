#!/usr/bin/env python3
"""Corrected elliptic quotient audit for the 5/13 genus-two curve.

The quotient elliptic curve is NOT y^2=x^3+x. Its correct Q-isomorphism
class is E_130: y^2=x^3+130^2*x, of exact rank 2. Thus the earlier
rank-zero obstruction is withdrawn; this file records the corrected map,
rank calculation, and a rational quotient point that does not lift to G.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

a, b = 5184, 18720
c, d = 37636, 20736
C = 5419584
C2 = C*C
big_twist = 704545920
scale = 2328
assert C == scale*scale
assert big_twist == 130*scale*scale
assert C2 == c*(d*d+b*b)
assert big_twist*big_twist == 130**2*scale**4

# Exact reciprocal quotient identity.
for t in [F(1,7),F(1,2),F(1),F(17),F(100),F(500),F(1023),F(1024),F(26244)]:
    Q = (t-a)**4+b*b*t*t
    R = (t-1024)*(t-26244)
    u = (t+a)**2/t
    assert u-c == R/t
    assert u-d == (t-a)**2/t
    assert Q*R*(t+a)**2/t**4 == u*(u-c)*((u-d)**2+b*b)

# Quartic-to-cubic and scaling:
# X=-1/u, Y=w/u^2 gives
# Y^2=(1+cX)*((1+dX)^2+b^2X^2).
p1 = c+2*d
p2 = d*d+b*b+2*c*d
p3 = c*(d*d+b*b)
assert (p1,p2,p3)==(79108,2341260288,C2)
assert p3//c==780420096 and p3%c==0
# After x1=C^2 X, y1=C^2 Y and x=x1+780420096:
# y1^2=x^3+big_twist^2*x.
for x in [0,1,-1,2,123456789,-987654321]:
    lhs=((x-780420096)**3+p2*(x-780420096)**2
         +p1*p3*(x-780420096)+p3*p3)
    assert lhs==x**3+big_twist**2*x

# The further Q-isomorphism is x=scale^2*X, y=scale^3*Y,
# giving E_130: Y^2=X^3+130^2*X.
# Its x-coordinate is X=144*(1-37636/u), not the x-coordinate
# of the rank-zero curve y^2=x^3+x.
assert 780420096//(scale*scale)==144
assert 780420096%(scale*scale)==0

# Standard 2-isogeny quartic covering tests.
def square_mod_pk(n,p,k):
    m=p**k
    n%=m
    if n==0:
        return True
    v=0
    while n%p==0:
        n//=p
        v+=1
    if v>=k:
        return True
    if v%2:
        return False
    if p==2:
        rem=k-v
        if rem==1: return n%2==1
        if rem==2: return n%4==1
        return n%8==1
    return pow(n%p,(p-1)//2,p)==1

def has_projective_solution_mod(A,B,D,p,k):
    assert B%D==0
    m=p**k
    bd=B//D
    for M in range(m):
        if square_mod_pk(D*M**4+A*M*M+bd,p,k):
            return True
    for e in range(m):
        if square_mod_pk(D+A*e*e+bd*e**4,p,k):
            return True
    return False

def signed_divisors(primes):
    return [sgn*prod(q for q,bit in zip(primes,bits) if bit)
            for bits in product((0,1),repeat=len(primes))
            for sgn in (1,-1)]

# E_130: y^2=x^3+A*x^2+B*x, A=0, B=130^2.
A, B = 0, 130**2
Ap, Bp = -2*A, A*A-4*B
assert (Ap,Bp)==(0,-67600)

# Real points on E_130 have x>=0, so only positive squareclasses occur.
cand_E = [d for d in signed_divisors((2,5,13)) if d>0]
surv_E = {d for d in cand_E
          if has_projective_solution_mod(A,B,d,5,3)}
assert surv_E == {1,10,26,65}

# The dual image has the four classes represented by its rational
# 2-torsion; modulo 2^8 every other candidate is obstructed.
cand_Ep = signed_divisors((2,5,13))
surv_Ep = {d for d in cand_Ep
           if has_projective_solution_mod(Ap,Bp,d,2,8)}
assert surv_Ep == {1,-1,65,-65}

# Global representatives for alpha_E:
# d=26 is the point (26,676); d=10 and d=65 have the displayed quartic
# covering solutions. d=65 is also the product of classes 10 and 26.
assert 676**2 == 26**3+130**2*26
assert 122770**2 == 10*197**4+(130**2//10)*9**4
assert 44785**2 == 65*73**4+(130**2//65)*28**4
# Dual representatives: O,(0,0),(260,0),(-260,0).
for x in [0,260,-260]:
    assert x**3-67600*x == 0

alpha_size, beta_size = len(surv_E), len(surv_Ep)
assert alpha_size==4 and beta_size==4
assert alpha_size*beta_size//4 == 4
rank_E130 = 2

# The interval 0<t<1024 maps to 0<X<144 on E_130.
for t in [F(1,100),F(1,2),F(1),F(500),F(1023)]:
    u=(t+a)**2/t
    X=144*(1-F(c,u))
    assert 0<X<144

# The rational point (26,676) lies in that x-interval but does not lift
# to a rational t on G: s=u-2a has nonsquare s^2-4a^2.
u=F(c*72,59)
s=u-2*a
disc=s*s-4*a*a
assert disc==F(4027748115456,3481)
assert isqrt(disc.numerator)**2 != disc.numerator
assert isqrt(disc.denominator)**2 == disc.denominator

print("PASS: reciprocal quotient map and all constants.")
print("PASS: quotient elliptic curve is E_130: y^2=x^3+130^2*x.")
print("PASS: 2-isogeny image sizes 4 and 4 give rank(E_130)=2.")
print("PASS: the interval maps to 0<x<144; the quotient alone does not obstruct it.")
print("PASS: (26,676) is a rational quotient point but fails the rational-t lift.")
