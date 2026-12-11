#!/usr/bin/env python3
"""Exact symbolic and F2 checks for the B-star/genus-five crosswalk."""
import sympy as sp

U1, V1, U2, V2, g = sp.symbols("U1 V1 U2 V2 g", nonzero=True)
W1, W2 = sp.symbols("W1 W2", nonzero=True)
A = U1 * U2 / g
B = V1 * U2 / g
C = U1 * V2 / g
E = W1 * U2 / g
F = U1 * W2 / g
T2 = (V1 * U2)**2 + (U1 * V2)**2
G2 = T2 / g**2
D2 = A**2 + G2
tau = U2 * B / A
yU = U2 * E / A
yV2 = U2**2 * G2 / A**2
yW2 = U2**2 * D2 / A**2
subs = {W1**2: U1**2 + V1**2, W2**2: U2**2 + V2**2}
checks = [
    sp.factor((yU**2 - tau**2 - U2**2).subs(subs)),
    sp.factor((yV2 - tau**2 - V2**2).subs(subs)),
    sp.factor((yW2 - tau**2 - W2**2).subs(subs)),
    sp.factor(C / A - V2 / U2),
    sp.factor(F / A - W2 / U2),
]
assert checks == [0, 0, 0, 0, 0], checks

def rank_f2(matrix):
    a = [row[:] for row in matrix]
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(m):
            if i != r and a[i][c]:
                a[i] = [x ^ y for x, y in zip(a[i], a[r])]
        r += 1
    return r

# Four K4 vertex stars, columns (v,u,e,q_A,q_B,q_C).
S = [
    [1, 1, 0, 1, 0, 0],
    [1, 0, 1, 0, 1, 0],
    [0, 1, 1, 0, 0, 1],
    [0, 0, 0, 1, 1, 1],
]
assert rank_f2(S) == 3
assert [sum(row[i] for row in S) % 2 for i in range(6)] == [0] * 6

# Pairwise-product / K3 coboundary matrix; also the linear part of O2.
H3 = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
assert rank_f2(H3) == 2
for x in range(8):
    v = [(x >> i) & 1 for i in range(3)]
    out = [sum(H3[i][j] * v[j] for j in range(3)) % 2 for i in range(3)]
    if x in (0, 7):
        assert out == [0, 0, 0]
    else:
        assert sum(out) % 2 == 0
    affine = [z ^ 1 for z in out]
    assert sum(affine) % 2 == 1

print("PASS: B-star genus-five identities; K4 star matrix rank 3; H3 rank 2, kernel <111>, even-weight image; O2 affine image odd-weight.")
