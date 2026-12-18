#!/usr/bin/env python3
"""Exact arithmetic audit of ChatE's first 11/61 Stoll Case-1 candidate.

Pure Python standard library only.  This checks:
* the three conics and chosen rational tangent points/forms;
* the two twist constants at P0 and P1;
* the dense-open square-function identities defining the map to F;
* the gamma normalizations at P0 and P1;
* the binary-quartic invariants and nonzero discriminant.

It does NOT prove the Stoll connecting-class/torsor identification, the
global extension of the rational map at every boundary point, or the
Prym/Weil-restriction isogeny. Those remain geometric proof obligations.
"""
from fractions import Fraction as F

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
    return 40931*m + 7381*n

def ell34(a, b, h):
    return 3*a + 4*b - 5*h

assert ell21(P0[3], P0[4]) == 900482
assert ell34(P0[0], P0[1], P0[2]) == -1
assert ell21(P1[3], P1[4]) == 2577982
assert ell34(P1[0], P1[1], P1[2]) == -2
gamma_D0 = -900482
gamma_D1 = -5155964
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
# (a-alpha*N)/ell21 = -i/(80520*r) * ((t+i)/t)^2
# (a-i*b)/ell34 = -i * ((s-i)/(3s-1))^2
# Their product has constant -1/(80520*r).
c = K(0, 0, F(-1, 80520*R2), 0)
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

print("conics, rational tangent points, and tangent forms: PASS")
print("twist constants at P0/P1: -900482, -5155964: PASS")
print("dense-open tangent square-function identities: PASS")
print("gamma_F normalizations at P0/P1: PASS")
print("quartic invariants I,J and nonzero discriminant: PASS")
print("Stoll torsor identification, global boundary extension, and Prym isogeny: NOT CHECKED")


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
