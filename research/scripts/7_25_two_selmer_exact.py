#!/usr/bin/env python3
"""Exact 2-Selmer upper-bound certificate for E: y^2=x(x-49)(x+625).

Only Python's standard library is used.  The local sieve is a necessary
condition: a Q_p point on a covering gives a primitive solution modulo p^k.
Eight surviving squareclass triples are then exhibited by rational points.
"""
from itertools import product
from math import isqrt

ROOTS = (0, 49, -625)
B = (
    (ROOTS[0]-ROOTS[1])*(ROOTS[0]-ROOTS[2]),  # -30625
    (ROOTS[1]-ROOTS[0])*(ROOTS[1]-ROOTS[2]),  # 33026
    (ROOTS[2]-ROOTS[0])*(ROOTS[2]-ROOTS[1]),  # 421250
)
PRIMES = ((2, 6), (5, 2), (7, 2), (337, 1))


def squarefree_divisors(n):
    primes = []
    q = abs(n)
    p = 2
    while p*p <= q:
        if q % p == 0:
            primes.append(p)
            while q % p == 0:
                q //= p
        p += 1
    if q > 1:
        primes.append(q)
    out = [1]
    for p in primes:
        out += [p*x for x in out[:]]
    return sorted(set(out))


def is_square_integer(n):
    if n < 0:
        return False
    r = isqrt(n)
    return r*r == n


DIVS = []
for b in B:
    ds = squarefree_divisors(b)
    DIVS.append(sorted(set(ds + [-d for d in ds])))


def square_residues(q):
    return sorted({(x*x) % q for x in range(q)})


def local_primitive_solution(d, p, k):
    q = p**k
    sq = square_residues(q)
    # Multiplication tables are needed because some d_i are not p-adic units.
    table2, table3 = {}, {}
    for s in sq:
        table2.setdefault((d[1]*s) % q, []).append(s)
        table3.setdefault((d[2]*s) % q, []).append(s)
    for s0 in sq:
        for s1 in sq:
            a = (d[0]*s1) % q
            target2 = (a - 49*s0) % q
            target3 = (a + 625*s0) % q
            for s2 in table2.get(target2, ()):
                for s3 in table3.get(target3, ()):
                    # At least one projective coordinate is a p-adic unit.
                    if any(s % p for s in (s0, s1, s2, s3)):
                        return (s0, s1, s2, s3)
    return None


def squareclass_product_is_one(d):
    n = d[0]*d[1]*d[2]
    if n <= 0:
        return False
    return is_square_integer(n)


CANDIDATES = [
    d for d in product(*DIVS)
    if squareclass_product_is_one(d)
]
assert len(CANDIDATES) == 64, len(CANDIDATES)

SURVIVORS = []
for d in CANDIDATES:
    if all(local_primitive_solution(d, p, k) is not None
           for p, k in PRIMES):
        SURVIVORS.append(d)

EXPECTED = {
    (1, 1, 1),
    (-1, -1, 1),
    (1, 674, 674),
    (-1, -674, 674),
    (-7, -14, 2),
    (7, 14, 2),
    (-7, -2359, 337),
    (7, 2359, 337),
}
assert set(SURVIVORS) == EXPECTED, (len(SURVIVORS), SURVIVORS)

# For each surviving class, exhibit (U0,U1,U2,U3) with
# d1*U1^2-d2*U2^2=49*U0^2 and
# d1*U1^2-d3*U3^2=-625*U0^2.
WITNESSES = {
    (1, 1, 1): (24, 175, 49, 625),
    (-1, -1, 1): (1, 0, 7, 25),
    (1, 674, 674): (1, 7, 0, 1),
    (-1, -674, 674): (1, 25, 1, 0),
    (-7, -14, 2): (1, 5, 4, 15),
    (7, 14, 2): (1, 5, 3, 20),
    (-7, -2359, 337): (4, 15, 1, 5),
    (7, 2359, 337): (3, 20, 1, 5),
}
for d, (u0, u1, u2, u3) in WITNESSES.items():
    lhs1 = d[0]*u1*u1 - d[1]*u2*u2
    lhs2 = d[0]*u1*u1 - d[2]*u3*u3
    assert lhs1 == 49*u0*u0, (d, lhs1)
    assert lhs2 == -625*u0*u0, (d, lhs2)

print("2-Selmer local sieve: PASS")
print("Squareclass candidates:", len(CANDIDATES))
print("Local survivors:", len(SURVIVORS))
for d in sorted(SURVIVORS):
    print("  ", d, "witness", WITNESSES[d])
print("The 2-Selmer group has at most 8 elements.")
print("The eight listed classes are all globally soluble.")
print("Since E(Q)[2] has order 4 and P=(-175,4200) is non-torsion, rank(E(Q))=1.")
