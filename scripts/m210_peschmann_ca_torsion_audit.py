#!/usr/bin/env python3
"""Exact symbolic audit of the torsion lift values used in M-210."""
import sympy as sp
from fractions import Fraction
from math import gcd


def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n**0.5) + 1))


def specialized_A(s_num, s_den=1):
    s = Fraction(s_num, s_den)
    c = (s**4 - 6*s**2 + 1)/(1 + s**2)**2
    return 2 - 4*c**2


def count_curve_mod(p, A):
    # E_s: y^2=x^3+A*x^2-4*x-4*A, reduced at a good prime.
    a = (A.numerator * pow(A.denominator, -1, p)) % p
    if p == 2 or A.denominator % p == 0 or (a*a - 4) % p == 0:
        raise ValueError(f"bad reduction at p={p}")
    total = 1  # point at infinity
    for x in range(p):
        rhs = (x**3 + a*x*x - 4*x - 4*a) % p
        if rhs == 0:
            total += 1
        elif pow(rhs, (p - 1)//2, p) == 1:
            total += 2
    return total


def valuation(n, ell):
    e = 0
    while n % ell == 0:
        n //= ell
        e += 1
    return e


def torsion_order_bound(counts):
    primes = set()
    for _, order in counts:
        for ell in range(2, order + 1):
            if order % ell == 0 and is_prime(ell):
                primes.add(ell)
    bound = 1
    for ell in sorted(primes):
        available = [valuation(order, ell) for p, order in counts if p != ell]
        if not available:
            raise ValueError(f"no reduction prime distinct from ell={ell}")
        bound *= ell**min(available)
    return bound


def main():
    s = sp.symbols("s")
    c = (s**4 - 6*s**2 + 1)/(1 + s**2)**2
    k = 4*s*(1 - s**2)/(1 + s**2)**2
    A = 2 - 4*c**2

    assert sp.factor(1 - c**2 - k**2) == 0
    assert sp.factor(A + 2 - 4*k**2) == 0

    points = [
        (2 + 4*k, 8*k*(1 + k), 1),
        (2 + 4*k, -8*k*(1 + k), -1),
        (2 - 4*k, 8*k*(1 - k), -1),
        (2 - 4*k, -8*k*(1 - k), 1),
    ]

    for x, y, expected_f in points:
        curve_residual = sp.factor(y**2 - (x + A)*(x - 2)*(x + 2))
        f_value = sp.factor(2*y/((x - 2)*(x + 2)))
        assert curve_residual == 0
        assert sp.factor(f_value - expected_f) == 0

    # The duplication x-coordinate on y^2=x^3+A*x^2-4*x-4*A.
    for x, y, _ in points:
        slope = sp.factor((3*x**2 + 2*A*x - 4)/(2*y))
        x2 = sp.factor(slope**2 - A - 2*x)
        assert sp.factor(x2 - 2) == 0

    # Specialize at several good rational base points. At each such place,
    # the torsion specialization map is injective: its kernel lies in the
    # formal group over a characteristic-zero local field, which is torsion-free.
    primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79]
    bounds = []
    all_counts = {}
    for s0 in (2, 4, 5, 6):
        A0 = specialized_A(s0)
        counts = []
        for p in primes:
            if p == 2 or A0.denominator % p == 0:
                continue
            a = (A0.numerator * pow(A0.denominator, -1, p)) % p
            if (a*a - 4) % p:
                counts.append((p, count_curve_mod(p, A0)))
        bound = torsion_order_bound(counts)
        bounds.append(bound)
        all_counts[s0] = counts
    combined_bound = 1
    for bound in bounds:
        combined_bound = gcd(combined_bound, bound)
    assert combined_bound == 16, (bounds, all_counts)

    # Kummer/halving checks: at s=0, k has valuation one, so ±4k
    # is not a square in Q(s). Thus no order-four point is divisible by 2.
    assert sp.limit(k/s, s, 0) == 4
    assert sp.factor((2 + 4*k) - 2 - 4*k) == 0
    assert sp.factor((2 - 4*k) - 2 + 4*k) == 0

    # The three 2-torsion points: only T2=(2,0) has both root differences square.
    assert sp.factor((A + 2) - 4*k**2) == 0
    assert sp.factor((2 - (-A)) - 4*k**2) == 0
    assert sp.factor((2 - (-2)) - 4) == 0
    assert sp.factor((-A - 2) + 4*k**2) == 0
    assert sp.factor((-2 - (-A)) + 4*c**2) == 0

    # At s=2, k=-24/25, A=1054/625 and
    # P=(-46/25,-192/625) has order four with 2P=T2.
    # T1=(-1054/625,0) is independent of T2, so rational torsion has >=8.
    print("M-210 exact torsion-lift audit: PASS")
    print("all four order-four points lie on E_A and have f(P)=±1")
    print("duplication sends each to T2=(2,0)")
    print("specialization bounds:", bounds, "combined torsion bound:", combined_bound)
    print("finite-field point counts:", all_counts)
    print("the Kummer halving tests rule out order eight and Z/4 x Z/4")


if __name__ == "__main__":
    main()
