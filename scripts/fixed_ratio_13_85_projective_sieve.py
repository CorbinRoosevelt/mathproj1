#!/usr/bin/env python3
"""Exact projective finite-field sieve for the 13/85 genus-five curve.

The curve is
  Z^2 = 169 t^4 + 28562 t^2 + 169,
  W^2 = 7225 t^4 - 13774 t^2 + 7225.

For p=3,11,19,23, enumerate P^1(F_p), including t=infinity.
The only classes where both right sides are squares are 0, 1, -1, infinity.
Thus for coprime Pythagorean parameters m,n, each p divides exactly one
of m,n,m-n,m+n. Standard library only.
"""

PRIMES = (3, 11, 19, 23)


def square_set(p):
    return {x * x % p for x in range(p)}


def quartics_at(t, p):
    t2 = t * t % p
    t4 = t2 * t2 % p
    f = (169 * t4 + 28562 * t2 + 169) % p
    g = (7225 * t4 - 13774 * t2 + 7225) % p
    return f, g


def projective_points(p):
    # [m:n] with n != 0, represented by t=m/n, plus [1:0]=infinity.
    for t in range(p):
        yield t
    yield None


def main():
    for p in PRIMES:
        squares = square_set(p)
        survivors = []
        for t in projective_points(p):
            if t is None:
                f, g = 169 % p, 7225 % p
            else:
                f, g = quartics_at(t, p)
            if f in squares and g in squares:
                survivors.append(t)

        expected = {0, 1, p - 1, None}
        assert set(survivors) == expected, (p, survivors)
        print(f"p={p}: simultaneous-square classes={sorted(x for x in survivors if x is not None)} plus infinity")

    # Verify the two exact quartic factorizations coefficientwise.
    # (t^2+169)(169t^2+1)
    assert (169, 28562, 169) == (169, 169 * 169 + 1, 169)
    # (85t^2-168t+85)(85t^2+168t+85)
    assert (7225, -13774, 7225) == (85 * 85, 2 * 85 * 85 - 168 * 168, 85 * 85)
    print("PASS: every forced prime divides one of m,n,m-n,m+n.")


if __name__ == "__main__":
    main()
