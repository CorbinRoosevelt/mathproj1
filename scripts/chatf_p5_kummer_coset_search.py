#!/usr/bin/env python3
"""Bounded exact search on the EH Kummer quartics for d=5,110,22.

For each d, search primitive positive U,V with max(U,V)<=BOUND in
    W^2 = d U^4 + 13816559 U^2 V^2 - (202502599200/d) V^4.

All computations are exact integers. A rational W must be an integer after
gcd(U,V)=1 because the right side is integral and a rational square integer
is an integer. U=0 is impossible over R; V=0 would require d square, which
is false for all three d. Positive U,V suffice up to the sign symmetries;
both W signs are recorded if a hit occurs.

A hit maps to EH by x=d U^2/V^2, y=d U W/V^3, so its Kummer class is [d].
For each sign of W the script applies the inverse map from §31:
 X=(4x+27633118)/453962, Z=8y/453962,
 u=Z/(X^2-3721), v=X*u^2-226981.
It reports the positive DH chart condition 0<u<61, v>0 and x>14641.
No group translation is needed unless a hit occurs; any future hit would
require checking the G0 translations before claiming a positive DH lift.

This is a finite search only, not a nonexistence proof.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, isqrt

A = 13816559
B = 202502599200
D_VALUES = (5, 110, 22)
BOUND = 5000


def quartic_rhs(d: int, U: int, V: int) -> int:
    assert B % d == 0
    return d * U**4 + A * U**2 * V**2 - (B // d) * V**4


def inverse_dh(xe: Fraction, ye: Fraction) -> tuple[Fraction, Fraction] | None:
    X = (4 * xe + 27633118) / 453962
    Z = 8 * ye / 453962
    denominator = X**2 - 3721
    if denominator == 0:
        return None
    u = Z / denominator
    v = X * u**2 - 226981
    return u, v


def search(d: int, bound: int) -> dict[str, object]:
    scanned = primitive = nonnegative = 0
    hits: list[tuple[int, int, int, int]] = []
    for U in range(1, bound + 1):
        U2, U4 = U * U, U**4
        for V in range(1, bound + 1):
            scanned += 1
            if gcd(U, V) != 1:
                continue
            primitive += 1
            rhs = d * U4 + A * U2 * V * V - (B // d) * V**4
            if rhs < 0:
                continue
            nonnegative += 1
            W = isqrt(rhs)
            if W * W == rhs:
                hits.append((U, V, W, rhs))

    mapped = []
    for U, V, W, rhs in hits:
        xe = Fraction(d * U * U, V * V)
        for signed_W in ({W, -W} if W else {0}):
            ye = Fraction(d * U * signed_W, V**3)
            inverse = inverse_dh(xe, ye)
            if inverse is None:
                lift = "exceptional inverse chart"
                positive = False
                u = v = None
            else:
                u, v = inverse
                positive = (0 < u < 61 and v > 0 and xe > 14641)
                lift = "positive-DH-chart" if positive else "outside-positive-DH-chart"
            mapped.append((U, V, signed_W, xe, ye, u, v, lift))
    return {
        "d": d, "bound": bound, "scanned": scanned,
        "primitive": primitive, "rhs_nonnegative": nonnegative,
        "hits": hits, "mapped": mapped,
    }


def main() -> None:
    print(f"BOUND={BOUND}")
    print("primitive normalization: gcd(U,V)=1, U,V>0")
    print("quartic: W^2=d*U^4+13816559*U^2*V^2-(202502599200/d)*V^4")
    for d in D_VALUES:
        result = search(d, BOUND)
        print(
            f"d={d}: scanned={result['scanned']}; "
            f"primitive={result['primitive']}; "
            f"rhs_nonnegative={result['rhs_nonnegative']}; "
            f"hits={len(result['hits'])}"
        )
        for hit in result["hits"]:
            print("HIT", d, *hit)
        for mapped in result["mapped"]:
            print("EH_MAP", d, mapped)
    print("Boundary: finite height search only; zero hits do not prove quartics")
    print("or their Kummer cosets empty. No positive DH conclusion is inferred")
    print("unless an actual hit survives the inverse map and all G0 translations.")


if __name__ == "__main__":
    main()
