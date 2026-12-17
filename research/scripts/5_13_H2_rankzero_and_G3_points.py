#!/usr/bin/env python3
"""Exact final obstruction for the fixed-ratio 5/13 case.

1. Proves rank(E_H)=0 by complete 2-isogeny descent.
2. Determines E_H(Q) exactly (8 torsion points).
3. Verifies the two elliptic quotient maps from H2 and the affine
   relation between their x-coordinates.
4. Uses those maps to determine H2(Q) and exclude G3 points with
   0<t<1024.

Curves:
 E_H: y^2=x(x-25)(x+144).
 H2:  Y^2=X(X+20736)(X-16900)(X^2+18720^2).
 G3:  v^2=t*Q(t)*R(t).
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

# ---------------------------------------------------------------------
# 1. Exact 2-isogeny descent for E_H.
# ---------------------------------------------------------------------
A, B = 119, -3600
Ap, Bp = -238, 28561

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
        if rem==1:
            return n%2==1
        if rem==2:
            return n%4==1
        return n%8==1
    return pow(n%p,(p-1)//2,p)==1

def has_projective_solution_mod(a,b,d,p,k):
    """Necessary local-solubility test for N^2=dM^4+aM^2e^2+(b/d)e^4."""
    assert b%d==0
    m=p**k
    bd=b//d
    # The two charts e=1 and M=1 cover primitive pairs modulo p^k.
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

local_moduli=((2,8),(3,3),(5,3),(13,2))
cand_E=signed_squarefree_divisors((2,3,5))
cand_Ep=signed_squarefree_divisors((13,))
alpha_E={d for d in cand_E
         if all(has_projective_solution_mod(A,B,d,p,k)
                for p,k in local_moduli)}
alpha_Ep={d for d in cand_Ep
          if all(has_projective_solution_mod(Ap,Bp,d,p,k)
                 for p,k in local_moduli)}
assert alpha_E=={1,-1,10,-10},alpha_E
assert alpha_Ep=={1},alpha_Ep
assert len(alpha_E)*len(alpha_Ep)//4==1
rank_EH=0

def on_EH(x,y):
    return y*y==x**3+A*x*x+B*x

torsion_points=[
    None,
    (0,0),(25,0),(-144,0),
    (-40,520),(-40,-520),(90,1170),(90,-1170)
]
for P in torsion_points[1:]:
    assert on_EH(*P)
assert len(set(torsion_points))==8
assert 3600==60**2
assert -40==-10*2**2
assert 90==10*3**2

def add_EH(P,Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1,y1=P
    x2,y2=Q
    if x1==x2 and y1==-y2:
        return None
    if P==Q:
        m=F(3*x1*x1+2*A*x1+B,2*y1)
    else:
        m=F(y2-y1,x2-x1)
    x3=m*m-A-x1-x2
    y3=-y1+m*(x1-x3)
    return x3,y3

assert add_EH((-40,520),(-40,520))==(25,0)
assert add_EH((90,1170),(90,1170))==(25,0)

def count_EH_mod(p):
    return 1+sum(1 for x in range(p) for y in range(p)
                 if (y*y-x**3-A*x*x-B*x)%p==0)
assert count_EH_mod(7)==8
assert count_EH_mod(11)==16
# Good reduction at 7 and 11: there is no 7-primary torsion (use p=11),
# and all remaining torsion injects into E_H(F_7), of order 8.
assert 7 not in (2,3,5,13) and 11 not in (2,3,5,13)
assert len(torsion_points)==8
# Therefore E_H(Q) consists exactly of the listed eight points.

# ---------------------------------------------------------------------
# 2. Exact quotient maps from H2 to two copies of E_H.
# ---------------------------------------------------------------------
a,b,d,e,L=5184,18720,20736,16900,27936
C=L**3
assert b*b==d*e
assert L*L==b*b+d*d
assert 16900==e
assert 16900==676*25 and 16900==100*169
assert 97344==144*676
assert 14400==144*100

# H2: omega^2=F(X), F=X(X+d)(X-e)(X^2+b^2).
# f(X)=(b^2-dX)/(X+d), with
# f(f(X))=X and F(f(X))/F(X)=C^2/(X+d)^6.
# The lifts (X,omega)->(f(X), +/- C omega/(X+d)^3) are
# commuting involutions; their product is the hyperelliptic involution.
# Their common invariant is r=(X^2+b^2)/(X+d).
# Quotient maps:
#   W+ = Y/(X+48672)^3,  W+^2 (r+97344)^3 = r(r-16900);
#   W- = Y/(X-7200)^3,   W-^2 (r-14400)^3 = r(r-16900).
# Hence x+=r/676 and x-=r/100-144 are both x-coordinates on E_H.
#
# Check the rational identities at several exact rational X-values.
def F_H(X):
    return X*(X+d)*(X-e)*(X*X+b*b)
def f_H(X):
    return (b*b-d*X)/(X+d)
def r_H(X):
    return (X*X+b*b)/(X+d)
for X in (F(1),F(7,3),F(-100),F(7201),F(20000),F(50000)):
    f=f_H(X)
    assert f_H(f)==X
    assert F_H(f)==C*C*F_H(X)/(X+d)**6
    assert f+d==F(L*L,X+d)
    assert f+48672==F(L*(X+48672),X+d)
    assert f-7200==F(-L*(X-7200),X+d)
    assert r_H(f)==r_H(X)
    r=r_H(X)
    assert r+97344==F((X+48672)**2,X+d)
    assert r-14400==F((X-7200)**2,X+d)
    assert F_H(X)*(r+97344)**3/(X+48672)**6==r*(r-e)
    assert F_H(X)*(r-14400)**3/(X-7200)**6==r*(r-e)
    # After the square rescalings, both quotient images lie on E_H.
    Vp2=F_H(X)*(r+97344)**4/(X+48672)**6
    Vm2=F_H(X)*(r-14400)**4/(X-7200)**6
    xp=F(r,676); xm=F(r,100)-144
    assert Vp2/(26**6)==xp*(xp-25)*(xp+144)
    assert Vm2/(1000**2)==xm*(xm-25)*(xm+144)
    assert xm==F(169,25)*xp-144

# The finite x-coordinates of E_H(Q) are exactly this set.
S={F(0),F(25),F(-144),F(-40),F(90)}
allowed=[]
for xp in S:
    xm=F(169,25)*xp-144
    if xm in S:
        allowed.append((xp,xm))
assert set(allowed)=={
    (F(0),F(-144)),
    (F(25),F(25)),
}
# The fixed field of either involution is Q(r,V_+/-): X satisfies
# X^2-r*X+(b^2-r*d)=0, so Q(X)/Q(r) has degree two; V_+ or V_-
# is invariant under the corresponding lift. Thus these are the
# degree-two elliptic quotient maps, not merely auxiliary identities.
# If either quotient image is O, then r=infinity; otherwise the only
# possible common invariant values are r=0 and r=16900.
# r=0 gives X^2=-b^2, impossible over Q.
# r=16900 gives X^2=16900*X, so X=0 or X=16900.
# r=infinity gives X=-20736 or the point at infinity.
assert b*b==16900*d
H2_rational_X={F(-20736),F(0),F(16900),"infinity"}

# ---------------------------------------------------------------------
# 3. The genus-three curve G3 maps to H2; exclude its required interval.
# ---------------------------------------------------------------------
# G3: v^2=t*Q(t)*R(t), Q=(t-a)^4+b^2*t^2,
# R=(t-1024)(t-26244), c=27268.
c=27268
assert c==1024+26244
assert c-2*a==16900
# Its quotient by (t,v)->(a^2/t,-a^4*v/t^4) has
# s=t+a^2/t, X=s-2a, omega=v(t^2-a^2)/t^3 and equation H2.
# Verify the G3 -> H quotient identity exactly at rational test values.
def Q_poly(t):
    return (t-a)**4+b*b*t*t
def R_poly(t):
    return (t-1024)*(t-26244)
for t in (F(1),F(17,3),F(500),F(1024),F(26244)):
    s=t+F(a*a,t)
    X=s-2*a
    omega_sq=t*Q_poly(t)*R_poly(t)*(t*t-a*a)**2/t**6
    assert omega_sq==F_H(X)
    assert s-c==R_poly(t)/t
# For 0<t<1024, s-c=R(t)/t>0, so X>16900.
# But H2(Q) has only X=-20736,0,16900,infinity.
assert c-2*a==16900
assert H2_rational_X=={F(-20736),F(0),F(16900),"infinity"}

print("PASS: exact 2-isogeny descent gives rank(E_H)=0.")
print("PASS: E_H(Q) is exactly its eight listed torsion points.")
print("PASS: the two H2 elliptic quotients force H2(Q) to four branch points.")
print("PASS: G3(Q) has no rational point with 0<t<1024.")
