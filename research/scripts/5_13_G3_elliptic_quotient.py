#!/usr/bin/env python3
"""Exact quotient and non-torsion certificate for the genus-three factor G3.

G3: v^2=t*Q(t)*R(t), where
Q(t)=(t-5184)^4+18720^2*t^2 and R(t)=(t-1024)(t-26244).
Its reciprocal involution has elliptic quotient
E3: y^2=x^3+33800*x^2+636048400*x.
The point (624260,506797200) is non-torsion, certified by reductions.
"""
from fractions import Fraction as F
from math import gcd

a,b,c=5184,18720,27268
A=33800
B=636048400
P=(624260,506797200)
assert P[1]**2==P[0]**3+A*P[0]**2+B*P[0]

# Reciprocal quotient identity:
# s=t+a^2/t, w=v/t^2, and v^2=t Q(t) R(t).
# Then w^2=(s-c)((s-2a)^2+b^2).
# With X=s-2a, x=X-16900, this is
# y^2=x((x+16900)^2+b^2)=x^3+33800x^2+636048400x.
assert 16900==c-2*a
assert 33800==2*16900
assert 636048400==16900**2+b*b

def count_mod(p):
    return 1+sum(
        1 for x in range(p) for y in range(p)
        if (y*y-x**3-A*x*x-B*x)%p==0
    )

def add_mod(P,Q,p):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P
    x2,y2=Q
    if x1==x2 and (y1+y2)%p==0: return None
    if P==Q:
        if y1%p==0: return None
        lam=(3*x1*x1+2*A*x1+B)*pow(2*y1,-1,p)%p
    else:
        lam=(y2-y1)*pow((x2-x1)%p,-1,p)%p
    x3=(lam*lam-A-x1-x2)%p
    y3=(-y1+lam*(x1-x3))%p
    return x3,y3

def order_mod(P,p):
    Q=None
    P=(P[0]%p,P[1]%p)
    for n in range(1,10*p+20):
        Q=add_mod(Q,P,p)
        if Q is None: return n
    raise AssertionError("order bound exceeded")

orders={p:count_mod(p) for p in (7,11,17,19)}
assert orders=={7:4,11:8,17:20,19:28}
for omitted in orders:
    vals=[n for p,n in orders.items() if p!=omitted]
    g=vals[0]
    for n in vals[1:]: g=gcd(g,n)
    assert g==4
assert gcd(*orders.values())==4
assert order_mod(P,11)==8

print("PASS: G3 reciprocal quotient is E3.")
print(f"PASS: good-reduction orders {orders}; P mod 11 has order 8.")
print("PASS: rational torsion order divides 4, so P is non-torsion.")
print("CONSEQUENCE: rank(J(G3)) >= rank(E3) >= 1.")
