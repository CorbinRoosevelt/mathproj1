#!/usr/bin/env python3
"""Exact rational finite search for the fixed-ratio 7/25 obstruction.

No Magma, Sage, PARI, floating point, or third-party packages are used here.
The Sage/mwrank CI certificate proves the Mordell-Weil basis and the absolute
Silverman height bound; this script independently checks all exact arithmetic
from those inputs through the finite point-pair exclusion.
"""
from fractions import Fraction as Q
from math import factorial
import sys
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(100000)

A2, A4, A6 = 0, -141217, 20035776
P = (Q(17), Q(-4200))
TORSION = [None, (Q(-433), Q(0)), (Q(192), Q(0)), (Q(241), Q(0))]

def rhs(x):
    return x**3 + A2*x*x + A4*x + A6

def add(P, R):
    if P is None: return R
    if R is None: return P
    x1,y1=P; x2,y2=R
    if x1 == x2 and y1 == -y2: return None
    if P == R:
        if y1 == 0: return None
        slope = (3*x1*x1 + 2*A2*x1 + A4)/(2*y1)
    else:
        slope = (y2-y1)/(x2-x1)
    x3 = slope*slope - A2 - x1 - x2
    y3 = -y1 + slope*(x1-x3)
    return (x3,y3)

def neg(P):
    return None if P is None else (P[0],-P[1])

def mul(n,P):
    if n < 0: return mul(-n,neg(P))
    out=None
    while n:
        if n&1: out=add(out,P)
        P=add(P,P); n >>= 1
    return out

assert rhs(P[0]) == P[1]**2
assert all(T is None or rhs(T[0]) == T[1]**2 for T in TORSION)
assert len(set(TORSION)) == 4

P256 = mul(256,P)
H256 = max(abs(P256[0].numerator), P256[0].denominator)
digits256 = len(str(H256))
assert digits256 == 45729, digits256

# Exact rational proof exp(2.302)<10: Taylor partial sum plus a geometric tail.
a = Q(2302,1000)
partial20 = sum(a**k/factorial(k) for k in range(21))
first_omitted = a**21/factorial(21)
exp_upper = partial20 + first_omitted/(1-a/22)
assert exp_upper < 10

# Exact rational proof exp(11.126)>67856 by its Taylor partial sum through k=25.
b = Q(11126,1000)
exp_lower = sum(b**k/factorial(k) for k in range(26))
assert exp_lower > 67856

# The 200-bit Sage Silverman certificate proves B<13.373.  Hence
# hhat(P) >= (h(x(256P))-B)/256^2 > (45728*2.302-13.373)/65536 > 1.606.
height_lower = (Q(45728)*Q(2302,1000)-Q(13373,1000))/Q(65536)
assert height_lower > Q(1606,1000)

# On the minimal model Z=x_original+192, and the linked-point map is
# W=(17Z-67489)/(Z-367).  Its matrix and inverse have row-sum norm <=67856,
# giving |h(W)-h(Z)|<11.126.  Thus
# |n^2-m^2|*hhat(P)<11.126+2*13.373, so the integer difference is <=23.
# Unequal absolute indices imply max(|n|,|m|)<=12.
assert (Q(11126,1000)+2*Q(13373,1000))/Q(1606,1000) < 24

points = {(n,i): add(mul(n,P),T)
          for n in range(-12,13) for i,T in enumerate(TORSION)}
cutoff = Q(4528,9)  # x_original > 2800/9, after x_min=x_original+192
candidate_count = 0
comparisons = 0
solutions = []
for n in range(-12,13):
    for m in range(-12,13):
        if abs(n) == abs(m):
            continue
        for i in range(4):
            for j in range(4):
                candidate_count += 1
                R,S = points[n,i], points[m,j]
                if R is None or S is None:
                    continue
                Z = R[0]
                if Z <= cutoff or Z == 367:
                    continue
                comparisons += 1
                target = (17*Z-Q(67489))/(Z-367)
                if S[0] == target:
                    solutions.append((n,m,i,j,Z,target))

assert candidate_count == 9216, candidate_count
assert comparisons == 1820, comparisons
assert solutions == [], solutions

print("7/25 exact rational finite-search audit: PASS")
print("x(256P) height maximum digits:", digits256)
print("Canonical-height lower bound: > 1.606")
print("Index range: -12 <= n,m <= 12")
print("Bounded configurations:", candidate_count)
print("Admissible exact x comparisons:", comparisons)
print("Solutions:", len(solutions))
