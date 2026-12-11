#!/usr/bin/env python3
"""Exhaustive finite audit of the M-109 four-prime equality patterns.

This checks the combinatorial classification only, not the imported M-80
edge-prime theorem or existence/nonexistence of a perfect cuboid.
"""
from itertools import product

VERTICES = ("A", "B", "C")
SUPPORTS = (("A",), ("B",), ("C",), ("A", "B"),
            ("A", "C"), ("B", "C"))
EXPECTED = {
    ("A", "AB", "AC", "BC"),
    ("AB", "AC", "AC", "B"),
    ("AB", "AB", "AC", "C"),
}

def canonical(assignment):
    return tuple(sorted("".join(s) for s in assignment))

def run():
    checked = 0
    survivors = set()
    for assignment in product(SUPPORTS, repeat=4):
        degrees = {v: sum(v in support for support in assignment)
                   for v in VERTICES}
        # A is the odd edge; B,C are the two even edges.
        if degrees["A"] < 3 or degrees["B"] < 2 or degrees["C"] < 2:
            continue
        # Since D>1, some N-prime must divide D. Such a prime cannot
        # divide two of A,B,C, so at least one singleton support is needed.
        if not any(len(support) == 1 for support in assignment):
            continue
        checked += 1
        survivors.add(canonical(assignment))

    assert survivors == EXPECTED, (survivors, EXPECTED)
    # In each pattern there is exactly one singleton label and three pairs.
    for pattern in survivors:
        singletons = [s for s in pattern if len(s) == 1]
        pairs = [s for s in pattern if len(s) == 2]
        assert len(singletons) == 1 and len(pairs) == 3
        deg = {v: sum(v in s for s in pattern) for v in VERTICES}
        assert deg["A"] == 3 and deg["B"] == 2 and deg["C"] == 2
    print(f"PASS: {checked} ordered assignments satisfy the constraints")
    print("PASS: exactly three support patterns survive (B/C-symmetric)")
    for pattern in sorted(survivors):
        print("  ", pattern)
    return checked

if __name__ == "__main__":
    run()
