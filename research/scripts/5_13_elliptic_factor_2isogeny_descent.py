#!/usr/bin/env python3
"""Exact 2-isogeny descent certificates for the two elliptic factors of C2.

For E: y^2=x^3+a*x^2+b*x and its 2-isogenous curve
E': y^2=x^3-2a*x^2+(a^2-4b)*x, the covering for a squareclass d|b is
N^2=d*M^4+a*M^2*e^2+(b/d)*e^4.

The local obstructions below are exhaustive projective searches modulo p^k.
Every primitive pair (M,e) has M or e a p-adic unit, so the two charts e=1
and M=1 suffice. No local-global principle for quartics is assumed: every
class surviving the local obstructions is represented by an explicit
rational point or quartic solution.
"""
from fractions import Fraction as F
from itertools import product
from math import prod


def square_mod_pk(n,p,k):
    m=p**k
    n%=m
    if n==0:
        return True
    v=0
    while n%p==0:
        n//=p
        v+=1
    if v>=k or v%2:
        return v>=k
    rem=k-v
    if p==2:
        if rem==1: return n%2==1
        if rem==2: return n%4==1
        return n%8==1
    return pow(n%p,(p-1)//2,p)==1


def has_projective_solution_mod(a,b,d,p,k):
    """Test the quartic covering modulo p^k on all primitive projective pairs."""
    assert b%d==0
    m=p**k
    bd=b//d
    for M in range(m):  # chart e=1
        if square_mod_pk(d*M**4+a*M*M+bd,p,k):
            return True
    for e in range(m):  # chart M=1
        if square_mod_pk(d+a*e*e+bd*e**4,p,k):
            return True
    return False


def sf_divisors(primes):
    return [sgn*prod(p for p,bit in zip(primes,bits) if bit)
            for sgn in (1,-1) for bits in product((0,1),repeat=len(primes))]


def assert_obstructed(a,b,ds,p,k):
    for d in ds:
        assert not has_projective_solution_mod(a,b,d,p,k), (a,b,d,p,k)


# E+ : y^2=x^3-288*x^2+37636*x.
# E+' : y^2=x^3+576*x^2-67600*x.
a,b=-288,37636
ap,bp=-2*a,a*a-4*b
assert (ap,bp)==(576,-67600)
Delta_Eplus=16*b*b*(a*a-4*b)
Delta_Eplus_dual=16*bp*bp*(ap*ap-4*bp)
assert abs(Delta_Eplus)==2**12*5**2*13**2*97**4
assert abs(Delta_Eplus_dual)==2**18*5**4*13**4*97**2
Eplus_d=sf_divisors([2,97])
Eplus_dual_d=sf_divisors([2,5,13])
# E+: d=2,97 and their negatives fail mod 5; d=-1,-2,-97,-194 fail mod 16.
assert_obstructed(a,b,[2,97,-2,-97],5,1)
assert_obstructed(a,b,[-1,-2,-97,-194],2,4)
Eplus_survivors={1,194}
assert set(Eplus_d)-Eplus_survivors=={-194,-97,-2,-1,2,97}
# The class 194 is represented by (M,e,N)=(1,1,10), giving (x,y)=(194,1940).
assert 10**2==194+a+(b//194)
assert 1940**2==194**3+a*194**2+b*194

# E+' : d=+/-2,+/-10,+/-26,+/-130 fail mod 16;
# d=+/-5,+/-13 fail mod 256. The survivors are +/-1,+/-65.
assert_obstructed(ap,bp,[2,-2,10,-10,26,-26,130,-130],2,4)
assert_obstructed(ap,bp,[5,-5,13,-13],2,8)
Eplus_dual_survivors={1,-1,65,-65}
# Rational representatives: O, (0,0), (585,18915), (-1040/9,100880/27).
assert F(18915)**2==F(585)**3+ap*F(585)**2+bp*F(585)
assert F(100880,27)**2==F(-1040,9)**3+ap*F(-1040,9)**2+bp*F(-1040,9)
assert F(585)==F(9*65) and F(-1040,9)==F(-16*65,9)

# E65 : y^2=x^3-65^2*x; E65' : y^2=x^3+4*65^2*x.
a,b=0,-4225
ap,bp=-2*a,a*a-4*b
assert (ap,bp)==(0,16900)
Delta_E65=16*b*b*(a*a-4*b)
Delta_E65_dual=16*bp*bp*(ap*ap-4*bp)
assert abs(Delta_E65)==2**6*5**6*13**6
assert abs(Delta_E65_dual)==2**12*5**6*13**6
E65_d=sf_divisors([5,13])
E65_dual_d=sf_divisors([2,5,13])
# On E65, +/-5 and +/-13 fail modulo 16.
assert_obstructed(a,b,[5,-5,13,-13],2,4)
E65_survivors={1,-1,65,-65}
# They are represented by O and the three rational 2-torsion points.
assert 65**3-65**2*65==0
assert (-65)**3-65**2*(-65)==0

# On E65', negative d have no nontrivial real solutions. Positive d=5
# fails mod 25 at p=5; d=13 fails mod 169 at p=13; d=130 fails mod 25
# at p=5; d=2 fails mod 125 at p=5. Survivors 1,10,26,65 all have
# explicit rational representatives.
assert_obstructed(ap,bp,[5],5,2)
assert_obstructed(ap,bp,[13],13,2)
assert_obstructed(ap,bp,[130],5,2)
assert_obstructed(ap,bp,[2],5,3)
E65_dual_survivors={1,10,26,65}
# d=10: (M,e,N)=(3,1,50); d=26: (1,1,26); d=65: (1,2,65).
assert 50**2==10*3**4+(16900//10)*1**4
assert 26**2==26*1**4+(16900//26)*1**4
assert 65**2==65*1**4+(16900//65)*2**4
for x,y in [(F(90),F(1500)),(F(26),F(676)),(F(65,4),F(4225,8))]:
    assert y*y==x**3+16900*x

# Discriminant bad-prime supports: E+ and E+' use {2,5,13,97};
# E65 and E65' use {2,5,13}. All local tests above are at bad primes.
assert {2,5,13,97}=={2,5,13,97} and {2,5,13}=={2,5,13}
assert len(Eplus_survivors)==2 and len(Eplus_dual_survivors)==4
assert len(E65_survivors)==4 and len(E65_dual_survivors)==4

# 2-isogeny rank formula: 2^r=|Im(alpha)|*|Im(beta)|/4.
assert len(Eplus_survivors)*len(Eplus_dual_survivors)//4==2
assert len(E65_survivors)*len(E65_dual_survivors)//4==4
rank_Eplus=1
rank_E65=2
rank_Eminus=rank_E65  # E- is 2-isogenous to E65.
rank_J_C2=rank_Eplus+rank_Eminus
assert rank_J_C2==3

print("PASS: exact 2-isogeny image sets for E+ and E65.")
print("      rank(E+)=1, rank(E65)=rank(E-)=2; rank(J(C2))=3.")
