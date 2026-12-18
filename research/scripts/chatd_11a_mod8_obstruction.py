#!/usr/bin/env python3
"""Finite residue audit for the exact mod-8 contradiction in 11|a.

This checks the residue implications used in the written proof. It does not
replace the integer gcd/squarefree argument or claim anything about 11|b.
"""
# gcd(F,G) | 14640, and removing the forced 2- and 3-parts leaves 305.
assert 14640 == 2**4 * 3 * 5 * 61
assert 305 == 5 * 61

# Quadratic residues modulo 11 among the squarefree divisors of 305.
qr11 = {x*x % 11 for x in range(11)}
delta_candidates = [1, 5, 61, 305]
assert [d for d in delta_candidates if d % 11 in qr11] == [1, 5]

# Both possible d-values give v2(30/d)=1.
for d in (1, 5):
    c = 30 // d
    assert c % 2 == 0 and (c // 2) % 2 == 1

# x even with v2(x)=1, y odd gives D= y^2-x^2 == 5 mod 8.
odd_squares_mod8 = {1}
even_v2_one_squares_mod8 = {4}
D_residues = {(y2 - x2) % 8 for y2 in odd_squares_mod8
              for x2 in even_v2_one_squares_mod8}
assert D_residues == {5}

# v^2-u^2 == 11D == 7 mod 8, and v2(uv)>=3, forces 8|v.
assert (11 * 5) % 8 == 7
assert (1 - 0) % 8 == 1       # u even, v odd: impossible
assert (0 - 1) % 8 == 7       # u odd, v even: required

# W^2-v^2=25D then forces W^2 == 5 mod 8, not a square residue.
square_residues_mod8 = {x*x % 8 for x in range(8)}
assert (25 * 5) % 8 == 5
assert 5 not in square_residues_mod8

print("mod-8 branch audit passed: D=5, v=0, W^2=5 (impossible)")
print("delta candidates mod 11: 1 and 5 only")
