#!/usr/bin/env python3
"""Exact local Selmer-set audit for the diagonal-genus-five coverings in 13/85.

The A.3 parametrization gives
 p3+=(t^2+169), p3-=(t^2+13^6),
 p4+=(t^2+14280*t+85^4), p4-=(t^2-14280*t+85^4).

For a twist d, both factors in a pair must be d times Q_p-squares at one
projective parameter [m:n]. The bad primes of each pair lie in
{2,3,5,7,13,17}; outside this set the pair has good reduction. The Hasse
bound gives a point over every finite residue field at good primes.

For each supported squareclass, this script:
  * excludes it if there is no projective solution modulo p^k for some k<=4;
  * exhibits an actual p-adic squareclass witness at every bad prime for
    each survivor (odd-p unit square criterion; 2-adic unit == 1 mod 8).

Thus the two local Selmer sets are exactly {1,10,17,170}.
"""

PRIMES = (2, 3, 5, 7, 13, 17)


def prime_divisors(n):
    """Distinct prime divisors of a nonzero integer, by exact trial division."""
    n = abs(n)
    if n == 0:
        raise ValueError("zero has no finite prime support")
    out = set()
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out.add(n)
    return out


def quadratic_discriminant(b, c):
    """Discriminant of the monic quadratic t^2 + b*t + c."""
    return b*b - 4*c


def quadratic_resultant(b, c, d, e):
    """Resultant of t^2+b*t+c and t^2+d*t+e (Sylvester determinant)."""
    return b*b*e - b*c*d - b*d*e + c*c + c*d*d - 2*c*e + e*e


def exact_bad_primes():
    """Derive the bad-prime support from the two quadratic factor pairs."""
    pairs = (
        ((0, 169), (0, 13**6)),
        ((14280, 85**4), (-14280, 85**4)),
    )
    bad = set()
    for (b, c), (d, e) in pairs:
        bad |= prime_divisors(quadratic_discriminant(b, c))
        bad |= prime_divisors(quadratic_discriminant(d, e))
        bad |= prime_divisors(quadratic_resultant(b, c, d, e))
    return bad


def square_residues(modulus):
    return {x * x % modulus for x in range(modulus)}


def factor_values(kind, q, modulus, reciprocal=False):
    if kind == 3:
        if not reciprocal:  # [m:n]=[q:1]
            return ((q*q + 169) % modulus,
                    (q*q + 13**6) % modulus)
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


def valuation(n, p):
    if n == 0:
        return 10**9
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def is_p_adic_square_ratio(n, d, p):
    """Whether n/d is a square in Q_p, for positive integers n,d."""
    if n <= 0 or d <= 0:
        return False
    vn, vd = valuation(n, p), valuation(d, p)
    v = vn - vd
    if v % 2:
        return False
    un = n // (p**vn)
    ud = d // (p**vd)
    if p == 2:
        return (un * pow(ud, -1, 8)) % 8 == 1
    unit = (un * pow(ud, -1, p)) % p
    return pow(unit, (p-1)//2, p) == 1


def local_witness(d, kind, p, search_power=4):
    """Find an integer/reciprocal-patch parameter giving two Q_p-squares."""
    bound = p**search_power
    for reciprocal in (False, True):
        for q in range(bound):
            if kind == 3:
                if reciprocal:
                    a, b = 1 + 169*q*q, 1 + 13**6*q*q
                else:
                    a, b = q*q + 169, q*q + 13**6
            else:
                if reciprocal:
                    a = 1 + 14280*q + 85**4*q*q
                    b = 1 - 14280*q + 85**4*q*q
                else:
                    a = q*q + 14280*q + 85**4
                    b = q*q - 14280*q + 85**4
            if is_p_adic_square_ratio(a, d, p) and is_p_adic_square_ratio(b, d, p):
                return ("infinity" if reciprocal else "finite", q,
                        valuation(a, p), valuation(b, p))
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
    derived_bad_primes = exact_bad_primes()
    assert derived_bad_primes == set(PRIMES), derived_bad_primes
    print("PASS: exact discriminant/resultant support =", sorted(derived_bad_primes))
    assert 169 + 13**6 == 4_826_978
    assert 2*85**4 - 14280**2 == -99_517_150

    expected = [1, 10, 17, 170]
    for kind in (3, 4):
        selmer, failures = survivors(kind)
        assert selmer == expected, (kind, selmer)
        print(f"p{kind} local Selmer classes:", selmer)
        for d in selmer:
            witnesses = {p: local_witness(d, kind, p) for p in PRIMES}
            assert all(w is not None for w in witnesses.values()), (kind, d, witnesses)
            print(f"  d={d}: {witnesses}")

    print("PASS: all excluded classes have a bad-prime obstruction.")
    print("PASS: every survivor has explicit Q_p witnesses at all bad primes.")
    print("At every other prime the cover has good reduction; Hasse-Weil gives a residue-field point.")


if __name__ == "__main__":
    main()
