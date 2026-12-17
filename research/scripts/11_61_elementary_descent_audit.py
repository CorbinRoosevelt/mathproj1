#!/usr/bin/env python3
"""Exact finite audit of the elementary 11/61 factor-gcd/parity proof.

The universal steps are proved in FIXED_RATIO_11_61_IMPOSSIBILITY.md.
This script checks the integer identities/constants and exhausts every
possible residue class in the final mod-8 contradiction. Standard library only.
"""
from math import gcd

# Core coefficient identities.
assert 61**2 == 3721
assert 11**2 == 121
assert 3721 - 121 == 3600
assert 3600 // 4 == 900
assert 900 == 30**2
assert gcd(11, 60) == 1
assert gcd(5, 60) == 5

# 3600 has 5-adic valuation exactly two.
n = 3600
v5 = 0
while n % 5 == 0:
    n //= 5
    v5 += 1
assert v5 == 2 and n == 144

# The final parity argument: x,y are opposite parity, with the even
# member having v2 exactly one; u,v are opposite parity, with the even
# member divisible by four.
odd_residues = (1, 3, 5, 7)
even_v2_one = (2, 6)
even_divisible_by_four = (0, 4)

sq = lambda z: (z * z) % 8
first_differences = {
    (sq(y) - sq(x)) % 8
    for x in odd_residues for y in even_v2_one
} | {
    (sq(y) - sq(x)) % 8
    for x in even_v2_one for y in odd_residues
}
second_differences = {
    (sq(v) - sq(u)) % 8
    for u in odd_residues for v in even_divisible_by_four
} | {
    (sq(v) - sq(u)) % 8
    for u in even_divisible_by_four for v in odd_residues
}
assert first_differences == {3, 5}, first_differences
assert second_differences == {1, 7}, second_differences
assert first_differences.isdisjoint(second_differences)

# Verify the mod-3 fact used in the gcd lemma: the only pair of square
# residues summing to zero is (0,0).
square_residues_mod3 = {x * x % 3 for x in range(3)}
zero_sum_pairs = {
    (x, y) for x in square_residues_mod3
    for y in square_residues_mod3 if (x + y) % 3 == 0
}
assert square_residues_mod3 == {0, 1}
assert zero_sum_pairs == {(0, 0)}

print("11/61 elementary descent audit: PASS")
print("v_5(3600) =", v5)
print("first difference residues mod 8:", sorted(first_differences))
print("second difference residues mod 8:", sorted(second_differences))
print("intersection:", sorted(first_differences & second_differences))
