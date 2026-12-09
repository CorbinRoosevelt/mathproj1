# Exact verification of the Q(i)-section and complex-conjugation identities.
# Requires SymPy; all arithmetic is exact in Q(i)(k).

import sympy as s

k = s.symbols("k")
i = s.I
A2 = 4 + 12*k
A4 = 32*k**2 + 96*k
A6 = 16*k**2*(k**2 - 8*k + 36)

Q = (32 - 12*k, -4*(k-12)*(k-4))
P = (
    (s.Rational(8,25) + s.Rational(6,25)*i)*k**2
    + (-s.Rational(132,25) - s.Rational(24,25)*i)*k
    + s.Rational(32,25) + s.Rational(224,25)*i,
    (s.Rational(18,125) + s.Rational(26,125)*i)*k**3
    + (-s.Rational(108,125) - s.Rational(156,125)*i)*k**2
    + (s.Rational(816,125) - s.Rational(1488,125)*i)*k
    + (-s.Rational(1344,125) + s.Rational(3392,125)*i),
)
Pbar = (
    (s.Rational(8,25) - s.Rational(6,25)*i)*k**2
    + (-s.Rational(132,25) + s.Rational(24,25)*i)*k
    + s.Rational(32,25) - s.Rational(224,25)*i,
    (s.Rational(18,125) - s.Rational(26,125)*i)*k**3
    + (-s.Rational(108,125) + s.Rational(156,125)*i)*k**2
    + (s.Rational(816,125) + s.Rational(1488,125)*i)*k
    + (-s.Rational(1344,125) - s.Rational(3392,125)*i),
)

def add(P1, P2):
    x1, y1 = P1
    x2, y2 = P2
    if s.cancel(x1-x2) == 0:
        if s.cancel(y1+y2) == 0:
            return None
        slope = s.cancel((3*x1**2 + 2*A2*x1 + A4)/(2*y1))
    else:
        slope = s.cancel((y2-y1)/(x2-x1))
    x3 = s.cancel(slope**2 - A2 - x1 - x2)
    y3 = s.cancel(-y1 + slope*(x1-x3))
    return x3, y3

def neg(Pt):
    return Pt[0], -Pt[1]

def mul(n, Pt):
    if n < 0:
        return mul(-n, neg(Pt))
    out = None
    while n:
        if n & 1:
            out = Pt if out is None else add(out, Pt)
        Pt = add(Pt, Pt)
        n //= 2
    return out

def same(P1, P2):
    return all(s.cancel(P1[j]-P2[j]) == 0 for j in (0,1))

# Check P is a section.
X, W = P
assert s.expand(W**2 - X**3 - A2*X**2 - A4*X - A6) == 0

# Check coefficientwise conjugation and the exact group-law identity.
assert same(Pbar, neg(add(P, mul(3, Q))))

# Check the non-torsion witness 2P+3Q.
V = add(mul(2, P), mul(3, Q))
V_expected = (-k**2-8, -i*(k-2)*(k**2-4*k-8))
assert same(V, V_expected)

print("P lies on E_k.")
print("Conjugation identity: Pbar = -P - 3Q.")
print("2P + 3Q =", V_expected)
print("All exact checks passed.")
