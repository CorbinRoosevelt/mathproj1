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
assert sp.factor(xq-e1-(r1+r2)*(r1+r3)) == 0
assert sp.factor(xq-e2-(r1+r2)*(r2+r3)) == 0
assert sp.factor(xq-e3-(r1+r3)*(r2+r3)) == 0

# Symbolic reductions for the weighted-sum difference identities.
U,V,W,A,B,C,E,F,G,D = sp.symbols("U V W A B C E F G D")
expr1 = V**2*E**2-U**2*G**2-(V**2-U**2)*B**2
expr2 = W**2*E**2-U**2*D**2-V**2*B**2
expr3 = W**2*G**2-V**2*D**2-U**2*B**2
# Substituting C=VA/U, W^2=U^2+V^2,
# E^2=A^2+B^2, G^2=B^2+C^2, F^2=A^2+C^2, D^2=B^2+F^2:
C2 = V**2*A**2/U**2
G2 = B**2+C2
F2 = A**2+C2
D2 = B**2+F2
W2 = U**2+V**2
assert sp.factor(expr1.subs({E**2:A**2+B**2,G**2:G2,C**2:C2})) == 0
assert sp.factor(expr2.subs({E**2:A**2+B**2,D**2:D2,W**2:W2})) == 0
assert sp.factor(expr3.subs({G**2:G2,D**2:D2,W**2:W2,C**2:C2,F**2:F2})) == 0

from math import gcd

# Finite corroboration of the exceptional-prime splitting lemma.
for m in range(2, 40):
    for n in range(1, m):
        if gcd(m, n) != 1 or (m + n) % 2 == 0:
            continue
        U0, V0, W0 = m*m-n*n, 2*m*n, m*m+n*n
        delta = abs(V0*V0-U0*U0)
        for p in sp.factorint(delta):
            if p == 2:
                continue
            assert pow(2, (p-1)//2, p) == 1
            assert p % 8 in (1, 7)
            assert (p % 8 == 1) == (p % 4 == 1)

print("PASS: generic split-cubic half formula; pairwise-product Kummer coordinates; three weighted-sum difference identities.")
