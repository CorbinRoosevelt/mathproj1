#!/usr/bin/env python3
"""Exact exhaustive F_17 audit for M-194.

The coupled d=2 covering system gives
    m*k = +/- (5*b^2 - 3*a^2),
    2*k^2 - m^2 = +/- 23*a*b.
For 17 not dividing a*b, set r=a/b, x=m^2/b^2,
y=2*k^2/b^2 in F_17. Then x,y are squares (2 is a square mod 17),
xy=2(5-3r^2)^2, and y-x=+/-23r.
"""
P = 17
squares = sorted({x*x % P for x in range(P)})
twice_squares = sorted({2*x*x % P for x in range(P)})
survivors = {}
for r in range(1, P):
    witnesses = []
    for x in squares:
        for y in twice_squares:
            product_ok = (x*y - 2*(5 - 3*r*r)**2) % P == 0
            difference_ok = ((y-x-23*r) % P == 0 or
                             (y-x+23*r) % P == 0)
            if product_ok and difference_ok:
                witnesses.append((x, y))
    if witnesses:
        survivors[r] = sorted(set(witnesses))

assert squares == [0, 1, 2, 4, 8, 9, 13, 15, 16]
assert twice_squares == squares
expected = {
    2: [(1, 13), (4, 16), (13, 1), (16, 4)],
    15: [(1, 13), (4, 16), (13, 1), (16, 4)],
}
assert survivors == expected, survivors

print("F_17 square set:", squares)
for r, pairs in sorted(survivors.items()):
    print(f"r={r}: (x,y)={pairs}")


// Exceptional projective branches, treated without dividing by a or b.
// If 17|a, normalize by b: x=m^2/b^2, y=2k^2/b^2.
// Then y=x and xy=2*5^2=16, so x=y is 4 or 13.
exceptional_a17 = []
for x in squares:
    y = x
    if (x*y - 2*5**2) % P == 0:
        exceptional_a17.append((x, y))
assert exceptional_a17 == [(4, 4), (13, 13)], exceptional_a17

// If 17|b, normalize by a: x=m^2/a^2, y=2k^2/a^2.
// Then y=x and xy=2*(-3)^2=1, so x=y is 1 or 16.
exceptional_b17 = []
for x in squares:
    y = x
    if (x*y - 2*(-3)**2) % P == 0:
        exceptional_b17.append((x, y))
assert exceptional_b17 == [(1, 1), (16, 16)], exceptional_b17

print("17|a exceptional normalized (x,y):", exceptional_a17)
print("17|b exceptional normalized (x,y):", exceptional_b17)
print("M-194 residue audit: PASS")
