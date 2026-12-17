#!/usr/bin/env python3
"""Exact standard-library audit of the 5/13 full-cover maps to E0.

Checks all four (d,e) pairs and all four case/sign combinations, including
the inverse formulas, the common E0 model, the positivity interval, and the
universal genus-3/genus-5 pullback polynomials.
"""
from fractions import Fraction as F
from itertools import product

PAIRS=((1,65),(5,13),(13,5),(65,1))
CASES=("I+","II+","I-","II-")

def sqr(q):
    q=F(q)
    def isqrt(n):
        x=int(n**0.5)
        while (x+1)**2<=n: x+=1
        while x*x>n: x-=1
        return x
    assert q>=0
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    assert a*a==q.numerator and b*b==q.denominator
    return F(a,b)

def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def add(a,b):
    n=max(len(a),len(b))
    return trim([(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(n)])
def sc(c,a): return trim([F(c)*v for v in a])
def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): z[i+j]+=x*y
    return trim(z)
def sub(a,b): return add(a,sc(-1,b))
def divrem(a,b):
    a,b=trim(a),trim(b)
    while a!=[0] and len(a)>=len(b):
        c=a[-1]/b[-1]; k=len(a)-len(b)
        for j,v in enumerate(b): a[j+k]-=c*v
        a=trim(a)
    return a
def pgcd(a,b):
    a,b=trim(a),trim(b)
    while b!=[0]: a,b=b,divrem(a,b)
    return sc(1/a[-1],a)

q=[F(0),F(1)]

def params(d,e,case):
    A,B=F(65*e,d),F(65*d,e)
    ra,rb=sqr(A),sqr(B)
    if case=="I+": r,s,b,g=ra,F(8),F(81),B
    elif case=="II+": r,s,b,g=ra,F(72),F(1),B
    elif case=="I-": r,s,b,g=rb,F(9),F(64),A
    else: r,s,b,g=rb,F(1),F(5184),A
    g0=sqr(g); c=b/g
    lam=F(4225)*s/r; mu=F(65)*lam/r
    q1=-c*s/r; q3=r/s; D=r*s
    return A,B,r,s,b,g,g0,c,lam,mu,q1,q3,D

def verify(d,e,case):
    A,B,r,s,b,g,g0,c,lam,mu,q1,q3,D=params(d,e,case)
    assert A*B==4225 and c*s*s/(r*r)==F(5184,4225)
    assert q1/q3==F(-5184,4225) and mu*mu*D==lam**3
    assert lam*q1-4225==-9409 and lam*q3-4225==0
    qend=-F(32)*r/(65*s)
    assert lam*qend-4225==-6305 and q1<qend<0<q3
    den=[c,F(0),F(1)]
    xn=[r*c,-2*c*s,-r]
    yn=[-c*s,-2*r,s]
    cubic=sc(D,mul(q,mul([-q1,F(1)],[-q3,F(1)])))
    assert sub(mul(xn,xn),sc(r*r,mul(den,den)))==sc(4*c,cubic)
    assert sub(sc(s*s,mul(den,den)),mul(yn,yn))==sc(4,cubic)
    lhs=sc(mu*mu,cubic)
    rhs=mul([F(-4225),lam],mul([F(0),lam],[F(5184),lam]))
    assert lhs==rhs
    # Extra Pythagorean quartic z^2=alpha*t^4+beta, in the E0-map t.
    if case=="I+": at,bt=F(81*d*d),F(64*e*e)
    elif case=="II+": at,bt=F(d*d),F(5184*e*e)
    elif case=="I-": at,bt=F(64*e*e),F(81*d*d)
    else: at,bt=F(5184*e*e),F(d*d)
    assert sqr(at)*(F(130)*s/g0)**2/sqr(bt)==18720

for (d,e),case in product(PAIRS,CASES):
    verify(d,e,case)

# E0 roots in the order (-9409,-4225,0).  Translation by (-9409,0)
# gives Kummer squareclasses [x+9409] and [-x(x+9409)].
assert F(5184*9409)==F((72*97)**2)

# Universal pullback: H(x)=D(x)^4+18720^2 f(x)^2=F1(x)F2(x).
Dx=[F(39753025),F(8450),F(1)]
fx=[F(0),F(39753025),F(13634),F(1)]
H=add(mul(mul(Dx,Dx),mul(Dx,Dx)),sc(18720**2,mul(fx,fx)))
F1=[F(63212119866025),F(39275988700),F(27426750),F(9100),F(1)]
F2=[F(39507574916265625),F(9043813187500),F(685668750),F(24700),F(1)]
assert H==mul(F1,F2)
def deriv(a): return [F(i)*a[i] for i in range(1,len(a))]
assert pgcd(H,deriv(H))==[F(1)]
assert pgcd(fx,H)==[F(1)]
fH=mul(fx,H)
assert len(H)-1==8 and len(fH)-1==11
assert pgcd(fH,deriv(fH))==[F(1)]

print("PASS: all 16 maps to E0, inverse identities, Kummer functions,")
print("      positivity interval, E65 quartic coefficient, and H8/C5 models.")
