#!/usr/bin/env python3
"""Exact bounded audit for M-41 Gaussian gcd / signed-channel identities."""
from math import gcd

def channels(a, b, m, n):
    return (
        gcd(a + b, m + n),
        gcd(a - b, m - n),
        gcd(a + b, m - n),
        gcd(a - b, m + n),
    )

def gaussian_gcd_channels(a, b, m, n):
    gp = gcd(a*m + b*n, a*n + b*m)
    gm = gcd(a*m - b*n, a*n - b*m)
    return gp, gm

def admissible(a, b, m, n):
    return (
        a > b > 0 and m > n > 0
        and gcd(a, b) == gcd(m, n) == 1
        and (a-b) % 2 == 1 and (m-n) % 2 == 1
    )

def check(a, b, m, n):
    dpp, dmm, dpm, dmp = channels(a, b, m, n)
    gp, gm = gaussian_gcd_channels(a, b, m, n)
    assert gp == dpm*dmp, (a,b,m,n,gp,dpm,dmp)
    assert gm == dpp*dmm, (a,b,m,n,gm,dpp,dmm)
    assert gcd(gp, gm) == 1, (a,b,m,n,gp,gm)
    return True

def main():
    tested = 0
    for a in range(2, 61):
        for b in range(1, a):
            for m in range(2, 61):
                for n in range(1, m):
                    if admissible(a,b,m,n):
                        check(a,b,m,n)
                        tested += 1
    examples = [(13,2,32,13), (72,23,94,39)]
    for q in examples:
        check(*q)
    print(f"M-41 PASS: {tested} admissible tuples; both M-38 examples pass.")

if __name__ == "__main__":
    main()
