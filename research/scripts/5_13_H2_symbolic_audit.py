#!/usr/bin/env python3
"""Independent exact audit of the replacement 5/13 genus-two obstruction.

Uses only the Python standard library.  It checks:
  * the finite 2-isogeny descent for E_H;
  * good-reduction point counts and the listed torsion points;
  * the quotient involution and both elliptic quotient identities as
    polynomial/rational-function identities (not sample substitutions);
  * the G3 -> H map as an exact rational-function identity;
  * the interval implication and compatible quotient x-coordinates.
"""
from fractions import Fraction as F
from itertools import product
from math import prod

# --------------------------------------------------------------------
# Exact local 2-isogeny descent for E_H and its 2-isogenous curve.
# --------------------------------------------------------------------
def is_square_mod(n, modulus):
    squares = {(x * x) % modulus for x in range(modulus)}
    return n % modulus in squares

def has_projective_solution_mod(a, b, d, p, exponent):
    """Test N^2=d M^4+a M^2 e^2+(b/d)e^4 on both primitive charts."""
    assert b % d == 0
    modulus = p ** exponent
    bd = b // d
    # If e is a unit, scale e=1.
    for M in range(modulus):
        rhs = d * M**4 + a * M**2 + bd
        if is_square_mod(rhs, modulus):
            return True
    # If M is a unit, scale M=1.
    for e in range(modulus):
        rhs = d + a * e**2 + bd * e**4
        if is_square_mod(rhs, modulus):
            return True
    return False

def signed_squarefree_divisors(primes):
    return [
        sign * prod(p for p, bit in zip(primes, bits) if bit)
        for bits in product((0, 1), repeat=len(primes))
        for sign in (1, -1)
    ]

A, B = 119, -3600
A2, B2 = -238, 28561
MODULI = ((2, 8), (3, 3), (5, 3), (13, 2))
candidates_E = signed_squarefree_divisors((2, 3, 5))
candidates_E2 = signed_squarefree_divisors((13,))
image_E = {
    d for d in candidates_E
    if all(has_projective_solution_mod(A, B, d, p, k)
           for p, k in MODULI)
}
image_E2 = {
    d for d in candidates_E2
    if all(has_projective_solution_mod(A2, B2, d, p, k)
           for p, k in MODULI)
}
assert image_E == {-10, -1, 1, 10}, image_E
assert image_E2 == {1}, image_E2
assert len(image_E) * len(image_E2) // 4 == 1
# The standard 2-isogeny rank formula gives rank(E_H)=0.

# --------------------------------------------------------------------
# Exact point counts and torsion certificate.
# --------------------------------------------------------------------
def count_EH_mod(p):
    return 1 + sum(
        1
        for x in range(p)
        for y in range(p)
        if (y*y - (x**3 + A*x*x + B*x)) % p == 0
    )

assert count_EH_mod(7) == 8
assert count_EH_mod(11) == 16
# The discriminant is supported on 2,3,5,13, so both are good primes.
# Prime-to-7 torsion injects mod 7; 7-primary torsion injects mod 11.
# Therefore rational torsion has order at most 8.
def on_EH(x, y):
    return y*y == x**3 + A*x*x + B*x

torsion = [
    None,
    (0, 0), (25, 0), (-144, 0),
    (-40, 520), (-40, -520), (90, 1170), (90, -1170),
]
assert all(on_EH(*P) for P in torsion[1:])
assert len(set(torsion)) == 8
# Rank zero plus the torsion bound proves this is all of E_H(Q).
# Explicit rational points represent every surviving first-isogeny class.
assert B == -1 * 60**2
assert F(-40) == F(-10) * 2**2
assert F(90) == F(10) * 3**2
# The dual image class 1 is represented by the identity.

# --------------------------------------------------------------------
# Polynomial and rational-function arithmetic over Q.
# Polynomials are coefficient lists in ascending degree.
# Rational functions are (numerator polynomial, denominator polynomial).
# --------------------------------------------------------------------
def trim(p):
    p = list(map(F, p))
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p

def padd(a, b):
    n = max(len(a), len(b))
    return trim([
        (a[i] if i < len(a) else F(0))
        + (b[i] if i < len(b) else F(0))
        for i in range(n)
    ])

def pneg(a):
    return trim([-x for x in a])

def psub(a, b):
    return padd(a, pneg(b))

def pmul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)

def pscale(c, a):
    return trim([F(c)*x for x in a])

def ppow(a, n):
    out = [F(1)]
    for _ in range(n):
        out = pmul(out, a)
    return out

def radd(r, s):
    return (padd(pmul(r[0], s[1]), pmul(s[0], r[1])),
            pmul(r[1], s[1]))

def rneg(r):
    return (pneg(r[0]), r[1])

def rsub(r, s):
    return radd(r, rneg(s))

def rmul(r, s):
    return (pmul(r[0], s[0]), pmul(r[1], s[1]))

def rpow(r, n):
    assert n >= 0
    return (ppow(r[0], n), ppow(r[1], n))

def rpoly(poly, r):
    out = ([F(0)], [F(1)])
    for c in reversed(poly):
        out = radd(rmul(out, r), ([F(c)], [F(1)]))
    return out

def req(r, s):
    return psub(pmul(r[0], s[1]), pmul(s[0], r[1])) == [F(0)]

# --------------------------------------------------------------------
# Symbolic verification of H and its two elliptic quotient maps.
# --------------------------------------------------------------------
X = ([F(0), F(1)], [F(1)])
d, e, b, L = 20736, 16900, 18720, 27936
D = [F(d), F(1)]
Fpoly = pmul(
    pmul(pmul([F(0), F(1)], [F(d), F(1)]),
         [F(-e), F(1)]),
    [F(b*b), F(0), F(1)]
)
f = ([F(b*b), F(-d)], D)
r = ([F(b*b), F(0), F(1)], D)

# f(f(X))=X and F(f(X))=L^6 F(X)/(X+d)^6.
f_num_at_f = rpoly(f[0], f)
f_den_at_f = rpoly(f[1], f)
ff = rmul(f_num_at_f, (f_den_at_f[1], f_den_at_f[0]))
assert req(ff, X)
F_at_f = rpoly(Fpoly, f)
lhs = rmul(F_at_f, (ppow(D, 6), [F(1)]))
rhs = (pscale(L**6, Fpoly), [F(1)])
assert req(lhs, rhs)

# r is invariant under f.
assert req(rpoly(r[0], f), rmul(rpoly(r[1], f), r))

# The two exact quotient identities:
# F(X)(X+48672)^2/(X+d)^4 = r(r-e)(r+97344),
# F(X)(X-7200)^2/(X+d)^4 = r(r-e)(r-14400).
r_minus_e = radd(r, ([F(-e)], [F(1)]))
r_plus_97344 = radd(r, ([F(97344)], [F(1)]))
r_minus_14400 = radd(r, ([F(-14400)], [F(1)]))
lhs_plus = rmul(
    (Fpoly, [F(1)]),
    rmul((ppow([F(48672), F(1)], 2), [F(1)]),
         ([F(1)], ppow(D, 4)))
)
lhs_minus = rmul(
    (Fpoly, [F(1)]),
    rmul((ppow([F(-7200), F(1)], 2), [F(1)]),
         ([F(1)], ppow(D, 4)))
)
rhs_plus = rmul(rmul(r, r_minus_e), r_plus_97344)
rhs_minus = rmul(rmul(r, r_minus_e), r_minus_14400)
assert req(lhs_plus, rhs_plus)
assert req(lhs_minus, rhs_minus)

# The exact scalings send both quotient equations to E_H.
assert 676**3 == 26**6
assert 100**3 == 1000**2
x_plus = (F(1, 676), [F(1)])  # placeholder is replaced below by rational-function pair
x_plus = (pscale(F(1, 676), r[0]), r[1])
x_minus = radd((pscale(F(1, 100), r[0]), r[1]),
               ([F(-144)], [F(1)]))
xplus_minus_25 = radd(x_plus, ([F(-25)], [F(1)]))
xplus_plus_144 = radd(x_plus, ([F(144)], [F(1)]))
xminus_minus_25 = radd(x_minus, ([F(-25)], [F(1)]))
xminus_plus_144 = radd(x_minus, ([F(144)], [F(1)]))
yplus_sq = (rhs_plus[0], pscale(26**6, rhs_plus[1]))
yminus_sq = (rhs_minus[0], pscale(1000**2, rhs_minus[1]))
assert req(yplus_sq, rmul(rmul(x_plus, xplus_minus_25), xplus_plus_144))
assert req(yminus_sq, rmul(rmul(x_minus, xminus_minus_25), xminus_plus_144))

# Exact square identities used to remove apparent poles.
assert req(r_plus_97344,
           (ppow([F(48672), F(1)], 2), D))
assert req(r_minus_14400,
           (ppow([F(-7200), F(1)], 2), D))
assert b*b == d*e
assert L*L == b*b + d*d

# After scaling, x+=r/676 and x-=r/100-144 lie on
# E_H: y^2=x(x-25)(x+144), and x-=169/25*x+-144.
assert F(169, 25) == F(676, 100)
S = {F(0), F(25), F(-144), F(-40), F(90)}
compatible = {
    (xp, F(169, 25)*xp - 144)
    for xp in S
    if F(169, 25)*xp - 144 in S
}
assert compatible == {
    (F(0), F(-144)),
    (F(25), F(25)),
}

# --------------------------------------------------------------------
# Symbolic verification of G3 -> H and the interval obstruction.
# --------------------------------------------------------------------
t = ([F(0), F(1)], [F(1)])
a = 5184
Q = [F(a**4), F(-4*a**3), F(6*a*a + b*b), F(-4*a), F(1)]
# Q(t)=(t-a)^4+b^2*t^2
R = [F(1024*26244), F(-(1024+26244)), F(1)]
# R(t)=(t-1024)(t-26244)
X_t = (ppow([F(a*a), F(-2*a), F(1)], 1), [F(0), F(1)])
# X=(t-a)^2/t = t+a^2/t-2a
X_t = ([F(a*a), F(-2*a), F(1)], [F(0), F(1)])
X_plus_4a = radd(X_t, ([F(4*a)], [F(1)]))
X_minus_16900 = radd(X_t, ([F(-16900)], [F(1)]))
X_sq_plus_b2 = radd(rpow(X_t, 2), ([F(b*b)], [F(1)]))
F_at_Xt = rmul(
    rmul(rmul(X_t, X_plus_4a), X_minus_16900),
    X_sq_plus_b2
)
# omega^2 = t Q(t) R(t) (t^2-a^2)^2 / t^6
omega_sq = (
    pmul(pmul(pmul([F(0), F(1)], Q), R),
         ppow([F(-a*a), F(0), F(1)], 2)),
    ppow([F(0), F(1)], 6)
)
assert req(omega_sq, F_at_Xt)
# X-16900 = R(t)/t, hence t in (0,1024) forces X>16900.
assert req(X_minus_16900, (R, [F(0), F(1)]))

# r=0 has no rational X; r=16900 gives X=0 or 16900;
# r=infinity gives X=-20736 or the unique point at infinity.
assert b*b == e*d
# Thus H(Q) consists of the four rational branch points only.

print("PASS: alpha(E_H)={1,-1,10,-10}; alpha(E_H')={1}; rank(E_H)=0.")
print("PASS: #E_H(F_7)=8 and #E_H(F_11)=16; the eight listed points are all E_H(Q).")
print("PASS: both elliptic quotient maps and their common x-coordinate relation hold identically.")
print("PASS: the G3 -> H map is an exact rational-function identity.")
print("PASS: 0<t<1024 implies X>16900, impossible for H(Q).")
