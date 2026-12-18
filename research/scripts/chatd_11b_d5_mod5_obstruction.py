#!/usr/bin/env python3
"""Exact finite-field check for the 11|b, d=5 mod-5 obstruction."""
units = (1, 2, 3, 4)
values = {}
for t in units:
    for w in units:
        value = (w**4 + (1 - t**2)*w**2 + t**2) % 5
        values[(t*t % 5, w*w % 5)] = value

expected = {
    (1, 1): 2,
    (1, 4): 2,
    (4, 1): 2,
    (4, 4): 3,
}
assert values == expected, (values, expected)
assert 0 not in values.values()
print("mod-5 obstruction verified; values by (t^2,w^2):", values)
