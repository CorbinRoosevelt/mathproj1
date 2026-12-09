# Exact rational-coefficient integral-section audit for the torsion-T surface.
# Requires SymPy. All polynomial arithmetic is over QQ.

import sympy as s

a, b, c, d, e, f, g, k = s.symbols("a b c d e f g k")
eqs = [
    d**2 - a**3,
    -3*a**2*b - 12*a**2 + 2*d*e,
    -3*a**2*c - 4*a**2 - 3*a*b**2 - 24*a*b - 32*a + 2*d*f + e**2 - 16,
    -6*a*b*c - 8*a*b - 24*a*c - 96*a - b**3 - 12*b**2 - 32*b
        + 2*d*g + 2*e*f + 128,
    -3*a*c**2 - 8*a*c - 3*b**2*c - 4*b**2 - 24*b*c - 96*b - 32*c
        + 2*e*g + f**2 - 576,
    -3*b*c**2 - 8*b*c - 12*c**2 - 96*c + 2*f*g,
    -c**3 - 4*c**2 + g**2,
]

# Lex order g > f > e > d > c > b > a.
G = s.groebner(eqs, g, f, e, d, c, b, a, order="lex")

a_elim = a*d*(a-1)**5*(a+1)*(a**2+4)**5*(25*a**2-16*a+4)
b_elim = a*d*(4*a+b+4)*(
    9*a**8 - 24*a**7 + 138*a**6 - 288*a**5 + 717*a**4
    - 1152*a**3 + 3016*a**2 + 800*a*b + 1664*a
    + 100*b**2 + 800*b + 2320
)
assert G.reduce(a_elim)[1] == 0
assert G.reduce(b_elim)[1] == 0

# Rational a != 0: d != 0, so a=1 (a=-1 contradicts d^2=a^3;
# the two quadratic factors have no rational roots). At a=1,
# b_elim specializes to 100*d*(b+8)^3.
assert s.factor(b_elim.subs(a, 1)) == 100*d*(b+8)**3
for dv in (1, -1):
    sols = s.solve([q.subs({a: 1, b: -8, d: dv}) for q in eqs],
                   [c, e, f, g], dict=True)
    print("a=1, d=", dv, ":", sols)

# Rational a=0: d=0. Compute the specialized lex basis.
eqs0 = [s.expand(q.subs({a: 0, d: 0})) for q in eqs]
G0 = s.groebner(eqs0, g, f, e, c, b, order="lex")
b_elim0 = (
    (b-4)**3 * (b+12)**3 * (b+4)**5
    * (b**2+16)**3 * (b**2+16*b+80)**3
)
assert G0.reduce(b_elim0)[1] == 0

for bv in (-4, 4, -12):
    sols = s.solve([q.subs({a: 0, d: 0, b: bv}) for q in eqs],
                   [c, e, f, g], dict=True)
    print("a=0, b=", bv, ":", sols)

# Directly verify the Weierstrass equation for every listed section.
A2 = 4 + 12*k
A4 = 32*k**2 + 96*k
A6 = 16*k**2*(k**2 - 8*k + 36)
sections = [
    (-4*k, 4*k*(k-4)),
    (-4*k, -4*k*(k-4)),
    (4*k, 4*k*(k+8)),
    (4*k, -4*k*(k+8)),
    (32-12*k, -4*(k-12)*(k-4)),
    (32-12*k, 4*(k-12)*(k-4)),
    (k**2-8*k, k**3-6*k**2+8*k),
    (k**2-8*k, -k**3+6*k**2-8*k),
]
for X, W in sections:
    assert s.expand(W**2 - X**3 - A2*X**2 - A4*X - A6) == 0

print("All elimination certificates and section substitutions verified.")
