#!/usr/bin/env python3
"""Exhaustive GF(2) audit of the S3 orbit of the M-22 decoder.

The S3 action permutes A,B,C and fixes D.  The six atom coordinates are
u=AC, v=AB, e=BC, qA=AD, qB=BD, qC=CD.
For each permutation, transport all six rows of the base M-22
observation matrix and verify rank six and all 64 inverse images.
"""
from itertools import permutations, product

ATOMS = ("u", "v", "e", "qA", "qB", "qC")
EDGES = {
    "u": ("A", "C"), "v": ("A", "B"), "e": ("B", "C"),
    "qA": ("A", "D"), "qB": ("B", "D"), "qC": ("C", "D"),
}
ATOM_OF_EDGE = {tuple(sorted(edge)): atom for atom, edge in EDGES.items()}
BASE = (
    (1, 1, 0, 1, 0, 0),  # A = u+v+qA
    (0, 1, 1, 0, 1, 0),  # B = v+e+qB
    (1, 0, 1, 0, 0, 1),  # C = u+e+qC
    (1, 0, 0, 0, 0, 0),  # U = u
    (0, 1, 0, 0, 0, 0),  # V = v
    (1, 0, 0, 0, 1, 0),  # X = u+qB
)

def rank_gf2(matrix):
    a = [list(row) for row in matrix]
    m, n, pivot_row = len(a), len(a[0]), 0
    for col in range(n):
        pivot = next((r for r in range(pivot_row, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        for r in range(m):
            if r != pivot_row and a[r][col]:
                a[r] = [x ^ y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
    return pivot_row

def transport_matrix(perm):
    sigma = {"A": perm[0], "B": perm[1], "C": perm[2], "D": "D"}
    atom_index = {atom: i for i, atom in enumerate(ATOMS)}
    transported = []
    for row in BASE:
        new_row = [0] * 6
        for i, coefficient in enumerate(row):
            if coefficient:
                image_edge = tuple(sorted(sigma[x] for x in EDGES[ATOMS[i]]))
                image_atom = ATOM_OF_EDGE[image_edge]
                new_row[atom_index[image_atom]] ^= 1
        transported.append(tuple(new_row))
    return tuple(transported)

def mat_vec(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) % 2 for row in matrix)

def main():
    tested = 0
    for perm in permutations(("A", "B", "C")):
        matrix = transport_matrix(perm)
        assert rank_gf2(matrix) == 6, (perm, matrix)
        for atom_vector in product((0, 1), repeat=6):
            observations = mat_vec(matrix, atom_vector)
            # Injectivity: no other one of the 64 vectors has these observations.
            preimages = [
                candidate for candidate in product((0, 1), repeat=6)
                if mat_vec(matrix, candidate) == observations
            ]
            assert preimages == [atom_vector], (perm, atom_vector, preimages)
            tested += 1
    print("S3 permutations checked:", 6)
    print("GF(2) matrices of rank six:", 6)
    print("Atom vectors exhaustively checked:", tested)
    print("PASS")

if __name__ == "__main__":
    main()
