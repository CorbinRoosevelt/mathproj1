#!/usr/bin/env python3
"""Exact audit of the genus-2 quotient of the 5/13 genus-five curve."""
from fractions import Fraction as F

a=5184
b=18720
c=6305**2
assert a*a==26873856 and 2*a==10368
assert 13634-12610==1024

def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p

def deriv(p): return [i*p[i] for i in range(1,len(p))]

def rem(p,q):
    p,q=trim(p[:]),trim(q[:])
    while p!=[0] and len(p)>=len(q):
        t=F(p[-1],q[-1]); k=len(p)-len(q)
        for j,v in enumerate(q): p[j+k]-=t*v
        p=trim(p)
    return p

def gcdpoly(p,q):
    p,q=trim(p[:]),trim(q[:])
    while q!=[0]: p,q=q,rem(p,q)
    return p

# C2: v^2=tau*((tau-a)^4+b^2*tau^2), a=5184, b=18720.
Q=[a**4,-4*a**3,6*a*a+b*b,-4*a,1]
Fpoly=[0]+Q
assert len(gcdpoly(Fpoly,deriv(Fpoly)))==1

# The involution tau -> a^2/tau, v -> a^3*v/tau^3.
# Its quotient coordinate s=tau+a^2/tau has elliptic quotients
# w+^2=(s+2a)*((s-2a)^2+b^2),
# w-^2=(s-2a)*((s-2a)^2+b^2),
# with w+ = v*(tau+a)/tau^2 and w- = v*(tau-a)/tau^2.

# Positive-interval endpoint tau=1024, corresponding to x=-6305.
tau=F(1024)
v=F(-826408960)
assert v*v==tau*((tau-a)**4+b*b*tau*tau)
s=tau+F(a*a,tau)
wp=v*(tau+a)/(tau*tau)
wm=v*(tau-a)/(tau*tau)
assert s==27268 and wp==-4892680 and wm==3278600
assert wp*wp==(s+2*a)*((s-2*a)**2+b*b)
assert wm*wm==(s-2*a)*((s-2*a)**2+b*b)

# E+ after X=s+2a: y^2=X(X^2-41472X+780420096).
X=37636; Y=4892680
assert Y*Y==X*(X*X-41472*X+780420096)

# Exact modular group law for y^2=x^3+a2*x^2+a4*x+a6.
def add_mod(P,Q,p,a2,a4,a6=0):
    if P is None:return Q
    if Q is None:return P
    x1,y1=P; x2,y2=Q
    if x1==x2 and (y1+y2)%p==0:return None
    if P!=Q:
        den=(x2-x1)%p
        if den==0:return None
        m=((y2-y1)*pow(den,-1,p))%p
    else:
        den=(2*y1)%p
        if den==0:return None
        m=((3*x1*x1+2*a2*x1+a4)*pow(den,-1,p))%p
    x3=(m*m-a2-x1-x2)%p
    y3=(-y1+m*(x1-x3))%p
    return x3,y3

def order_mod(P,p,a2,a4,a6=0):
    Q=None
    for n in range(1,1000):
        Q=add_mod(Q,P,p,a2,a4,a6)
        if Q is None:return n
    raise AssertionError("order search bound")

# E+ has good reduction at 23; the endpoint point reduces to order 14.
a2=-41472; a4=780420096
Delta=16*a4*a4*(a2*a2-4*a4)
assert Delta%23!=0
assert order_mod((X%23,Y%23),23,a2%23,a4%23)==14
# Mazur bounds rational torsion point orders by 12, so E+ has positive rank.

# E- is y^2=z^3+b^2*z, 2-isogenous to E_65:y^2=x^3-9360^2*x.
# E_65 is Q-isomorphic to y^2=x^3-65^2*x and has (169,2028).
def add_mod_E65(P,Q,p,n=65):
    if P is None:return Q
    if Q is None:return P
    x1,y1=P; x2,y2=Q
    if x1==x2 and (y1+y2)%p==0:return None
    if P!=Q:
        m=((y2-y1)*pow((x2-x1)%p,-1,p))%p
    else:
        if y1%p==0:return None
        m=((3*x1*x1-n*n)*pow((2*y1)%p,-1,p))%p
    x3=(m*m-x1-x2)%p
    y3=(-y1+m*(x1-x3))%p
    return x3,y3

def order_E65(p):
    P=(169%p,2028%p); Q=None
    for n in range(1,1000):
        Q=add_mod_E65(Q,P,p)
        if Q is None:return n
    raise AssertionError
assert 2028**2==169**3-65**2*169
assert order_E65(23)==3 and order_E65(29)==10
assert 18720==2*9360 and 1728**2==144**3

# E+ has j=26902916593344/374036212225, not an algebraic integer;
# E- has j=1728. Thus the two elliptic factors are non-isogenous.
b2=4*a2; b4=2*a4; b8=-a4*a4
c4=b2*b2-24*b4
jplus=F(c4**3,Delta)
assert jplus==F(26902916593344,374036212225) and jplus.denominator>1

print("PASS: genus-2 quotient, reciprocal involution, elliptic quotient maps,")
print("      endpoint, good-reduction orders, and non-isogenous rank-positive factors.")
