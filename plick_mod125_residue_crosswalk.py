#!/usr/bin/env python3
"""Exhaustive mod-125 residue crosswalk for Plick's cuboid constraint.

Enumerates squared edge residues A=a^2, B=b^2, C=c^2 and all four
Pythagorean square conditions. It checks Plick's theorem and records the
5-adic classes of the three (face diagonal, opposite edge) E1 pairs.
This is a finite local census, not a proof of global nonexistence.
"""
from collections import Counter
from itertools import product

MOD = 125
SQUARES = sorted({x * x % MOD for x in range(MOD)})


def v5_class(square_residue: int) -> int:
    """0: 5-unit; 1: v5(length)=1; 2: v5(length)>=2."""
    if square_residue % MOD == 0:
        return 2
    if square_residue in (25, 100):
        return 1
    return 0


def main() -> None:
    square_set = set(SQUARES)
    triples = []
    pair_patterns = Counter()
    triple_pair_patterns = Counter()
    space_class_counts = Counter()

    for A, B, C in product(SQUARES, repeat=3):
        AB, AC, BC = (A + B) % MOD, (A + C) % MOD, (B + C) % MOD
        ABC = (A + B + C) % MOD
        if not all(x in square_set for x in (AB, AC, BC, ABC)):
            continue

        lengths_sq = (A, B, C, AB, AC, BC, ABC)
        classes = tuple(v5_class(x) for x in lengths_sq)
        # Plick: one 25-divisible length; among the other six, either
        # another 25-divisible length or at least two exactly-5-divisible lengths.
        assert 2 in classes
        for i, ci in enumerate(classes):
            if ci == 2:
                rest = classes[:i] + classes[i + 1 :]
                assert 2 in rest or sum(c == 1 for c in rest) >= 2

        # Three E1 orientations: (d_ab,c), (d_ac,b), (d_bc,a).
        pairs = (
            tuple(sorted((v5_class(AB), v5_class(C)))),
            tuple(sorted((v5_class(AC), v5_class(B)))),
            tuple(sorted((v5_class(BC), v5_class(A)))),
        )
        for pair in pairs:
            pair_patterns[pair] += 1
        triple_pair_patterns[pairs] += 1
        space_class_counts[classes[6]] += 1
        triples.append((A, B, C, classes, pairs))

    assert len(SQUARES) == 53
    assert len(triples) == 2113
    assert sum(pair_patterns.values()) == 3 * len(triples)
    print(f"Square residues mod 125: {len(SQUARES)}")
    print(f"Admissible ordered squared-edge triples: {len(triples)}")
    print(f"Pair-pattern counts over 3 E1 orientations: {dict(sorted(pair_patterns.items()))}")
    print(f"Space-diagonal 5-adic classes: {dict(sorted(space_class_counts.items()))}")
    print("Most common three-orientation patterns:")
    for pattern, count in triple_pair_patterns.most_common():
        print(f"  {pattern}: {count}")
    print("PASS: all admissible residue triples satisfy Plick's modulo-125 alternative.")


if __name__ == "__main__":
    main()
