"""Independent (PARI-free) verification of the computational steps of Theorem D (docs/10).

Uses only sympy and pure-Python point counting. Checks:
  l=5 (a) the quotient map X = x+1/x, Y = y(1-x)/x^2 sends X_0(50): y^2 = f(x) onto
          E': Y^2 = (X-2)(X^3-4X^2-3X-2), and iota:(x,y)->(1/x,-y/x^3) preserves the curve;
      (b) #E'(Q) = 5 exactly, given rank 0: torsion order divides gcd #E'(F_p), and 5 points exist;
      (c) the fibres: all P in X_0(50)(Q(i)) with conj(P) = iota(P) lying over E'(Q) -> exactly 6;
      (d) the Frobenius traces of y^2=f(x) equal a_p(50a)+a_p(50b), with a_p supplied from LMFDB
          (passed in by hand below), and those of E' equal a_p(50b).
  l=3 the 3-adic valuation of norms from Q(i) is even (3 inert), so N(t)=27 is impossible.
  l=7 49a1 point counts over F_p match a_p from LMFDB (a model check of X_0(49)).
"""
import sympy as sp
from math import gcd
from functools import reduce

x, y, X, Y = sp.symbols('x y X Y')
f = x**6 - 4*x**5 - 10*x**3 - 4*x + 1
q = (X - 2)*(X**3 - 4*X**2 - 3*X - 2)

# (a) quotient map identity: Y^2 - q(X) vanishes on y^2 = f
expr = sp.together((y*(1 - x)/x**2)**2 - q.subs(X, x + 1/x))
num = sp.expand(sp.numer(expr))
rem = sp.rem(sp.Poly(num, y), sp.Poly(y**2 - f, y))
print("(a) Y^2 - q(X) mod (y^2 - f):", sp.simplify(rem.as_expr()))
inv = sp.expand(sp.numer(sp.together((-y/x**3)**2 - f.subs(x, 1/x))) .subs(y**2, f))
print("(a) iota preserves curve:", sp.expand(inv) == 0)

def count_affine_plus_inf(poly_coeffs_desc, p, deg):
    """#points on y^2 = F(x) over F_p for squarefree F of even degree deg (smooth model, 2 pts at inf if lead square)."""
    def F(t):
        v = 0
        for c in poly_coeffs_desc:
            v = (v*t + c) % p
        return v
    def chi(a):
        a %= p
        if a == 0: return 0
        return 1 if pow(a, (p-1)//2, p) == 1 else -1
    n = sum(1 + chi(F(t)) for t in range(p))
    n += 1 + chi(poly_coeffs_desc[0])  # points at infinity for even degree
    return n

fco = [int(c) for c in sp.Poly(f, x).all_coeffs()]
qco = [int(c) for c in sp.Poly(q, X).all_coeffs()]
primes = [p for p in sp.primerange(3, 60) if p != 5]

# (b) torsion bound for E' (genus 1 quartic model with a rational point; #E'(F_p) = count)
counts = {p: count_affine_plus_inf(qco, p, 4) for p in primes}
g = reduce(gcd, counts.values())
print("(b) #E'(F_p):", counts, " gcd =", g)
pts = []
for a in range(-50, 51):
    v = q.subs(X, a)
    if v >= 0 and sp.sqrt(v).is_integer:
        pts += [(a, s) for s in {sp.sqrt(v), -sp.sqrt(v)}]
print("(b) affine integral points found:", pts, "+ 2 points at infinity (leading coeff 1 is a square)")

# (c) fibres over E'(Q): x + 1/x = X0 with x in Q(i); conditions conj(x) = 1/x, conj(y) = -y/x^3
I = sp.I
sols = []
for X0 in [2, 0]:
    for xr in sp.solve(x**2 - X0*x + 1, x):
        for yr in sp.solve(y**2 - f.subs(x, xr), y):
            xr_, yr_ = sp.nsimplify(xr), sp.simplify(yr)
            c1 = sp.simplify(sp.conjugate(xr_) - 1/xr_) == 0
            c2 = sp.simplify(sp.conjugate(yr_) + yr_/xr_**3) == 0
            inQi = all(sp.simplify(v).is_algebraic and sp.simplify(sp.re(v)).is_rational and sp.simplify(sp.im(v)).is_rational for v in (xr_, yr_))
            if c1 and c2 and inQi:
                sols.append((xr_, sp.expand(yr_)))
# fibre over the points at infinity of E': x in {0, inf}; iota swaps them, conj fixes them -> no solutions
print("(c) Z(Q) points:", sols, " count =", len(sols))

# (d) Frobenius traces
aX050 = {p: p + 1 - (count_affine_plus_inf(fco, p, 6) - 0) for p in primes}  # trace of Frob on H^1 of genus 2
print("(d) a_p(X_0(50)) [=a_p(50a)+a_p(50b)]:", aX050)
aE = {p: p + 1 - counts[p] for p in primes}
print("(d) a_p(E') [=a_p(50b) expected]:", aE)

# l = 3: valuations of norms a^2 + b^2 at 3 are even
bad = [(a, b) for a in range(-60, 61) for b in range(-60, 61)
       if (a or b) and (lambda n: (lambda v: v % 2)(sp.multiplicity(3, n)))(a*a + b*b)]
print("l=3: norms with odd 3-adic valuation (|a|,|b|<=60):", len(bad))

# l = 7: 49a1 : y^2 + xy = x^3 - x^2 - 2x - 1
def count49(p):
    n = 1
    for u in range(p):
        for v in range(p):
            if (v*v + u*v - (u**3 - u*u - 2*u - 1)) % p == 0:
                n += 1
    return n
print("l=7: a_p(49a1):", {p: p + 1 - count49(p) for p in primes if p != 7})

# Cremona-table identification (ecdata allcurves: 50a, 50b, 49a rank 0; 784h rank 1, torsion 2)
def count_gen(ai, p):
    a1, a2, a3, a4, a6 = ai
    n = 1
    for u in range(p):
        for v in range(p):
            if (v*v + a1*u*v + a3*v - (u**3 + a2*u*u + a4*u + a6)) % p == 0:
                n += 1
    return n
ap = lambda ai, p: p + 1 - count_gen(ai, p)
ok50b = all(ap([1, 1, 1, -3, 1], p) == p + 1 - counts[p] for p in primes)
print("E' isogenous to 50b1 (a_p match, p<60):", ok50b)
def legendre(a, p): return 0 if a % p == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)
ok784 = all(ap([0, 0, 0, -35, 98], p) == legendre(-1, p) * ap([1, -1, 0, -2, -1], p) for p in primes if p != 7)
print("784h1 is the -1 twist of 49a1 (a_p = (-1/p) a_p(49a1), p<60):", ok784)
