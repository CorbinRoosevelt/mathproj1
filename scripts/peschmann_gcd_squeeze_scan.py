#!/usr/bin/env python3
"""Scan normalized first 2-isogeny classes for the prime-divisor obstruction.

Requires sympy. This is a finite search, not a proof about all (a,b).
"""
from math import gcd
from sympy import factorint, legendre_symbol


def squarefree_divisors_from_e1(e: int):
    primes = [int(q) for q in factorint(abs(e)) if int(q) % 4 == 1]
    divisors = [1]
    for q in primes:
        divisors += [d * q for d in divisors]
    return sorted(divisors)


def find_obstructions(a: int, b: int):
    if gcd(a, b) != 1 or (a - b) % 2 == 0:
        return []

    d = a * a + b * b
    e = a * a - b * b
    ab_primes = [int(q) for q in factorint(a * b) if int(q) != 2]
    d_primes = [int(p) for p in factorint(d)]
    results = []

    for delta in squarefree_divisors_from_e1(e):
        if delta == 1 or delta % 8 != 1:
            continue

        # This ensures local solubility at every odd prime dividing ab.
        if any(legendre_symbol(delta, q) != 1 for q in ab_primes):
            continue

        for p in d_primes:
            if p % 8 != 1:
                continue
            if legendre_symbol(delta, p) != -1:
                continue
            if any(legendre_symbol(q, p) != 1 for q in ab_primes):
                continue
            results.append((a, b, delta, p))
            break

    return results


if __name__ == "__main__":
    rows = []
    for a in range(1, 101):
        for b in range(a + 1, 101):
            rows.extend(find_obstructions(a, b))

    print("(a,b), delta, obstruction prime")
    for a, b, delta, p in rows:
        print(f"({a},{b}), {delta}, {p}")
    print(f"Total coverings: {len(rows)}")
    print(f"Distinct pairs: {len({(a,b) for a,b,_,_ in rows})}")
