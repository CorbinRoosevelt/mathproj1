#!/usr/bin/env python3
"""Finite-field audit of the direct 11|b, d=1 support case table."""

def squares(p):
    return {x * x % p for x in range(p)}

# If P,Q are both 5-units, their square sum cannot be E^2 with E a 5-unit.
sq5 = squares(5)
unit_squares5 = sq5 - {0}
sums5 = {(x + y) % 5 for x in unit_squares5 for y in unit_squares5}
assert not (sums5 & unit_squares5), (sums5, unit_squares5)
# The P-side case P=0 forces Q = +/-2 * n^2, both nonsquares mod 5.
assert {2, (-2) % 5} == {2, 3}
assert not ({2, 3} & unit_squares5)

# Conditional p=3,7,19 table.
# For p|Q: E is a square; for p|P: E has squareclass 2.
expected = {
    3: {"Q": (True, False, "u", "y"), "P": (False, True, "v", "x")},
    7: {"Q": (True, True, "u", "unit"), "P": (True, True, "unit", "x")},
    19: {"Q": (True, True, "u", "unit"), "P": (False, False, "unit", "y")},
}
for p, cases in expected.items():
    sq = squares(p)
    neg_one_square = (-1) % p in sq
    assert not neg_one_square  # all three primes are 3 mod 4
    for side, (e_square, eleven_e_square, uv_factor, xy_factor) in cases.items():
        actual_e_square = (1 if side == "Q" else 2) in sq
        actual_eleven_e_square = (11 * (1 if side == "Q" else 2)) % p in sq
        assert actual_e_square == e_square, (p, side, actual_e_square)
        assert actual_eleven_e_square == eleven_e_square, (p, side, actual_eleven_e_square)
        assert uv_factor in ("u", "v", "unit")
        assert xy_factor in ("x", "y", "unit")

print("5-adic support: 5|Q, 5∤P forced by the mod-5 square-class checks")
for p, cases in expected.items():
    print(f"p={p}: Q-side -> {cases['Q']}; P-side -> {cases['P']}")
