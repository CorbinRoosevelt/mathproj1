#!/usr/bin/env python3
"""Exact symbolic audit of the torsion lift values used in M-210."""
import sympy as sp


def main():
    s = sp.symbols("s")
    c = (s**4 - 6*s**2 + 1)/(1 + s**2)**2
    k = 4*s*(1 - s**2)/(1 + s**2)**2
    A = 2 - 4*c**2

    assert sp.factor(1 - c**2 - k**2) == 0
    assert sp.factor(A + 2 - 4*k**2) == 0

    points = [
        (2 + 4*k, 8*k*(1 + k), 1),
        (2 + 4*k, -8*k*(1 + k), -1),
        (2 - 4*k, 8*k*(1 - k), -1),
        (2 - 4*k, -8*k*(1 - k), 1),
    ]

    for x, y, expected_f in points:
        curve_residual = sp.factor(y**2 - (x + A)*(x - 2)*(x + 2))
        f_value = sp.factor(2*y/((x - 2)*(x + 2)))
        assert curve_residual == 0
        assert sp.factor(f_value - expected_f) == 0

    # The duplication x-coordinate on y^2=x^3+A*x^2-4*x-4*A.
    for x, y, _ in points:
        slope = sp.factor((3*x**2 + 2*A*x - 4)/(2*y))
        x2 = sp.factor(slope**2 - A - 2*x)
        assert sp.factor(x2 - 2) == 0

    print("M-210 exact torsion-lift audit: PASS")
    print("all four order-four points lie on E_A and have f(P)=±1")
    print("duplication sends each to T2=(2,0)")


if __name__ == "__main__":
    main()
