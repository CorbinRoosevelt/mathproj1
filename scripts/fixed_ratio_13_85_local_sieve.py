#!/usr/bin/env python3
"""Exact finite-field check for the 13/85 primitive system.

For p in {3,11,19,23}, checks that no nonzero square t mod p makes
1+t, 7225*t+169, and 169*t+7225 all quadratic residues (zero allowed).
This proves p | a*b for every primitive solution of the 13/85 system.
Only the Python standard library is used.
"""

PRIMES = (3, 11, 19, 23)


def square_residues(p):
    return {x * x % p for x in range(p)}


def check_prime(p):
    squares = square_residues(p)
    nonzero_squares = squares - {0}
    survivors = []
    for t in sorted(nonzero_squares):
        values = ((1 + t) % p,
                  (7225 * t + 169) % p,
                  (169 * t + 7225) % p)
        if all(value in squares for value in values):
            survivors.append((t, values))
    assert not survivors, (p, survivors)
    print(f"p={p}: nonzero squares={sorted(nonzero_squares)}; survivors=[]")


def main():
    for p in PRIMES:
        check_prime(p)
    print("PASS: 3*11*19*23 divides a*b in every primitive 13/85 solution.")


if __name__ == "__main__":
    main()
