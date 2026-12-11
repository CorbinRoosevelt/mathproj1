#!/usr/bin/env python3
"""Exact positive-integer models for the signed torsion valuation lemma (M-35).

Constructs positive X>Y and H with X^2-Y^2=H^2,
v_p(X)=v_p(Y)=m < alpha=v_p(H), for both normalized residue signs.
This tests the product-difference identity only, not the extra factorization
X=EF, Y=BC from a perfect-cuboid specialization.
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
    u = 1
    v = 1 + q if sign == 1 else q - 1
    X0, Y0 = u * u + v * v, 2 * u * v
    H0 = abs(u * u - v * v)
    X, Y, H = (p ** m) * X0, (p ** m) * Y0, (p ** m) * H0
    assert X > Y > 0 and H > 0
    assert X * X - Y * Y == H * H
    assert vp(X, p) == vp(Y, p) == m
    alpha = vp(H, p)
    assert alpha == m + k and alpha > m
    rho = (X0 * pow(Y0, -1, p)) % p
    assert rho == (1 if sign == 1 else p - 1)
    actual = vp(X - Y, p) - alpha
    expected = alpha - m if rho == 1 else m - alpha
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
    print(f"M-35 positive-integer product-difference audit passed {tested} cases.")
    print("Both residue signs occur for every tested odd prime.")

if __name__ == "__main__":
    main()