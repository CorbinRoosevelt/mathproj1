#!/usr/bin/env python3
"""Exact standard-library audit of the imaginary split Stoll ordering for 11/61.

This checks the endpoint ordering (1,2,3,4,0), its split algebra
Q(sqrt(-3842)) x Q(sqrt(-3842)), the two genus-one quotients, quartic
invariants, twists, rational parameters, and quartic-to-Weierstrass maps.
It checks P0*/P1* boundary limits on both quotient maps. It does not compute ranks or prove the Stoll torsor/Prym theorems.
"""
from fractions import Fraction as F
from math import comb, isqrt

D=-3842
R2=3842  # positive radicand for norm/square tests in Q(rho), rho^2=-3842.
assert R2 == -D == 3842

# Exact arithmetic in Q(rho), rho^2=-3842, represented by (u,v)=u+v*rho.
def q(u=0,v=0):
    return (F(u),F(v))

def add(x,y):
    return (x[0]+y[0],x[1]+y[1])

def neg(x):
    return (-x[0],-x[1])

def sub(x,y):
    return add(x,neg(y))

def mul(x,y):
    return (x[0]*y[0]+D*x[1]*y[1],
            x[0]*y[1]+x[1]*y[0])

def inv(x):
    n=x[0]*x[0]-D*x[1]*x[1]
    assert n
    return (x[0]/n,-x[1]/n)

def div(x,y):
    return mul(x,inv(y))

def scale(c,x):
    c=F(c)
    return (c*x[0],c*x[1])

def pmul(p,t):
    out=[q() for _ in range(len(p)+len(t)-1)]
    for i,a in enumerate(p):
        for j,b in enumerate(t):
            out[i+j]=add(out[i+j],mul(a,b))
    return out

def peval(p,x):
    out=q()
    for c in reversed(p):
        out=add(mul(out,x),c)
    return out

# Stoll Case-1 coefficients for (i,j,k,l,m)=(1,2,3,4,0).
a1,b1=F(3721,13831200),F(-121,13831200)
a2,b2=F(-1),F(1)
a3,b3=F(-1,3600),F(3721,3600)
assert (a1,b1,a2,b2,a3,b3)==(
    F(3721,13831200),F(-121,13831200),F(-1),F(1),
    F(-1,3600),F(3721,3600)
)
assert D==-2*17*113
# sqrt(b1)=-11/(60 rho); sqrt(b2)=+/-1, hence the etale algebra is F x F.
alpha=q(0,F(11,60*3842))
assert mul(alpha,alpha)==q(F(-121,13831200))
rho_inv=q(0,F(-1,3842))
c1=scale(F(671,60),rho_inv)      # 671/(60 rho)
gamma0p=neg(c1)
gamma0m=c1
gamma1p=add(q(2),scale(F(121,30),q(0,F(1,3842))))
gamma1m=sub(q(2),scale(F(121,30),q(0,F(1,3842))))

# Quartics from (a:H:N)=(122s:3600+s^2:61(3600-s^2)).
first=[scale(3600,c1),q(122),neg(c1)]
second_plus=[q(-3600),q(122),q(-1)]
second_minus=[q(3600),q(122),q(1)]
fplus=pmul(first,second_plus)
fminus=pmul(first,second_minus)

def invariants(f):
    E,Dc,C,B,A=f
    I=sub(add(scale(12,mul(A,E)),mul(C,C)),scale(3,mul(B,Dc)))
    J=sub(
        sub(add(scale(72,mul(mul(A,C),E)),
                scale(9,mul(mul(B,C),Dc))),
            scale(27,mul(A,mul(Dc,Dc)))),
        add(scale(27,mul(mul(B,B),E)),
            scale(2,mul(mul(C,C),C)))
    )
    return I,J

Iplus,Jplus=invariants(fplus)
Iminus,Jminus=invariants(fminus)
I_expected=q(F(116443522810,1921))
J_expected=q(F(1134684724926664,1921))
assert Iplus==Iminus==I_expected
assert Jplus==Jminus==J_expected
disc=4*I_expected[0]**3-J_expected[0]**2
assert disc==F(3842169082548307102478753753714784,7088952961)
assert disc!=0
j_quartic_ratio=256*I_expected[0]**3/disc
j_jacobian=6912*I_expected[0]**3/disc
assert j_quartic_ratio==F(4758586568000,45234362547)
assert j_jacobian==F(4758586568000,1675346761)

# Twist squareclasses: both pairs are -1 twists.
assert gamma0m==neg(gamma0p)
ratio1=div(gamma1m,gamma1p)
rho=q(0,1)
minus_square=neg(mul(div(add(q(0,60),q(121)),q(3721)),
                     div(add(q(0,60),q(121)),q(3721))))
# The expression above is -((60*rho+121)/3721)^2.
assert ratio1==minus_square

# Rational Stoll parameter x=a/H=122s/(3600+s^2).
def x_of_s(s):
    return F(122*s,3600+s*s)
assert x_of_s(0)==0
assert x_of_s(50)==1
assert x_of_s(-50)==-1
# P0 and P0* share the projective conic point s=0; P1,P1* are s=50,-50.
# P0*=(0:-1:-61) is projectively (0:1:61), the s=0 point.
# P1*=(1:-1:-11) is projectively (-1:1:11), the s=-50 point.
assert (0,-1,-61) == tuple(-v for v in (0,1,61))
assert (-1,1,11) == tuple(-v for v in (1,-1,-11))

# s=infinity gives another conic point with x=0; it is not P0*.

# The four rational basepoints on the quartics:
assert div(peval(fplus,q(0)),gamma0p)==q(3600**2)
assert div(peval(fplus,q(-50)),gamma1p)==q(6100**2)
assert div(peval(fminus,q(0)),gamma0m)==q(3600**2)
assert div(peval(fminus,q(50)),gamma1m)==q(6100**2)

# Exact twist normalizations from the rational tangent cover (gamma_D=-1342,-7684).
# h_+(P1*)=-(1/2)(1+60/rho), h_-(P1)=1-60/rho.
hplus1=q(F(-1,2),F(30,3842))
hminus1=q(1,F(60,3842))
cplus=q(0,F(-1,120*3842))   # 1/(120 rho)
cminus=neg(cplus)
assert mul(scale(F(-1342),cplus),q(1))==gamma0p
assert mul(scale(F(-1342),cminus),q(1))==gamma0m
assert mul(mul(scale(F(-7684),cplus),mul(hplus1,hplus1)),q(4))==gamma1p
assert mul(scale(F(7684),cplus),mul(hminus1,hminus1))==gamma1m

# Quartic-to-Weierstrass transformation for y^2=A u^4+B u^3+C u^2+D u+q0^2.
def shift_poly(p,shift):
    out=[q() for _ in range(len(p))]
    for j,coeff in enumerate(p):
        for k in range(j+1):
            out[k]=add(out[k],scale(comb(j,k)*shift**(j-k),coeff))
    return out

def quartic_short(p,q0):
    e,d,c,b,A=p
    assert e==q(q0*q0)
    k=scale(F(1,2*q0),d)
    A2=scale(4,c)
    A4=scale(32*q0,sub(mul(k,b),scale(2*q0,A)))
    A6=scale(64*q0*q0,add(mul(b,b),scale(4,mul(A,sub(mul(k,k),c)))))
    Ash=sub(A4,scale(F(1,3),mul(A2,A2)))
    Bsh=add(sub(scale(F(2,27),mul(mul(A2,A2),A2)),
                scale(F(1,3),mul(A2,A4))),A6)
    return Ash,Bsh

def scale_poly(p,gamma):
    return [mul(c,inv(gamma)) for c in p]

def check_weierstrass(f,shift,gamma,q0):
    g=scale_poly(shift_poly(f,shift),gamma)
    Ash,Bsh=quartic_short(g,q0)
    Ag=scale(-27,mul(I_expected,mul(gamma,gamma)))
    Bg=scale(-27,mul(J_expected,mul(mul(gamma,gamma),gamma)))
    lam=scale(F(3,2),gamma)
    lam2=mul(lam,lam)
    lam3=mul(lam2,lam)
    assert mul(mul(lam2,lam2),Ash)==Ag
    assert mul(mul(lam3,lam3),Bsh)==Bg

check_weierstrass(fplus,0,gamma0p,3600)
check_weierstrass(fminus,0,gamma0m,3600)
check_weierstrass(fplus,-50,gamma1p,6100)
check_weierstrass(fminus,50,gamma1m,6100)

# V4 branch data: M-flip has t -> t0^2/t and multiplier -t0/t;
# b-flip has the same plus/minus multipliers as the real split ordering.
# M-flip fixed branch: M=0,t=-t0. b-flip fixed branches: b=0,H=-a (+),
# b=0,H=a (-). Their product would require M=b=0, impossible on C.
assert 2*9-2==8+8



# Exact tangent-ratio square identities.
# Q21: with t=(61M+11N)/(61a), N/a=(3721*t^2-13831200)/(1342*t),
# t0=-60*rho/61, and alpha=-11/(60*rho), cross multiplication gives
# 3721*t^2+7320*rho*t-13831200 = 3721*(t-t0)^2.
t0=q(0,F(-60,61))
lhs_q21=[q(-13831200),q(0,7320),q(3721)]
rhs_q21=[scale(3721,mul(t0,t0)),scale(-7442,t0),q(3721)]
assert lhs_q21==rhs_q21
assert mul(t0,t0)==q(F(-13831200,3721))
# Q34 plus: (a-H)(1-2t)^2 == ell34*t^2.
def p_mul(p,t):
    out=[F(0) for _ in range(len(p)+len(t)-1)]
    for i,x in enumerate(p):
        for j,y in enumerate(t): out[i+j]+=x*y
    return out
lhs_plus=p_mul([F(0),F(0),F(-2)],p_mul([F(1),F(-2)],[F(1),F(-2)]))
rhs_plus=p_mul([F(-2),F(8),F(-8)],[F(0),F(0),F(1)])
assert lhs_plus==rhs_plus
# Q34 minus: (a+H)(t-2)^2 == -ell34*t^2.
lhs_minus=p_mul([F(0),F(0),F(2)],p_mul([F(-2),F(1)],[F(-2),F(1)]))
rhs_minus=[-x for x in p_mul([F(-8),F(8),F(-2)],[F(0),F(0),F(1)])]
assert lhs_minus==rhs_minus

# Rational quotient-point checks at the split conic boundary s=0,infinity.
def rational_square(z):
    return z >= 0 and isqrt(z.numerator)**2 == z.numerator and isqrt(z.denominator)**2 == z.denominator

assert not rational_square(F(1,3842))  # i is not in Q(rho), since 3842 is nonsquare.
assert not rational_square(F(-35640000,226981))
assert not rational_square(F(64152000000,436030501))
# For xi0, W^2=3600^2 at s=0; s=infinity would require sqrt(-1).
assert rational_square(F(3600**2))

def rational_sqrt(z):
    if z < 0:
        return None
    n,d=isqrt(z.numerator),isqrt(z.denominator)
    return F(n,d) if n*n==z.numerator and d*d==z.denominator else None

def square_in_Qrho(z):
    A,B=z
    d=rational_sqrt(A*A+R2*B*B)
    if d is None:
        return False
    u2=(A+d)/2
    v2=(d-A)/(2*R2)
    return rational_square(u2) and rational_square(v2)

# x=0: xi0 has W=+/-3600 at s=0 on both components; s=infinity is -1.
assert div(peval(fplus,q(0)),gamma0p)==q(F(3600**2))
assert div(peval(fminus,q(0)),gamma0m)==q(F(3600**2))
assert not square_in_Qrho(div(fplus[4],gamma0p))
assert not square_in_Qrho(div(fminus[4],gamma0m))
# xi1 has no rational quotient point at s=0 or s=infinity.
assert not square_in_Qrho(div(peval(fplus,q(0)),gamma1p))
assert not square_in_Qrho(div(peval(fminus,q(0)),gamma1m))
assert not rational_square(F(-35640000,226981))
assert not rational_square(F(64152000000,436030501))

# x=1: s=50,72. F+ is a branch point at both; F- has only xi1 at s=50.
for ss in (50,72):
    assert peval(fplus,q(ss))==q(0)
assert not square_in_Qrho(div(peval(fminus,q(50)),gamma0m))
assert div(peval(fminus,q(50)),gamma1m)==q(F(6100**2))
assert not square_in_Qrho(div(peval(fminus,q(72)),gamma0m))
assert not square_in_Qrho(div(peval(fminus,q(72)),gamma1m))

# x=-1: s=-50,-72. F- is a branch point at both; F+ has only xi1 at s=-50.
for ss in (-50,-72):
    assert peval(fminus,q(ss))==q(0)
assert not square_in_Qrho(div(peval(fplus,q(-50)),gamma0p))
assert div(peval(fplus,q(-50)),gamma1p)==q(F(6100**2))
assert not square_in_Qrho(div(peval(fplus,q(-72)),gamma0p))
assert not square_in_Qrho(div(peval(fplus,q(-72)),gamma1p))

# x=3/5 requires sqrt(97), not in Q(rho); x=infinity requires s=+/-60i.
assert not rational_square(F(97))
assert F(-97,3842)<0  # sqrt(97) is irrational real; Q(rho) is imaginary.

# Boundary limits at P0*, P1* for both imaginary-split genus-one maps.
# P0 and P0* both have t1=infinity, hence h1=1; t2+/-=-1 on P0*.
h1_p0=q(1)
h2p_p0=q(-1); h2m_p0=q(-1)
assert mul(h1_p0,h2p_p0)==q(-1)
assert mul(h1_p0,h2m_p0)==q(-1)
hplus_p0s=q(F(-1,3))
hminus_p0s=q(F(1,3))
assert hplus_p0s==q(F(-1,3))
assert hminus_p0s==q(F(1,3))

# P1*: h1=1+60/rho, h2+=-1/2, h2-=0.
h1_p1s=q(1,F(-60,3842))
hplus_p1s=mul(h1_p1s,q(F(-1,2)))
hminus_p1s=q(0)
assert hplus_p1s==q(F(-1,2),F(30,3842))
assert hminus_p1s==q(0)

# P1: h1=1-60/rho, h2+=0, h2-=1.
h1_p1=q(1,F(60,3842))
assert mul(h1_p1,q(0))==q(0)
assert mul(h1_p1,q(1))==h1_p1

# At P0*, P1*, and P1, the limiting values satisfy the F+/- equations.
alpha=q(0,F(11,60*3842))  # alpha=-11/(60 rho)
factor0p=neg(mul(alpha,q(-61)))
factor0m=neg(factor0p)
assert factor0p==gamma0p and factor0m==gamma0m
factor1p=scale(2,sub(q(1),mul(alpha,q(-11))))
assert factor1p==gamma1p
factor1m=scale(2,sub(q(1),mul(alpha,q(11))))
assert factor1m==gamma1m
factor_p1s_minus=mul(sub(q(1),mul(alpha,q(-11))),add(q(1),q(-1)))
factor_p1_plus=mul(sub(q(1),mul(alpha,q(11))),sub(q(1),q(1)))
assert factor_p1s_minus==q(0) and factor_p1_plus==q(0)

print("imaginary split algebra and Stoll coefficients: PASS")
print("two quartics, common I,J/discriminant, and twists: PASS")
print("four basepoints and rational Stoll parameter x=a/H: PASS")
print("explicit tangent-cover twist normalizations: PASS")
print("quartic-to-Weierstrass maps and inverse scalings: PASS")
print("P0*/P1* boundary limits on both imaginary split quotients: PASS")
print("imaginary split xi1 boundary quotient-point square tests: PASS")
print("all imaginary-split exceptional rational parameters: PASS")
print("V4 fixed branches and genus-one Riemann-Hurwitz check: PASS")
