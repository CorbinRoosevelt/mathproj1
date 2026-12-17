#!/usr/bin/env python3
"""Exact rank-one 2-isogeny descent for the elliptic quotient E_Q of D.

D: z^2=Q(rho^2), Q(t)=(t-5184)^4+18720^2*t^2.
The involution rho -> -rho has quotient z^2=Q(t), a genus-one quartic.
This script maps that quartic to E: y^2=x(x+84240)(x+510705),
certifies rank(E)=1 by a complete 2-isogeny descent, and checks a
non-torsion point by good reduction.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

# ---- Quartic-to-Weierstrass transformation ----
a0, b0 = 5184, 18720
c0 = a0*a0 + F(b0*b0, 2)

# If X=z+t^2-2*a0*t-c0, the quartic equation is
# A(X)t^2+B(X)t+C(X)=0 with these exact polynomials.
# The discriminant is 8*(X+185836032)*(X+228966912)*(X+447316992).
def padd(a, b):
    n = max(len(a), len(b))
    out = [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0)
           for i in range(n)]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)

def pmul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i+j] += ai*bj
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)

def pscale(a, k):
    return tuple(k*x for x in a)

AX = (-808372224, -2)
BX = (4747857887232, 20736)
CX = (40119399147110400, 404186112, 1)
disc = padd(pmul(BX, BX), pscale(pmul(AX, CX), -4))
disc_expected = pscale(
    pmul(pmul((185836032, 1), (228966912, 1)), (447316992, 1)), 8
)
assert disc == disc_expected
assert (185836032, 228966912, 447316992) == tuple(
    512*n for n in (362961, 447201, 873666)
)
assert 8*512**3 == 32768**2

def quartic_to_E(t, z):
    X = z+t*t-2*a0*t-c0
    A = -2*X-808372224
    B = 20736*X+4747857887232
    Y = 2*A*t+B
    x = X/F(512)+362961
    y = Y/F(32768)
    return x, y

def Q(t):
    return (t-a0)**4+b0*b0*t*t

for t,z,expected in [
    (F(0), F(a0*a0), (F(20736),F(34012224))),
    (F(a0), F(b0*a0), (F(105300),F(-110880900))),
    (F(a0), F(-b0*a0), (F(-273780),F(-110880900))),
]:
    assert z*z == Q(t)
    P = quartic_to_E(t,z)
    assert P == expected

# ---- Elliptic curve and its 2-isogenous curve ----
# E: y^2=x^3+A*x^2+B*x.
A = 594945
B = 84240*510705
assert B == 43021789200
assert A*A-4*B == 3**16*5**2*13**2

Ap = -2*A
Bp = A*A-4*B
assert (Ap,Bp) == (-1189890,181872396225)
assert Bp == 3**16*5**2*13**2

def square_mod_pk(n, p, k):
    m = p**k
    n %= m
    if n == 0:
        return True
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    if v >= k:
        return True
    if v % 2:
        return False
    rem = k-v
    if p == 2:
        if rem == 1:
            return n % 2 == 1
        if rem == 2:
            return n % 4 == 1
        return n % 8 == 1
    return pow(n % p, (p-1)//2, p) == 1

def has_projective_solution_mod(a, b, d, p, k):
    """Both primitive charts for N^2=d*M^4+a*M^2*e^2+(b/d)*e^4."""
    assert b % d == 0
    m = p**k
    bd = b//d
    for M in range(m):  # e=1
        if square_mod_pk(d*M**4+a*M*M+bd, p, k):
            return True
    for e in range(m):  # M=1
        if square_mod_pk(d+a*e*e+bd*e**4, p, k):
            return True
    return False

def sf_divisors(primes):
    return [prod(p for p, bit in zip(primes, bits) if bit)
            for bits in product((0,1), repeat=len(primes))]

# E first-isogeny candidates: signed squarefree divisors of B.
cand_E = {s*d for d in sf_divisors((2,3,5,13,97)) for s in (1,-1)}
# Modulo 2^8 remove every class with 2 in its support.
# Modulo 3^8 remove every class with 3 in its support.
surv_E = {
    d for d in cand_E
    if has_projective_solution_mod(A,B,d,2,8)
    and has_projective_solution_mod(A,B,d,3,8)
}
H = {1,97,13,1261,-5,-485,-65,-6305}
assert surv_E == H | {-d for d in H}
# The remaining negative coset is removed because -1 has no primitive
# covering solution modulo 3^9.
assert not has_projective_solution_mod(A,B,-1,3,9)

# Every class in H is globally represented:
# 1: O; 97: (0,0); -65: (-84240,0); -6305: (-510705,0);
# 13: (105300,-110880900); -5: (-273780,-110880900).
def on_E(P):
    x,y=P
    return y*y == x**3+A*x*x+B*x
for P in [(0,0),(-84240,0),(-510705,0),
          (105300,-110880900),(-273780,-110880900)]:
    assert on_E(P)
assert 84240 == 65*36**2
assert 510705 == 6305*9**2
assert 105300 == 13*90**2
assert 273780 == 5*234**2
# Products in Q*/Q*2 give 1261=13*97, -485=(-5)*97,
# -65=(-5)*13, and -6305=(-5)*13*97.
alpha_size = 8

# Dual-isogeny candidates for E': signed squarefree divisors of B'.
cand_Ep = {s*d for d in sf_divisors((3,5,13)) for s in (1,-1)}
surv_Ep = {
    d for d in cand_Ep
    if has_projective_solution_mod(Ap,Bp,d,2,8)
    and has_projective_solution_mod(Ap,Bp,d,5,3)
    and has_projective_solution_mod(Ap,Bp,d,13,2)
}
assert surv_Ep == {1}  # 1 is represented by O.
beta_size = 1
assert alpha_size*beta_size//4 == 2
rank_E = 1

# ---- Explicit non-torsion certificate ----
P = (105300, -110880900)
def count_E_mod(p):
    ap, bp = A % p, B % p
    assert 16*bp*bp*(ap*ap-4*bp) % p != 0
    return 1 + sum(
        1 for x in range(p) for y in range(p)
        if (y*y-(x**3+ap*x*x+bp*x)) % p == 0
    )

def add_mod(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1,y1=P
    x2,y2=Q
    if x1 == x2 and (y1+y2) % p == 0:
        return None
    if P == Q:
        if y1 % p == 0:
            return None
        lam = (3*x1*x1+2*A*x1+B)*pow(2*y1,-1,p) % p
    else:
        lam = (y2-y1)*pow((x2-x1) % p,-1,p) % p
    x3 = (lam*lam-A-x1-x2) % p
    y3 = (-y1+lam*(x1-x3)) % p
    return x3,y3

def point_order_mod(P, p):
    P = (P[0] % p, P[1] % p)
    Q = None
    for n in range(1, 5*p+20):
        Q = add_mod(Q,P,p)
        if Q is None:
            return n
    raise AssertionError("order search bound failed")

orders = {p: count_E_mod(p) for p in (7,11,17,19)}
assert orders == {7:12,11:16,17:20,19:12}
assert point_order_mod(P,7) == 6
# Prime-to-p injectivity at these four good primes forces every rational
# torsion order to divide gcd(12,16,20,12)=4. Since P mod 7 has order 6,
# P cannot be torsion.
assert gcd(gcd(orders[7],orders[11]),gcd(orders[17],orders[19])) == 4
for omitted in (7,11,17,19):
    others = [orders[p] for p in (7,11,17,19) if p != omitted]
    assert gcd(gcd(others[0],others[1]),others[2]) == 4

print("PASS: E_Q is birational to y^2=x(x+84240)(x+510705).")
print("      Im(alpha_E) has size 8; Im(beta_E') has size 1.")
print("      The exact 2-isogeny formula gives rank(E_Q)=1.")
print(f"      Good-reduction orders={orders}; P mod 7 has order 6.")
