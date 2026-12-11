#!/usr/bin/env python3
"""Finite combinatorial audit for M-93.

The mathematical proof is the incidence count in
FOUR_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md. This script verifies that:
(1) no collection of at most three prime supports on A,B,C, each of
    size at most two, can give degrees at least (3,2,2) in some order;
(2) four supports can attain the incidence lower bound 7.
It does not prove the imported M-80 edge-prime theorem.
"""
from itertools import combinations, product

VERTICES = ("A", "B", "C")
SUPPORTS = tuple(
    frozenset(s)
    for k in (1, 2)
    for s in combinations(VERTICES, k)
)
TARGETS = tuple(sorted((3, 2, 2), reverse=True))


def degree_vector(prime_supports):
    return tuple(
        sum(vertex in support for support in prime_supports)
        for vertex in VERTICES
    )


def meets_edge_prime_counts(degrees):
    ordered = tuple(sorted(degrees, reverse=True))\n    return ordered[0] >= 3 and ordered[1] >= 2 and ordered[2] >= 2


def run():
    checked = 0
    for count in range(1, 4):
        for assignment in product(SUPPORTS, repeat=count):
            degrees = degree_vector(assignment)
            assert not meets_edge_prime_counts(degrees), (assignment, degrees)
            checked += 1

    witness = (
        frozenset(("A", "B")),
        frozenset(("A", "C")),
        frozenset(("B", "C")),
        frozenset(("A",)),
    )
    degrees = degree_vector(witness)
    assert degrees == (3, 2, 2)
    assert sum(map(len, witness)) == 7
    assert len(witness) == 4
    print(f"PASS: {checked} support assignments with <=3 primes")
    print("PASS: four-prime sharpness witness has incidence degrees", degrees)
    return checked


if __name__ == "__main__":
    run()
