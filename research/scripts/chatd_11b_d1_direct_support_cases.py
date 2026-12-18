#!/usr/bin/env python3
"""Finite-field audit of the direct 11|b, d=1 support case table."""

def squares(p):
    return {x * x % p for x in range(p)}

def is_square(a, p):
    return a % p in squares(p)

# If P,Q are both 5-units, their square sum cannot be E^2 with E a 5-unit.
sq5 = squares(5)
unit_squares5 = sq5 - {0}
sums5 = {(x + y) % 5 for x in unit_squares5 for y in unit_squares5}
assert not (sums5 & unit_squares5), (sums5, unit_squares5)
# If 5|P, the Euclid formulas force Q = +/-2*n^2, a nonsquare.
assert {2, (-2) % 5} == {2, 3}
assert not ({2, 3} & unit_squares5)

# For p|Q, E has squareclass 1; for p|P, E has squareclass 2.
# Determine the forced factor placements from E=v^2-u^2 and
# 11E=y^2-x^2, using the product valuations of uv and xy.
expected = {
    3: {"Q": ("u", "y"), "P": ("v", "x")},
    7: {"Q": ("u", "unit"), "P": ("unit", "x")},
    19: {"Q": ("u", "unit"), "P": ("unit", "y")},
}
for p, cases in expected.items():
    assert not is_square(-1, p)  # p = 3 mod 4
    for side, (expected_uv, expected_xy) in cases.items():
        e_class = 1 if side == "Q" else 2
        d_class = (11 * e_class) % p
        e_square = is_square(e_class, p)
        d_square = is_square(d_class, p)

        # If p|Q then p|uv; if p=3|P, 3|uv from the factor 30.
        uv_divisible = side == "Q" or p == 3
        if not uv_divisible:
            uv_factor = "unit"
        elif e_square and not is_square(-e_class, p):
            uv_factor = "u"  # u divisible: E = v^2
        elif not e_square and is_square(-e_class, p):
            uv_factor = "v"  # v divisible: E = -u^2
        else:
            raise AssertionError(("ambiguous/impossible uv allocation", p, side))

        # If p|P then p|xy; if p=3|Q, 3|xy from the factor 30.
        xy_divisible = side == "P" or p == 3
        if not xy_divisible:
            xy_factor = "unit"
        elif d_square and not is_square(-d_class, p):
            xy_factor = "x"  # x divisible: 11E = y^2
        elif not d_square and is_square(-d_class, p):
            xy_factor = "y"  # y divisible: 11E = -x^2
        else:
            raise AssertionError(("ambiguous/impossible xy allocation", p, side))

        assert (uv_factor, xy_factor) == (expected_uv, expected_xy), (
            p, side, uv_factor, xy_factor
        )

print("unit-square sums mod 5:", sorted(sums5))
print("nonzero squares mod 5:", sorted(unit_squares5))
for p, cases in expected.items():
    print(f"p={p}: Q-side -> {cases['Q']}; P-side -> {cases['P']}")
print("all support residue assertions pass")
