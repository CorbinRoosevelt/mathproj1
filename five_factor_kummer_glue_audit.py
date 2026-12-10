#!/usr/bin/env python3
"""Audit the affine fifth-factor Kummer gluing relation and common twist."""
HK = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
labels = ["lU", "lV", "lW", "sUV", "sUW", "sVW"]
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

def h3(v):
    return [v[0]^v[1], v[0]^v[2], v[1]^v[2]]

# Kummer row order is (xy,xz,yz); O2 uses a row permutation.
HO = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
assert rank_f2(HK) == rank_f2(HO) == 2
assert sorted(map(tuple, HK)) == sorted(map(tuple, HO))

# Four old blocks.
blocks = [["lU","lV","sUV"],["lU","lW","sUW"],
          ["lV","lW","sVW"],["sUV","sUW","sVW"]]
M = []
for block in blocks:
    for row in HK:
        M.append([row[block.index(label)] if label in block else 0 for label in labels])

# Fifth block: rho_ij = b_ij + l_i + l_j + s_ij.
R = [[1,1,0,1,0,0],[1,0,1,0,1,0],[0,1,1,0,0,1]]
for row in HK:
    M.append([sum(row[j]*R[j][k] for j in range(3)) % 2 for k in range(6)])
assert len(M) == 15 and rank_f2(M) == 5
ones = [1]*6
assert all(sum(row[j]*ones[j] for j in range(6)) % 2 == 0 for row in M)

# Exhaustively verify the affine formula for every old input and every b-offset.
for mask in range(1 << 9):
    bits = [(mask >> i) & 1 for i in range(9)]
    lU,lV,lW,sUV,sUW,sVW,bUV,bUW,bVW = bits
    rhoUV = bUV ^ lU ^ lV ^ sUV
    rhoUW = bUW ^ lU ^ lW ^ sUW
    rhoVW = bVW ^ lV ^ lW ^ sVW
    deltaB = h3([rhoUV,rhoUW,rhoVW])
    dUV = h3([lU,lV,sUV])
    dUW = h3([lU,lW,sUW])
    dVW = h3([lV,lW,sVW])
    dSigma = h3([sUV,sUW,sVW])
    c = [bUV^bUW,bUV^bVW,bUW^bVW]
    predicted = [c[0]^dVW[0]^dSigma[0],
                 c[1]^dUW[0]^dSigma[1],
                 c[2]^dUV[0]^dSigma[2]]
    assert deltaB == predicted

    # Simultaneous common flip of all six old inputs flips all rho inputs,
    # but every HK output is invariant.
    rho_flip = [rhoUV^1,rhoUW^1,rhoVW^1]
    assert h3(rho_flip) == deltaB
    assert h3([lU^1,lV^1,sUV^1]) == dUV
    assert h3([lU^1,lW^1,sUW^1]) == dUW
    assert h3([lV^1,lW^1,sVW^1]) == dVW
    assert h3([sUV^1,sUW^1,sVW^1]) == dSigma

print("PASS: 15x6 rank 5, common all-six kernel, and exhaustive affine fifth-factor gluing identity.")
