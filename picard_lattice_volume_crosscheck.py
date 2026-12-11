#!/usr/bin/env python3
"""Exact audit of the Gaussian Picard lattice / orbifold-volume crosscheck.

Sources:
- Stover, "Volumes of Picard Modular Surfaces" (2011), §5.3:
  the standard Gaussian Picard orbifold has Euler-Poincare characteristic 1/32.
- Sato, "Curves of Genus at Most One on the Perfect Cuboid Surface" (2026),
  reports [Gamma_1:Lambda]=1536 and orbifold Euler number 48.
- Kobayashi-Nakamura-Sakai (1989), Theorem 12, supplies the
  log-canonical orbifold Miyaoka-Yau equality criterion.

This script verifies only the integral Hermitian-form change of basis and
the numerical covering-degree identity. It does not prove Sato's index,
uniformization, or curve classification.
"""

from fractions import Fraction


H_STOVER = (
    (0, 0, 1),
    (0, 1, 0),
    (1, 0, 0),
)
H_SATO = (
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, -1),
)
P = (
    (0, 1, 1),
    (1, -1, -1),
    (1, 0, -1),
)


def transpose(a):
    return tuple(zip(*a))


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0])))
        for i in range(len(a))
    )


def determinant3(a):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def main():
    transformed = matmul(matmul(transpose(P), H_STOVER), P)
    assert transformed == H_SATO, (transformed, H_SATO)
    assert determinant3(P) == 1

    base_euler = Fraction(1, 32)
    cover_index = 1536
    quotient_euler = cover_index * base_euler
    assert quotient_euler == 48
    assert cover_index == 64 * 24

    print("P^T H_Stover P = H_Sato: verified")
    print("det(P) = 1: verified")
    print("1536 * (1/32) = 48: verified")
    print("1536 = 64 * 24: verified")
    print("Scope: consistency check only; no uniformization or curve theorem proved.")


if __name__ == "__main__":
    main()
