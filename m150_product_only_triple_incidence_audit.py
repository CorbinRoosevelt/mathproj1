#!/usr/bin/env python3
"""M-150 exact local triple-incidence valuation regression.

Checks the 81-entry capped-gcd sum against the closed formula for the
ordinary-edge tie/unequal cases and both strict diagonal orientations.
This is a transcription regression, not a cuboid search or independent proof.
"""
from itertools import product


def triple_energy(areas, hypotenuses, k):
    return sum(min(k, a, h) for a in areas for h in hypotenuses)


def check_x_edge(alpha, beta, rho, k):
    c = min(alpha, beta)
    if alpha != beta:
        delta = abs(alpha - beta)
        areas = (delta, alpha, beta, alpha, beta, c,
                 delta, delta, alpha + beta)
        hyp = (0,) * 9
        expected = 0
    else:
        areas = (0, c, c, c, c, c, 0, 0, 2 * c)
        hyp = (0, 0, rho, 0, 0, 0, rho, rho, 0)
        expected = 18 * min(k, rho)
    got = triple_energy(areas, hyp, k)
    assert got == expected, ("x", alpha, beta, rho, k, got, expected)


def check_y_edge(alpha, gamma, rho, k):
    c = min(alpha, gamma)
    if alpha != gamma:
        delta = abs(alpha - gamma)
        areas = (alpha, delta, gamma, alpha, c, gamma,
                 delta, alpha + gamma, delta)
        hyp = (0,) * 9
        expected = 0
    else:
        areas = (c, 0, c, c, c, c, 0, 2 * c, 0)
        hyp = (0, rho, 0, 0, 0, 0, rho, 0, rho)
        expected = 18 * min(k, rho)
    got = triple_energy(areas, hyp, k)
    assert got == expected, ("y", alpha, gamma, rho, k, got, expected)


def check_diagonal(a, d, k):
    c = min(a, d)
    areas = (a, a, 0, a-c, 0, 0, a+d, a+d-2*c, a+d-2*c)
    hyp = (c, 0, 0, d-c, d, d, 0, 0, 0)
    omega = min(c, a-c) if a > d else 0
    delta = min(c, d-c) if d > a else 0
    expected = 9*k + 9*min(k, omega) + 11*min(k, delta)
    got = triple_energy(areas, hyp, k)
    assert got == expected, ("D", a, d, k, got, expected)


def main(bound=80):
    edge_cases = diagonal_cases = 0
    for alpha, beta in product(range(1, bound + 1), repeat=2):
        c = min(alpha, beta)
        if alpha != beta:
            for k in range(c + 1):
                check_x_edge(alpha, beta, 0, k)
                check_y_edge(alpha, beta, 0, k)
                edge_cases += 2
        else:
            for rho in range(bound + 1):
                for k in range(c + 1):
                    check_x_edge(alpha, beta, rho, k)
                    check_y_edge(alpha, beta, rho, k)
                    edge_cases += 2
    for a, d in product(range(1, bound + 1), repeat=2):
        if a == d:
            continue
        for k in range(min(a, d) + 1):
            check_diagonal(a, d, k)
            diagonal_cases += 1
    print(f"M-150 local regression passed: {edge_cases} ordinary-edge "
          f"profiles and {diagonal_cases} diagonal profiles; bound={bound}.")


if __name__ == "__main__":
    main()
