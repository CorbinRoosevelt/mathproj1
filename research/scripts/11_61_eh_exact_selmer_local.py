#!/usr/bin/env python3
"""Exact local Selmer calculation for the E_H 2-isogeny descent.

This upgrades the earlier finite p^2 sieve to an exact Selmer-group
calculation.  The quartics are genus-one curves.  Away from the primes
dividing their discriminants, smooth reduction plus the Hasse bound gives
a point over F_p and hence a Q_p-point.  At the bad primes, the script
checks all signed squarefree divisors modulo p^2 and supplies explicit
nonsingular odd-prime points / 2-adic square witnesses for the survivors.

This computes Selmer groups, NOT the global Kummer image E(Q)/phi'(E'(Q)).
The remaining distinction is precisely the possible Sha[phi] classes.
"""

from math import isqrt
from itertools import product

A = 13816559
B = -202502599200
AP = -2 * A
BP = A * A - 4 * B

BAD = (2, 3, 5, 11, 17, 61, 113)
SUPPORT = (2, 3, 5, 11, 17, 113)


def signed_squarefree_divisors(primes):
    out = []
    for bits in product((0, 1), repeat=len(primes)):
        d = 1
        for p, bit in zip(primes, bits):
            if bit:
                d *= p
        out.extend((d, -d))
    return out


def squares_mod(q):
    return {n * n % q for n in range(q)}


def soluble_mod_p2(d, a, b, p):
    """Primitive projective test on both charts modulo p^2."""
    q = p * p
    sq = squares_mod(q)
    c = b // d

    # V is a unit: scale (U,V)=(u,1).
    for u in range(q):
        rhs = (d * pow(u, 4, q) + a * pow(u, 2, q) + c) % q
        if rhs in sq:
            return True

    # p|V: primitivity forces U a unit; scale (U,V)=(1,p*s).
    for s in range(p):
        v = p * s
        rhs = (d + a * v * v + c * pow(v, 4, q)) % q
        if rhs in sq:
            return True
    return False


def survivors(a, b, support, bad_primes, positive_only=False):
    candidates = signed_squarefree_divisors(support)
    if positive_only:
        candidates = [d for d in candidates if d > 0]
    return sorted(d for d in candidates
                  if all(soluble_mod_p2(d, a, b, p) for p in bad_primes))


def squarefree(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    d = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e & 1:
            d *= p
        p += 1
    if n > 1:
        d *= n
    return sign * d


def rhs(d, u, v):
    return d * u**4 + A * u*u*v*v + (B // d) * v**4


# One explicit nonsingular point modulo each odd bad prime, for each
# nontrivial coset representative.  N is nonzero, so dF/dN=2N != 0.
ODD_POINTS = {
    5: {
        3: (1, 1, 1), 5: (1, 1, 2), 11: (1, 0, 4),
        17: (1, 1, 1), 61: (0, 1, 7), 113: (1, 2, 38),
    },
    22: {
        3: (1, 0, 1), 5: (1, 1, 1), 11: (1, 1, 3),
        17: (1, 1, 1), 61: (0, 1, 5), 113: (1, 0, 19),
    },
    110: {
        3: (1, 1, 1), 5: (1, 1, 2), 11: (1, 1, 3),
        17: (1, 0, 5), 61: (0, 1, 26), 113: (1, 3, 41),
    },
}

# For each representative, the exact RHS at the chosen 2-adic (U,V).
# Its 2-adic valuation is even and its odd unit is 1 mod 8, hence a square.
TWO_ADIC = {
    5: ((1, 2), -647953051199),
    22: ((4, 3), -743588161472),
    110: ((0, 1), -1840932720),
}


def v2(n):
    n = abs(n)
    e = 0
    while n and n % 2 == 0:
        n //= 2
        e += 1
    return e


def main():
    # First isogeny: all 128 signed squarefree divisors are tested at
    # precisely the bad primes.  The exact survivor set has 32 elements.
    first = survivors(A, B, SUPPORT, BAD)
    expected = sorted([
        1, -1, 5, -5, 22, -22, 110, -110,
        34, -34, 170, -170, 187, -187, 935, -935,
        113, -113, 565, -565, 2486, -2486, 12430, -12430,
        3842, -3842, 19210, -19210, 21131, -21131,
        105655, -105655,
    ])
    assert first == expected, (first, expected)

    g0 = {1, -1, 3842, -3842, 187, -187, 2486, -2486}
    cosets = []
    for rep in (1, 5, 22, 110):
        cosets.append({squarefree(rep * g) for g in g0})
    assert set.union(*cosets) == set(first)
    assert sum(map(len, cosets)) == 32

    # Verify all explicit odd-prime nonsingular points.
    for d, table in ODD_POINTS.items():
        for p, (u, v, n) in table.items():
            assert (n*n - rhs(d, u, v)) % p == 0, (d, p, u, v, n)
            assert n % p != 0, (d, p, n)

    # Verify exact 2-adic RHS and square criterion.
    for d, ((u, v), expected_rhs) in TWO_ADIC.items():
        value = rhs(d, u, v)
        assert value == expected_rhs, (d, value, expected_rhs)
        e = v2(value)
        unit = value // (2**e)
        assert e % 2 == 0 and unit % 8 == 1, (d, e, unit % 8)

    # Dual isogeny: real solubility forces d>0.  Since B'=61^8,
    # the only candidates are 1 and 61; 61 fails mod 11^2 and 17^2.
    dual = survivors(AP, BP, (61,), BAD, positive_only=True)
    assert dual == [1], dual
    assert not soluble_mod_p2(61, AP, BP, 11)
    assert not soluble_mod_p2(61, AP, BP, 17)

    print("First-isogeny Selmer group: 32 classes (exact).")
    print("Dual-isogeny Selmer group: 1 class (exact).")
    print("All 32 first-isogeny classes are locally soluble at every place.")
    print("This is not the global Kummer image; Sha[phi] remains unresolved.")


if __name__ == "__main__":
    main()
