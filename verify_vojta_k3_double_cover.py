"""Exact algebraic regression checks for the product-only K3 double-cover model.

Requires SymPy. These checks verify line-arrangement combinatorics,
polynomial identities, quartic squarefreeness data, and local tangent
directions. They do not replace the divisor-theoretic proof in
ABC_CONDITIONAL_PRODUCT_ONLY_APPLICATION_2026-12-09.md.
"""

from itertools import combinations

import sympy as sp


def projectively_distinct(vectors):
    for a, b in combinations(vectors, 2):
        assert any(
            sp.simplify(a[i] * b[j] - a[j] * b[i]) != 0
            for i, j in combinations(range(3), 2)
        )


def main():
    x, y, z, t = sp.symbols("x y z t")
    I = sp.I

    # The six branch lines of R=0 over Qbar.
    lines = [
        (1, I, 0),
        (1, -I, 0),
        (1, 0, -1),
        (1, 0, 1),
        (0, 1, -1),
        (0, 1, 1),
    ]

    # No three branch lines are concurrent.
    for indices in combinations(range(6), 3):
        matrix = sp.Matrix([lines[i] for i in indices])
        assert sp.simplify(matrix.det()) != 0

    # Enumerate all 15 pairwise intersections and check the 12
    # non-coordinate nodes have m,S,Q all nonzero.
    nodes = []
    for i, j in combinations(range(6), 2):
        vector = sp.Matrix(lines[i]).cross(sp.Matrix(lines[j]))
        for coordinate in vector:
            if coordinate != 0:
                vector = sp.simplify(vector / coordinate)
                break
        X, Y, Z = map(sp.simplify, vector)
        m_value = sp.simplify(X * Y * Z)
        S_value = sp.simplify(X**2 + Y**2 - Z**2)
        Q_value = sp.simplify(
            Z**2 * (X**2 + Y**2) - X**2 * Y**2
        )
        nodes.append((X, Y, Z, m_value, S_value, Q_value))

    coordinate_nodes = [
        node for node in nodes if node[3] == 0
    ]
    assert len(nodes) == 15
    assert len(coordinate_nodes) == 3
    for node in nodes:
        if node not in coordinate_nodes:
            assert node[3] != 0
            assert node[4] != 0
            assert node[5] != 0

    # Exact product-only identity m^2 - R = S Q.
    m = x * y * z
    S = x**2 + y**2 - z**2
    Q = z**2 * (x**2 + y**2) - x**2 * y**2
    R = (x**2 + y**2) * (x**2 - z**2) * (y**2 - z**2)
    assert sp.expand(m**2 - R - S * Q) == 0

    # The genus-three candidate conductor curve.
    f_plus = t**4 - 2 * t**3 + 2 * t**2 + 2 * t + 1
    f_minus = t**4 + 2 * t**3 + 2 * t**2 - 2 * t + 1
    assert sp.gcd(f_plus, f_minus) == 1
    assert sp.discriminant(f_plus, t) == 2304
    assert sp.discriminant(f_minus, t) == 2304
    conic_restriction = (
        (2 * t) ** 4
        + (2 * t) ** 2 * (1 - t**2) ** 2
        + (1 - t**2) ** 4
    )
    assert sp.expand(conic_restriction - f_plus * f_minus) == 0

    # Distinct tangent directions on the three A1 exceptional conics.
    projectively_distinct(
        [
            (0, 1, 1),
            (0, 1, -1),
            (1, 0, 1),
            (1, 0, -1),
            (1, I, 0),
            (1, -I, 0),
        ]
    )
    projectively_distinct(
        [
            (0, 1, I),
            (0, 1, -I),
            (1, 0, 1),
            (1, 0, -1),
            (1, 1, 0),
            (1, -1, 0),
        ]
    )
    projectively_distinct(
        [
            (0, 1, I),
            (0, 1, -I),
            (1, 0, 1),
            (1, 0, -1),
            (1, 1, 0),
            (1, -1, 0),
        ]
    )

    print("exact K3 branch-geometry checks passed")
    print(f"branch nodes: {len(nodes)}; coordinate nodes: {len(coordinate_nodes)}")


if __name__ == "__main__":
    main()
