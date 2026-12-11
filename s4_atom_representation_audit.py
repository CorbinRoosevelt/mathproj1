#!/usr/bin/env python3
"""Exact F2 audit of the S4 action transported to M-22 observation coordinates."""
from itertools import permutations

VERTICES = "ABCD"
EDGES = (("A", "C"), ("A", "B"), ("B", "C"),
         ("A", "D"), ("B", "D"), ("C", "D"))
M = (
    (1, 1, 0, 1, 0, 0),
    (0, 1, 1, 0, 1, 0),
    (1, 0, 1, 0, 0, 1),
    (1, 0, 0, 0, 0, 0),
    (0, 1, 0, 0, 0, 0),
    (1, 0, 0, 0, 1, 0),
)


def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(6)) % 2
                       for j in range(6)) for i in range(6))


def eye():
    return tuple(tuple(int(i == j) for j in range(6)) for i in range(6))


def inverse(A):
    aug = [list(A[i]) + [int(i == j) for j in range(6)] for i in range(6)]
    for col in range(6):
        pivot = next((r for r in range(col, 6) if aug[r][col]), None)
        if pivot is None:
            raise AssertionError("M is singular over F2")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        for r in range(6):
            if r != col and aug[r][col]:
                aug[r] = [(x + y) % 2 for x, y in zip(aug[r], aug[col])]
    return tuple(tuple(row[6:]) for row in aug)


def edge_perm(p):
    inv = {p[i]: i for i in range(4)}
    P = [[0] * 6 for _ in range(6)]
    for i, (a, b) in enumerate(EDGES):
        pre = tuple(sorted((VERTICES[inv[a]], VERTICES[inv[b]])))
        j = next(j for j, e in enumerate(EDGES) if tuple(sorted(e)) == pre)
        P[i][j] = 1
    return tuple(tuple(row) for row in P)


def main():
    Minv = inverse(M)
    assert mm(M, Minv) == eye()
    actions = {}
    for p in permutations(range(4)):
        P = edge_perm(p)
        T = mm(mm(M, P), Minv)
        actions[p] = T
    assert len(set(actions.values())) == 24

    for p, T in actions.items():
        if p in [(1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2)]:
            assert mm(T, T) == eye()

    for p, Tp in actions.items():
        for q, Tq in actions.items():
            comp = tuple(p[q[i]] for i in range(4))
            assert mm(Tp, Tq) == actions[comp]

    ab = (1, 0, 2, 3)
    bc = (0, 2, 1, 3)
    cd = (0, 1, 3, 2)
    A, B, C = actions[ab], actions[bc], actions[cd]
    assert mm(A, A) == mm(B, B) == mm(C, C) == eye()
    assert mm(A, C) == mm(C, A)
    assert mm(mm(A, B), A) == mm(mm(B, A), B)

    for T in actions.values():
        assert all(T[i][j] == 0 for i in range(3) for j in range(3, 6))
    print("PASS: all 24 S4 actions; M inverse; representation law; Coxeter relations.")
    print("PASS: first three star-observation coordinates transform independently.")


if __name__ == "__main__":
    main()
