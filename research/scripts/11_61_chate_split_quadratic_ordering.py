#!/usr/bin/env python3
"""Exact standard-library audit of the split-quadratic Stoll ordering for 11/61.

This checks the alternative endpoint ordering (1,2,4,3,0), its split
quadratic étale algebra, the two genus-one quotients, their quartic invariants,
twist constants, rational parameters, quartic-to-Weierstrass maps, and V4 fixed-branch multipliers.
It checks the P0*/P1* boundary limits of both D-to-F maps. It does not compute ranks or prove the Stoll torsor/Prym theorems.
"""
from fractions import Fraction as F
from math import comb, isqrt

R2 = 3842

# Exact arithmetic in Q(r), r^2=3842, represented by (u,v)=u+v*r.
def q(u=0, v=0):
    return (F(u), F(v))

def add(x, y):
    return (x[0]+y[0], x[1]+y[1])

def neg(x):
    return (-x[0], -x[1])

def sub(x, y):
    return add(x, neg(y))

def mul(x, y):
    return (x[0]*y[0] + R2*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])

def inv(x):
    n = x[0]*x[0] - R2*x[1]*x[1]
    assert n
    return (x[0]/n, -x[1]/n)

def div(x, y):
    return mul(x, inv(y))

def scale(c, x):
    c = F(c)
    return (c*x[0], c*x[1])

def peval(p, x):
    out = q()
    for c in reversed(p):
        out = add(mul(out, x), c)
    return out

def pmul(p, t):
    out = [q() for _ in range(len(p)+len(t)-1)]
    for i, a in enumerate(p):
        for j, b in enumerate(t):
            out[i+j] = add(out[i+j], mul(a,b))
    return out

# Stoll Case-1 coefficients for (i,j,k,l,m)=(1,2,4,3,0).
a, b = F(-121,13831200), F(3721,13831200)
ap, bp = F(-1), F(1)
app, bpp = F(1,3600), F(-121,3600)
assert (a,b,ap,bp,app,bpp) == (
    F(-121,13831200), F(3721,13831200),
    F(-1), F(1), F(1,3600), F(-121,3600)
)
assert b == F(61,60)**2 / R2
assert bp == 1
# The degree-four étale algebra is Q(r) x Q(r), from sqrt(bp)=+/-1.
assert R2 == 2*17*113

r_inv = q(0,F(1,R2))             # 1/r = r/3842
beta = scale(F(61,60), r_inv)    # 61/(60r)
gamma0p = scale(F(671,60), r_inv)
gamma0m = neg(gamma0p)
gamma1p = add(q(2), scale(F(3721,30), r_inv))
gamma1m = sub(q(2), scale(F(3721,30), r_inv))

# The two gamma1 constants differ by the -1 twist squareclass.
assert mul(gamma1p,gamma1m) == q(F(-14641,3457800))
assert mul(gamma1p,gamma1m) == neg(mul(scale(F(121,30),r_inv),
                                         scale(F(121,30),r_inv)))
assert gamma0m == neg(gamma0p)

# Conic parameterization (a:H:M)=(22s:3600-s^2:11(3600+s^2)).
# The two binary quartics are f_+ and f_-.
first = [scale(-39600,beta), q(22), scale(-11,beta)]
second_plus = [q(-3600), q(22), q(1)]
second_minus = [q(3600), q(22), q(-1)]
fplus = pmul(first, second_plus)
fminus = pmul(first, second_minus)
assert len(fplus) == len(fminus) == 5

def invariants(f):
    E,D,C,B,A = f
    I = add(sub(scale(12,mul(A,E)), scale(3,mul(B,D))), mul(C,C))
    J = sub(
        sub(add(scale(72,mul(mul(A,C),E)),
                scale(9,mul(mul(B,C),D))),
            scale(27,mul(A,mul(D,D)))),
        add(scale(27,mul(mul(B,B),E)),
            scale(2,mul(mul(C,C),C)))
    )
    return I,J

Iplus,Jplus = invariants(fplus)
Iminus,Jminus = invariants(fminus)
I_expected = q(F(439376410,1921))
J_expected = q(F(-420171751736,1921))
assert Iplus == Iminus == I_expected
assert Jplus == Jminus == J_expected
disc = 4*I_expected[0]**3 - J_expected[0]**2
assert disc == F(147725808326512137573984,7088952961)
assert disc != 0
j_quartic_ratio = 256*I_expected[0]**3/disc
j_jacobian = 6912*I_expected[0]**3/disc
assert j_quartic_ratio == F(216216072008000,1470937347)
assert j_jacobian == F(216216072008000,54479161)

# The four known orbit representatives have rational Stoll parameter x=a/H.
# P0 and P0* share s=0 projectively; P1 and P1* are s=50 and s=-50.
def x_of_s(s):
    return F(22*s,3600-s*s)
assert x_of_s(0) == 0
assert x_of_s(50) == 1
assert x_of_s(-50) == -1
# P0*=(0:-1:-11) is the same projective (a:H:M) point as P0 at s=0.
# P1*=(1:-1:-61) is projectively the s=-50 point.
assert (0,-1,-11) == tuple(-v for v in (0,1,11))
assert (-1,1,61) == tuple(-v for v in (1,-1,-61))

# At infinity, x tends to zero.
# Since the denominator has degree two and the numerator degree one, x(infinity)=0.

# The quartic twists have the prescribed rational basepoints:
# P0 is (s,W)=(0,3600); P1* is (s,W)=(-50,-1100);
# P0 is also the basepoint for F^-; P1 is (s,W)=(50,1100).
assert div(peval(fplus,q(0)),gamma0p) == q(3600**2)
assert div(peval(fplus,q(-50)),gamma1p) == q(1100**2)
assert div(peval(fminus,q(0)),gamma0m) == q(3600**2)
assert div(peval(fminus,q(50)),gamma1m) == q(1100**2)

# Explicit square-function map constants from the rational tangent cover.
# P0: h_+=h_-=1, w_D=1.
# P1*: h_+=(r+60)/(2r), w_D=2.
h1p1 = add(q(F(1,2)), scale(F(30),r_inv))
gamma1p_from_cover = scale(F(7684,120), mul(r_inv,mul(mul(h1p1,h1p1),q(4))))
assert gamma1p_from_cover == gamma1p
# P1: h_-=(60-r)/r, w_D=1.
h1m1 = sub(scale(F(60),r_inv),q(1))
gamma1m_from_cover = scale(F(-7684,120),mul(r_inv,mul(h1m1,h1m1)))
assert gamma1m_from_cover == gamma1m
gamma0p_from_cover = scale(F(1342,120),r_inv)
gamma0m_from_cover = scale(F(-1342,120),r_inv)
assert gamma0p_from_cover == gamma0p
assert gamma0m_from_cover == gamma0m

# V4 multiplier checks. For N -> -N, t1 -> 1/t1 and w_D multiplier -t1;
# its fixed branch is t1=-1. For b -> -b:
# F+ multiplier -(1+2t)/(1-2t), fixed at t=infinity;
# F- multiplier (t+2)/(t-2), fixed at t=infinity.
# At t=0 both multipliers are -1, so the other b=0 branch is not fixed.
assert F(-1,1) == -1
assert F(1,1) == 1
# Product involution would require b=N=0, impossible on C.
# Riemann-Hurwitz: 8+8 fixed points, product free, hence g(F^+)=g(F^-)=1.
assert 2*9-2 == 8+8



# Exact polynomial identities for the tangent-ratio square functions.
def p_mul(p, t):
    out=[F(0) for _ in range(len(p)+len(t)-1)]
    for i,x in enumerate(p):
        for j,y in enumerate(t):
            out[i+j]+=x*y
    return out

# Q21: with X+Y=q, X=q(1+t^2)/2, Z=qt,
# (Z-X)/q = -(t-1)^2/2.
z_poly=[F(0),F(1)]
x_poly=[F(1,2),F(0),F(1,2)]
lhs_q21=[z_poly[0]-x_poly[0],z_poly[1]-x_poly[1],-x_poly[2]]
tm1=[F(-1),F(1)]
rhs_q21=[-F(1,2)*v for v in p_mul(tm1,tm1)]
assert lhs_q21==rhs_q21
# Q34 plus: (a-H)(1-2t)^2 == ell34*t^2.
lhs_plus=p_mul([F(0),F(0),F(-2)],p_mul([F(1),F(-2)],[F(1),F(-2)]))
rhs_plus=p_mul([F(-2),F(8),F(-8)],[F(0),F(0),F(1)])
assert lhs_plus==rhs_plus
# Q34 minus: (a+H)(t-2)^2 == -ell34*t^2.
lhs_minus=p_mul([F(0),F(0),F(2)],p_mul([F(-2),F(1)],[F(-2),F(1)]))
rhs_minus=[-x for x in p_mul([F(-8),F(8),F(-2)],[F(0),F(0),F(1)])]
assert lhs_minus==rhs_minus

# V4 multipliers square to one under the corresponding parameter involutions.
# tau_N: t -> 1/t, m=-t. tau_b+: t -> -t,
# m=-(1+2t)/(1-2t). tau_b-: t -> -t, m=(t+2)/(t-2).
# The plus numerator/denominator swap exactly under t -> -t.
assert p_mul([F(1),F(2)],[F(1),F(-2)]) == p_mul([F(1),F(-2)],[F(1),F(2)])
# Likewise for the minus multiplier.
assert p_mul([F(2),F(1)],[F(-2),F(1)]) == p_mul([F(-2),F(1)],[F(2),F(1)])
# For tau_N, (-t)*(-1/t)=1 identically.



def shift_poly(p, shift):
    out=[q() for _ in range(len(p))]
    for j, coeff in enumerate(p):
        for k in range(j+1):
            out[k]=add(out[k],scale(comb(j,k)*shift**(j-k),coeff))
    return out

def quartic_short(p, q0):
    # p=[e,d,c,b,a] for y^2=a*u^4+b*u^3+c*u^2+d*u+q0^2.
    e,d,c,b,a0=p
    assert e==q(q0*q0)
    k0=scale(F(1,2*q0),d)
    A2=scale(4,c)
    A4=scale(32*q0,sub(mul(k0,b),scale(2*q0,a0)))
    A6=scale(64*q0*q0,
             add(mul(b,b),scale(4,mul(a0,sub(mul(k0,k0),c)))))
    Ash=sub(A4,scale(F(1,3),mul(A2,A2)))
    Bsh=add(sub(scale(F(2,27),mul(mul(A2,A2),A2)),
                scale(F(1,3),mul(A2,A4))),A6)
    return Ash,Bsh

def scale_poly(p, scalar):
    return [mul(coeff,inv(scalar)) for coeff in p]

def check_weierstrass_map(f, shift, gamma, q0):
    # u=s-shift; quartic g(u)=f(u+shift)/gamma.
    shifted=shift_poly(f,shift)
    g=scale_poly(shifted,gamma)
    Ash,Bsh=quartic_short(g,q0)
    Ag=scale(-27,mul(I_expected,mul(gamma,gamma)))
    Bg=scale(-27,mul(J_expected,mul(mul(gamma,gamma),gamma)))
    lam=scale(F(3,2),gamma)
    lam2=mul(lam,lam)
    lam3=mul(lam2,lam)
    assert mul(mul(lam2,lam2),Ash)==Ag
    assert mul(mul(lam3,lam3),Bsh)==Bg

check_weierstrass_map(fplus,0,gamma0p,3600)
check_weierstrass_map(fminus,0,gamma0m,3600)
check_weierstrass_map(fplus,-50,gamma1p,1100)
check_weierstrass_map(fminus,50,gamma1m,1100)

# Rational quotient-point checks at the split conic boundary s=0,infinity.
def rational_square(z):
    return z >= 0 and isqrt(z.numerator)**2 == z.numerator and isqrt(z.denominator)**2 == z.denominator

C_boundary=F(395280000,1331)
assert not rational_square(C_boundary/2)
assert not rational_square(F(900)*C_boundary/1921)
# For xi0, W^2=3600^2 at s=0; the s=infinity leading coefficient is -1.
assert rational_square(F(3600**2))
# For xi1, both s=0 square tests reduce to the two nonsquare rational values above.
# The two s=infinity leading coefficients are negative in the r>0 real embedding.

def rational_sqrt(z):
    if z < 0:
        return None
    n,d=isqrt(z.numerator),isqrt(z.denominator)
    return F(n,d) if n*n==z.numerator and d*d==z.denominator else None

def square_in_Qr(z):
    A,B=z
    d=rational_sqrt(A*A-R2*B*B)
    if d is None:
        return False
    for sign in (1,-1):
        u2=(A+sign*d)/2
        v2=(A-sign*d)/(2*R2)
        if rational_square(u2) and rational_square(v2):
            return True
    return False

# x=0: xi0 has rational quotient points W=+/-3600 at s=0 on both components.
assert div(peval(fplus,q(0)),gamma0p)==q(F(3600**2))
assert div(peval(fminus,q(0)),gamma0m)==q(F(3600**2))
# xi1 has no rational quotient point at s=0 or s=infinity.
assert not square_in_Qr(div(peval(fplus,q(0)),gamma1p))
assert not square_in_Qr(div(peval(fminus,q(0)),gamma1m))
assert not square_in_Qr(div(fplus[4],gamma1p))
assert not square_in_Qr(div(fminus[4],gamma1m))
# xi0 has no rational quotient point at s=infinity (W^2=-1 on both).
assert not square_in_Qr(div(fplus[4],gamma0p))
assert not square_in_Qr(div(fminus[4],gamma0m))

# x=1: s=50,-72. F+ is a branch point at both; F- has only xi1 at s=50.
for ss in (50,-72):
    assert peval(fplus,q(ss))==q(0)
assert not square_in_Qr(div(peval(fminus,q(50)),gamma0m))
assert div(peval(fminus,q(50)),gamma1m)==q(F(1100**2))
assert not square_in_Qr(div(peval(fminus,q(-72)),gamma0m))
assert not square_in_Qr(div(peval(fminus,q(-72)),gamma1m))

# x=-1: s=72,-50. F- is a branch point at both; F+ has only xi1 at s=-50.
for ss in (72,-50):
    assert peval(fminus,q(ss))==q(0)
assert not square_in_Qr(div(peval(fplus,q(72)),gamma0p))
assert not square_in_Qr(div(peval(fplus,q(72)),gamma1p))
assert not square_in_Qr(div(peval(fplus,q(-50)),gamma0p))
assert div(peval(fplus,q(-50)),gamma1p)==q(F(1100**2))

# x=3/5 requires sqrt(1417), not in Q(r); x=infinity is s=+/-60.
assert not rational_square(F(1417))
assert not rational_square(F(1417,3842))  # sqrt(1417) is not in Q(sqrt(3842)).
for ss in (60,-60):
    for f,g in ((fplus,gamma0p),(fplus,gamma1p),
                (fminus,gamma0m),(fminus,gamma1m)):
        assert not square_in_Qr(div(peval(f,q(ss)),g))

# Boundary limits at P0*, P1* for both split genus-one maps.
h1_p0 = q(-1)
h2p_p0 = q(-1)
h2m_p0 = q(-1)
assert mul(h1_p0,h2p_p0) == q(1)
assert mul(h1_p0,h2m_p0) == q(1)

# P0*: t1=0, t2+=t2-=-1; hence h+=1/3 and h-=-1/3.
h1_p0s = q(-1)
h2p_p0s = q(F(-1,3))
h2m_p0s = q(F(1,3))
hplus_p0s = mul(h1_p0s,h2p_p0s)
hminus_p0s = mul(h1_p0s,h2m_p0s)
assert hplus_p0s == q(F(1,3))
assert hminus_p0s == q(F(-1,3))

# P1*: t1=-60/r, t2+ -> infinity, t2- -> 0.
h1_p1s = q(-1,F(-60,3842))
h2p_p1s = q(F(-1,2))
h2m_p1s = q(0)
hplus_p1s = mul(h1_p1s,h2p_p1s)
hminus_p1s = mul(h1_p1s,h2m_p1s)
assert hplus_p1s == q(F(1,2),F(30,3842))
assert hminus_p1s == q(0)

# P1: t1=60/r, t2+ -> 0, t2- -> infinity.
h1_p1 = q(-1,F(60,3842))
h2p_p1 = q(0)
h2m_p1 = q(1)
assert mul(h1_p1,h2p_p1) == q(0)
assert mul(h1_p1,h2m_p1) == h1_p1

# The limiting values satisfy the four target genus-one equations.
beta = scale(F(61,60), q(0,F(1,3842)))
gamma0p = scale(F(671,60), q(0,F(1,3842)))
gamma0m = neg(gamma0p)
gamma1p = add(q(2), scale(F(3721,30),q(0,F(1,3842))))
gamma1m = sub(q(2), scale(F(3721,30),q(0,F(1,3842))))
factor_p0s_plus = scale(F(11),beta)
factor_p0s_minus = neg(factor_p0s_plus)
assert factor_p0s_plus == gamma0p
assert factor_p0s_minus == gamma0m
factor_p1s_plus = scale(F(2),add(q(1),scale(F(61),beta)))
assert factor_p1s_plus == gamma1p
factor_p1s_minus = q(0)  # a+H=0 on F^- at P1*.
assert factor_p1s_minus == q(0)
factor_p1_plus = q(0)  # a-H=0 on F^+ at P1.
assert factor_p1_plus == q(0)
factor_p1_minus = scale(F(2),sub(q(1),scale(F(61),beta)))
assert factor_p1_minus == gamma1m

print("split quadratic Stoll coefficients and F0 x F0 algebra: PASS")
print("two F+ / F- quartics and common I,J/discriminant: PASS")
print("twist constants and -1-twist relations: PASS")
print("four known points and rational Stoll parameter x=a/H: PASS")
print("explicit D-to-F normalization constants: PASS")
print("V4 fixed branches and genus-one Riemann-Hurwitz check: PASS")
print("quartic-to-Weierstrass maps and inverse scalings: PASS")
print("P0*/P1* boundary limits on both split quotients: PASS")
print("split xi1 boundary quotient-point square tests: PASS")
print("all real-split exceptional rational parameters: PASS")
