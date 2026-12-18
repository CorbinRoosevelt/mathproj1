#!/usr/bin/env python3
"""Exact finite residue checks for ChatD's 11|a square-factor reduction.

The script verifies only the displayed prime-field residue tables. It is not
an exhaustive search for integer solutions and does not claim global
nonexistence.
"""


def squares(p):
    return {x * x % p for x in range(p)}


def unit_square_ratios(p, c):
    """t=m^2/n^2 with m,n units, requiring t, t+c, c*t+1 all squares."""
    sq = squares(p)
    return [t for t in range(1, p) if t in sq
            and (t + c) % p in sq and (c * t + 1) % p in sq]


def main():
    assert unit_square_ratios(3, 121 % 3) == []
    assert unit_square_ratios(7, 121 % 7) == []
    survivors_19 = unit_square_ratios(19, 121 % 19)
    assert survivors_19 == [9, 17]

    # Both p=19 survivors differ from 1, so P=(m^2-n^2)/11 is a
    # 19-adic unit; Q=2mn is also a unit under the assumed m,n-unit case.
    assert all((t - 1) % 19 != 0 for t in survivors_19)

    # For p=5, F=m^2+121n^2 == m^2+n^2 (mod 5). If m,n are
    # both units, t=m^2/n^2 is 1 or 4; t+1 is 2 or 0, never
    # a nonzero square as required by 5 not dividing H=m^2+n^2.
    sq5 = squares(5)
    assert [t for t in (1, 4)
            if (t + 1) % 5 in sq5 and (t + 1) % 5 != 0] == []

    print("p=3 unit ratios:", unit_square_ratios(3, 121 % 3))
    print("p=7 unit ratios:", unit_square_ratios(7, 121 % 7))
    print("p=19 unit ratios:", survivors_19)
    print("p=5 nonzero-square D unit ratios: []")


if __name__ == "__main__":
    main()
