#!/usr/bin/env python3
"""Exact finite residue checks for the 11|a square-factor reduction (d=1 and d=5).

The F,G square-factor identity used by this script is valid only in the 11|a
branch. The script does not audit 11|b. It verifies only the displayed
prime-field residue tables, not an exhaustive integer search or global
nonexistence.
"""


def squares(p):
    return {x * x % p for x in range(p)}


def is_square_class(a, p):
    return (a % p) in squares(p)


def unit_square_ratios(p, c):
    """t=m^2/n^2 with m,n units, requiring t, t+c, c*t+1 all squares."""
    sq = squares(p)
    return [t for t in range(1, p) if t in sq
            and (t + c) % p in sq and (c * t + 1) % p in sq]


def main():
    # For p|P_d, m^2 == n^2 and the two forms require 122/d to be
    # a square. For p|Q_d, one of m,n is 0 mod p and the forms require
    # d to be a square. These residue classes force the allocation below.
    expected = {
        (1, 3): ("Q", False, True),
        (1, 7): ("Q", False, True),
        (1, 19): ("Q", False, True),
        (5, 3): ("P", True, False),
        (5, 7): ("P", True, False),
        (5, 19): ("Q", False, True),
    }
    for (d, p), (side, p_class_square, q_class_square) in expected.items():
        assert is_square_class(122 * pow(d, -1, p), p) == p_class_square
        assert is_square_class(d, p) == q_class_square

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
    # In d=5, m^2/n^2 == -1 mod 5 and both F/5,G/5 must be squares.
    # Writing z=D/n^2, this requires z+4 and z+1 to be squares; only z=0.
    d5_z = [z for z in range(5)
            if (z + 4) % 5 in sq5 and (z + 1) % 5 in sq5]
    assert d5_z == [0]

    print("p=5 d=1 nonzero-square D unit ratios: []")
    print("p=5 d=5 simultaneous square z residues:", d5_z)
    print("11|a support allocation (d=1): 3,7,19 | Q")
    print("11|a support allocation (d=5): 3,7 | P; 19 | Q")


if __name__ == "__main__":
    main()
