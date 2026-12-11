#!/usr/bin/env python3
"""Exhaustive F2 audit for M-46: sparse local image removes the common twist."""
from itertools import product

# Edge order: BE, BG, BD, EG, ED, GD.
# Faces: UV=(BE,BG,EG), UW=(BE,BD,ED), VW=(BG,BD,GD), Sigma=(EG,ED,GD).
triangles = ((0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5))
rows = []
for face in triangles:
    for i, j in ((0, 1), (0, 2), (1, 2)):
        row = [0] * 6
        row[face[i]] = 1
        row[face[j]] = 1
        rows.append(tuple(row))

def matvec(v):
    return tuple(sum(a*b for a, b in zip(row, v)) % 2 for row in rows)

def rank_f2(matrix):
    a = [list(row) for row in matrix]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(len(a)):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
    return r

assert len(rows) == 12
assert rank_f2(rows) == 5
ambient = list(product((0, 1), repeat=6))
ones = (1, 1, 1, 1, 1, 1)
for v in ambient:
    zero = matvec(v) == (0,) * 12
    assert zero == (v in ((0,)*6, ones))

sparse = [(0,)*6] + [
    tuple(1 if i == j else 0 for i in range(6)) for j in range(6)
]
images = [matvec(v) for v in sparse]
assert len(set(images)) == 7

for v in sparse[1:]:
    out = matvec(v)
    face_weights = [sum(out[3*k:3*k+3]) for k in range(4)]
    assert sum(w != 0 for w in face_weights) == 2
    assert sorted(w for w in face_weights if w) == [2, 2]

print("M-46 audit passed")
print("rank(K) =", rank_f2(rows), "; kernel = {0, 111111}")
print("7 sparse states have 7 distinct Kummer images")
print("each nonzero edge state affects exactly 2 faces, weight 2 each")
