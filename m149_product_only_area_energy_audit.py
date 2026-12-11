#!/usr/bin/env python3
"""Exact local-profile regression for M-149.

This checks the valuation arithmetic in the hand proof, including the
equal-endpoint ordinary-edge cases where a face hypotenuse may carry extra
p-adic valuation. It is not a cuboid search, a proof of imported support
theorems, or an independent proof.
"""
from itertools import product


def energy(exponents, k):
    return sum(min(k, e) for e in exponents)


def check_edge_ab(alpha, beta, k):
    c = min(alpha, beta)
    delta = abs(alpha - beta)
    if alpha != beta:
        areas = (delta, alpha, beta, alpha, beta, c,
                 delta, delta, alpha + beta)
    else:
        # v_p(E) may exceed c; c is the exact lower bound needed since k<=c.
        areas = (0, c, c, c, c, c, 0, 0, 2 * c)
    actual = energy(areas, k)
    predicted = 6 * k + 3 * min(k, delta)
    assert actual == predicted, (alpha, beta, k, actual, predicted)


def check_edge_ac(alpha, gamma, k):
    c = min(alpha, gamma)
    delta = abs(alpha - gamma)
    if alpha != gamma:
        areas = (alpha, delta, gamma, alpha, c, gamma,
                 delta, alpha + gamma, delta)
    else:
        # v_p(F) may exceed c; c is the exact lower bound needed since k<=c.
        areas = (c, 0, c, c, c, c, 0, 2 * c, 0)
    actual = energy(areas, k)
    predicted = 6 * k + 3 * min(k, delta)
    assert actual == predicted, (alpha, gamma, k, actual, predicted)


def check_diagonal_ad(a, d, k):
    c = min(a, d)
    areas = (a, a, 0, a - c, 0, 0, a + d,
             a + d - 2 * c, a + d - 2 * c)
    omega = min(c, a - c) if a > d else 0
    delta = min(c, d - c) if d > a else 0
    actual = energy(areas, k)
    predicted = (3 * k + 3 * min(k, omega)
                 + 2 * min(k, delta))
    assert actual == predicted, (a, d, k, actual, predicted)


def main(bound=80):
    edge_profiles = diagonal_profiles = 0
    for alpha, beta in product(range(1, bound + 1), repeat=2):
        for k in range(min(alpha, beta) + 1):
            check_edge_ab(alpha, beta, k)
            check_edge_ac(alpha, beta, k)
            edge_profiles += 2
    for a, d in product(range(1, bound + 1), repeat=2):
        if a == d:
            continue
        for k in range(min(a, d) + 1):
            check_diagonal_ad(a, d, k)
            diagonal_profiles += 1
    print(f"M-149 local profile regression passed: "
          f"{edge_profiles} ordinary-edge cases, "
          f"{diagonal_profiles} diagonal cases, bound={bound}.")


if __name__ == "__main__":
    main()
