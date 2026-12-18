#!/usr/bin/env python3
"""Mod-64 audit of the quartic obstruction forcing 61 | Q in 11|b,d=1."""
modulus = 64
squares = {x*x % modulus for x in range(modulus)}
counts = {"odd-even": 0, "even-odd": 0, "odd-odd": 0}
for W in range(modulus):
    for V in range(modulus):
        if W % 2 == 0 and V % 2 == 0:
            continue  # not a primitive projective pair
        rhs = (-61*W**4 + 3842*W*W*V*V - 7381*V**4) % modulus
        if W % 2 and V % 2:
            counts["odd-odd"] += 1
            assert rhs == 48
        elif W % 2:
            counts["odd-even"] += 1
            assert rhs % 8 == 3
        else:
            counts["even-odd"] += 1
            assert rhs % 8 == 3
        assert rhs not in squares, (W, V, rhs)
print("no primitive (W,V) modulo 64 gives a square right-hand side")
print("parity cases checked:", counts)
