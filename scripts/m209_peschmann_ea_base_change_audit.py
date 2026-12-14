#!/usr/bin/env python3
"""Exact symbolic regression checks for M-209.

The proof of Kodaira fibre types and Shioda--Tate is in M-209.
This script checks the rational parameter identity, Legendre parameter
transformation, degree-two branch locus, and resulting lattice arithmetic.
"""
import sympy as sp


def main():
    s = sp.symbols("s")
    r = 2*s/(s**2 - 1)
    c = (s**4 - 6*s**2 + 1)/(1 + s**2)**2
    h = (1 + r**2)/(1 - r**2)

    assert sp.factor(c - 1/h) == 0

    k = 4*s*(1 - s**2)/(1 + s**2)**2
    assert sp.factor(1 - c**2 - k**2) == 0
    z = 2*r/(1 - r**2)
    assert sp.factor(h**2 - 1 - z**2) == 0

    A = 2 - 4*c**2
    lambda_A = (A - 2)/(A + 2)
    lambda_M204 = h**2
    assert sp.factor(lambda_A - 1/(1 - lambda_M204)) == 0
    assert sp.factor(A + 2 - (2*k)**2) == 0

    # The map r(s) has degree two; its critical points s=±i map to r=∓i.
    dr = sp.factor(sp.diff(r, s))
    assert sp.factor(dr + 2*(s**2 + 1)/(s**2 - 1)**2) == 0
    assert sp.simplify(r.subs(s, sp.I) + sp.I) == 0
    assert sp.simplify(r.subs(s, -sp.I) - sp.I) == 0

    # Four unramified I4 fibres split twice; two ramified I4 fibres become I8.
    fibre_euler = 8*4 + 2*8
    root_rank = 8*3 + 2*7
    chi = fibre_euler // 12
    pg = chi - 1
    b2 = fibre_euler - 2
    h11 = b2 - 2*pg
    mw_upper_bound = h11 - 2 - root_rank

    assert fibre_euler == 48
    assert chi == 4
    assert pg == 3
    assert h11 == 40
    assert root_rank == 38
    assert mw_upper_bound == 0

    print("M-209 exact symbolic audit: PASS")
    print("Legendre identity verified; branch values are ±i")
    print("fibre configuration I4^8 I8^2; e=48, h11=40, root rank=38")
    print("Shioda--Tate geometric Mordell-Weil rank upper bound = 0")


if __name__ == "__main__":
    main()
