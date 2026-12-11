#!/usr/bin/env python3
"""Bounded exact regression for M-144 row/column cross-gcd energies.

This checks the local valuation-profile summations. It is not a cuboid search,
does not establish realizability of abstract profiles, and is not a proof.
"""
from itertools import product


def row_sums(area, hyp):
    return tuple(sum(min(a, h) for h in hyp) for a in area)


def column_sums(area, hyp):
    return tuple(sum(min(a, h) for a in area) for h in hyp)


def diagonal_profiles(a, d):
    x = min(a, d)
    area = (a, a, 0, a - x, 0, 0,
            a + d, a + d - 2 * x, a + d - 2 * x)
    hyp = (x, 0, 0, d - x, d, d, 0, 0, 0)
    return area, hyp


def diagonal_row_formula(a, d):
    x = min(a, d)
    t = d - x
    o = min(x, a - x)
    delta = min(x, t)
    return (3*x + delta, 3*x + delta, 0,
            3*o, 0, 0,
            3*d, 3*t + 3*o + delta, 3*t + 3*o + delta)


def diagonal_column_formula(a, d):
    x = min(a, d)
    t = d - x
    o = min(x, a - x)
    delta = min(x, t)
    return (3*x + 3*o + 2*delta, 0, 0,
            3*t + 2*delta, 3*d + 3*o, 3*d + 3*o,
            0, 0, 0)


def matching_profiles(alpha, beta, gamma):
    area = (0, 0, 0, gamma, beta, alpha, 0, 0, 0)
    hyp = (gamma, beta, alpha, 0, 0, 0,
           alpha + beta, alpha + gamma, beta + gamma)
    return area, hyp


def matching_row_formula(alpha, beta, gamma):
    r_ef = min(alpha, beta)
    r_eg = min(alpha, gamma)
    r_fg = min(beta, gamma)
    return (0, 0, 0,
            3*gamma + 2*(r_eg + r_fg),
            3*beta + 2*(r_ef + r_fg),
            3*alpha + 2*(r_ef + r_eg),
            0, 0, 0)


def matching_column_formula(alpha, beta, gamma):
    r_ef = min(alpha, beta)
    r_eg = min(alpha, gamma)
    r_fg = min(beta, gamma)
    return (gamma + r_eg + r_fg,
            beta + r_ef + r_fg,
            alpha + r_ef + r_eg,
            0, 0, 0,
            alpha + beta + r_eg + r_fg,
            alpha + gamma + r_ef + r_eg,
            beta + gamma + r_ef + r_eg)


def main():
    diagonal_cases = 0
    for a in range(0, 41):
        for d in range(1, 41):
            if a == d:
                continue
            area, hyp = diagonal_profiles(a, d)
            assert row_sums(area, hyp) == diagonal_row_formula(a, d)
            assert column_sums(area, hyp) == diagonal_column_formula(a, d)
            diagonal_cases += 1

    matching_cases = 0
    for alpha, beta, gamma in product(range(0, 21), repeat=3):
        if alpha + beta + gamma == 0:
            continue
        if min(alpha, beta, gamma) != 0:
            continue
        area, hyp = matching_profiles(alpha, beta, gamma)
        assert row_sums(area, hyp) == matching_row_formula(alpha, beta, gamma)
        assert column_sums(area, hyp) == matching_column_formula(
            alpha, beta, gamma
        )
        matching_cases += 1

    singleton_cases = 0
    for d in range(1, 41):
        area = (0, 0, 0, 0, 0, 0, d, d, d)
        hyp = (0, 0, 0, d, d, d, 0, 0, 0)
        assert row_sums(area, hyp) == (0, 0, 0, 0, 0, 0, 3*d, 3*d, 3*d)
        assert column_sums(area, hyp) == (0, 0, 0, 3*d, 3*d, 3*d, 0, 0, 0)
        singleton_cases += 1

    print(
        "PASS: "
        f"{diagonal_cases} unequal diagonal profiles, "
        f"{matching_cases} matching-support profiles, "
        f"{singleton_cases} singleton-D profiles; "
        "all 9 row and 9 column formulas agree."
    )


if __name__ == "__main__":
    main()
