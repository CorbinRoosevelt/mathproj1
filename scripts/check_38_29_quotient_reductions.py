#!/usr/bin/env python3
"""Exact finite-field checks for the (38,29) terminal quotient curves.

Uses only Python's integer arithmetic.  The curves are
    E_AB: y^2 = x (x + A^2) (x + B^2)
for (A,B)=(U,V) and (U,W), where U=603, V=2204, W=2285.
It also enumerates the affine F_p-points of
    y_U^2=T^2+U^2, y_V^2=T^2+V^2, y_W^2=T^2+W^2
and records the orders of their induced quotient points.
"""

def legendre_symbol(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def square_roots(a: int, p: int) -> list[int]:
    return [y for y in range(p) if y * y % p == a % p]


def point_count(A: int, B: int, p: int) -> int:
    # Count affine points by summing 1 + (rhs/p), then add O.
    return p + 1 + sum(
        legendre_symbol(x * (x + A * A) * (x + B * B), p)
        for x in range(p)
    )


def add_point(P, Q, A: int, B: int, p: int):
    """Group law on y^2=x^3+(A^2+B^2)x^2+A^2B^2x; None is O."""
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    a2 = (A * A + B * B) % p
    if P == Q:
        derivative = (3 * x1 * x1 + 2 * a2 * x1 + A * A * B * B) % p
        slope = derivative * pow(2 * y1, -1, p) % p
    else:
        slope = (y2 - y1) * pow((x2 - x1) % p, -1, p) % p
    x3 = (slope * slope - a2 - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    return (x3, y3)


def point_order(P, A: int, B: int, p: int) -> int:
    Q = None
    for n in range(1, point_count(A, B, p) + 1):
        Q = add_point(Q, P, A, B, p)
        if Q is None:
            return n
    raise AssertionError("point order exceeded group order")


def check_quotient(p: int, label: str, A: int, B: int, expected: int) -> None:
    assert A % p != 0 and B % p != 0
    assert (A * A - B * B) % p != 0
    n = point_count(A, B, p)
    trace = p + 1 - n
    assert n == expected, (p, label, n, expected)
    assert trace % p != 0, (p, label, trace, "not ordinary")
    assert n % p != 0, (p, label, n, "group order divisible by p")
    print(f"p={p:2d} {label:4s}: #E(F_p)={n:2d}, a_p={trace:2d}, p∤#E(F_p)")


def check_curve_residue_disks(p: int, U: int, V: int, W: int,
                              expected_uv: dict[int, int],
                              expected_uw: dict[int, int],
                              expected_T: dict[int, int]) -> None:
    assert len({U * U % p, V * V % p, W * W % p}) == 3
    affine_points = []
    for T in range(p):
        roots_u = square_roots(T * T + U * U, p)
        roots_v = square_roots(T * T + V * V, p)
        roots_w = square_roots(T * T + W * W, p)
        for yu in roots_u:
            for yv in roots_v:
                for yw in roots_w:
                    affine_points.append((T, yu, yv, yw))

    uv_orders: dict[int, int] = {}
    uw_orders: dict[int, int] = {}
    T_counts: dict[int, int] = {}
    for T, yu, yv, yw in affine_points:
        T_counts[T] = T_counts.get(T, 0) + 1
        P_uv = (T * T % p, T * yu * yv % p)
        P_uw = (T * T % p, T * yu * yw % p)
        o_uv = point_order(P_uv, U, V, p)
        o_uw = point_order(P_uw, U, W, p)
        uv_orders[o_uv] = uv_orders.get(o_uv, 0) + 1
        uw_orders[o_uw] = uw_orders.get(o_uw, 0) + 1

    assert uv_orders == expected_uv, (p, "UV disk orders", uv_orders)
    assert uw_orders == expected_uw, (p, "UW disk orders", uw_orders)
    assert T_counts == expected_T, (p, "T-coordinate distribution", T_counts)
    if p == 11:
        assert set(T_counts) == {0}
    if p == 13:
        assert set(T_counts) == {0, 2, 11}
        assert all((T * T + W * W) % p == 0 for T in (2, 11))
    assert all(p % order != 0 for order in uv_orders)
    assert all(p % order != 0 for order in uw_orders)
    print(f"p={p:2d} C(F_p) affine points={len(affine_points)}, "
          f"T distribution={T_counts}, UV orders={uv_orders}, UW orders={uw_orders}")
    print(" " * 5 + "The eight points at infinity are treated by the "
          "separate sigma-ratio cancellation.")


def main() -> None:
    U, V, W = 603, 2204, 2285
    for p, counts, expected_uv, expected_uw, expected_T in (
        (11, {"UV": 8, "UW": 16}, {2: 8}, {2: 8}, {0: 8}),
        (13, {"UV": 16, "UW": 16}, {2: 8, 4: 8}, {2: 16},
         {0: 8, 2: 4, 11: 4}),
    ):
        check_quotient(p, "UV", U, V, counts["UV"])
        check_quotient(p, "UW", U, W, counts["UW"])
        check_curve_residue_disks(p, U, V, W, expected_uv, expected_uw, expected_T)


if __name__ == "__main__":
    main()
