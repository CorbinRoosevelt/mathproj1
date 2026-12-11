#!/usr/bin/env python3
"""Exact checks for the six split-line curves on the perfect-cuboid K3 base."""
import itertools
import sympy as sp

I = sp.I
sqrt2 = sp.sqrt(2)
x, y, z, t = sp.symbols("x y z t")
lines = [(1,I,0),(1,-I,0),(1,0,-1),(1,0,1),(0,1,-1),(0,1,1)]
R = (x**2+y**2)*(x**2-z**2)*(y**2-z**2)
m = x*y*z
S = x**2+y**2-z**2

nodes = {}
for i,j in itertools.combinations(range(6),2):
    p = sp.Matrix(lines[i]).cross(sp.Matrix(lines[j]))
    first = next(v for v in p if v != 0)
    nodes[(i,j)] = tuple(sp.simplify(v/first) for v in p)

def pairings(items):
    if not items:
        yield ()
        return
    a = items[0]
    for k in range(1,len(items)):
        b = items[k]
        rest = items[1:k]+items[k+1:]
        for tail in pairings(rest):
            yield ((a,b),)+tail

good = []
for matching in pairings(tuple(range(6))):
    pts = [nodes[tuple(sorted(pair))] for pair in matching]
    if sp.simplify(sp.Matrix(pts).det()) == 0:
        good.append((matching,pts))
assert len(list(pairings(tuple(range(6))))) == 15
assert len(good) == 6

line_coeffs = set()
for _,pts in good:
    c = sp.Matrix(pts[0]).cross(sp.Matrix(pts[1]))
    c = tuple(sp.simplify(v) for v in c)
    first = next(v for v in c if v != 0)
    line_coeffs.add(tuple(sp.simplify(v/first) for v in c))
expected_coeffs = {
    (1,-1,0),(1,1,0),(0,1,-I),(0,1,I),(1,0,I),(1,0,-I)
}
assert line_coeffs == expected_coeffs, (line_coeffs,expected_coeffs)

# (substitution, chosen square root kappa, numerator sign, denominator sign)
cases = [
    ({x:1,y:1,z:t}, sqrt2*(1-t**2), -1, 1),
    ({x:1,y:-1,z:t}, sqrt2*(1-t**2), 1, -1),
    ({x:t,y:I,z:1}, I*sqrt2*(t**2-1), -1, -1),
    ({x:t,y:-I,z:1}, I*sqrt2*(t**2-1), 1, 1),
    ({x:I,y:t,z:1}, I*sqrt2*(t**2-1), -1, -1),
    ({x:-I,y:t,z:1}, I*sqrt2*(t**2-1), 1, 1),
]
for sub,kap,num_sign,den_sign in cases:
    rr = sp.factor(R.subs(sub))
    assert sp.simplify(kap**2-rr) == 0
    f = sp.factor((m*S/(m-kap)).subs(sub))
    expected_f = num_sign*t*(t**2-2)/(sqrt2*t**2+den_sign*t-sqrt2)
    assert sp.simplify(f-expected_f) == 0, (f,expected_f)

# Each denominator shares exactly one simple root with t(t^2-2).
# After cancellation, there are two simple finite zeros, one simple
# finite pole, and a simple pole at infinity: exactly four odd places.
for den_sign in (-1,1):
    num_poly = sp.Poly(t*(t**2-2),t,extension=sqrt2)
    den_poly = sp.Poly(sqrt2*t**2+den_sign*t-sqrt2,t,extension=sqrt2)
    common = sp.gcd(num_poly,den_poly)
    assert common.degree() == 1
    qn,rn = sp.div(num_poly,common)
    qd,rd = sp.div(den_poly,common)
    assert rn.is_zero and rd.is_zero
    assert qn.degree() == 2 and qd.degree() == 1
    assert sp.discriminant(qn.as_expr(),t) != 0
    assert sp.discriminant(qd.as_expr(),t) != 0
    assert sp.gcd(qn,qd).degree() == 0

print("exact split-line checks passed")
print("perfect matchings:",15)
print("collinear node matchings:",len(good))
print("split lines:",len(line_coeffs))
print("residual branch count on each rational component: b(D)=4")
