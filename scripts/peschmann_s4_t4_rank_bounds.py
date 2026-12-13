#!/usr/bin/env python3
"""Exact local square-residue filters for the s=4 Peschmann T4-cover factors.

For y^2 = x(x^2 + A*x + B), the 2-isogeny coverings have
    N^2 = d*U^4 + A*U^2*V^2 + (B/d)*V^4,
where d runs over signed squarefree divisors of B.

At each prime-power modulus m, primitive p-adic pairs can be normalized
to U=1 or V=1. If neither chart has a square RHS modulo m, that d is
rigorously excluded from the corresponding local Kummer image.

This is a necessary-condition sieve: survivors are upper bounds, not
claims of local solubility. Python standard library plus SymPy factorint.
"""
from math import log2
from sympy import factorint

MODULI = {
    2: 2**8,
    3: 3**4,
    5: 5**4,
    7: 7**3,
    17: 17**3,
    23: 23**3,
}

# Elliptic curves are given by their three integral roots.
CURVES = {
    "E_A": (0, 334084, 103684),
    "E_A_prime": (-240, 240, 289),
    "E_A_doubleprime": (-289, -240, 240),
    "E_plus": (-578, 578, -322),
    "E_minus": (-578, 578, 322),
}


def signed_squarefree_divisors(primes):
    ds = [1]
    for p in primes:
        ds += [p*d for d in ds]
    return sorted(ds + [-d for d in ds])


def local_square_intersections(d, A, B, modulus):
    squares = {x*x % modulus for x in range(modulus)}
    bd = B // d
    chart_u, chart_v = set(), set()
    for t in range(modulus):
        t2 = t*t % modulus
        t4 = t2*t2 % modulus
        chart_u.add((d + A*t2 + bd*t4) % modulus)
        chart_v.add((d*t4 + A*t2 + bd) % modulus)
    return len(chart_u & squares), len(chart_v & squares)


def image_upper_bound(A, B):
    support = tuple(int(p) for p in factorint(abs(B)))
    candidates = signed_squarefree_divisors(support)
    bad_primes = sorted(set(factorint(abs(B))) | set(factorint(abs(A*A-4*B))))
    moduli = [MODULI[int(p)] for p in bad_primes]
    survivors, exclusions = [], {}
    for d in candidates:
        first_failure = None
        for m in moduli:
            if local_square_intersections(d, A, B, m) == (0, 0):
                first_failure = m
                break
        if first_failure is None:
            survivors.append(d)
        else:
            exclusions[d] = first_failure
    return survivors, exclusions


def model_from_roots(roots, kernel):
    other = [r for r in roots if r != kernel]
    A = 2*kernel - other[0] - other[1]
    B = (kernel-other[0])*(kernel-other[1])
    return A, B


def main():
    chosen_kernels = {
        "E_A": 0,
        "E_A_prime": 240,
        "E_A_doubleprime": -289,
        "E_plus": -578,
        "E_minus": 578,
    }
    for name, roots in CURVES.items():
        A, B = model_from_roots(roots, chosen_kernels[name])
        Ap, Bp = -2*A, A*A-4*B
        alpha, alpha_ex = image_upper_bound(A, B)
        dual, dual_ex = image_upper_bound(Ap, Bp)
        rank_bound = log2(len(alpha)) + log2(len(dual)) - 2
        print(name)
        print("  chosen kernel:", chosen_kernels[name])
        print("  (A,B):", (A,B), "dual:", (Ap,Bp))
        print("  alpha upper set:", alpha)
        print("  dual upper set:", dual)
        print("  2-isogeny rank upper bound:", rank_bound)


if __name__ == "__main__":
    main()
