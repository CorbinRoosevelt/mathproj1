#!/usr/bin/env python3
"""Exact 2-isogeny descent for the C5 discriminant elliptic curve.

D0: z^2=(rho^2-1024)(rho^2-26244) maps by (X,Y)=(rho^2,rho*z)
to E_D: Y^2=X(X-1024)(X-26244), which is Q-isomorphic to
E: y^2=x^3-6817*x^2+1296^2*x.

The 2-isogenous curve is E': y^2=x^3+13634*x^2+6305^2*x.
The image sets are exactly Im(alpha_E)={1} and
Im(beta_E')={+/-1,+/-65,+/-97,+/-6305}; hence rank(E)=rank(D0)=1.
"""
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
    """Check both charts e=1 and M=1 for N^2=d*M^4+a*M^2*e^2+(b/d)*e^4."""
    assert b%d==0
    m=p**k
    bd=b//d
    for M in range(m):
        if square_mod_pk(d*M**4+a*M*M+bd,p,k):
            return True
    for e in range(m):
        if square_mod_pk(d+a*e*e+bd*e**4,p,k):
            return True
    return False


def assert_obstructed(a,b,ds,p,k):
    for d in ds:
        assert not has_projective_solution_mod(a,b,d,p,k),(a,b,d,p,k)


# E: y^2=x^3-6817*x^2+1296^2*x.
a,b=-6817,1296**2
assert b==2**8*3**8
# Squarefree divisors supported on {2,3}: +/-1,+/-2,+/-3,+/-6.
assert_obstructed(a,b,[2,-2],5,1)
assert_obstructed(a,b,[3,6,-3,-6],3,8)
# d=-1 has no real point: every nonzero term of
# -M^4-6817*M^2*e^2-1296^2*e^4 is negative.
# d=1 is represented by O. Therefore Im(alpha_E)={1}.

# E': y^2=x^3+13634*x^2+6305^2*x.
ap,bp=-2*a,a*a-4*b
assert (ap,bp)==(13634,6305**2)
assert bp==5**2*13**2*97**2
# The 16 squarefree divisor candidates are +/-1,+/-5,+/-13,+/-65,
# +/-97,+/-485,+/-1261,+/-6305.
assert_obstructed(ap,bp,[5,13,485,1261],2,9)       # modulo 512
assert_obstructed(ap,bp,[-5,-13,-485,-1261],2,10)  # modulo 1024
# Remaining classes are +/-1,+/-65,+/-97,+/-6305.

# Global representatives:
# 1: O.  -1: (-4225,0), a rational 2-torsion point.
assert 0==(-4225)**3+ap*(-4225)**2+bp*(-4225)
# 6305: (6305,1021410); -6305: (-6305,201760).
for x,y in [(6305,1021410),(-6305,201760)]:
    assert y*y==x**3+ap*x*x+bp*x
# 97: quartic solution (M,e,N)=(487,113,10656754).
d,M,e,N=97,487,113,10656754
assert N**2==d*M**4+ap*M*M*e*e+(bp//d)*e**4
# Products in Q*/Q*2 give classes 65=6305*97 and their negatives.
# Thus all eight locally surviving classes are globally represented.

alpha_size=1
beta_size=8
assert alpha_size*beta_size//4==2
rank_E=1
rank_D0=rank_E
print("PASS: Im(alpha_E)={1}; Im(beta_E') has exactly 8 classes.")
print("      rank(E)=rank(D0)=1.")
