#!/usr/bin/env python3
"""Algebraic audit for the coupled six-triangle Gaussian generator matrix.

Checks exponent-pair construction, torsion-orientation character rows,
the stacked F2 orientation-incidence matrix, and first-order residue templates.
It is not a proof checker for p-adic lifting or global shared-side gluing.
"""
from itertools import product

# Triangle order: v,u,e,A,B,C.
# Valuation order: E,F,G,D,v,u,e,qA,qB,qC.
H = [
    [1,0,0,0,-1,0,0,0,0,0],
    [0,1,0,0,0,-1,0,0,0,0],
    [0,0,1,0,0,0,-1,0,0,0],
    [0,0,0,1,0,0,0,-1,0,0],
    [0,0,0,1,0,0,0,0,-1,0],
    [0,0,0,1,0,0,0,0,0,-1],
]
O = [[0,1,1],[1,0,1],[1,1,0]]

def rank_f2(rows):
    a = [sum((x & 1) << j for j, x in enumerate(row))
         for row in rows]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((r for r in range(rank, len(a))
                      if (a[r] >> col) & 1), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for r in range(len(a)):
            if r != rank and ((a[r] >> col) & 1):
                a[r] ^= a[rank]
        rank += 1
    return rank

def exponent_pairs(h, orientation):
    return [((2*n, 0) if s else (0, 2*n))
            for n, s in zip(h, orientation)]

def torsion_bits(body_bits):
    a, b, c = body_bits
    return (1 ^ b ^ c, 1 ^ a ^ c, 1 ^ a ^ b)


def check_local_templates(p):
    iota = next(x for x in range(p) if (x*x) % p == p-1)
    for se, sb, sc in product((1,-1), repeat=3):
        A,B,C,D,E,F,G = (0, se*iota, 1, 0, sc*iota, -sb*se, 0)
        assert E*E % p == (A*A+B*B) % p
        assert F*F % p == (A*A+C*C) % p
        assert G*G % p == (B*B+C*C) % p
        assert D*D % p == (A*A+G*G) % p
        assert D*D % p == (B*B+F*F) % p
        assert D*D % p == (C*C+E*E) % p
    for su, sa, sc in product((1,-1), repeat=3):
        A,B,C,D,E,F,G = (1, 0, su*iota, 0, -sc*su, 0, sa*iota)
        assert E*E % p == (A*A+B*B) % p
        assert F*F % p == (A*A+C*C) % p
        assert G*G % p == (B*B+C*C) % p
        assert D*D % p == (A*A+G*G) % p
        assert D*D % p == (B*B+F*F) % p
        assert D*D % p == (C*C+E*E) % p
    for sv, sa, sb in product((1,-1), repeat=3):
        A,B,C,D,E,F,G = (1, sv*iota, 0, 0, 0, -sb*sv, sa*iota)
        assert E*E % p == (A*A+B*B) % p
        assert F*F % p == (A*A+C*C) % p
        assert G*G % p == (B*B+C*C) % p
        assert D*D % p == (A*A+G*G) % p
        assert D*D % p == (B*B+F*F) % p
        assert D*D % p == (C*C+E*E) % p

def main():
    assert rank_f2(O) == 2
    for x in product((0,1), repeat=3):
        y = tuple(t ^ 1 for t in x)
        assert torsion_bits(x) == torsion_bits(y)
    assert sum(1 for x in product((0,1), repeat=3)
               if torsion_bits(x) == torsion_bits((0,0,0))) == 2

    samples = [(0,0,0,0,0,0), (1,0,2,3,0,1), (2,2,2,2,2,2)]
    for h in samples:
        for s in product((0,1), repeat=6):
            pairs = exponent_pairs(h, s)
            for n, (ep, eb) in zip(h, pairs):
                assert ep + eb == 2*n
                assert ep == 0 or eb == 0
                if n == 0:
                    assert (ep, eb) == (0,0)
    for p in (5, 13):
        check_local_templates(p)
    print("PASS: stacked orientation-incidence matrix has rank 2 and formal kernel <111>.")
    print("PASS: all 64 six-triangle orientation masks satisfy exponent constraints.")
    print("PASS: each Gaussian norm exponent is twice the normalized hypotenuse valuation.")
    print("PASS: all 24 support/sign templates (three strata x eight signs) satisfy all six equations mod 5 and mod 13.")
    print("LIMIT: these are residue solutions only; no Hensel lift or global realization is asserted.")

if __name__ == "__main__":
    main()
