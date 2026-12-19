#!/usr/bin/env python3
"""Projective local sieve for the diagonal-genus-five covering twists in 13/85.

The rational-factorization model uses
  p3(t)=(t^2+169)(t^2+13^6),
  p4(t)=(t^2+14280*t+85^4)(t^2-14280*t+85^4).

For a twist class d, the two quadratic factors in each pair must both lie
in d*(Q_p^*)^2 at the same projective parameter [m:n]. The bad primes of
the two pairs are contained in {2,3,5,7,13,17}; outside this set the factors
are separable and pairwise coprime modulo p, so a common twist class cannot
have odd p-valuation. All factors are positive definite over R, so d>0.

This script checks every squarefree d supported on those six primes. If a
class has no solution modulo p^k for some k<=4, it cannot be in the Selmer
twist set. Survivors are a certified finite superset, not a claim that each
survivor is locally soluble at every place.
"""

PRIMES = (2, 3, 5, 7, 13, 17)


def square_residues(modulus):
    return {x * x % modulus for x in range(modulus)}


def factor_values(kind, patch_value, modulus, reciprocal=False):
    """Evaluate the two homogeneous quadratic factors on a projective patch."""
    q = patch_value
    if kind == 3:
        if not reciprocal:  # [m:n]=[q:1]
            return ((q*q + 169) % modulus,
                    (q*q + 13**6) % modulus)
        # [m:n]=[1:q]
        return ((1 + 169*q*q) % modulus,
                (1 + 13**6*q*q) % modulus)
    if kind == 4:
        if not reciprocal:
            return ((q*q + 14280*q + 85**4) % modulus,
                    (q*q - 14280*q + 85**4) % modulus)
        return ((1 + 14280*q + 85**4*q*q) % modulus,
                (1 - 14280*q + 85**4*q*q) % modulus)
    raise ValueError(kind)


def local_obstruction(d, kind, p, max_power=4):
    """First (p,k) with no projective solution modulo p^k; None if not found."""
    for k in range(1, max_power + 1):
        modulus = p**k
        d_squares = {(d*y*y) % modulus for y in range(modulus)}
        found = False
        for reciprocal in (False, True):
            for q in range(modulus):
                a, b = factor_values(kind, q, modulus, reciprocal)
                if a in d_squares and b in d_squares:
                    found = True
                    break
            if found:
                break
        if not found:
            return p, k
    return None


def squarefree_divisors(primes):
    values = [1]
    for p in primes:
        values += [p*x for x in values]
    return sorted(values)


def survivors(kind):
    result = []
    failures = {}
    for d in squarefree_divisors(PRIMES):
        obstruction = None
        for p in PRIMES:
            obstruction = local_obstruction(d, kind, p)
            if obstruction is not None:
                break
        if obstruction is None:
            result.append(d)
        else:
            failures[d] = obstruction
    return result, failures


def main():
    # Exact factorization identities from the A.3 parametrizations.
    # p3 = t^4 + 4,826,978*t^2 + 13^8.
    assert 169 + 13**6 == 4_826_978
    # p4 = t^4 - 99,517,150*t^2 + 85^8.
    assert 2*85**4 - 14280**2 == -99_517_150

    s3, f3 = survivors(3)
    s4, f4 = survivors(4)
    assert s3 == [1, 10, 17, 170], s3
    assert s4 == [1, 10, 17, 170], s4

    print("p3 covering twist candidates:", s3)
    print("p4 covering twist candidates:", s4)
    print("PASS: every other supported squareclass has an explicit p-adic obstruction.")
    print("The true Selmer sets, and hence their product twist set, are contained in these candidates.")


if __name__ == "__main__":
    main()
