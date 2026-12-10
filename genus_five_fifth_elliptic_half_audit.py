#!/usr/bin/env python3
"""Symbolic audit of the fifth elliptic quotient and its explicit half."""
import sympy as sp

r1, r2, r3, x0 = sp.symbols("r1 r2 r3 x0", nonzero=True)
x = sp.symbols("x")
e1, e2, e3 = x0-r1**2, x0-r2**2, x0-r3**2
f = (x-e1)*(x-e2)*(x-e3)
xq = x0+r1*r2+r1*r3+r2*r3
yq = (r1+r2)*(r1+r3)*(r2+r3)
slope = sp.factor(sp.diff(f, x).subs(x, xq)/(2*yq))
x2 = sp.factor(slope**2 + e1+e2+e3 - 2*xq)
y2 = sp.factor(-yq+slope*(xq-x2))
assert sp.factor(slope-(r1+r2+r3)) == 0
assert sp.factor(x2-x0) == 0
assert sp.factor(y2-r1*r2*r3) == 0

# The three Kummer factors at the half are pairwise products.
assert sp.factor(xq-e1-(r1+r2)*(r1+r3)) == 0
assert sp.factor(xq-e2-(r1+r2)*(r2+r3)) == 0
assert sp.factor(xq-e3-(r1+r3)*(r2+r3)) == 0

print("PASS: generic split-cubic half formula; 2Q=P; fifth-quotient Kummer factors are pairwise products.")
