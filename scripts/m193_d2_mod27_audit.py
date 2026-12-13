#!/usr/bin/env python3
"""Exact finite residue audit for M-193 (stdlib only)."""

MOD = 27
SQUARES = {x * x % MOD for x in range(MOD)}
UNITS = [r for r in range(MOD) if r % 3]
VALUES = {r: (72 * pow(r, 4, MOD) + 289 * pow(r, 2, MOD) + 200) % MOD
          for r in UNITS}
SURVIVORS = [r for r in UNITS if VALUES[r] in SQUARES]
EXPECTED = [4, 13, 14, 23]

assert SQUARES == {0, 1, 4, 7, 9, 10, 13, 16, 19, 22, 25}
assert SURVIVORS == EXPECTED
assert [r % 9 for r in SURVIVORS] == [4, 4, 5, 5]
assert all((r * r) % 9 == 7 for r in SURVIVORS)

for r in UNITS:
    print(f"r={r:2d}: f(r)={VALUES[r]:2d} "
          f"{'square' if r in SURVIVORS else 'excluded'}")
print("M-193 residue audit: PASS")
