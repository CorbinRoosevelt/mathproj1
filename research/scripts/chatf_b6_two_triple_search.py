#!/usr/bin/env python3
"""Finite two-triple search for the divided B6 projective arithmetic locus.

The curve is
    61*r*s = 11*m*n,
    r**2 - s**2 = m**2 - n**2.

For primitive, positive, opposite-parity parameter pairs (m,n) and (r,s),
integrality of Q=2*m*n/11 and Q1=2*r*s/121 requires 11*61 | m*n.
Because gcd(m,n)=1, the 11 and 61 factors are allocated wholly between m and n.
The four cases below exhaust those allocations.

For each case, the two free positive multipliers a,b are independently bounded
by --bound. The search checks m>n, opposite parity, gcd(m,n)=1, then tests
whether the required product r*s=11*m*n/61 gives an integer hypotenuse T and
integer squares r**2=(T+P)/2, s**2=(T-P)/2, with P=m**2-n**2. It then checks
the primitive/opposite-parity conditions on (r,s).

This is a finite search only. A zero-hit result through a chosen bound is not
a proof that the arithmetic locus is empty, and the projective curve has
rational boundary points that do not lift to admissible positive parameters.
"""

from __future__ import annotations

import argparse
from math import gcd, isqrt
from typing import Callable


Allocation = tuple[str, Callable[[int, int], tuple[int, int]]]


def allocations() -> tuple[Allocation, ...]:
    """All four placements of 11 and 61 across the coprime pair (m,n)."""
    return (
        ("both_11_61_in_m", lambda a, b: (671 * a, b)),
        ("both_11_61_in_n", lambda a, b: (a, 671 * b)),
        ("61_in_m_11_in_n", lambda a, b: (61 * a, 11 * b)),
        ("11_in_m_61_in_n", lambda a, b: (11 * a, 61 * b)),
    )


def search(bound: int) -> tuple[dict[str, tuple[int, ...]], list[tuple[int, ...] | tuple[str, int, ...]]]:
    """Search all 1 <= a,b <= bound in each allocation.

    Stage counts are: scanned pairs, ordered/opposite-parity pairs,
    coprime pairs, pairs with integral target r*s, and admissible hits.
    """
    if bound < 1:
        raise ValueError("bound must be positive")

    stats: dict[str, tuple[int, ...]] = {}
    hits: list[tuple[int, ...] | tuple[str, int, ...]] = []

    for name, make_pair in allocations():
        stages = [0, 0, 0, 0, 0]

        for a in range(1, bound + 1):
            for b in range(1, bound + 1):
                stages[0] += 1
                m, n = make_pair(a, b)

                if m <= n or ((m - n) & 1) == 0:
                    continue
                stages[1] += 1

                if gcd(m, n) != 1:
                    continue
                stages[2] += 1

                mn = m * n
                if mn % 671 != 0:
                    continue

                rs_numerator = 11 * mn
                if rs_numerator % 61 != 0:
                    continue
                rs_target = rs_numerator // 61
                stages[3] += 1

                p = m * m - n * n
                t_squared = p * p + (2 * rs_target) ** 2
                t = isqrt(t_squared)
                if t * t != t_squared:
                    continue
                if (t + p) % 2 or (t - p) % 2:
                    continue

                r_squared = (t + p) // 2
                s_squared = (t - p) // 2
                if r_squared < 0 or s_squared < 0:
                    continue

                r = isqrt(r_squared)
                s = isqrt(s_squared)
                if r * r != r_squared or s * s != s_squared:
                    continue
                if r <= s or gcd(r, s) != 1 or ((r - s) & 1) == 0:
                    continue
                if r * s != rs_target or (r * s) % 121 != 0:
                    continue

                stages[4] += 1
                hits.append((a, b, m, n, r, s, p, rs_target))

        stats[name] = tuple(stages)

    return stats, hits


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Finite two-triple audit for the divided B6 arithmetic locus."
    )
    parser.add_argument(
        "--bound",
        type=int,
        default=2000,
        help="inclusive bound for each of the two free positive multipliers",
    )
    args = parser.parse_args()
    if args.bound < 1:
        parser.error("--bound must be positive")

    stats, hits = search(args.bound)
    for name, stages in stats.items():
        scanned, ordered, primitive, integral_product, admissible = stages
        print(
            f"{name}: scanned={scanned}; ordered_opposite_parity={ordered}; "
            f"primitive={primitive}; integral_product={integral_product}; "
            f"admissible_hits={admissible}"
        )
    print(f"total_admissible_hits={len(hits)}")
    for hit in hits:
        print("HIT", *hit)


if __name__ == "__main__":
    main()
