#!/usr/bin/env python3
"""Exact finite audit of the 11/61 factor-gcd descent.

Checks arithmetic constants, the mod-3 square-residue fact, the mod-8
contradiction when 11 does not divide ab, and compatibility of the two
remaining 11-divisible branches. The gcd arguments themselves are proved
in FIXED_RATIO_11_61_FACTOR_DESCENT.md.
"""
from math import gcd

assert 61**2 == 3721
assert 11**2 == 121
assert 3721 - 121 == 3600
assert 3600 // 4 == 900
assert 900 == 30**2
assert 4389 == 3 * 7 * 11 * 19
assert gcd(11, 60) == 1

for p, expected in ((5, 2), (11, 0)):
    z, v = 3600, 0
    while z % p == 0:
        z //= p
        v += 1
    assert v == expected

squares3 = {x*x % 3 for x in range(3)}
assert squares3 == {0, 1}
assert {(x, y) for x in squares3 for y in squares3
        if (x+y) % 3 == 0} == {(0, 0)}

odd = range(1, 8, 2)
even_v2_exactly_one = (2, 6)
even_divisible_by_eight = (0,)
sq8 = lambda x: x*x % 8

Da = {
    (sq8(y)-sq8(x)) % 8
    for x in odd for y in even_v2_exactly_one
} | {
    (sq8(y)-sq8(x)) % 8
    for x in even_v2_exactly_one for y in odd
}
Db = {
    (sq8(v)-sq8(u)) % 8
    for u in odd for v in even_divisible_by_eight
} | {
    (sq8(v)-sq8(u)) % 8
    for u in even_divisible_by_eight for v in odd
}
assert Da == {3, 5}
assert Db == {1, 7}
assert Da.isdisjoint(Db)

# In the 11|a branch, Db = 11*Da mod 8; in the 11|b branch,
# Da = 11*Db mod 8. Thus neither exceptional branch is excluded here.
assert {11*x % 8 for x in Da} == Db
assert {11*x % 8 for x in Db} == Da

# H is 1 mod 4 because every prime divisor of a primitive Pythagorean
# hypotenuse is 1 mod 4. This fixes the even variables in the two branches.
# 11|a: x even gives D_a=5 mod 8 and D_b=7, so v even.
# 11|b: u even gives D_b=1 mod 8 and D_a=3, so y even.
assert 11 * 5 % 8 == 7
assert 11 * 1 % 8 == 3

print("11/61 factor-descent audit: PASS")
print("11∤ab difference residues:", sorted(Da), sorted(Db))
print("11-divisible branch residues are compatible modulo 8.")
