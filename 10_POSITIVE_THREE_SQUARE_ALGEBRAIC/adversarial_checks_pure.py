#!/usr/bin/env python3
"""Dependency-free exact replay of the positive-branch lift checks.

The Magma transcript supplies the rank upper bound.  This companion script
does not call a rank or analytic routine; it verifies the model, map identity,
explicit torsion points, threshold, and nonsquare obstruction with Python
integers/Fractions only.
"""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

def check(ok, msg):
    if not ok:
        raise AssertionError(msg)

def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out

def pscale(p, c):
    return [c*x for x in p]

# Exact primitive Pythagorean tuple and E_Z coefficients.
m, n = 80, 33
U, V, W = m*m-n*n, 2*m*n, m*m+n*n
check((U, V, W) == (5311, 5280, 7489), "UVW")
check(gcd(m, n) == 1 and (m-n) % 2 == 1, "primitive/parity")
check(gcd(U, gcd(V, W)) == 1 and W*W == U*U+V*V, "Pythagorean relation")
u4, v4, w4 = U**4, V**4, W**4
a, b = u4+v4, u4*v4
check((a, b) == (1572824296131841, 618359298485483766127656960000),
      "raw E_Z coefficients")
K, base = U*U*V*V*W*W, U*U*V*V

# Positive three-square map, checked by clearing t denominators.  Put x=t^2:
# R=(base*x+K)/x and Y^2=K^2*(x+U^2)(x+V^2)(x+W^2)/x^3.
Rnum = [K, base]
RpU = [K, base+u4]
RpV = [K, base+v4]
lhs_num = pmul(pmul(Rnum, RpU), RpV)
rhs_num = pscale(pmul(pmul([U*U, 1], [V*V, 1]), [W*W, 1]), K*K)
check(lhs_num == rhs_num, "E_Z map identity")
check(base > 0 and K > 0, "positive constants")

# Elliptic group arithmetic for y^2=x^3+a*x^2+b*x, with infinity=None.
def eadd(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and y1 == -y2:
        return None
    if P == Q:
        if y1 == 0:
            return None
        lam = Fraction(3*x1*x1 + 2*a*x1 + b, 2*y1)
    else:
        lam = Fraction(y2-y1, x2-x1)
    x3 = lam*lam - a - x1 - x2
    y3 = -y1 + lam*(x1-x3)
    return x3, y3

def emul(k, P):
    R, Q = None, P
    while k:
        if k & 1:
            R = eadd(R, Q)
        Q = eadd(Q, Q)
        k >>= 1
    return R

def yroot(x):
    yy = x*x*x + a*x*x + b*x
    check(yy >= 0, "nonnegative y^2")
    y = isqrt(yy)
    check(y*y == yy, "integral y square")
    return y

# Torsion x-values and the order-eight signed formula.
x2 = [0, -u4, -v4]
x4 = [-base, base]
eps = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
x8 = sorted(base + U*V*W*(e1*U+e2*V+e3*W) for e1,e2,e3 in eps)
points = [None]
for x in x2:
    points.append((Fraction(x), Fraction(0)))
for x in x4 + x8:
    y = yroot(x)
    points += [(Fraction(x), Fraction(y)), (Fraction(x), Fraction(-y))]
check(len(points) == 16, "16 explicit torsion points")
check(all(P is None or eadd(P, (P[0], -P[1])) is None for P in points),
      "negation")
for P in points:
    check(P is None or (P[1]*P[1] == P[0]**3 + a*P[0]**2 + b*P[0]),
          "point on E_Z")

def porder(P):
    if P is None:
        return 1
    Q = None
    for k in range(1, 33):
        Q = eadd(Q, P)
        if Q is None:
            return k
    raise AssertionError("order > 32")

orders = [porder(P) for P in points]
check({j: orders.count(j) for j in set(orders)} == {1:1, 2:3, 4:4, 8:8},
      "order census")
check(all(porder((Fraction(x), Fraction(yroot(x)))) == 4 for x in x4),
      "order-four points")
check(all(porder((Fraction(x), Fraction(yroot(x)))) == 8 for x in x8),
      "order-eight points")

# Positive branch: R=base+K/t^2 strictly exceeds base.  Only one torsion x
# survives that inequality; its inverse t^2 is the nonsquare below.
above = [x for x in x8 if x > base]
check(above == [base + U*V*W*(U+V+W)], "unique above-threshold x")
check(all(x < base for x in x2 + [x for x in x4 if x != base]
          + [x for x in x8 if x not in above]), "remaining x below threshold")
candidate = above[0]
t2_num, t2_den = K, candidate-base
check(t2_num % t2_den == 0, "integral t2")
t2 = t2_num // t2_den
check(t2 == U*V*W//(U+V+W) == n*(m-n)*W == 11615439, "t2 identity")
check(isqrt(t2)**2 != t2, "t2 nonsquare")
check(t2 == 3*11*47*7489, "factorization")

audit = {
    "target": "CA_80_33_E_Z",
    "E_Z_ainvs": [0, a, 0, b, 0],
    "m": m, "n": n, "UVW": [U, V, W],
    "threshold_R": str(base),
    "explicit_torsion_points": len(points),
    "torsion_order_census": {"1": 1, "2": 3, "4": 4, "8": 8},
    "order2_x": [str(x) for x in sorted(x2)],
    "order4_x": [str(x) for x in sorted(x4)],
    "order8_x": [str(x) for x in x8],
    "order8_x_above_threshold": [str(x) for x in above],
    "candidate_R": str(candidate),
    "candidate_t2": str(t2),
    "candidate_t2_factor": "3 * 11 * 47 * 7489",
    "candidate_t2_is_square": False,
    "map_identity_checked": True,
    "rank_call_made": False,
    "status": "CONDITIONAL_MAP_LIFT_AFTER_MAGMA_RANKBOUND_0",
}
(HERE / "adversarial_checks_pure.json").write_text(
    json.dumps(audit, indent=2, sort_keys=True) + "\n")
print("ADVERSARIAL_PURE_OK", json.dumps({
    "E_Z_ainvs": audit["E_Z_ainvs"],
    "torsion_order_census": audit["torsion_order_census"],
    "order8_x_above_threshold": audit["order8_x_above_threshold"],
    "candidate_t2": audit["candidate_t2"],
    "candidate_t2_factor": audit["candidate_t2_factor"],
    "candidate_t2_is_square": audit["candidate_t2_is_square"],
    "map_identity_checked": audit["map_identity_checked"],
    "rank_call_made": audit["rank_call_made"],
}, sort_keys=True))
