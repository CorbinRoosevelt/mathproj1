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

# Lift the quartic square condition to modulus 81.
MOD81 = 81
SQUARES81 = {x * x % MOD81 for x in range(MOD81)}
UNITS81 = [r for r in range(MOD81) if r % 3]
VALUES81 = {r: (72 * pow(r, 4, MOD81) + 289 * pow(r, 2, MOD81) + 200) % MOD81
            for r in UNITS81}
SURVIVORS81 = [r for r in UNITS81 if VALUES81[r] in SQUARES81]
EXPECTED81 = [4, 13, 23, 31, 50, 58, 68, 77]
assert SURVIVORS81 == EXPECTED81, SURVIVORS81
assert all(r % 27 in EXPECTED for r in SURVIVORS81)
for r in UNITS81:
    if r in SURVIVORS81:
        print(f"mod 81 survivor r={r:2d}: f(r)={VALUES81[r]:2d}")
print("M-193 mod-81 lift audit: PASS")

# Exploratory next lift: modulus 243. The output is recorded by CI;
# the exact survivor list is promoted into assertions after inspection.
MOD243 = 243
SQUARES243 = {x * x % MOD243 for x in range(MOD243)}
UNITS243 = [r for r in range(MOD243) if r % 3]
VALUES243 = {r: (72 * pow(r, 4, MOD243) + 289 * pow(r, 2, MOD243) + 200) % MOD243
             for r in UNITS243}
SURVIVORS243 = [r for r in UNITS243 if VALUES243[r] in SQUARES243]
print("M-193 mod-243 survivor count:", len(SURVIVORS243))
print("M-193 mod-243 survivors:", SURVIVORS243)
assert all(r % 81 in EXPECTED81 for r in SURVIVORS243)
EXPECTED243 = [4, 13, 23, 31, 50, 58, 77, 85, 94, 104, 112, 131, 139, 149, 158, 166, 185, 193, 212, 220, 230, 239]
assert SURVIVORS243 == EXPECTED243, SURVIVORS243
print("M-193 mod-243 lift audit: PASS")
