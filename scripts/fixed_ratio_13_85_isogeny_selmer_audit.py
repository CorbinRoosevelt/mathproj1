#!/usr/bin/env python3
"""Exact local audit of the rational 2-isogeny Selmer classes in 13/85.

The two quartic projections in the diagonal genus-five model induce the same
2-isogeny after identifying their elliptic curves. In a model with kernel
(0,0), the source and target are
  E : y^2 = x(x-7056)(x-7225)
  E': y^2 = x(x+1)(x+28561).

For y^2=x^3+A*x^2+B*x, the isogeny descent covering for squareclass d is
  N^2 = d*U^4 + A*U^2*V^2 + (B/d)*V^4.
A primitive p-adic pair has U or V a unit, so it can be normalized to 1.
The tested primes include all bad primes and 2. Every excluded class fails
modulo p^k; every survivor is represented by an explicit rational point.
"""

from math import isqrt
from fractions import Fraction

BAD_PRIMES = (2, 3, 5, 7, 13, 17)


def square_residues(modulus):
    return {x * x % modulus for x in range(modulus)}


def local_obstruction(d, A, B, p, max_power=4):
    """Return first (p,k) with no primitive solution modulo p^k, else None."""
    assert B % d == 0
    for k in range(1, max_power + 1):
        modulus = p ** k
        squares = square_residues(modulus)
        found = False
        for s in range(modulus):
            # U=1,V=s or U=s,V=1.
            rhs1 = (d + A*s*s + (B//d)*s**4) % modulus
            rhs2 = (d*s**4 + A*s*s + B//d) % modulus
            if rhs1 in squares or rhs2 in squares:
                found = True
                break
        if not found:
            return p, k
    return None


def squarefree_divisors_from_primes(primes):
    values = [1]
    for p in primes:
        values += [p*x for x in values]
    return sorted(values)


def is_rational_square(q):
    q_num, q_den = q.numerator, q.denominator
    return q_num >= 0 and isqrt(q_num)**2 == q_num and isqrt(q_den)**2 == q_den


def verify_point(A, B, point, squareclass):
    x, y = point
    assert y*y == x*(x*x + A*x + B)
    assert is_rational_square(Fraction(x) / squareclass)


def main():
    # E: after translating the chosen rational 2-torsion point to x=0.
    A, B = -14281, 7140**2
    candidates = squarefree_divisors_from_primes((2, 3, 5, 7, 17))
    survivors = []
    for d in candidates:
        obstruction = next(
            ((p, why) for p in BAD_PRIMES
             if (why := local_obstruction(d, A, B, p)) is not None),
            None,
        )
        if obstruction is None:
            survivors.append(d)
    assert survivors == [1, 10, 17, 170], survivors

    # Explicit rational points realize the three nontrivial squareclasses.
    verify_point(A, B, (26010, 3043170), 10)
    verify_point(A, B, (Fraction(187425, 16), Fraction(31674825, 64)), 17)
    verify_point(A, B, (8330, 108290), 170)

    # The 2-isogenous target E': y^2=x(x+1)(x+28561).
    A2, B2 = 28562, 28561
    target_candidates = (1, 13, -1, -13)
    target_survivors = []
    for d in target_candidates:
        obstruction = next(
            ((p, why) for p in BAD_PRIMES
             if (why := local_obstruction(d, A2, B2, p)) is not None),
            None,
        )
        if obstruction is None:
            target_survivors.append(d)
    assert target_survivors == [1, -1], target_survivors
    # The classes 1 and -1 are represented by O and the 2-torsion point (-1,0).

    print("E Selmer classes:", survivors)
    print("E' Selmer classes:", sorted(target_survivors))
    print("PASS: every other squareclass has an explicit local obstruction.")
    print("PASS: every surviving class is represented by a rational point.")


if __name__ == "__main__":
    main()
