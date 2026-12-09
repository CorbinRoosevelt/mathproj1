#!/usr/bin/env python3
"""Exact finite-field checks for the (38,29) terminal quotient curves.

Uses only Python's integer arithmetic.  The curves are
    y^2 = x (x + A^2) (x + B^2)
for (A,B)=(U,V) and (U,W), with U=603, V=2204, W=2285.
"""

def legendre_symbol(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def point_count(A: int, B: int, p: int) -> int:
    # Count affine points by summing 1 + (rhs/p), then add O.
    return p + 1 + sum(
        legendre_symbol(x * (x + A * A) * (x + B * B), p)
        for x in range(p)
    )


def check(p: int, label: str, A: int, B: int, expected: int) -> None:
    assert p >= 5
    assert A % p != 0 and B % p != 0
    assert (A * A - B * B) % p != 0
    n = point_count(A, B, p)
    trace = p + 1 - n
    assert n == expected, (p, label, n, expected)
    assert trace % p != 0, (p, label, trace, "not ordinary")
    assert n % p != 0, (p, label, n, "group order divisible by p")
    print(f"p={p:2d} {label:4s}: #E(F_p)={n:2d}, a_p={trace:2d}, p∤#E(F_p)")


def main() -> None:
    U, V, W = 603, 2204, 2285
    for p, expected in ((11, {"UV": 8, "UW": 16}),
                        (13, {"UV": 16, "UW": 16})):
        check(p, "UV", U, V, expected["UV"])
        check(p, "UW", U, W, expected["UW"])


if __name__ == "__main__":
    main()
