"""Finite audit for the all-odd Kummer-O branch elimination.

The proof is in ALL_ODD_KUMMER_O_BRANCH_ELIMINATION_2026-12-09.md.
This checks the valuation parity case split and the sign-residue obstruction.
It is a finite consistency audit, not the proof of the infinite theorem.
"""

from itertools import product


def pair_sum_valuations(e):
    e1, e2, e3 = e
    return (e1 + e2, e1 + e3, e2 + e3)


def unique_minimum(values):
    m = min(values)
    return values.count(m) == 1


def audit_valuation_box(bound=31):
    odd_nonzero = [0] + [n for n in range(-bound, bound + 1) if n % 2]
    checked = 0
    excluded_two_nonzero = 0
    surviving_even_sum = []

    for e in product(odd_nonzero, repeat=3):
        if sum(e) % 2:
            continue
        checked += 1
        nz = sum(x != 0 for x in e)

        # The Kummer square-class condition says the sum is even.
        # Exactly one or three nonzero odd entries therefore cannot occur.
        if nz in (1, 3):
            raise AssertionError(f"odd sum unexpectedly even: {e}")

        if nz == 2:
            vals = pair_sum_valuations(e)
            m = min(vals)
            # If both nonzero entries are positive, every pair-sum
            # valuation is positive (the minimum need not be unique).
            # Otherwise the minimum is unique and negative.
            if all(x > 0 for x in e if x != 0):
                assert m > 0
            else:
                assert unique_minimum(vals)
                assert m < 0
            excluded_two_nonzero += 1
            continue

        assert nz == 0
        surviving_even_sum.append(e)

    return checked, excluded_two_nonzero, len(surviving_even_sum)


def audit_sign_residues(prime_bound=97):
    primes = []
    for n in range(3, prime_bound + 1, 2):
        if all(n % d for d in range(3, int(n**0.5) + 1, 2)):
            primes.append(n)

    checked = 0
    for p in primes:
        for signs in product((-1, 1), repeat=3):
            value = signs[0] * signs[1] + signs[0] * signs[2] + signs[1] * signs[2]
            assert (value - 1) % p != 0
            checked += 1
    return len(primes), checked


if __name__ == "__main__":
    valuations, excluded, surviving = audit_valuation_box()
    prime_count, sign_checks = audit_sign_residues()
    print(f"Parity-compatible valuation triples checked: {valuations}")
    print(f"Two-nonzero patterns excluded by a unique nonzero minimum: {excluded}")
    print(f"Survivors after local compatibility: {surviving} (the all-zero triple only)")
    print(f"Odd primes checked: {prime_count}")
    print(f"Sign triples checked: {sign_checks}")
    print("All finite consistency checks passed.")
