#!/usr/bin/env python3
"""Check p-integrality inputs for all eight rank-one height/Kummer fibers.

The data are the eight rows and sieve-prime lists in Cipollini, Table (14).
For every quotient used at every listed prime this script checks:
  * good ordinary reduction and p not dividing #E(F_p);
  * no odd-prime multiplicative component index divisible by p;
  * the possible 2-adic multiplicative indices (or the additive component
    group bound) are not divisible by p.

It does not evaluate p-adic heights, run a full Tate algorithm, or prove the
height normalization.  The mathematical deduction from these checks to
v_p(alpha)>=-1 under the standard global height normalization is in
docs/69_general_rank_one_height_scalar_integrality_criterion.md.
"""

from __future__ import annotations

FIBERS = {
    (38, 29): (("UV", "UW"), (11, 13)),
    (41, 18): (("UW", "VW"), (11, 13)),
    (64, 49): (("UV", "VW"), (11,)),
    (64, 55): (("UV", "A"), (13, 19)),
    (73, 64): (("UV", "A"), (11, 17, 19, 37, 41, 43)),
    (74, 3): (("UV", "VW"), (13,)),
    (92, 13): (("UW", "VW"), (11, 17, 19)),
    (100, 59): (("UW", "VW"), (11, 19)),
}


def valuation(n: int, p: int) -> int:
    n = abs(n)
    if n == 0:
        raise ValueError("valuation of zero")
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def factorint(n: int) -> dict[int, int]:
    n = abs(n)
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def uvw(m: int, n: int) -> tuple[int, int, int]:
    return m * m - n * n, 2 * m * n, m * m + n * n


def curve_data(label: str, U: int, V: int, W: int):
    if label == "A":
        a2 = U * U + V * V + W * W
        a4 = U * U * V * V + U * U * W * W + V * V * W * W
        c4 = 16 * (a2 * a2 - 3 * a4)
        delta = 16 * (U * U - V * V) ** 2 * (U * U - W * W) ** 2 * (V * V - W * W) ** 2
        return c4, delta, (U * U - V * V, U * U - W * W, V * V - W * W)
    A, B = {"UV": (U, V), "UW": (U, W), "VW": (V, W)}[label]
    c4 = 16 * (A**4 - A * A * B * B + B**4)
    delta = 16 * A**4 * B**4 * (A * A - B * B) ** 2
    return c4, delta, (A, B, A * A - B * B)


def point_count(label: str, U: int, V: int, W: int, p: int) -> int:
    if label == "A":
        rhs = lambda x: (x + U * U) * (x + V * V) * (x + W * W)
    else:
        A, B = {"UV": (U, V), "UW": (U, W), "VW": (V, W)}[label]
        rhs = lambda x: x * (x + A * A) * (x + B * B)
    return p + 1 + sum(legendre(rhs(x), p) for x in range(p))


def odd_component_indices(label: str, U: int, V: int, W: int) -> dict[int, int]:
    """Multiplicative index n=v_q(Delta_min)=v_q(Delta) at odd bad q."""
    out: dict[int, int] = {}
    if label == "A":
        diffs = (U * U - V * V, U * U - W * W, V * V - W * W)
        occurrences: dict[int, int] = {}
        for d in diffs:
            for q, e in factorint(d).items():
                if q == 2:
                    continue
                occurrences[q] = occurrences.get(q, 0) + 1
                out[q] = 2 * e
        # No triple-root odd reduction occurs in these two A-quotients.
        assert all(k == 1 for k in occurrences.values()), occurrences
    else:
        A, B = {"UV": (U, V), "UW": (U, W), "VW": (V, W)}[label]
        for x in (A, B):
            for q, e in factorint(x).items():
                if q != 2:
                    out[q] = 4 * e
        for q, e in factorint(A * A - B * B).items():
            if q != 2:
                out[q] = 2 * e
    return out


def check_two_adic_component_bound(label: str, U: int, V: int, W: int, p: int) -> None:
    c4, delta, _ = curve_data(label, U, V, W)
    vc4, vd = valuation(c4, 2), valuation(delta, 2)
    vj = 3 * vc4 - vd
    if vj < 0:
        # Potentially multiplicative: the minimal discriminant valuation is
        # the displayed value minus 12k for some k>=0.
        possible = [vd - 12 * k for k in range(vd // 12 + 1) if vd - 12 * k > 0]
        assert all(n % p for n in possible), (label, p, vc4, vd, possible)
    else:
        # Potentially good additive reduction (or good reduction): geometric
        # component group order is at most 4.
        assert p > 4


def main() -> None:
    total = 0
    for (m, n), (labels, primes) in FIBERS.items():
        U, V, W = uvw(m, n)
        for p in primes:
            # Smooth good reduction of the genus-five fiber requires the
            # three branch values +/-iU, +/-iV, +/-iW to remain distinct.
            assert U % p and V % p and W % p
            assert len({U * U % p, V * V % p, W * W % p}) == 3
            for label in labels:
                c4, delta, _ = curve_data(label, U, V, W)
                assert delta % p != 0, (m, n, label, p, "bad reduction")
                N = point_count(label, U, V, W, p)
                trace = p + 1 - N
                assert N % p != 0, (m, n, label, p, N, "p divides group order")
                assert trace % p != 0, (m, n, label, p, trace, "supersingular")
                indices = odd_component_indices(label, U, V, W)
                offenders = {q: e for q, e in indices.items() if e % p == 0}
                assert not offenders, (m, n, label, p, offenders)
                check_two_adic_component_bound(label, U, V, W, p)
                print(f"({m},{n}) {label:2s} p={p:2d}: #E(F_p)={N:2d}, "
                      f"a_p={trace:3d}, odd component indices p-units")
                total += 1
    print(f"PASS: {total} curve/prime rows across all eight rank-one fibers")


if __name__ == "__main__":
    main()
