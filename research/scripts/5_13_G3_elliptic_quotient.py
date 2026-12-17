#!/usr/bin/env python3
"""Exact rank-one 2-isogeny descent and non-torsion certificate for E3.

G3: v^2=t*Q(t)*R(t), where
Q(t)=(t-5184)^4+18720^2*t^2 and R(t)=(t-1024)(t-26244).
Its reciprocal involution quotient is
E3: y^2=x^3+33800*x^2+636048400*x.
"""
from itertools import product
from math import gcd, isqrt, prod

A, B = 33800, 636048400
Ap, Bp = -2*A, A*A-4*B
P = (624260,506797200)
assert P[1]**2 == P[0]**3+A*P[0]**2+B*P[0]
assert (Ap,Bp)==(-67600,-1401753600)

# Quotient identities:
# s=t+5184^2/t, w=v/t^2 gives
# w^2=(s-27268)((s-10368)^2+18720^2).
# With X=s-10368 and x=X-16900:
# y^2=x((x+16900)^2+18720^2).
assert 16900 == 27268-2*5184
assert A == 2*16900
assert B == 16900**2+18720**2

def square_mod_pk(n,p,k):
    m=p**k
    n%=m
    if n==0: return True
    v=0
    while n%p==0:
        n//=p
        v+=1
    if v>=k: return True
    if v%2: return False
    if p==2:
        rem=k-v
        if rem==1: return n%2==1
        if rem==2: return n%4==1
        return n%8==1
    return pow(n%p,(p-1)//2,p)==1

def has_projective_solution_mod(a,b,d,p,k):
    assert b%d==0
    m=p**k
    bd=b//d
    for M in range(m):
        if square_mod_pk(d*M**4+a*M*M+bd,p,k):
            return True
    for e in range(m):
        if square_mod_pk(d+a*e*e+bd*e**4,p,k):
            return True
    return False

def signed_squarefree_divisors(primes):
    return [sgn*prod(q for q,bit in zip(primes,bits) if bit)
            for bits in product((0,1),repeat=len(primes))
            for sgn in (1,-1)]

# E3: B=2^4*5^2*13^2*97^2; bad primes also include 3.
cand_E=signed_squarefree_divisors((2,5,13,97))
surv_E={d for d in cand_E
        if all(has_projective_solution_mod(A,B,d,p,k)
               for p,k in ((2,12),(3,3),(5,3),(13,3),(97,1)))}
assert surv_E=={1,65}

# E3': B'=-2^12*3^4*5^2*13^2.
cand_Ep=signed_squarefree_divisors((2,3,5,13))
surv_Ep={d for d in cand_Ep
         if all(has_projective_solution_mod(Ap,Bp,d,p,k)
                for p,k in ((2,12),(3,3),(5,3),(13,3),(97,1)))}
assert surv_Ep=={1,-1,65,-65}

# Global representatives:
# E3 image classes 1 and 65 are O and P.
assert 624260 == 65*(98**2)
# E3' classes 1,-1,65,-65 are represented by
# O,(0,0),(84240,0),(-16640,0), respectively.
for x in (0,84240,-16640):
    assert x**3+Ap*x*x+Bp*x==0

alpha_size,beta_size=len(surv_E),len(surv_Ep)
assert alpha_size==2 and beta_size==4
assert alpha_size*beta_size//4==2
rank_E3=1

# Independent non-torsion certificate:
def count_mod(p):
    return 1+sum(1 for x in range(p) for y in range(p)
                 if (y*y-x**3-A*x*x-B*x)%p==0)

def add_mod(P,Q,p):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P; x2,y2=Q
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
    P=(P[0]%p,P[1]%p)
    Q=None
    for n in range(1,10*p+20):
        Q=add_mod(Q,P,p)
        if Q is None: return n
    raise AssertionError("order search bound exceeded")

orders={p:count_mod(p) for p in (7,11,17,19)}
assert orders=={7:4,11:8,17:20,19:28}
for omitted in orders:
    vals=[n for p,n in orders.items() if p!=omitted]
    g=vals[0]
    for n in vals[1:]: g=gcd(g,n)
    assert g==4
assert order_mod(P,11)==8

print("PASS: G3 reciprocal quotient is E3.")
print("PASS: Kummer image sizes 2 and 4 give exact rank(E3)=1.")
print(f"PASS: good-reduction orders {orders}; P mod 11 has order 8.")
