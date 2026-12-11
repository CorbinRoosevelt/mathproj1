#!/usr/bin/env python3
"""Exact local-exponent regression for M-146.

Checks the square-transfer, exact gcd-decomposition, and signed-channel
gcd-energy identities in the corrected product-only/master-tuple cases.
This is a regression check of the case table, not a proof or cuboid search.
"""


def check(vz: int, vr: int, vh1z: int, vs: int, edpp: int, label: object) -> None:
    assert min(vz, vr, vh1z, vs, edpp) >= 0, (label, vz, vr, vh1z, vs, edpp)
    assert vz == vh1z + 2 * vr, (label, vz, vr, vh1z)
    # q_1 = gcd(r,d_{++}) has exponent min(v_p(r),v_p(d_{++})).
    vq1 = min(vr, edpp)
    assert min(vz, edpp) == vh1z + vq1, (label, vz, vr, vh1z, edpp, vq1)
    # The product gcd-energy identity uses gcd(s,d_{++}) as the other factor.
    assert min(vz, edpp) + min(vs, edpp) == vh1z + edpp, (label, vz, vs, vh1z, edpp)


def main() -> None:
    checked = 0

    # Strict signed-valuation gap: alpha != gamma, e=min and M=max.
    for e in range(1, 31):
        for M in range(e + 1, 32):
            check(2 * M, M, 0, 0, e, ("gap-z", e, M))
            checked += 1
            check(0, 0, 0, M, e, ("gap-no-z", e, M))
            checked += 1

    # Equal signed valuations: alpha=gamma=e; beta=v_p(kappa), c=v_p(z).
    for e in range(1, 31):
        for beta in range(0, 2 * e + 1):
            for c in range(0, 2 * e + 1):
                if beta < c and beta + c == 2 * e:
                    check(c, e - beta, beta, beta, e, ("equal-beta-lt-c", e, beta, c))
                    checked += 1
                elif beta > c and c == e:
                    check(c, 0, e, e, e, ("equal-beta-gt-c", e, beta, c))
                    checked += 1
                elif beta == c and c <= e:
                    check(c, 0, c, e, e, ("equal-beta-eq-c", e, beta, c))
                    checked += 1

    # Outside-m part of d_{++}: s carries the full d_{++} exponent, while z,r,h1z are units.
    for e in range(1, 31):
        check(0, 0, 0, e, e, ("outside-m", e))
        checked += 1

    assert checked == 2385, checked
    print(f"PASS: {checked} exact local exponent cases")


if __name__ == "__main__":
    main()
