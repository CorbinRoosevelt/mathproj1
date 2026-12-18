#!/usr/bin/env python3
"""Finite congruence-sieve upper bound for the ratio-curve Jacobian.

Curve: E: y^2=(x-6958)(x-7442)(x+7442).
The sieve enumerates all 2-descent squareclass triples supported on
{2,3,5,11,61}, and removes a class whenever its standard covering has no
primitive solution modulo one of the listed prime powers. Survivors form a
superset of Sel_2(E), not an exact Selmer computation.
"""
from math import gcd

SUPPORT = (2, 3, 5, 11, 61)
MODULI = ((2, 6), (3, 5), (5, 5), (11, 5), (61, 3))
E1, E2, E3 = 6958, 7442, -7442
C12 = E2 - E1
C13 = E3 - E1

# Squareclasses are encoded by a sign bit and a subset of SUPPORT.
def class_value(mask):
    value = -1 if (mask & 1) else 1
    for i, p in enumerate(SUPPORT, start=1):
        if mask & (1 << i):
            value *= p
    return value

CLASSES = [class_value(mask) for mask in range(1 << 6)]

def make_rep_context(p, k):
    legendre = None
    if p != 2:
        legendre = [False] * p
        for a in range(1, p):
            legendre[a] = pow(a, (p - 1) // 2, p) == 1
    invs = {}
    for d in CLASSES:
        vd = 1 if d % p == 0 else 0
        d0 = d // (p ** vd)
        invs[d] = (vd, [pow(d0 % (p ** K), -1, p ** K)
                        for K in range(1, k + 1)])
    return p ** k, legendre, invs

def representable(R, d, p, k, context):
    modulus, legendre, invs = context
    R %= modulus
    if R == 0:
        return True
    vd, inv_list = invs[d]
    vr = 0
    unit = R
    while unit % p == 0:
        unit //= p
        vr += 1
    if vr < vd or ((vr - vd) & 1):
        return False
    K = k - vr
    inv = inv_list[K - 1]
    quotient = (unit * inv) % (p ** K)
    if p == 2:
        if K == 1:
            return quotient % 2 == 1
        if K == 2:
            return quotient % 4 == 1
        return quotient % 8 == 1
    return quotient % p != 0 and legendre[quotient % p]

def locally_possible(d1, d2, d3, p, k, context):
    modulus = p ** k
    c12, c13 = C12 % modulus, C13 % modulus
    d1m = d1 % modulus
    # A primitive local solution has z0 or z1 a unit; normalize it to 1.
    for z1 in range(modulus):
        a = (d1m * z1 * z1 - c12) % modulus
        if not representable(a, d2, p, k, context):
            continue
        b = (d1m * z1 * z1 - c13) % modulus
        if representable(b, d3, p, k, context):
            return True
    for z0 in range(modulus):
        a = (d1m - c12 * z0 * z0) % modulus
        if not representable(a, d2, p, k, context):
            continue
        b = (d1m - c13 * z0 * z0) % modulus
        if representable(b, d3, p, k, context):
            return True
    return False

def add_mod(P, Q, p, a2, a4):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        den = (2 * y1) % p
        if den == 0:
            return None
        lam = ((3 * x1 * x1 + 2 * a2 * x1 + a4)
               * pow(den, -1, p)) % p
    else:
        den = (x2 - x1) % p
        lam = ((y2 - y1) * pow(den, -1, p)) % p
    x3 = (lam * lam - a2 - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return x3, y3

def count_points_mod(p, a2, a4, a6):
    total = 1  # point at infinity
    for x in range(p):
        rhs = (x**3 + a2*x*x + a4*x + a6) % p
        total += sum(1 for y in range(p) if y*y % p == rhs)
    return total

def point_order_mod(P, p, a2, a4):
    Q = None
    for n in range(1, 4*p + 10):
        Q = add_mod(Q, P, p, a2, a4)
        if Q is None:
            return n
    raise AssertionError("order search bound unexpectedly exceeded")

def main():
    candidates = []
    for mask1 in range(64):
        d1 = CLASSES[mask1]
        for mask2 in range(64):
            d2 = CLASSES[mask2]
            d3 = CLASSES[mask1 ^ mask2]
            candidates.append((d1, d2, d3))
    print("initial candidates:", len(candidates))
    for p, k in MODULI:
        context = make_rep_context(p, k)
        candidates = [c for c in candidates
                      if locally_possible(*c, p, k, context)]
        print(f"after mod {p}^{k}: {len(candidates)}")
    print("survivors:")
    for candidate in candidates:
        print(candidate)
    assert candidates == [
        (1, 1, 1), (-1, -1, 1),
        (5, 1, 5), (-5, -1, 5),
        (22, 671, 122), (-22, -671, 122),
        (110, 671, 610), (-110, -671, 610),
    ]

    # E: y^2=x^3-6958*x^2-7442^2*x+6958*7442^2.
    a2 = -6958
    a4 = -(7442 ** 2)
    a6 = 6958 * (7442 ** 2)
    P = (4078, 334080)
    assert P[1] ** 2 == ((P[0] - 6958) * (P[0] - 7442)
                         * (P[0] + 7442))
    n7 = count_points_mod(7, a2, a4, a6)
    n13 = count_points_mod(13, a2, a4, a6)
    n43 = count_points_mod(43, a2, a4, a6)
    p43_order = point_order_mod((P[0] % 43, P[1] % 43), 43, a2, a4)
    assert (n7, n13, n43, p43_order) == (8, 16, 48, 24)
    print("non-torsion point:", P)
    print("#E(F_7), #E(F_13), #E(F_43) =", n7, n13, n43,
          "; order of P mod 43 =", p43_order)
    print("rank(E/Q) = 1: Selmer sieve gives rank <= 1, and P is non-torsion")

if __name__ == "__main__":
    main()
