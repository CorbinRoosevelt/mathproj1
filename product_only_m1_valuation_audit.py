#!/usr/bin/env python3
"""Exact finite audit of the local valuation formulas for m1.

Standard library only. This is a consistency check, not a proof.
"""
from fractions import Fraction
from math import gcd, isqrt
import sys


def vp_int(n, p):
    n = abs(n)
    if n == 0:
        return 10**9
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def vp_fraction(q, p):
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out[p] = e
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def main(limit):
    counts = {
        "R_square_Q_positive": 0,
        "one_variable_b_lt_a": 0,
        "one_variable_b_ge_a": 0,
        "two_variable_unequal": 0,
        "two_variable_equal_good": 0,
        "two_variable_equal_bad": 0,
        "prime_instances": 0,
    }

    for x in range(3, limit + 1, 2):
        xx = x * x
        fx = factor(x)
        for y in range(3, x, 2):
            yy = y * y
            fy = factor(y)
            for z in range(1, y, 2):
                if gcd(gcd(x, y), z) != 1 or y * y == x * z:
                    continue
                fz = factor(z)
                zz = z * z
                F1, F2, F3 = xx + yy, xx - zz, yy - zz
                R = F1 * F2 * F3
                k = isqrt(R)
                if k * k != R:
                    continue
                m = x * y * z
                Q = xx * zz + yy * zz - xx * yy
                if Q <= 0 or m <= k:
                    continue

                counts["R_square_Q_positive"] += 1
                S = xx + yy - zz
                A2 = Fraction(m * S, m - k)
                h = gcd(m, k)
                m1 = m // h

                factors = (fx, fy, fz)
                primes = set(fx) | set(fy) | set(fz)
                for p in primes:
                    exps = [f.get(p, 0) for f in factors]
                    support = [i for i, e in enumerate(exps) if e]
                    assert len(support) in (1, 2), (x, y, z, p, exps)
                    counts["prime_instances"] += 1
                    b = vp_int(k, p)
                    vm1 = vp_int(m1, p)
                    va2 = vp_fraction(A2, p)

                    if len(support) == 1:
                        a = exps[support[0]]
                        assert vm1 == max(a - b, 0), (x, y, z, p, exps, b, vm1)
                        if b < a:
                            assert va2 == a + b, (x, y, z, p, exps, b, va2)
                            assert (va2 - vm1) % 2 == 0
                            counts["one_variable_b_lt_a"] += 1
                        else:
                            assert va2 >= 2 * a, (x, y, z, p, exps, b, va2)
                            counts["one_variable_b_ge_a"] += 1
                        continue

                    i, j = support
                    a, b2 = exps[i], exps[j]
                    if a != b2:
                        expected = max(a, b2)
                        assert va2 == expected, (x, y, z, p, exps, va2, expected)
                        assert vm1 == expected, (x, y, z, p, exps, vm1, expected)
                        counts["two_variable_unequal"] += 1
                    else:
                        e = a
                        vals = (x, y, z)
                        u, v = vals[i], vals[j]
                        sign = 1 if {i, j} == {0, 1} else -1
                        normalized = (u // (p ** e)) ** 2 + sign * (v // (p ** e)) ** 2
                        if normalized % p:
                            assert va2 == e, (x, y, z, p, exps, normalized, va2)
                            assert vm1 == e, (x, y, z, p, exps, vm1)
                            counts["two_variable_equal_good"] += 1
                        else:
                            assert va2 < e, (x, y, z, p, exps, normalized, va2)
                            counts["two_variable_equal_bad"] += 1

                # Exact identities underlying the valuation formulas.
                assert A2 * (m - k) == m * S
                assert A2 * Q == m * (m + k)

    print("Exact valuation audit passed.")
    for key, value in counts.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    main(N)
