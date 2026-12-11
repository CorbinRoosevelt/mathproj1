"""Degree-one case of the rational-curve problem: t = g(s) with g Moebius.

A curve x -> (s(x), t(x)) lifts to the box variety iff  s t,  (s^2+1)(t^2+1),  (s^2-1)(t^2-1)
are squares in C(x).  For t = g(s), g Moebius, it must preserve the cusp set, so g is one of
the 24 octahedral rotations.  Each g that works gives a rational curve in P^1 x P^1 whose
(Z/2)^3-cover splits into 8 rational curves on the box variety.
"""
import itertools
import sympy as sp
s = sp.Symbol('s'); I = sp.I
cusps = [0, 1, -1, I, -I, sp.oo]
def mob(m, w):
    a, b, c, d = m
    if w == sp.oo:
        return sp.oo if c == 0 else sp.simplify(a / c)
    den = c * w + d
    return sp.oo if sp.simplify(den) == 0 else sp.simplify((a * w + b) / den)
# all Moebius maps permuting the 6 cusps: determined by images of 0, 1, oo
group = []
for i0, i1, iinf in itertools.permutations(cusps, 3):
    # solve for m with m(0)=i0, m(1)=i1, m(oo)=iinf
    a, b, c, d = sp.symbols('a b c d')
    eqs = []
    for x, y in [(0, i0), (1, i1), (sp.oo, iinf)]:
        if x == sp.oo:
            eqs.append(c if y == sp.oo else a - y * c)
        elif y == sp.oo:
            eqs.append(c * x + d)
        else:
            eqs.append(a * x + b - y * (c * x + d))
    sol = sp.solve(eqs + [d - 1], [a, b, c, d], dict=True) or sp.solve(eqs + [c - 1], [a, b, c, d], dict=True)
    if not sol:
        continue
    m = tuple(sp.simplify(sol[0][v]) for v in (a, b, c, d))
    if set(mob(m, w) for w in cusps) == set(cusps):
        group.append(m)
print("Moebius maps preserving the cusps:", len(group))
def is_square_Cx(f):
    f = sp.factor(sp.together(f), extension=I)
    num, den = sp.fraction(f)
    for part in (num, den):
        _, facs = sp.factor_list(part, s, extension=I)
        if any(e % 2 for _, e in facs):
            return False
    return True
good = []
for m in group:
    a, b, c, d = m
    t = (a * s + b) / (c * s + d)
    if all(is_square_Cx(f) for f in (s * t, (s**2 + 1) * (t**2 + 1), (s**2 - 1) * (t**2 - 1))):
        good.append(sp.simplify(t))
print("g giving rational curves:", good, "->", 8 * len(good), "rational curves on the box variety")
