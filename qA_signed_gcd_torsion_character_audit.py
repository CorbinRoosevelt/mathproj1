#!/usr/bin/env python3
"""Exact q_A / signed-gcd / E1-blocker examples for both 5-adic signs.

The two inputs are primitive Euler bricks (Master-Hits), not perfect cuboids.
The script verifies the master tuple, the six physical gcd atoms, the E1
normalization signature, the signed-gcd channel, rho_1, the 29 canonical
expressions from Peschmann's arXiv:2605.00573, and the displayed exact
factorization of f_1. It is a two-example certificate, not a global search.
"""
from math import gcd, isqrt

CASES = [
    {
        "name": "rho_plus / d_pp",
        "edges": (9405, 2964, 9152),
        "face_diagonals": (9861, 13123, 9620),
        "master": (13, 2, 32, 13),
        "atoms": (11, 57, 52, 5, 1, 1),  # u,v,e,q_A,q_B,q_C
        "g": 15,
        "signed_gcds": (15, 1, 1, 1),  # d_pp,d_mm,d_pm,d_mp
        "h": (75, 15, 15),
        "rho": 1,
        "f1_factors": {3: 2, 5: 4, 29: 1, 421: 1, 593: 1},
        "master_square_root": 144300,
    },
    {
        "name": "rho_minus / d_pm",
        "edges": (51205, 36432, 51324),
        "face_diagonals": (62843, 72499, 62940),
        "master": (72, 23, 94, 39),
        "atoms": (7, 11, 12, 5, 1, 1),
        "g": 665,
        "signed_gcds": (19, 1, 5, 7),
        "h": (3325, 665, 665),
        "rho": -1,
        "f1_factors": {5: 6, 7: 2, 19: 2, 41: 1, 109: 1, 2357: 1},
        "master_square_root": 41855100,
    },
]


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def factor_from_certificate(n, factors):
    remaining = n
    for p, e in factors.items():
        assert is_prime(p)
        for _ in range(e):
            assert remaining % p == 0
            remaining //= p
    assert remaining == 1


def canonical_values(a, b, m, n):
    U1, V1, W1 = a*a-b*b, 2*a*b, a*a+b*b
    U2, V2, W2 = m*m-n*n, 2*m*n, m*m+n*n
    return [
        a, b, m, n, a+b, a-b, m+n, m-n,
        W1, U1, W2, U2, a*b, m*n, V1, V2,
        W1*U2, U1*V2, W1*V2, V1*U2, U1*U2, V1*V2, W1*W2,
        U1, V1, W1, U2, V2, W2,
    ]


def check(case):
    A, B, C = case["edges"]
    E, F, G = case["face_diagonals"]
    a, b, m, n = case["master"]
    U1, V1, W1 = a*a-b*b, 2*a*b, a*a+b*b
    U2, V2, W2 = m*m-n*n, 2*m*n, m*m+n*n

    assert gcd(a, b) == gcd(m, n) == 1
    assert a > b > 0 and m > n > 0
    assert (a-b) % 2 == (m-n) % 2 == 1
    assert U1*U1 + V1*V1 == W1*W1
    assert U2*U2 + V2*V2 == W2*W2
    assert (A*A+B*B, A*A+C*C, B*B+C*C) == (E*E, F*F, G*G)

    u, v, e, qA, qB, qC = case["atoms"]
    g = case["g"]
    assert A == g*u*v and B == v*V1 and C == u*V2
    assert E == v*W1 and F == u*W2
    assert gcd(A, C) == u and gcd(A, B) == v and gcd(B, C) == e
    assert gcd(A, G) == qA and gcd(B, F) == qB and gcd(C, E) == qC
    assert gcd(g, qB) == gcd(g, qC) == 1 and g % qA == 0

    hA, hB, hC = case["h"]
    assert (hA, hB, hC) == (g*qA, g*qB, g*qC)
    assert tuple(v5(x) for x in (hA, hB, hC)) == (2, 1, 1)
    assert (v5(qA), v5(g)) == (1, 1)

    dpp = gcd(a+b, m+n)
    dmm = gcd(a-b, m-n)
    dpm = gcd(a+b, m-n)
    dmp = gcd(a-b, m+n)
    assert (dpp, dmm, dpm, dmp) == case["signed_gcds"]
    assert dpp*dmm*dpm*dmp == g
    assert gcd(dpp, dmm) == gcd(dpp, dpm) == gcd(dpp, dmp) == 1
    assert gcd(dmm, dpm) == gcd(dmm, dmp) == gcd(dpm, dmp) == 1

    # p=5 divides exactly the displayed signed channel. Its residue character:
    # d++ -> (+1)(-1)(-1)=+1; d+- -> (-1)(+1)=-1.
    p = 5
    channels = [dpp, dmm, dpm, dmp]
    selected = [i for i, d in enumerate(channels) if d % p == 0]
    assert len(selected) == 1
    idx = selected[0]
    assert idx in (0, 2, 3)  # d-- is the excluded perfect-cuboid channel.
    w1v1 = (W1 * pow(V1, -1, p)) % p
    w2v2 = (W2 * pow(V2, -1, p)) % p
    rho = (w1v1*w2v2) % p
    assert rho == case["rho"] % p
    expected = {0: 1, 2: -1, 3: -1}
    assert rho == expected[idx] % p

    # Peschmann's 29-entry canonical list, including the six repeated
    # abbreviations at the end of the list.
    canonical = canonical_values(a, b, m, n)
    assert len(canonical) == 29
    f1 = (W1*U2)**2 + (U1*V2)**2
    factor_from_certificate(f1, case["f1_factors"])
    blockers = [
        p for p, exponent in case["f1_factors"].items()
        if exponent % 2 == 1 and all(value % p != 0 for value in canonical)
    ]
    assert blockers
    assert all(is_prime(p) for p in blockers)

    M = (V1*U2)**2 + (U1*V2)**2
    assert isqrt(M)**2 == M
    assert isqrt(M) == case["master_square_root"]
    assert isqrt(f1)**2 != f1  # These are Euler bricks, not perfect cuboids.
    return idx, rho, blockers, f1


def v5(n):
    v = 0
    while n % 5 == 0:
        n //= 5
        v += 1
    return v


def main():
    results = [check(case) for case in CASES]
    assert results[0][1] == 1 and results[1][1] == 4
    assert results[0][0] == 0 and results[1][0] == 2
    print("PASS: both signs occur with q_A=5 and identical h valuation (2,1,1).")
    for case, (channel, rho, blockers, f1) in zip(CASES, results):
        print(f"{case['name']}: channel={channel}, rho={rho}, "
              f"blockers={blockers}, f1={f1}")
    print("Scope: two exact positive-integer Master-Hits; no perfect cuboid claimed.")


if __name__ == "__main__":
    main()
