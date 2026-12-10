#!/usr/bin/env python3
"""Exact finite checks for the signed torsion valuation lemma (M-35).

This tests the local valuation algebra for X,Y with
(X+Y)(X-Y)=H^2 and v_p(X)=v_p(Y)=m < alpha=v_p(H).
It is not a search over perfect cuboids.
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

def check(p, m, k, unit, sign):
    # Choose normalized units with quotient congruent to sign mod p.
    y = 1
    x = sign + (p ** k) * unit
    if x % p == 0:
        return None
    X, Y = (p ** m) * x, (p ** m) * y
    product = (X + Y) * (X - Y)
    if product == 0 or vp(product, p) % 2:
        return None
    alpha = vp(product, p) // 2
    if alpha <= m:
        return None
    rho = (x * pow(y, -1, p)) % p
    assert rho in (1, p - 1)
    actual = vp(X - Y, p) - alpha
    expected = alpha - m if rho == 1 else m - alpha
    assert actual == expected, (p, m, k, unit, rho, actual, expected)
    assert vp(X + Y, p) + vp(X - Y, p) == 2 * alpha
    return rho, actual

def main():
    tested = 0
    signs_by_prime = {p: set() for p in (3, 5, 7, 11, 13)}
    for p in signs_by_prime:
        for m in range(3):
            for k in (2, 4):
                for unit in range(1, min(p, 6)):
                    for sign in (1, -1):
                        result = check(p, m, k, unit, sign)
                        if result:
                            tested += 1
                            signs_by_prime[p].add(result[0])
    assert all(len(signs) == 2 for signs in signs_by_prime.values())
    print(f"M-35 valuation identity passed {tested} local integer tests.")
    print("Both residue signs were exercised for every tested odd prime.")

if __name__ == "__main__":
    main()