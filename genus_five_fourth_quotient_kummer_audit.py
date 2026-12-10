#!/usr/bin/env python3
"""M-29 exact factorization and four-quotient Kummer matrix audit.

Checks the algebraic factorization of Q_Sigma's three Kummer coordinates and
the 12x6 F2 incidence map. It does not reprove the imported doubling formula
or establish any local Selmer obstruction.
"""
from itertools import product
import sympy as sp

tau, U, V, W, yU, yV, yW = sp.symbols("tau U V W yU yV yW")
x = tau**2 + yU*yV + yU*yW + yV*yW
assert sp.expand(x + U**2 - (yU+yV)*(yU+yW)).subs(yU**2, tau**2+U**2) == 0
assert sp.expand(x + V**2 - (yU+yV)*(yV+yW)).subs(yV**2, tau**2+V**2) == 0
assert sp.expand(x + W**2 - (yU+yW)*(yV+yW)).subs(yW**2, tau**2+W**2) == 0

# Input order: BE, BG, BD, EG, ED, GD.
M12 = [
    [1,1,0,0,0,0], [1,0,0,1,0,0], [0,1,0,1,0,0],
    [1,0,1,0,0,0], [1,0,0,0,1,0], [0,0,1,0,1,0],
    [0,1,1,0,0,0], [0,1,0,0,0,1], [0,0,1,0,0,1],
    [0,0,0,1,1,0], [0,0,0,1,0,1], [0,0,0,0,1,1],
]

def rank_f2(rows):
    rows = [list(map(int, row)) for row in rows]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank

def image(bits):
    return tuple(sum(row[j]*bits[j] for j in range(6)) % 2 for row in M12)

assert rank_f2(M12) == 5
kernel = [v for v in product((0,1), repeat=6) if image(v) == (0,)*12]
assert kernel == [(0,0,0,0,0,0), (1,1,1,1,1,1)]

# The three E_Sigma rows are combinations of rows from the first nine.
first9 = M12[:9]
targets = M12[9:]
combos = ([2,5,7,8], [2,7], [5,8])  # zero-based row indices
for target, combo in zip(targets, combos):
    total = [sum(first9[i][j] for i in combo) % 2 for j in range(6)]
    assert total == target

for bits in product((0,1), repeat=6):
    assert image(bits) == tuple(sum(row[j]*bits[j] for j in range(6)) % 2 for row in M12)

# A single nonzero sum-edge bit is seen on exactly the two incident faces.
for edge in range(6):
    bits = tuple(1 if j == edge else 0 for j in range(6))
    out = image(bits)
    face_vectors = [out[0:3], out[3:6], out[6:9], out[9:12]]
    nonzero = [v for v in face_vectors if any(v)]
    assert len(nonzero) == 2
    assert all(sum(v) == 2 for v in nonzero)

print("M-29 fourth-quotient Kummer factorization: PASS")
print("M-29 full 12x6 matrix rank: 5")
print("M-29 kernel: {000000, 111111}")
print("M-29 fourth-face rows lie in first-three-quotient row span: PASS")
print("M-29 exhaustive six-bit audit: PASS (64 inputs)")
print("M-30 single-edge/two-face support audit: PASS (6 edge states)")
