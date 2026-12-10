#!/usr/bin/env python3
"""Exact integer audit for the signed torsion valuation lemma (M-35).

Constructs exact Pythagorean product-difference identities
(X+Y)(X-Y)=H^2 with v_p(X)=v_p(Y)=m < alpha=v_p(H).
This is a local algebra test, not a search over perfect cuboids.
"""
def vp(n, p):
    n = abs(n)
    if n == 0:
        return 10**9
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def check(p, m, k, sign):
    q = p ** k
    x = 1 + q * q
    y = (1 - q * q) if sign == 1 else -(1 - q * q)
    X, Y, H = (p ** m) * x, (p ** m) * y, 2 * (p ** m) * q
    assert X * X - Y * Y == H * H
    assert vp(X, p) == vp(Y, p) == m
    alpha = vp(H, p)
    assert alpha == m + k and alpha > m
    rho = (x * pow(y, -1, p)) % p
    assert rho == (1 if sign == 1 else p - 1)
    actual = vp(X - Y, p) - alpha
    expected = (alpha - m) if rho == 1 else (m - alpha)
    assert actual == expected, (p, m, k, rho, actual, expected)
    assert vp(X + Y, p) + vp(X - Y, p) == 2 * alpha
    return rho, actual

def main():
    tested = 0
    signs_by_prime = {p: set() for p in (3, 5, 7, 11, 13)}
    for p in signs_by_prime:
        for m in range(3):
            for k in range(1, 5):
                for sign in (1, -1):
                    rho, _ = check(p, m, k, sign)
                    tested += 1
                    signs_by_prime[p].add(rho)
    assert all(len(signs) == 2 for signs in signs_by_prime.values())
    print(f"M-35 exact product-difference identity passed {tested} integer tests.")
    print("Both residue signs occur in the local identity for every tested odd prime.")

if __name__ == "__main__":
    main()