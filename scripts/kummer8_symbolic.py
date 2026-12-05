"""Symbolic check (all s): the Kummer classes of E_s[8] lie in <s, s^2+1, s^2-1, 2, i>.
Prints x(2P) for the six 4-torsion x-coordinates (must be 0, 0, 1, 1, lambda, lambda)
and the odd-multiplicity factors / constants of every x(P) - e_j."""
import sympy as sp
s=sp.Symbol('s'); I=sp.I
lam=-(s**2-1)**2/(4*s**2)
e=[sp.Integer(0),sp.Integer(1),lam]
# all 4-torsion x-coordinates (halves of the three 2-torsion points)
r_lam=I*(s**2-1)/(2*s); r_1ml=(s**2+1)/(2*s)
xs=[ r_lam, -r_lam, 1+r_1ml, 1-r_1ml, lam+(s**4-1)/(4*s**2), lam-(s**4-1)/(4*s**2)]
# check they are 4-torsion halves: x - e_j products etc. Verify (x-e1)(x-e2)(x-e3) is a square-compatible: skip, check doubling
def dbl_x(x):
    # x(2P) for y^2=f(x): (x^2 - ... ) use formula x(2P) = (f'(x)^2/(4f(x))) - (sum e) - 2x... simpler: lambda=f'/(2y)
    f=x*(x-1)*(x-lam); fp=sp.diff(sp.Symbol('t')*(sp.Symbol('t')-1)*(sp.Symbol('t')-lam),sp.Symbol('t')).subs(sp.Symbol('t'),x)
    return sp.simplify(fp**2/(4*f) + (1+lam) - 2*x)
for x in xs:
    print('2P x =', sp.factor(dbl_x(x)))
classes=set()
for x in xs:
    for ej in e:
        v=sp.factor(sp.together(x-ej), extension=I)
        c,facs=sp.factor_list(sp.numer(sp.together(v))*sp.denom(sp.together(v)), s, extension=I)
        odd=[f for f,k in facs if k%2]
        classes.add((sp.nsimplify(c), tuple(sorted(map(str,odd)))))
for c in sorted(classes, key=str): print(c)
