#!/usr/bin/env python3
"""Bounded exact regression for the local valuation sums in M-143.

This checks the displayed diagonal-atom and matching-square-root valuation
profiles. It is not a cuboid search and does not replace the hand proof.
"""
from itertools import product


def cross_energy(area, hyp):
    return sum(min(a, h) for a in area for h in hyp)


def diagonal_profiles(a, d):
    x = min(a, d)
    area = (a, a, 0, a - x, 0, 0, a + d, a + d - 2 * x, a + d - 2 * x)
    hyp = (x, 0, 0, d - x, d, d, 0, 0, 0)
    return area, hyp


def diagonal_formula(a, d):
    # The support theorem excludes a == d.
    omega = min(d, a - d) if a > d else 0
    delta = min(a, d - a) if d > a else 0
    return 9 * d + 9 * omega + 4 * delta


def matching_profiles(alpha, beta, gamma):
    area = (0, 0, 0, gamma, beta, alpha, 0, 0, 0)
    hyp = (
        gamma, beta, alpha, 0, 0, 0,
        alpha + beta, alpha + gamma, beta + gamma,
    )
    return area, hyp


def matching_formula(alpha, beta, gamma):
    z = alpha + beta + gamma
    r = min(alpha + beta, alpha + gamma, beta + gamma)
    return 3 * z + 4 * r


def main():
    diagonal_cases = 0
    for a in range(0, 41):
        for d in range(1, 41):
            if a == d:
                continue
            area, hyp = diagonal_profiles(a, d)
            got = cross_energy(area, hyp)
            want = diagonal_formula(a, d)
            assert got == want, (a, d, got, want)
            diagonal_cases += 1

    matching_cases = 0
    for alpha, beta, gamma in product(range(0, 21), repeat=3):
        if alpha + beta + gamma == 0 or min(alpha, beta, gamma) != 0:
            continue
        area, hyp = matching_profiles(alpha, beta, gamma)
        got = cross_energy(area, hyp)
        want = matching_formula(alpha, beta, gamma)
        assert got == want, (alpha, beta, gamma, got, want)
        matching_cases += 1

    # The singleton-D profile contributes exactly 9d.
    singleton_cases = 0
    for d in range(1, 41):
        area = (0, 0, 0, 0, 0, 0, d, d, d)
        hyp = (0, 0, 0, d, d, d, 0, 0, 0)
        assert cross_energy(area, hyp) == 9 * d
        singleton_cases += 1

    print(
        "PASS: "
        f"{diagonal_cases} unequal diagonal-support pairs, "
        f"{matching_cases} matching-support triples, "
        f"{singleton_cases} singleton-D profiles."
    )


if __name__ == "__main__":
    main()
