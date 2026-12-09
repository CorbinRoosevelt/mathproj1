#!/usr/bin/env python3
"""Small exact full-2-Selmer prototype for the fixed-(m,n) elliptic fiber.

This script assembles the local Kummer bases recorded in
RESEARCH_HANDOFF_2026-12-09.md. It uses only Python's standard library.
It is a research cross-check, not a proof certificate or a replacement
for an independent Magma/Sage implementation.
"""

from itertools import combinations


def factorint(n):
    n = abs(n)
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def v_p(n, p):
    n = abs(n)
    e = 0
    while n and n % p == 0:
        n //= p
        e += 1
    return e


def qclass_odd(n, p):
    """Q_p*/Q_p*2 as (valuation mod 2, nonsquare-unit bit), p odd."""
    e = v_p(n, p)
    unit = n // (p ** e)
    legendre = pow(unit % p, (p - 1) // 2, p)
    return (e & 1, 0 if legendre == 1 else 1)


def qclass_2(n):
    """Q_2*/Q_2*2 as (valuation mod 2, two bits for unit mod 8)."""
    e = v_p(n, 2)
    unit = n // (2 ** e)
    unit_mod8 = unit % 8
    unit_bits = {1: (0, 0), 3: (0, 1), 5: (1, 0), 7: (1, 1)}[unit_mod8]
    return (e & 1,) + unit_bits


def local_vector(triple, p):
    convert = qclass_2 if p == 2 else lambda x: qclass_odd(x, p)
    return tuple(bit for x in triple for bit in convert(x))


def span(generators):
    zero = (0,) * len(generators[0])
    result = {zero}
    for g in generators:
        result |= {tuple(a ^ b for a, b in zip(x, g)) for x in tuple(result)}
    return result


def odd_local_basis(p, kind, U, V, d):
    eps = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)

    if kind == "d":
        e = v_p(d, p)
        T = (-1, -d, d)
        C = (1, eps, eps)
        triples = [T, C]
        if p % 8 == 1 and e % 2 == 0:
            triples = [C, (1, p, p)]
    elif kind == "U":
        if p % 4 == 1:
            triples = [(eps, 1, eps), (p, 1, p)]
        else:
            triples = [(-1, 1, -1), (p, 1, p)]
    elif kind == "V":
        if p % 4 == 1:
            triples = [(eps, eps, 1), (p, p, 1)]
        else:
            triples = [(-1, -1, 1), (p, p, 1)]
    else:
        raise ValueError(kind)

    return [local_vector(t, p) for t in triples]


def two_adic_basis(q, d):
    T = (-1, -d, d)
    C = (5, 5, 1)
    if q == 1:
        # Point z=8 on y^2=z(z+4V^2)(z+4U^2).
        D = (2, 6, 3)
    elif q == 2:
        # Point z=16.
        D = (1, 5, 5)
    else:
        # q>=3: point z=32.
        D = (2, 2, 1)
    return [local_vector(t, 2) for t in (T, C, D)]


def global_selmer_dimension(m, n):
    if not (m > n > 0):
        raise ValueError("Require m>n>0")
    if __import__("math").gcd(m, n) != 1 or (m - n) % 2 == 0:
        raise ValueError("Require coprime opposite-parity m,n")

    U = m * m - n * n
    V = 2 * m * n
    d = U * U - V * V

    support = sorted(set(factorint(U)) | set(factorint(V)) | set(factorint(d)) | {2})
    places = support
    local_images = {}

    for p in places:
        if p == 2:
            local_images[p] = span(two_adic_basis(v_p(V, 2), d))
        elif U % p == 0:
            local_images[p] = span(odd_local_basis(p, "U", U, V, d))
        elif V % p == 0:
            local_images[p] = span(odd_local_basis(p, "V", U, V, d))
        elif d % p == 0:
            local_images[p] = span(odd_local_basis(p, "d", U, V, d))
        else:
            raise AssertionError("Prime in support has no assigned bad factor")

    # A global squareclass supported on -1 and support is encoded by
    # one sign bit followed by one bit per prime in support. Two such
    # classes determine the third, since b1*b2*b3 is a square.
    k = 1 + len(support)
    admissible = 0
    for mask in range(1 << (2 * k)):
        bits = tuple((mask >> i) & 1 for i in range(2 * k))
        e1, e2 = bits[:k], bits[k:]

        def representative(exponents):
            value = -1 if exponents[0] else 1
            for p, bit in zip(support, exponents[1:]):
                if bit:
                    value *= p
            return value

        b1 = representative(e1)
        b2 = representative(e2)
        triple = (b1, b2, b1 * b2)

        if any(local_vector(triple, p) not in local_images[p] for p in places):
            continue

        signs = tuple(int(x < 0) for x in triple)
        real_generator = (1, 1, 0) if d > 0 else (1, 0, 1)
        if signs not in ((0, 0, 0), real_generator):
            continue

        admissible += 1

    # The admissible set is an F_2-vector space.
    assert admissible > 0 and admissible & (admissible - 1) == 0
    return {
        "m": m, "n": n, "U": U, "V": V, "d": d,
        "bad_primes": support,
        "selmer_size": admissible,
        "selmer_dimension": admissible.bit_length() - 1,
    }


def point_count_mod_p(m, n, p):
    """Count points on the displayed Weierstrass model over F_p."""
    U = m * m - n * n
    V = 2 * m * n
    B = 4 * U * U - 2 * V * V
    count = 1  # point at infinity
    for x in range(p):
        rhs = ((x * x - 4 * V ** 4) * (x + B)) % p
        if rhs == 0:
            count += 1
        elif pow(rhs, (p - 1) // 2, p) == 1:
            count += 2
    return count


def sample_rank_zero_check(m, n, primes=(11, 13)):
    """Combine prototype Selmer dimension and two good-reduction counts."""
    result = global_selmer_dimension(m, n)
    U, V, d = result["U"], result["V"], result["d"]
    counts = []
    for p in primes:
        if (2 * U * V * d) % p == 0:
            raise ValueError(f"{p} is not a good-reduction prime")
        counts.append((p, point_count_mod_p(m, n, p)))
    g = 0
    for _, count in counts:
        from math import gcd
        g = gcd(g, count)
    result["reduction_counts"] = counts
    result["gcd_reduction_counts"] = g
    result["rank_zero_candidate"] = (
        result["selmer_dimension"] == 2 and g == 8
    )
    return result


if __name__ == "__main__":
    for pair in ((3, 2), (4, 1), (5, 2), (5, 4), (7, 2), (7, 4)):
        print(global_selmer_dimension(*pair))
    print("rank-zero sample checks:")
    for pair in ((3, 2), (4, 1), (5, 4)):
        print(sample_rank_zero_check(*pair))
