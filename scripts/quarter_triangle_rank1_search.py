#!/usr/bin/env python3
"""Bounded diagnostic for the T3-quarter rank-one parameter system.

This script is exploratory, not a proof.  It enumerates primitive Euclid
pairs (m,n) with m <= max_m and quarter-triangle pairs generated from
primitive Pythagorean parameters R,S < max_quarter_parameter.  It checks:

  A1 ~ A2, B1 ~ B2, A1*B1 ~ 2*r*s,
  B = C+1, A-C >= 3,

where A_i=m_i(m_i+n_i), B_i=n_i(m_i-n_i),
A=v2(m1*n1), B=v2(m2*n2), C=v2(r*s).

It then records the edge-reconstruction squareclass D and the necessary
rank-one compatibility squareclass test Z.  Bounds are finite diagnostics
only; no conclusion is drawn about parameters outside the search.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt

from sympy import factorint


def squarefree_part(n: int) -> int:
    """Positive squarefree representative of a positive integer."""
    n = abs(int(n))
    if n == 0:
        raise ValueError("squarefree_part(0) is undefined")
    result = 1
    for p, exponent in factorint(n).items():
        if exponent % 2:
            result *= int(p)
    return result


def valuation2(n: int) -> int:
    n = abs(int(n))
    if n == 0:
        raise ValueError("v2(0) is undefined")
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def is_rational_square(q: Fraction) -> bool:
    q = Fraction(q)
    if q < 0:
        return False
    return isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator


def primitive_parameter_pairs(max_m: int):
    groups = defaultdict(list)
    for m in range(2, max_m + 1):
        for n in range(1, m):
            if gcd(m, n) != 1 or (m - n) % 2 == 0:
                continue
            A = squarefree_part(m * (m + n))
            B = squarefree_part(n * (m - n))
            groups[(A, B)].append((m, n))
    return groups


def quarter_pairs(max_parameter: int):
    """Map sf(2rs) to sorted legs r>s of primitive Pythagorean triples."""
    groups = defaultdict(list)
    for R in range(2, max_parameter):
        for S in range(1, R):
            if gcd(R, S) != 1 or (R - S) % 2 == 0:
                continue
            odd_leg = R * R - S * S
            even_leg = 2 * R * S
            r, s = max(odd_leg, even_leg), min(odd_leg, even_leg)
            tau = R * R + S * S
            groups[squarefree_part(2 * r * s)].append((r, s, tau, R, S))
    return groups


def run(max_m: int, max_quarter_parameter: int):
    parameter_groups = primitive_parameter_pairs(max_m)
    quarter_groups = quarter_pairs(max_quarter_parameter)
    rows = []

    for (A_sf, B_sf), pairs in parameter_groups.items():
        N_class = squarefree_part(A_sf * B_sf)
        for m1, n1 in pairs:
            for m2, n2 in pairs:
                if (m1, n1) == (m2, n2):
                    continue
                for r, s, tau, R, S in quarter_groups.get(N_class, []):
                    A = valuation2(m1 * n1)
                    B = valuation2(m2 * n2)
                    C = valuation2(r * s)
                    if B != C + 1 or A - C < 3:
                        continue

                    D = squarefree_part(
                        (m1 * m1 - n1 * n1) * (m2 * m2 - n2 * n2)
                    )
                    Z = Fraction(
                        m2 * (m1 + n1) - n2 * (m1 - n1),
                        m2 * (m1 - n1) + n2 * (m1 + n1),
                    )
                    rows.append(
                        {
                            "Nclass": N_class,
                            "pair1": (m1, n1),
                            "pair2": (m2, n2),
                            "quarter": (r, s, tau),
                            "quarter_euclid": (R, S),
                            "A_B_C": (A, B, C),
                            "D": D,
                            "Z": Z,
                            "Z_square": is_rational_square(Z),
                        }
                    )

    rows.sort(
        key=lambda row: (
            row["Nclass"],
            row["pair1"],
            row["pair2"],
            row["quarter"],
        )
    )
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-m", type=int, default=500)
    parser.add_argument("--max-quarter-parameter", type=int, default=150)
    args = parser.parse_args()

    rows = run(args.max_m, args.max_quarter_parameter)
    print(
        f"bounds: m_i <= {args.max_m}, "
        f"quarter Euclid parameters R,S < {args.max_quarter_parameter}"
    )
    print(f"ordered matches satisfying (P'') and (V2): {len(rows)}")
    for row in rows:
        print(
            f"Nclass={row['Nclass']:>5} "
            f"pair1={row['pair1']} pair2={row['pair2']} "
            f"quarter={row['quarter']} RS={row['quarter_euclid']} "
            f"A,B,C={row['A_B_C']} D={row['D']} "
            f"Z={row['Z']} Z_square={row['Z_square']}"
        )

    d_counts = defaultdict(int)
    z_values = set()
    for row in rows:
        d_counts[row["D"]] += 1
        z_values.add(row["Z"])
    print("D counts:", dict(sorted(d_counts.items())))
    print("distinct Z values:", ", ".join(map(str, sorted(z_values))))
    print(
        "WARNING: this is a bounded search, not a proof or a global exclusion."
    )


if __name__ == "__main__":
    main()
