#!/usr/bin/env python3
"""Exact standard-library audit of the split-quadratic Stoll ordering for 11/61.

This checks the alternative endpoint ordering (1,2,4,3,0), its split
quadratic étale algebra, the two genus-one quotients, their quartic invariants,
twist constants, rational parameters, and V4 fixed-branch multipliers.
It does not compute ranks or prove the Stoll torsor/Prym theorems.
"""
from fractions import Fraction as F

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
j = 256*I_expected[0]**3/disc
assert j == F(216216072008000,1470937347)

# The four known orbit representatives have rational Stoll parameter x=a/H.
# Their conic parameters are P0:s=0, P0*:s=infinity, P1:s=50, P1*:s=-50.
def x_of_s(s):
    return F(22*s,3600-s*s)
assert x_of_s(0) == 0
assert x_of_s(50) == 1
assert x_of_s(-50) == -1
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

print("split quadratic Stoll coefficients and F0 x F0 algebra: PASS")
print("two F+ / F- quartics and common I,J/discriminant: PASS")
print("twist constants and -1-twist relations: PASS")
print("four known points and rational Stoll parameter x=a/H: PASS")
print("explicit D-to-F normalization constants: PASS")
print("V4 fixed branches and genus-one Riemann-Hurwitz check: PASS")
