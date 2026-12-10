#!/usr/bin/env python3
"""Exact checks for the six split-line curves on the perfect-cuboid K3 base."""
import itertools
import sympy as sp

I = sp.I
sqrt2 = sp.sqrt(2)
x, y, z, t = sp.symbols("x y z t")
lines = [
    (1, I, 0), (1, -I, 0),
    (1, 0, -1), (1, 0, 1),
    (0, 1, -1), (0, 1, 1),
]
R = (x**2 + y**2) * (x**2 - z**2) * (y**2 - z**2)
m = x*y*z
S = x**2 + y**2 - z**2

# Each node is indexed by the pair of branch lines meeting there.
nodes = {}
for i, j in itertools.combinations(range(6), 2):
    p = sp.Matrix(lines[i]).cross(sp.Matrix(lines[j]))
    first = next(v for v in p if v != 0)
    p = tuple(sp.simplify(v/first) for v in p)
    nodes[(i, j)] = p

def pairings(items):
    if not items:
        yield ()
        return
    a = items[0]
    for k in range(1, len(items)):
        b = items[k]
        rest = items[1:k] + items[k+1:]
        for tail in pairings(rest):
            yield ((a, b),) + tail

good = []
for matching in pairings(tuple(range(6))):
    pts = [nodes[tuple(sorted(pair))] for pair in matching]
    if sp.simplify(sp.Matrix(pts).det()) == 0:
        good.append((matching, pts))

assert len(list(pairings(tuple(range(6))))) == 15
assert len(good) == 6

expected = {
    (0, 1, 0),   # x-y
    (0, 1, 0),   # x+y, distinguished below by sign normalization
}
# Determine the six lines from cross products and normalize coefficients.
line_coeffs = set()
for _, pts in good:
    c = sp.Matrix(pts[0]).cross(sp.Matrix(pts[1]))
    c = tuple(sp.simplify(v) for v in c)
    first = next(v for v in c if v != 0)
    c = tuple(sp.simplify(v/first) for v in c)
    line_coeffs.add(c)

expected_coeffs = {
    (-1, 1, 0), (1, 1, 0),
    (0, 1, -I), (0, 1, I),
    (1, 0, I), (1, 0, -I),
}
assert line_coeffs == expected_coeffs, (line_coeffs, expected_coeffs)

# Check the representative restrictions and the residual function f.
cases = [
    ({x: 1, y: 1, z: t}, sqrt2*(1-t**2), -1),
    ({x: 1, y: -1, z: t}, sqrt2*(1-t**2), 1),
    ({x: t, y: I, z: 1}, I*sqrt2*(t**2-1), -1),
    ({x: t, y: -I, z: 1}, I*sqrt2*(t**2-1), 1),
    ({x: I, y: t, z: 1}, I*sqrt2*(t**2-1), -1),
    ({x: -I, y: t, z: 1}, I*sqrt2*(t**2-1), 1),
]
for sub, kap, sign in cases:
    rr = sp.factor(R.subs(sub))
    assert sp.simplify(kap**2 - rr) == 0
    f = sp.factor((m*S/(m-kap)).subs(sub))
    expected_f = sign * t*(t**2-2) / (
        sqrt2*t**2 + sign*t - sqrt2
    )
    assert sp.simplify(f - expected_f) == 0

# For each sign, the denominator has exactly one common simple root
# with t*(t^2-2); cancellation leaves two simple zeros, one finite
# simple pole, and a simple pole at infinity.
for sign in (-1, 1):
    num = t*(t**2-2)
    den = sqrt2*t**2 + sign*t - sqrt2
    gcd = sp.gcd(sp.Poly(num, t, extension=sqrt2),
                 sp.Poly(den, t, extension=sqrt2))
    assert sp.degree(gcd) == 1
    reduced_num = sp.cancel(num/gcd.as_expr())
    reduced_den = sp.cancel(den/gcd.as_expr())
    assert sp.degree(reduced_num, t) == 2
    assert sp.degree(reduced_den, t) == 1
    assert sp.discriminant(sp.Poly(reduced_num, t), t) != 0
    assert sp.discriminant(sp.Poly(reduced_den, t), t) != 0
    assert sp.gcd(sp.Poly(reduced_num, t, extension=sqrt2),
                  sp.Poly(reduced_den, t, extension=sqrt2)).degree() == 0

print("exact split-line checks passed")
print("perfect matchings:", 15)
print("collinear node matchings:", len(good))
print("split lines:", len(line_coeffs))
print("residual branch count on each rational component: b(D)=4")
