#!/usr/bin/env python3
"""Finite-field audit of the valid d=5, 11|b mod-5 obstruction."""
units = range(1, 5)
solutions = []
for r in units:
    for s in units:
        for lam in units:
            product_condition = (r * s) % 5 in (2, 3)  # ±2
            difference_condition = (lam * lam * (s*s - 1) - (r*r - 1)) % 5 == 0
            if product_condition and difference_condition:
                solutions.append((r, s, lam))
assert not solutions, solutions
print("no nonzero (r,s,lambda) in F_5 satisfy both D28a and D28c")
