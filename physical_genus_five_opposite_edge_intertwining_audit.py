"""Audit the shared K3 incidence factorization in M-94.

Pure Python, no third-party dependencies. Run:
    python physical_genus_five_opposite_edge_intertwining_audit.py
"""
from itertools import product

H = [
    [1, 1, 0],
    [0, 1, 1],
    [1, 0, 1],
]
O = [
    [1, 0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0, 1],
    [0, 0, 1, 1, 0, 0],
]
T = [
    [1, 1, 0, 0, 1, 1],
    [0, 1, 1, 1, 0, 1],
    [1, 0, 1, 1, 1, 0],
]
Pi = [
    [0, 1, 0, 0, 1, 0],  # BG + ED
    [0, 0, 1, 1, 0, 0],  # BD + EG
    [1, 0, 0, 0, 0, 1],  # BE + GD
]
Phi = [
    [0, 1, 1, 1, 1, 0],  # BG + BD + EG + ED
    [1, 0, 1, 1, 0, 1],  # BE + BD + EG + GD
    [1, 1, 0, 0, 1, 1],  # BE + BG + ED + GD
]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % 2
             for j in range(len(B[0]))] for i in range(len(A))]


def rank(A):
    M = [row[:] for row in A]
    r = 0
    for c in range(len(M[0])):
        pivot = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pivot is None:
            continue
        M[r], M[pivot] = M[pivot], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                M[i] = [a ^ b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def mv(A, x):
    return [sum(a * b for a, b in zip(row, x)) % 2 for row in A]


assert mm(H, O) == T, "physical derived-triangle factorization T=H O failed"
assert mm(H, Pi) == Phi, "genus-five fifth-factor factorization Phi=H Pi failed"
assert rank(H) == 2
assert rank(O) == 3
assert rank(T) == 2
assert rank(Pi) == 3
assert rank(Phi) == 2

for x in product((0, 1), repeat=3):
    y = mv(H, x)
    assert sum(y) % 2 == 0
    assert (y == [0, 0, 0]) == (x in ((0, 0, 0), (1, 1, 1)))

columns = [mv(Phi, [int(i == j) for i in range(6)]) for j in range(6)]
assert columns == [
    [0, 1, 1],  # BE
    [1, 0, 1],  # BG
    [1, 1, 0],  # BD
    [1, 1, 0],  # EG
    [1, 0, 1],  # ED
    [0, 1, 1],  # GD
]

for s in product((0, 1), repeat=6):
    eta = mv(Pi, s)
    assert (mv(Phi, s) == [0, 0, 0]) == (eta[0] == eta[1] == eta[2])
assert sum(1 for s in product((0, 1), repeat=6)
           if mv(Phi, s) == [0, 0, 0]) == 16

print("M-94 matrix audit: PASS")
print("rank(H), rank(O), rank(T), rank(Pi), rank(Phi) =", 2, 3, 2, 3, 2)
print("ker(Phi) has 16 vectors (dimension 4); opposite-pair sums are all equal.")
print("The fifth-factor one-hot outputs pair opposite K4 edges exactly.")
