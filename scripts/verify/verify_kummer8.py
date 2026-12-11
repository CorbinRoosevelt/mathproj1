"""Exact check of the Kummer description of K(s)(E_s[8]) over K(s), K = Q(i).
E_s: y^2 = x(x-1)(x-lam), lam = -(s^2-1)^2/(4 s^2). A point P is halvable over a field F iff
x(P), x(P)-1, x(P)-lam are all squares in F (2-descent for full 2-torsion; for P in 2E these
three classes multiply to a square). K(s)(E[8]) = K(s)(E[4])(sqrt of all these classes) since E[4] is K(s)-rational.
We compute the square classes in K(s)^*/K(s)^*2, i.e. (constant in Q(i)^*/squares, squarefree poly part).
"""
import sympy as sp
s = sp.symbols('s')
I = sp.I
lam = -(s**2 - 1)**2 / (4*s**2)
r0 = I*(s**2 - 1)/(2*s)               # sqrt(lam)
r1 = (s**2 + 1)/(2*s)                 # sqrt(1 - lam)
assert sp.simplify(r0**2 - lam) == 0 and sp.simplify(r1**2 - (1 - lam)) == 0
X4 = [r0, -r0, 1 + r1, 1 - r1, lam + r0*r1*I*(-1)**0, lam - r0*r1*I]  # candidate halves of (lam,0)
# verify the last two: halves of (lam,0) have x = lam +- sqrt(lam^2 - lam)
sq = sp.sqrt(sp.factor(lam**2 - lam))
X4 = [r0, -r0, 1 + r1, 1 - r1]
c = sp.factor(lam**2 - lam)
# lam^2 - lam = lam(lam-1) = -r0^2 r1^2 ; sqrt = I*r0*r1
assert sp.simplify((I*r0*r1)**2 - (lam**2 - lam)) == 0
X4 += [lam + I*r0*r1, lam - I*r0*r1]

def sqclass(expr):
    """square class of a nonzero element of Q(i)(s): (squarefree factors with odd multiplicity over Q(i), leading const)"""
    expr = sp.factor(sp.together(expr), extension=I)
    num, den = sp.fraction(expr)
    f = sp.factor_list(sp.expand(num * den), s, extension=I)
    const, facs = f
    odd = sp.Mul(*[g for g, e in facs if e % 2])
    return sp.simplify(const), sp.expand(odd)

for xv in X4:
    xv = sp.factor(xv)
    classes = [sqclass(xv - e) for e in (0, 1, lam)]
    print("x(P4) =", xv)
    for e, cl in zip(("x", "x-1", "x-lam"), classes):
        print("   ", e, " class: const", cl[0], " poly", cl[1])
