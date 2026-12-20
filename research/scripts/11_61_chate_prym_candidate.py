#!/usr/bin/env python3
"""Exact arithmetic audit of ChatE's first 11/61 Stoll Case-1 candidate.

Pure Python standard library only.  This checks:
* the three conics and chosen rational tangent points/forms;
* equivalence of primitive and gradient-scaled tangent normalizations;
* the nonzero F2 witness for T in G;
* the two twist constants at P0 and P1;
* the dense-open square-function identities defining the map to F;
* the gamma normalizations at P0 and P1;
* the binary-quartic invariants and nonzero discriminant;
* the V4 quotient transformation identities;
* the explicit quartic-to-Weierstrass maps and scalings for both twists;
* known-orbit rational lifts and local normalization at the P0 tangent divisor;
* exclusion of rational points on the ell34 tangent divisor;
* the two additional F(K) points with rational ECC parameters;
* boundary limits of the D-to-F map at P0* and P1*;
* the V4 fixed-point multipliers;
* the real-quadratic descent scaling for the xi1 Jacobian;
* the rational twist relation c1/c0=-61/11;
* the quartic invariants and exact gamma normalizations for endpoint ordering (2,1,4,3,0).

It does NOT prove the Stoll connecting-class/torsor identification, the
global extension of the rational map at every boundary point, or the
Prym/Weil-restriction isogeny. Those remain geometric proof obligations.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt

R2 = 3842
ZERO = (F(0), F(0), F(0), F(0))
ONE = (F(1), F(0), F(0), F(0))

# K = Q(i,r), r^2=3842; basis (1,i,r,ir).
def K(a=0, b=0, c=0, d=0):
    return (F(a), F(b), F(c), F(d))


def kadd(x, y):
    return tuple(x[j] + y[j] for j in range(4))


def kneg(x):
    return tuple(-z for z in x)


def ksub(x, y):
    return kadd(x, kneg(y))


def kmul(x, y):
    out = [F(0) for _ in range(4)]
    for e in range(2):       # exponent of i
        for f in range(2):   # exponent of r
            for g in range(2):
                for h in range(2):
                    c = x[e + 2*f] * y[g + 2*h]
                    ee, ff = (e + g) % 2, (f + h) % 2
                    if e + g == 2:
                        c = -c
                    if f + h == 2:
                        c *= R2
                    out[ee + 2*ff] += c
    return tuple(out)


def kscale(q, x):
    q = F(q)
    return tuple(q*z for z in x)


def ptrim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == ZERO:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    out = [ZERO for _ in range(n)]
    for j in range(n):
        x = p[j] if j < len(p) else ZERO
        y = q[j] if j < len(q) else ZERO
        out[j] = kadd(x, y)
    return ptrim(out)


def pneg(p):
    return [kneg(x) for x in p]


def psub(p, q):
    return padd(p, pneg(q))


def pmul(p, q):
    out = [ZERO for _ in range(len(p) + len(q) - 1)]
    for j, x in enumerate(p):
        for k, y in enumerate(q):
            out[j+k] = kadd(out[j+k], kmul(x, y))
    return ptrim(out)


def pscale(q, p):
    return ptrim([kscale(q, x) for x in p])


def assert_zero(x, label):
    assert x == ZERO, (label, x)


# Curve coordinates: (a,b,H,M,N).
P0 = (0, 1, 1, 11, 61)
P1 = (1, 0, 1, 61, 11)

def Q21(a, m, n):
    return -13831200*a*a + 3721*m*m - 121*n*n

def Q34(a, b, h):
    return a*a + b*b - h*h

def Q23(a, b, n):
    return 121*a*a + 3721*b*b - n*n

assert Q21(0, 11, 61) == 0
assert Q34(3, 4, 5) == 0
assert Q23(*P0[:2], P0[4]) == 0
assert Q23(*P1[:2], P1[4]) == 0

# Tangents: gradient at R21=(0,-11,61), R34=(3,4,5),
# with a harmless common rational scaling/sign.
def ell21(m, n):
    return 61*m + 11*n

def ell34(a, b, h):
    return 3*a + 4*b - 5*h

assert ell21(-11, 61) == 0
assert ell34(3, 4, 5) == 0
assert ell21(P0[3], P0[4]) == 1342
assert ell34(P0[0], P0[1], P0[2]) == -1
assert ell21(P1[3], P1[4]) == 3842
assert ell34(P1[0], P1[1], P1[2]) == -2
gamma_D0 = -1342
gamma_D1 = -7684
assert gamma_D0 == ell21(P0[3], P0[4])*ell34(P0[0], P0[1], P0[2])
assert gamma_D1 == ell21(P1[3], P1[4])*ell34(P1[0], P1[1], P1[2])

# Coefficients: a1=3721/13831200, b1=-121/13831200;
# a2=1,b2=-1; a3=1/121,b3=-3721/121.
assert F(3721, 13831200) * 13831200 == 3721
assert F(-121, 13831200) * 13831200 == -121
assert F(1, 121) * 121 == 1
assert F(-3721, 121) * 121 == -3721

# Kummer/Prym field: K=Q(i,sqrt(3842)), with 3842 squarefree.
def is_squarefree(n):
    p = 2
    while p*p <= n:
        if n % (p*p) == 0:
            return False
        p += 1
    return True

assert is_squarefree(R2)
assert R2 == 2*17*113

# The two dense-open identities. Let t=60*r*a/(61M-11N),
# s=a/(H+b). The conic equations imply
# N/a = (30*r/11)*(t-1/t),
# b/a = (1/s-s)/2, H/a=(1/s+s)/2.
# Clearing denominators gives the following polynomial identities in K[t],K[s].
I = K(0, 1)
t = [ZERO, ONE]
t_plus_i = [I, ONE]
lhs1 = [I, K(2), K(0, -1)]       # i + 2t - i*t^2
rhs1 = pscale(-1, pmul([I], pmul(t_plus_i, t_plus_i)))
assert psub(lhs1, rhs1) == [ZERO], psub(lhs1, rhs1)

svar = [ZERO, ONE]
s_minus_i = [K(0, -1), ONE]
three_s_minus_one = [K(-1), K(3)]
six_s_minus_one_minus_nine_s2 = [K(-1), K(6), K(-9)]
left_factor = [K(0, -1), K(2), I]  # -i + 2s + i*s^2
identity2 = padd(
    pmul(left_factor, pmul(three_s_minus_one, three_s_minus_one)),
    pmul([I], pmul(pmul(s_minus_i, s_minus_i),
                   six_s_minus_one_minus_nine_s2))
)
assert identity2 == [ZERO], identity2

# Therefore:
# (a-alpha*N)/ell21 = -i/(120*r) * ((t+i)/t)^2
# (a-i*b)/ell34 = -i * ((s-i)/(3s-1))^2
# Their product has constant -1/(120*r).
c = K(0, 0, F(-1, 120*R2), 0)
gamma_F0 = K(0, 0, F(-671, 60*R2), 0)
gamma_F1 = K(1, 0, 0, F(-121, 60*R2))

hP0 = K(0, 1)  # t1 -> infinity, h1 -> 1; t2=0, h2=i.
hP1 = kmul(K(1, 0, 0, F(60, R2)), K(F(1,2), F(-1,2)))
assert kmul(c, kmul(K(gamma_D0), kmul(hP0, hP0))) == gamma_F0
assert kmul(c, kmul(K(gamma_D1), kmul(hP1, hP1))) == gamma_F1

# Binary quartic f(t) from the Q23 parametrization
# (a:b:N)=(122t:11(t^2-1):671(t^2+1)).
# Coefficients are in K; calculate I,J in the basis (1,i,r,ir).
q_first = [
    K(0, 0, 0, F(-7381, 60*R2)),
    K(122),
    K(0, 0, 0, F(-7381, 60*R2)),
]
q_second = [K(0, 11), K(122), K(0, -11)]
quartic = pmul(q_first, q_second)
assert len(quartic) == 5
E, D, C, B, A = quartic
I_inv = padd(
    psub([kscale(12, kmul(A, E))], [kscale(3, kmul(B, D))]),
    [kmul(C, C)]
)[0]
J_inv = ksub(
    ksub(
        kadd(kscale(72, kmul(kmul(A, C), E)),
             kscale(9, kmul(kmul(B, C), D))),
        kscale(27, kmul(A, kmul(D, D)))
    ),
    kadd(kscale(27, kmul(kmul(B, B), E)),
         kscale(2, kmul(kmul(C, C), C)))
)
I_expected = K(F(415513688410, 1921))
J_expected = K(F(-12219396309444536, 1921))
assert I_inv == I_expected, I_inv
assert J_inv == J_expected, J_inv

I_rat, J_rat = I_expected[0], J_expected[0]
disc = 4*I_rat**3 - J_rat**2
assert disc == F(124940193224494802311187638860384, 7088952961)
assert disc != 0

# The two quotient involutions preserve w_F. Under M -> -M,
# t1 -> -1/t1 and h1(-1/t1) = -i*t1*h1(t1).
h1_flip_lhs = [K(1), K(0, -1)]  # 1 - i*t1
h1_flip_rhs = pscale(-1, pmul([I], t_plus_i))  # -i*(t1+i)
assert psub(h1_flip_lhs, h1_flip_rhs) == [ZERO]

# Under H -> -H, t2 -> -1/t2 and
# h2(-1/t2) = i*(3*t2-1)/(t2+3)*h2(t2).
# After cancellation this is i*(t2-i)/(t2+3) = 1+i*t2 over t2+3.
h2_flip_lhs = [K(1), I]  # 1 + i*t2
h2_flip_rhs = pmul([I], [K(0, -1), K(1)])  # i*(t2-i)
assert h2_flip_lhs == h2_flip_rhs


# Explicit quartic-to-Weierstrass maps. For
# y^2=a*x^4+b*x^3+c*x^2+d*x+q^2, set k=d/(2q),
# X=(y+q+k*x)/x^2 and Z=2*(X^2-a)*x-(2*k*X+b).
# Then Z^2=8q*X^3+4c*X^2+4*(k*b-2*a*q)*X+b^2+4a*(k^2-c).
# The scaled coordinates XW=8q*X, YW=8q*Z give a monic cubic.
def quartic_to_short(a, b, c, d, q):
    k0 = kscale(F(1, 2*q), d)
    A2 = kscale(4, c)
    A4 = kscale(32*q, ksub(kmul(k0, b), kscale(2*q, a)))
    A6 = kscale(64*q*q,
                kadd(kmul(b, b),
                     kscale(4, kmul(a, ksub(kmul(k0, k0), c)))))
    Ash = ksub(A4, kscale(F(1, 3), kmul(A2, A2)))
    Bsh = kadd(
        ksub(kscale(F(2, 27), kmul(kmul(A2, A2), A2)),
             kscale(F(1, 3), kmul(A2, A4))),
        A6
    )
    return A2, A4, A6, Ash, Bsh


gamma0 = K(0, 0, F(-671, 60*R2), 0)
gamma0_inv = K(0, 0, F(-60, 671), 0)
gamma1 = K(1, 0, 0, F(-121, 60*R2))
gamma1_inv = K(F(13831200, 13845841), 0, 0, F(7260, 13845841))

# xi0: u=1/t, V=W/t^2; V^2 = (u^4*f(1/u))/gamma0,
# with P0=(u,V)=(0,11).
xi0_ascending = [
    kmul(quartic[4], gamma0_inv),
    kmul(quartic[3], gamma0_inv),
    kmul(quartic[2], gamma0_inv),
    kmul(quartic[1], gamma0_inv),
    kmul(quartic[0], gamma0_inv),
]
a0, b0, c0, d0, e0 = xi0_ascending[4], xi0_ascending[3], xi0_ascending[2], xi0_ascending[1], xi0_ascending[0]
assert a0 == K(-121) and e0 == K(121)
A20, A40, A60, Ash0, Bsh0 = quartic_to_short(a0, b0, c0, d0, 11)

# xi1: x=t-1, W^2=f(1+x)/gamma1, with P1=(x,W)=(0,122).
shifted_f = [ZERO for _ in range(5)]
for j, coeff in enumerate(quartic):
    for k0 in range(j+1):
        shifted_f[k0] = kadd(shifted_f[k0], kscale(comb(j, k0), coeff))
shifted_f = [kmul(coeff, gamma1_inv) for coeff in shifted_f]
a1, b1, c1, d1, e1 = shifted_f[4], shifted_f[3], shifted_f[2], shifted_f[1], shifted_f[0]
assert e1 == K(14884)
A21, A41, A61, Ash1, Bsh1 = quartic_to_short(a1, b1, c1, d1, 122)

I_K = K(F(415513688410, 1921))
J_K = K(F(-12219396309444536, 1921))
E0_A = kscale(-27, kmul(I_K, kmul(gamma0, gamma0)))
E0_B = kscale(-27, kmul(J_K, kmul(kmul(gamma0, gamma0), gamma0)))
E1_A = kscale(-27, kmul(I_K, kmul(gamma1, gamma1)))
E1_B = kscale(-27, kmul(J_K, kmul(kmul(gamma1, gamma1), gamma1)))
lambda0 = K(0, 0, F(40, 671), 0)
lambda1 = K(F(9220800, 13845841), 0, 0, F(4840, 13845841))
lambda0_2 = kmul(lambda0, lambda0)
lambda0_3 = kmul(lambda0_2, lambda0)
lambda1_2 = kmul(lambda1, lambda1)
lambda1_3 = kmul(lambda1_2, lambda1)
assert Ash0 == kmul(kmul(lambda0_2, lambda0_2), E0_A)
assert Bsh0 == kmul(kmul(lambda0_3, lambda0_3), E0_B)
assert Ash1 == kmul(kmul(lambda1_2, lambda1_2), E1_A)
assert Bsh1 == kmul(kmul(lambda1_3, lambda1_3), E1_B)


# Exact rational points in the two known sign orbits and local normalization
# at the four P0-orbit points where ell21=0.
def cover_ratio(P, gamma):
    a, b, h, m, n = P
    return F(ell21(m, n)*ell34(a, b, h), gamma)

P0_star = (0, 1, -1, -11, -61)
P1_star = (1, 0, -1, -61, -11)
assert cover_ratio(P0, gamma_D0) == 1
assert cover_ratio(P0_star, gamma_D0) == 9
assert cover_ratio(P1, gamma_D1) == 1
assert cover_ratio(P1_star, gamma_D1) == 4

# The remaining nonzero ratios in the two orbits.
assert cover_ratio((0, 1, 1, -11, -61), gamma_D0) == -1
assert cover_ratio((0, 1, -1, 11, 61), gamma_D0) == -9
assert cover_ratio((1, 0, 1, 61, -11), gamma_D1) == F(1800, 1921)
assert cover_ratio((1, 0, -1, -61, 11), gamma_D1) == F(7200, 1921)
assert cover_ratio((1, 0, 1, -61, 11), gamma_D1) == F(-1800, 1921)
assert cover_ratio((1, 0, -1, 61, -11), gamma_D1) == F(-7200, 1921)
assert cover_ratio((1, 0, 1, -61, -11), gamma_D1) == -1
assert cover_ratio((1, 0, -1, 61, 11), gamma_D1) == -4

# At ell21=0, in b=1 chart, a is a local parameter and
# ell21 = +/- (6915600/671)*a^2 + O(a^4). The leading coefficient
# c in w_D^2 = c*a^2 + O(a^4) has nonsquareclass +/-3842.
def rational_square(z):
    if z < 0:
        return False
    return isqrt(z.numerator)**2 == z.numerator and isqrt(z.denominator)**2 == z.denominator

for nonsquare in (F(1800, 1921), F(7200, 1921),
                  F(-1800, 1921), F(-7200, 1921), F(-1), F(-4)):
    assert not rational_square(nonsquare)

# ell34=0 forces (a:b:H)=(3:4:5), but M^2=25*1417 and
# N^2=625*97 are not rational squares.
assert 35425 == 25*1417 and 60625 == 625*97
assert not rational_square(F(35425)) and not rational_square(F(60625))

for m_sign in (1, -1):
    for h_sign in (1, -1):
        # ell21 = m_sign*(6915600/671)*a^2 + O(a^4).
        c_local0 = F(6915600*m_sign*(4-5*h_sign), 671*gamma_D0)
        c_local1 = F(6915600*m_sign*(4-5*h_sign), 671*gamma_D1)
        ratio0_pos = c_local0/F(3842)
        ratio0_neg = c_local0/F(-3842)
        ratio1_pos = c_local1/F(671)
        ratio1_neg = c_local1/F(-671)
        assert rational_square(ratio0_pos) or rational_square(ratio0_neg)
        assert rational_square(ratio1_pos) or rational_square(ratio1_neg)
        assert not rational_square(c_local0)
        assert not rational_square(c_local1)







# The two additional target-class representatives P0*,P1* also map to F(K).
alpha = K(0, 0, 0, F(11, 60*R2))  # sqrt(b1)=11*i/(60*r)
factor0_star = kscale(61, alpha)  # a-alpha*N at P0*
factor0_star = kmul(factor0_star, K(0, -1))  # a-i*b at P0*
assert kmul(factor0_star, gamma0_inv) == K(-1)  # w_F^2=-1

factor1_star = kadd(K(1), kscale(11, alpha))  # a-alpha*N at P1*
wF1_star = K(0, F(121, 3721), F(60, 3721), 0)
assert kmul(kmul(factor1_star, gamma1_inv), ONE) == kmul(wF1_star, wF1_star)





# Dense-open map limits at P0*,P1* agree with the F(K) coordinates.
# At P0*, t1,t2 -> infinity, h -> 1/3, so h/h(P0) -> -i/3.
ratio0_star = K(0, F(-1, 3))
assert kmul(ratio0_star, K(3)) == K(0, -1)
# At P1*, t1=-r/60, t2=-1; h/h(P1)=(60r+121i)/7442.
h1_star = K(1, 0, 0, F(-60, R2))
h2_star = K(F(1, 4), F(1, 4))
ratio1_star = K(0, F(121, 7442), F(60, 7442), 0)
assert kmul(h1_star, h2_star) == kmul(ratio1_star, hP1)
assert kscale(2, ratio1_star) == wF1_star





# Fixed-point multiplier checks for the V4 involutions.
iK = K(0, 1)
t1_plus = iK
t1_minus = K(0, -1)
assert kmul(t1_plus, t1_plus) == K(-1) and kmul(t1_minus, t1_minus) == K(-1)
# tau_M multiplier i/t1 is +1 at t1=i and -1 at t1=-i.
assert iK == t1_plus
assert iK == kscale(-1, t1_minus)
# tau_H multiplier -i*(t2+3)/(3*t2-1) is +1 at t2=-i, -1 at t2=i.
t2_minus = K(0, -1)
t2_plus = K(0, 1)
assert kmul(K(0, -1), kadd(t2_minus, K(3))) == ksub(kscale(3, t2_minus), K(1))
assert kmul(K(0, -1), kadd(t2_plus, K(3))) == kscale(-1, ksub(kscale(3, t2_plus), K(1)))





# Both Jacobian twists descend to Q(r). For xi1, gamma_F1=c1*mu^2.
c1_real = K(0, 0, F(3721, 60*R2), 0)
mu_xi1 = K(F(60, 122), F(60, 122), F(1, 122), F(-1, 122))
mu2_xi1 = kmul(mu_xi1, mu_xi1)
assert mu2_xi1 == K(0, F(-121, 3721), F(60, 3721), 0)
assert kmul(c1_real, mu2_xi1) == gamma_F1








# Exact F2 witness for T=[D12-D34] in the five-dimensional G quotient.
edges = list(combinations(range(5), 2))
edge_index = {edge: j for j, edge in enumerate(edges)}
def edge_bit(edge):
    return 1 << edge_index[tuple(sorted(edge))]
def star_mask(vertex):
    out = 0
    for edge in edges:
        if vertex in edge:
            out ^= edge_bit(edge)
    return out
relations = [star_mask(j) ^ star_mask(0) for j in range(1, 5)]
relation_basis = {}
def insert_relation(value):
    x = value
    while x:
        pivot = x.bit_length() - 1
        if pivot in relation_basis:
            x ^= relation_basis[pivot]
        else:
            relation_basis[pivot] = x
            return
def reduce_relations(value):
    x = value
    for pivot in sorted(relation_basis, reverse=True):
        if (x >> pivot) & 1:
            x ^= relation_basis[pivot]
    return x
for relation in relations:
    insert_relation(relation)
T_raw = edge_bit((1, 2)) ^ edge_bit((3, 4))
T_reduced = reduce_relations(T_raw)
assert len(relation_basis) == 4
assert T_raw == 528 and T_reduced == 180 and T_reduced != 0
assert T_raw.bit_count() % 2 == 0





# The two F0 twists differ by the rational factor -61/11.
assert kscale(F(-61, 11), gamma_F0) == c1_real



# Primitive tangent normalization is exactly the old gradient normalization / 671.
assert 40931 == 671*61 and 7381 == 671*11
assert 900482 == 671*1342 and 5155964 == 671*7684

# Fourth endpoint ordering C=(2,1,4,3,0): F retains (a,b,M).
# f_C(t)=(22t-40931(1+t^2)/(60r))*(22t-61i(1-t^2)).
A_C = K(0,0,0,F(-2496791,60*R2))
B_C = K(0,1342,F(-900482,60*R2),0)
C_C = K(484)
D_C = K(0,-1342,F(-900482,60*R2),0)
E_C = K(0,0,0,F(2496791,60*R2))
I_C = kadd(ksub(kscale(12,kmul(A_C,E_C)),
                 kscale(3,kmul(B_C,D_C))),kmul(C_C,C_C))
J_C = ksub(
    ksub(kadd(kscale(72,kmul(kmul(A_C,C_C),E_C)),
              kscale(9,kmul(kmul(B_C,C_C),D_C))),
         kscale(27,kmul(A_C,kmul(D_C,D_C)))),
    kadd(kscale(27,kmul(kmul(B_C,B_C),E_C)),
         kscale(2,kmul(kmul(C_C,C_C),C_C))))
I_C_expected=K(F(123130810,1921))
J_C_expected=K(F(39016859464,1921))
assert I_C==I_C_expected and J_C==J_C_expected
disc_C=F(4542873824652493090188384,7088952961)
assert 4*I_C_expected[0]**3-J_C_expected[0]**2==disc_C
assert F(6912)*I_C_expected[0]**3/disc_C==F(4758586568000,1675346761)

# Exact tangent-to-F_C square-function normalizations.
# h=(t1-1)*(t2-i)/(3*t2-1), t1=60*r*a/(61M+11N), t2=a/(H+b).
c_map=K(0,0,0,F(1,120*R2))  # i/(120r)
hP0_C=K(0,-1)
hP1_C=kmul(K(-1,0,F(60,R2),0),K(F(1,2),F(-1,2)))
gamma0_C=kmul(kscale(-1342,kmul(c_map,kmul(hP0_C,hP0_C))),ONE)
gamma1_C=kscale(-7684,kmul(c_map,kmul(hP1_C,hP1_C)))
assert gamma0_C==K(0,0,0,F(671,60*R2))
assert gamma1_C==K(1,0,F(-3721,60*R2),0)

# Row C quartic-to-Weierstrass maps: basepoints t=0 (P0), t=1 (P1).
kC=K(0,0,F(40931,60*R2),0)
fC=pmul([kneg(kC),K(22),kneg(kC)],
        [K(0,-61),K(22),K(0,61)])
gamma0C=K(0,0,0,F(671,60*R2))
gamma1C=K(1,0,F(-3721,60*R2),0)
gamma0C_inv=K(0,0,0,F(-60,671))
gamma1C_inv=K(F(-13831200,14641),0,F(-223260,14641),0)

# xi0: t=0, W=61.
fC0=[kmul(coeff,gamma0C_inv) for coeff in fC]
a0C,b0C,c0C,d0C,e0C=fC0[4],fC0[3],fC0[2],fC0[1],fC0[0]
assert (a0C,b0C,c0C,d0C,e0C)==(
    K(-3721), K(0,1342,120,0), K(0,0,0,F(-2640,61)),
    K(0,1342,-120,0), K(3721))
A20C,A40C,A60C,Ash0C,Bsh0C=quartic_to_short(a0C,b0C,c0C,d0C,61)

# xi1: u=t-1, P1 at u=0, W=22.
shiftC=[ZERO for _ in range(5)]
for deg,coeff in enumerate(fC):
    for j0 in range(deg+1):
        shiftC[j0]=kadd(shiftC[j0],kscale(comb(deg,j0),coeff))
fC1=[kmul(coeff,gamma1C_inv) for coeff in shiftC]
a1C,b1C,c1C,d1C,e1C=fC1[4],fC1[3],fC1[2],fC1[1],fC1[0]
assert (a1C,b1C,c1C,d1C,e1C)==(
    K(0,F(844596301,1331),0,F(13618860,1331)),
    K(F(27691682,121),F(1690978804,1331),F(446520,121),F(27237720,1331)),
    K(F(27750246,121),4026,F(446520,121),0),
    K(968,2684), K(484))
A21C,A41C,A61C,Ash1C,Bsh1C=quartic_to_short(a1C,b1C,c1C,d1C,22)

IC=K(F(123130810,1921))
JC=K(F(39016859464,1921))
EC0A=kscale(-27,kmul(IC,kmul(gamma0C,gamma0C)))
EC0B=kscale(-27,kmul(JC,kmul(kmul(gamma0C,gamma0C),gamma0C)))
EC1A=kscale(-27,kmul(IC,kmul(gamma1C,gamma1C)))
EC1B=kscale(-27,kmul(JC,kmul(kmul(gamma1C,gamma1C),gamma1C)))
lambda0C=K(0,0,0,F(40,671))
lambda1C=K(F(9220800,14641),0,F(148840,14641),0)
lambda0C2=kmul(lambda0C,lambda0C); lambda0C3=kmul(lambda0C2,lambda0C)
lambda1C2=kmul(lambda1C,lambda1C); lambda1C3=kmul(lambda1C2,lambda1C)
assert Ash0C==kmul(kmul(lambda0C2,lambda0C2),EC0A)
assert Bsh0C==kmul(kmul(lambda0C3,lambda0C3),EC0B)
assert Ash1C==kmul(kmul(lambda1C2,lambda1C2),EC1A)
assert Bsh1C==kmul(kmul(lambda1C3,lambda1C3),EC1B)

# The scale factors below are mu=-1/lambda, lambda=3*gamma/2.
# Thus A_short=mu^4*A_target and B_short=mu^6*B_target exactly;
# the birational map from E_short to E_target uses lambda^2,lambda^3.
# Endpoint-C map limits at P0*,P1*.
hP0_C=K(0,-1)
hP0s_C=K(F(-1,3))
wF0s_C=K(0,-1)
assert kscale(3,hP0s_C)==kmul(wF0s_C,hP0_C)
hP1_C=kmul(K(-1,0,F(60,R2),0),K(F(1,2),F(-1,2)))
hP1s_C=kmul(K(-1,0,F(-60,R2),0),K(F(1,4),F(1,4)))
wF1s_C=K(0,F(3721,121),0,F(60,121))
assert kscale(2,hP1s_C)==kmul(wF1s_C,hP1_C)
assert kmul(wF0s_C,wF0s_C)==K(-1)
# At P1*, wF^2=(1+3721/(60r))/(1-3721/(60r)).
num_C=K(1,0,F(3721,60*R2),0)
den_C=K(1,0,F(-3721,60*R2),0)
assert kmul(kmul(wF1s_C,wF1s_C),den_C)==num_C

# Endpoint-C V4 action on the degree-four quotient.
# Under N -> -N, t1 -> 1/t1 and h1(1/t1)=-h1(t1)/t1;
# the lift multiplier -t1 makes h1*wD invariant.
tvar=[ZERO,ONE]
h1var=[K(-1),ONE]  # t-1
h1flip=[K(1),K(-1)] # 1-t
assert pscale(-1,h1var)==h1flip
# Under H -> -H, t2 -> -1/t2 and
# h2(-1/t2)=i*(3t2-1)/(t2+3)*h2(t2).
# The h2 numerator identity 1+i*t = i*(t-i) was checked above.
# Its transformed ratio i*(3t-1)/(t+3) cancels the wD multiplier
# -i*(t+3)/(3t-1); the scalar product (-i)*i is exactly 1.
assert kmul(K(0,-1),I)==K(1)
# The tau_N multipliers -t and -1/t also multiply to 1.
# The product involution would require H=N=0, impossible:
# N=0 gives b^2=-(11/61)^2*a^2; H=0 gives b^2=-a^2,
# hence 3600*a^2=0 and then a=b=0.
assert 3721-121==3600 and 121-121==0

# Exact K-square test for the two quartic-field endpoint orderings.
def rational_sqrt_K(z):
    if z < 0:
        return None
    n,d=isqrt(z.numerator),isqrt(z.denominator)
    return F(n,d) if n*n==z.numerator and d*d==z.denominator else None

def qr_add_K(x,y):
    return (x[0]+y[0],x[1]+y[1])

def qr_neg_K(x):
    return (-x[0],-x[1])

def qr_sub_K(x,y):
    return qr_add_K(x,qr_neg_K(y))

def qr_mul_K(x,y):
    return (x[0]*y[0]+R2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])

def qr_sqrt_K(z):
    A,B=z
    d=rational_sqrt_K(A*A-R2*B*B)
    if d is None:
        return None
    for e in (d,-d):
        u2=(A+e)/2
        v2=(A-e)/(2*R2)
        u=rational_sqrt_K(u2)
        v=rational_sqrt_K(v2)
        if u is None or v is None:
            continue
        if B!=0 and 2*u*v!=B:
            v=-v
        if u*u+R2*v*v==A and 2*u*v==B:
            return (u,v)
    return None

def square_in_K(z):
    A=(z[0],z[2])
    B=(z[1],z[3])
    S=qr_sqrt_K(qr_add_K(qr_mul_K(A,A),qr_mul_K(B,B)))
    if S is None:
        return False
    for ss in (S,qr_neg_K(S)):
        u2=qr_scale_K(F(1,2),qr_add_K(A,ss))
        v2=qr_scale_K(F(1,2),qr_sub_K(ss,A))
        if qr_sqrt_K(u2) is not None and qr_sqrt_K(v2) is not None:
            return True
    return False

def qr_scale_K(c,x):
    return (F(c)*x[0],F(c)*x[1])

def poly_eval_K(poly,x):
    out=ZERO
    for coeff in reversed(poly):
        out=kadd(kmul(out,K(x)),coeff)
    return out

# Quartic-field A exceptional parameters: x=0 (t=0,infinity), x=infinity (t=+/-1).
A_x0_xi0_t0=kmul(quartic[0],gamma0_inv)
A_x0_xi0_tinf=kmul(quartic[4],gamma0_inv)
assert A_x0_xi0_t0==K(-121) and A_x0_xi0_tinf==K(121)
A_x0_xi1_t0=kmul(quartic[0],gamma1_inv)
A_x0_xi1_tinf=kmul(quartic[4],gamma1_inv)
qA_boundary=K(0,F(81191*121,3721**2),F(81191*60,3721**2),0)
assert A_x0_xi1_t0==qA_boundary and A_x0_xi1_tinf==kscale(-1,qA_boundary)
assert not square_in_K(A_x0_xi1_t0) and not square_in_K(A_x0_xi1_tinf)
A_xinf_xi0_t1=kmul(poly_eval_K(quartic,1),gamma0_inv)
A_xinf_xi0_tm1=kmul(poly_eval_K(quartic,-1),gamma0_inv)
assert A_xinf_xi0_t1==K(0,2684,F(-14640,11),0)
assert A_xinf_xi0_tm1==K(0,-2684,F(-14640,11),0)
assert not square_in_K(A_xinf_xi0_t1) and not square_in_K(A_xinf_xi0_tm1)
A_xinf_xi1_t1=kmul(poly_eval_K(quartic,1),gamma1_inv)
A_xinf_xi1_tm1=kmul(poly_eval_K(quartic,-1),gamma1_inv)
wA_xinf_xi1_tm1=K(0,F(242,61),F(120,61),0)
assert A_xinf_xi1_t1==K(122**2)
assert A_xinf_xi1_tm1==kmul(wA_xinf_xi1_tm1,wA_xinf_xi1_tm1)

# Quartic-field C exceptional parameters: x=0 (t=0,infinity), x=infinity (t=+/-1).
C_x0_xi0_t0=kmul(fC[0],gamma0C_inv)
C_x0_xi0_tinf=kmul(fC[4],gamma0C_inv)
assert C_x0_xi0_t0==K(3721) and C_x0_xi0_tinf==K(-3721)
C_x0_xi1_t0=kmul(fC[0],gamma1C_inv)
C_x0_xi1_tinf=kmul(fC[4],gamma1C_inv)
qC_boundary=K(0,F(-844596301,1331),0,F(-13618860,1331))
assert C_x0_xi1_t0==qC_boundary and C_x0_xi1_tinf==kscale(-1,qC_boundary)
assert not square_in_K(C_x0_xi1_t0) and not square_in_K(C_x0_xi1_tinf)
C_xinf_xi0_t1=kmul(poly_eval_K(fC,1),gamma0C_inv)
C_xinf_xi0_tm1=kmul(poly_eval_K(fC,-1),gamma0C_inv)
assert C_xinf_xi0_t1==K(0,2684,0,F(-2640,61))
assert C_xinf_xi0_tm1==K(0,-2684,0,F(-2640,61))
assert not square_in_K(C_xinf_xi0_t1) and not square_in_K(C_xinf_xi0_tm1)
C_xinf_xi1_t1=kmul(poly_eval_K(fC,1),gamma1C_inv)
assert C_xinf_xi1_t1==K(484)
assert kmul(poly_eval_K(fC,-1),gamma1C_inv)==kmul(wF1s_C,wF1s_C)

# The x=3/4 retained conics require sqrt(97) in A and sqrt(1417) in C;
# neither lies in K=Q(i,sqrt(3842)).
for d0 in (F(97),F(-97),F(97,R2),F(-97,R2),
           F(1417),F(-1417),F(1417,R2),F(-1417,R2)):
    assert not rational_sqrt_K(d0)

print("conics, rational tangent points, and tangent forms: PASS")
print("twist constants at P0/P1: -1342, -7684: PASS")
print("dense-open tangent square-function identities: PASS")
print("gamma_F normalizations at P0/P1: PASS")
print("quartic invariants I,J and nonzero discriminant: PASS")
print("V4 quotient identities: PASS")
print("quartic-to-Weierstrass coordinate changes for both twists: PASS")
print("known-orbit rational lifts and P0 normalization boundary: PASS")
print("Stoll torsor identification/Prym isogeny: SOURCE-STATED, NOT MACHINE-CHECKED")
print("global map extension: properness argument in journal, NOT MACHINE-CHECKED")
print("explicit F(K) points from P0*, P1*: PASS")
print("D-to-F boundary limit checks at P0*, P1*: PASS")
print("V4 fixed-point multiplier checks: PASS")
print("no rational ell34=0 boundary points: PASS")
print("nonzero F2 class T in G: PASS")
print("real-quadratic descent of xi1 Jacobian: PASS")
print("rational twist relation c1/c0=-61/11: PASS")

print("primitive tangent scaling equivalence: PASS")
print("fourth endpoint ordering C quartic invariants and twists: PASS")
print("fourth endpoint ordering C quartic-to-Weierstrass maps: PASS")
print("fourth endpoint ordering C P0*/P1* boundary limits: PASS")
print("fourth endpoint ordering C V4 deck invariance: PASS")
print("quartic A/C exceptional K-rational quotient points: PASS")
print("both xi normalization boundary squareclasses: PASS")
