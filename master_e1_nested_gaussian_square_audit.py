#!/usr/bin/env python3
"""Exact audit of the nested Gaussian-square bridge M -> E1.

For a Master-Hit let
  M = (V1 U2)^2 + (U1 V2)^2 = T^2,
  f1 = (W1 U2)^2 + (U1 V2)^2.
Since W1^2 - V1^2 = U1^2, f1 = T^2 + (U1 U2)^2.
If f1 is also a square, the normalized pair
  (T/h, U1 U2/h), h=gcd(T,U1 U2),
is a primitive Pythagorean triple. Independently, the master norm
has primitive legs after division by d=gcd(V1 U2,U1 V2).
This script audits both primitive Gaussian-square descriptions on the
two M-38 Master-Hits. Their E1 norms are nonsquares, so it does not
pretend to exhibit a perfect cuboid or an E1 Gaussian square.
"""
from math import gcd, isqrt

CASES = [
    (13, 2, 32, 13, 75, 780, 15, (11, 8), "real"),
    (72, 23, 94, 39, 3325, 7980, 665, (69, 22), "imag"),
]


def euclid_square_pair(x, y):
    """Return primitive r>s with (odd,even) legs (r^2-s^2,2rs)."""
    assert x % 2 == 1 and y % 2 == 0
    H2 = x*x + y*y
    H = isqrt(H2)
    assert H*H == H2
    r2, s2 = (H+x)//2, (H-x)//2
    r, s = isqrt(r2), isqrt(s2)
    assert r*r == r2 and s*s == s2 and r > s > 0
    assert r*r-s*s == x and 2*r*s == y
    assert gcd(r,s) == 1 and (r-s) % 2 == 1
    return r,s


def check(case):
    a,b,m,n,h_expected,d_expected,g0_expected,master_rs,unit = case
    U1,V1,W1 = a*a-b*b, 2*a*b, a*a+b*b
    U2,V2,W2 = m*m-n*n, 2*m*n, m*m+n*n

    X,Y = V1*U2, U1*V2
    M = X*X+Y*Y
    T = isqrt(M)
    assert T*T == M

    d = gcd(X,Y)
    g0 = gcd(W1*U2,Y)
    assert (d,g0) == (d_expected,g0_expected)
    mx,my = X//d,Y//d
    mh = T//d
    assert T % d == 0 and gcd(mx,my) == 1
    assert mx*mx+my*my == mh*mh

    if mx % 2:
        r,s = euclid_square_pair(mx,my)
        assert (r,s) == master_rs and unit == "real"
        # mx + i my = (r + i s)^2
    else:
        # mx even, my odd: i*(r - i s)^2 = 2rs + i(r^2-s^2)
        r,s = euclid_square_pair(my,mx)
        assert (r,s) == master_rs and unit == "imag"

    xi,eta = W1*U2//g0, Y//g0
    assert gcd(xi,eta) == 1 and xi % 2 == 1 and eta % 2 == 0
    f1_primitive = xi*xi+eta*eta
    assert isqrt(f1_primitive)**2 != f1_primitive

    K = U1*U2
    h = gcd(T,K)
    assert h == h_expected
    assert (T//h)**2 + (K//h)**2 == f1_primitive * (g0//h)**2 if g0 % h == 0 else True
    assert (W1*U2)**2 + Y*Y == T*T + K*K

    # Conditional E1-square consequence:
    # if xi^2+eta^2=S0^2, then (xi,eta,S0) is primitive and
    # xi=r0^2-s0^2, eta=2*r0*s0, gcd(r0,s0)=1, opposite parity.
    # Equivalently xi+i*eta is a Gaussian square up to a unit.
    print(f"({a},{b};{m},{n}): M-root={T}, d={d}, g0={g0}, "
          f"master primitive legs=({mx},{my}), hyp={mh}, "
          f"master Gaussian parameters={master_rs}, "
          f"E1 primitive legs=({xi},{eta}), E1 norm square? no, "
          f"gcd(T,U1*U2)={h}, d/g0={d/g0}")


def main():
    for case in CASES:
        check(case)
    print("PASS: exact master Gaussian squares and the M/E1 difference identity.")
    print("Conditional conclusion: if f1 is square, E1's primitive Gaussian integer")
    print("must itself be a Gaussian square up to a unit; no contradiction obtained.")


if __name__ == "__main__":
    main()
