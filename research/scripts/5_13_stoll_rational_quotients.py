#!/usr/bin/env python3
# MISATTRIBUTED LEGACY PATH (2026-12-17): this script operates on the 11/61 diagonal genus-five curve with coefficients 61^2 and 11^2, NOT the 5/13 system. Preserved for historical reproducibility; do not use as 5/13 evidence. Correct 5/13 route: research/5_13_FULL_COVER_E0_AND_GENUS5.md.
"""Exact rational Stoll genus-one quotients for the 22 Q-field models.

Coordinates are (a,b,H,M,N). The squared-coordinate nullspace is generated
by P0^2=(0,1,1,121,3721) and P1^2=(1,0,1,3721,121). For every Stoll
Case-1/Case-2 model whose two field radicands are rational squares, this
script:
  * writes the relevant conic exactly;
  * parametrizes it through P0 or P1;
  * constructs the quartic defining F_{T,xi};
  * computes its binary-quartic invariants I,J and Jacobian
    y^2=x^3-27 I x-27 J;
  * records the squareclass ratio of the gamma twists from P0 and P1.

All arithmetic is over Q using Fraction. No Magma or CAS is used.
"""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from collections import Counter


P0 = (0, 1, 1, 11, 61)
P1 = (1, 0, 1, 61, 11)
V = (0, 1, 1, 121, 3721)
W = (1, 0, 1, 3721, 121)
COL = tuple(zip(V, W))
EDGES = list(combinations(range(5), 2))


def det2(x, y):
    return x[0]*y[1] - x[1]*y[0]


def conic_coefficients(triple):
    i, j, k = triple
    return {
        i: det2(COL[j], COL[k]),
        j: det2(COL[k], COL[i]),
        k: det2(COL[i], COL[j]),
    }


def sqrt_fraction(q):
    q = F(q)
    if q < 0:
        return None
    n, d = isqrt(q.numerator), isqrt(q.denominator)
    if n*n == q.numerator and d*d == q.denominator:
        return F(n, d)
    return None


def factor_integer(n):
    n = abs(int(n))
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def squareclass(q):
    q = F(q)
    parity = {}
    for p, e in factor_integer(q.numerator).items():
        parity[p] = (parity.get(p, 0)+e) % 2
    for p, e in factor_integer(q.denominator).items():
        parity[p] = (parity.get(p, 0)+e) % 2
    d = 1
    for p, e in parity.items():
        if e:
            d *= p
    return -d if q < 0 else d


def padd(P, Q):
    n = max(len(P), len(Q))
    return [(P[i] if i < len(P) else F(0))
            +(Q[i] if i < len(Q) else F(0)) for i in range(n)]


def pscale(c, P):
    return [F(c)*x for x in P]


def pmul(P, Q):
    out = [F(0)]*(len(P)+len(Q)-1)
    for i, a in enumerate(P):
        for j, b in enumerate(Q):
            out[i+j] += a*b
    return out


def psub(P, Q):
    return padd(P, pscale(-1, Q))


def quartic_invariants(high_coeffs):
    a, b, c, d, e = map(F, high_coeffs)
    I = 12*a*e - 3*b*d + c*c
    J = 72*a*c*e + 9*b*c*d - 27*a*d*d - 27*b*b*e - 2*c*c*c
    return I, J


def j_invariant(I, J):
    den = 4*I**3-J**2
    assert den != 0
    return F(6912)*I**3/den


def parameterized_conic(A, B, x0, z0, y0):
    """For y^2=A*x^2+B*z^2, return homogeneous quadratics X,Z,Y."""
    assert z0 != 0
    x0, y0 = F(x0)/F(z0), F(y0)/F(z0)
    assert y0*y0 == A*x0*x0+B
    X = [x0*A, -2*y0, x0]
    Z = [-A, F(0), F(1)]
    Y = [-y0*A, 2*A*x0, -y0]
    # Independent identity check in Q[t].
    lhs = pmul(Y, Y)
    rhs = padd(pscale(A, pmul(X, X)), pscale(B, pmul(Z, Z)))
    assert lhs == rhs
    return X, Z, Y


def gamma_case1(indices, b, bp, P):
    i, j, k, l, m = indices
    sb, sbp = sqrt_fraction(b), sqrt_fraction(bp)
    return (F(P[m])-sb*F(P[l]))*(F(P[m])-sbp*F(P[j]))


def gamma_case2(indices, bp, bpp, P):
    i, j, k, l, m = indices
    sbp, sbpp = sqrt_fraction(bp), sqrt_fraction(bpp)
    return (F(P[l])-sbp*F(P[m]))*(F(P[l])-sbpp*F(P[m]))


def choose_case1_point(indices, A, B, Pbase):
    i, j, k, l, m = indices
    if Pbase[j] == 0:
        return None
    P = list(Pbase)
    P[m], P[l], P[j] = abs(P[m]), -abs(P[l]), -abs(P[j])
    if F(P[m])**2 != A*F(P[l])**2+B*F(P[j])**2:
        return None
    return tuple(P)


def choose_case2_point(indices, A, B, Pbase):
    i, j, k, l, m = indices
    if Pbase[m] == 0:
        return None
    P = list(Pbase)
    P[l], P[m] = abs(P[l]), -abs(P[m])
    if F(P[l])**2 != A*F(P[i])**2+B*F(P[m])**2:
        return None
    return tuple(P)


models = []

# Stoll Case 1: disjoint edges; four endpoint choices per class.
for e, f in combinations(EDGES, 2):
    if not set(e).isdisjoint(f):
        continue
    m = next(x for x in range(5) if x not in set(e) | set(f))
    for i, j in (e, e[::-1]):
        for k, l in (f, f[::-1]):
            c1 = conic_coefficients((k, l, m))  # Q_ij
            c2 = conic_coefficients((i, j, m))  # Q_kl
            c3 = conic_coefficients((j, l, m))  # Q_ik
            b = -F(c1[l], c1[m])
            bp = -F(c2[j], c2[m])
            A = -F(c3[l], c3[m])
            B = -F(c3[j], c3[m])
            models.append(("I", (i, j, k, l, m), A, B, b, bp))

# Stoll Case 2: ordered center i and unordered pair {j,k}.
for i in range(5):
    rest = [x for x in range(5) if x != i]
    for j, k in combinations(rest, 2):
        l, m = [x for x in rest if x not in (j, k)]
        c1 = conic_coefficients((i, l, m))  # Q_jk
        c2 = conic_coefficients((j, l, m))  # Q_ik
        c3 = conic_coefficients((k, l, m))  # Q_ij
        A = -F(c1[i], c1[l])
        B = -F(c1[m], c1[l])
        bp = -F(c2[m], c2[l])
        bpp = -F(c3[m], c3[l])
        models.append(("II", (i, j, k, l, m), A, B, bp, bpp))

results = []
factor_pairs = []  # exact quadratic factors L1,L2 for each quartic, in ascending order
for kind, inds, A, B, r1, r2 in models:
    s1, s2 = sqrt_fraction(r1), sqrt_fraction(r2)
    if s1 is None or s2 is None:
        continue
    i, j, k, l, m = inds

    if kind == "I":
        P = next((choose_case1_point(inds, A, B, Pbase)
                  for Pbase in (P0, P1)
                  if choose_case1_point(inds, A, B, Pbase) is not None), None)
        assert P is not None
        X, Z, Y = parameterized_conic(A, B, P[l], P[j], P[m])
        gamma = gamma_case1(inds, r1, r2, P)
        assert gamma != 0
        L1 = psub(Y, pscale(s1, X))
        L2 = psub(Y, pscale(s2, Z))
    else:
        P = next((choose_case2_point(inds, A, B, Pbase)
                  for Pbase in (P0, P1)
                  if choose_case2_point(inds, A, B, Pbase) is not None), None)
        assert P is not None
        X, Z, Y = parameterized_conic(A, B, P[i], P[m], P[l])
        gamma = gamma_case2(inds, r1, r2, P)
        assert gamma != 0
        L1 = psub(Y, pscale(s1, Z))
        L2 = psub(Y, pscale(s2, Z))

    quartic_low = pscale(1/gamma, pmul(L1, L2))
    quartic_low += [F(0)]*(5-len(quartic_low))
    quartic_high = list(reversed(quartic_low))
    factor_pairs.append((list(L1), list(L2)))
    I, J = quartic_invariants(quartic_high)
    j = j_invariant(I, J)
    results.append((kind, inds, P, gamma, quartic_high, I, J, j))

assert len(results) == 22
assert sum(x[0] == "I" for x in results) == 15
assert sum(x[0] == "II" for x in results) == 7
assert len({x[7] for x in results}) == 12

# The Jacobian of y^2=f(t) is y^2=x^3-27I*x-27J.
# All quartics are separable, and the rational quadratic factorization
# gives a rational 2-torsion point on every Jacobian.
assert all(4*x[5]**3-x[6]**2 != 0 for x in results)

print("rational-field genus-one models =", len(results),
      "(15 Case 1 + 7 Case 2)")
print("distinct rational Jacobian j-invariants =", len({x[7] for x in results}))
for kind, inds, P, gamma, quartic, I, J, j in results:
    print(kind, inds, "P =", P, "gamma =", gamma)
    print("  quartic =", quartic)
    print("  I =", I, "J =", J, "j =", j)
print("All conic, quartic, and invariant identities passed.")
