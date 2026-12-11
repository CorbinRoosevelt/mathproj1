#!/usr/bin/env python3
"""Exact F_2 audit for the unified prime-local fingerprint incidence maps.

Checks only the combinatorial composition M-34; it does not prove any
p-adic valuation statement or global perfect-cuboid obstruction.
"""
from itertools import product

# State order: v, e, q_A, q_B, q_C, singleton-B.
# Sum-edge order: BE, BG, BD, EG, ED, GD.
R = (
    (1, 0, 0, 0, 0, 0),
    (0, 1, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 1),
    (0, 0, 1, 0, 0, 0),
    (0, 0, 0, 0, 1, 0),
    (0, 0, 0, 1, 0, 0),
)

# Faces Q_UV, Q_UW, Q_VW, Q_Sigma; columns BE, BG, BD, EG, ED, GD.
F_FACE = (
    (1, 1, 0, 1, 0, 0),
    (1, 0, 1, 0, 1, 0),
    (0, 1, 1, 0, 0, 1),
    (0, 0, 0, 1, 1, 1),
)

# For each face, rows are the three pairwise sums of its three edge bits.
KUMMER = (
    (1, 1, 0, 0, 0, 0), (1, 0, 0, 1, 0, 0), (0, 1, 0, 1, 0, 0),
    (1, 0, 1, 0, 0, 0), (1, 0, 0, 0, 1, 0), (0, 0, 1, 0, 1, 0),
    (0, 1, 1, 0, 0, 0), (0, 1, 0, 0, 0, 1), (0, 0, 1, 0, 0, 1),
    (0, 0, 0, 1, 1, 0), (0, 0, 0, 1, 0, 1), (0, 0, 0, 0, 1, 1),
)


def matvec(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) % 2 for row in matrix)


def rank_f2(matrix):
    a = [list(map(lambda x: x % 2, row)) for row in matrix]
    r = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(len(a)):
            if i != r and a[i][col]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def main():
    assert rank_f2(R) == 6
    assert all(sum(row[j] for row in F_FACE) == 2 for j in range(6))
    assert rank_f2(F_FACE) == 3
    assert rank_f2(KUMMER) == 5
    all_one = (1, 1, 1, 1, 1, 1)
    assert all(not any(matvec(KUMMER, all_one))
               for _ in [0])  # common twist lies in the kernel

    # A single edge affects exactly its two incident faces, and each
    # affected face has exactly two nonzero pairwise-product coordinates.
    for edge in range(6):
        x = tuple(int(i == edge) for i in range(6))
        face_support = matvec(F_FACE, x)
        assert sum(face_support) == 2
        kummer_image = matvec(KUMMER, x)
        for face in range(4):
            block = kummer_image[3 * face:3 * face + 3]
            assert sum(block) == (2 if face_support[face] else 0)

    # Check every possible edge-parity vector: the Kummer image is
    # invariant under the common all-six-edge twist.
    for x in product((0, 1), repeat=6):
        shifted = tuple(a ^ b for a, b in zip(x, all_one))
        assert matvec(KUMMER, x) == matvec(KUMMER, shifted)

    print("state-to-sum-edge map: rank 6 (permutation)")
    print("face-edge incidence: rank 3; every edge belongs to two faces")
    print("four-face Kummer map: rank 5; common-twist kernel")
    print("all six one-edge states satisfy the two-face / weight-two rule")
    print("all 64 parity vectors invariant under common all-edge twist")


if __name__ == "__main__":
    main()
