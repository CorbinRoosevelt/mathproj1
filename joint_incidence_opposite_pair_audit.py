#!/usr/bin/env python3
"""Exact F_2 audit for the joint physical/product/opposite-pair incidence map."""
from itertools import product

M = [
    [1, 1, 0, 1, 0, 0],
    [0, 1, 1, 0, 1, 0],
    [1, 0, 1, 0, 0, 1],
    [0, 0, 0, 1, 1, 1],
]
P = [
    [0, 1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0],
]
O = [
    [1, 0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0, 1],
    [0, 0, 1, 1, 0, 0],
]
H = [
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1],
]
T = [
    [1, 1, 0, 0, 1, 1],
    [0, 1, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 0],
]

def rank_f2(rows):
    a = [[x & 1 for x in row] for row in rows]
    if not a:
        return 0
    r, n = 0, len(a[0])
    for c in range(n):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(len(a)):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r

def stack(*blocks):
    return [row[:] for block in blocks for row in block]

def matmul_f2(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
             for j in range(len(b[0]))] for i in range(len(a))]

assert rank_f2(M) == 3
assert rank_f2(stack(M, P)) == 5
assert rank_f2(stack(M, O)) == 4
assert rank_f2(stack(M, P, O)) == 6
assert rank_f2(stack(M, P, O[:2])) == 6
assert matmul_f2(H, O) == T

# Exhaustively verify injectivity of the combined map on all 64 parity vectors.
def apply(rows, v):
    return tuple(sum(a * b for a, b in zip(row, v)) % 2 for row in rows)

joint = stack(M, P, O)
images = {apply(joint, v) for v in product((0, 1), repeat=6)}
assert len(images) == 64

print("PASS: rank(M)=3, rank([M;P])=5, rank([M;O])=4")
print("PASS: rank([M;P;O])=6 and rank([M;P;O1;O2])=6")
print("PASS: H O = T")
print("PASS: all 64 atom-parity vectors have distinct joint images")
