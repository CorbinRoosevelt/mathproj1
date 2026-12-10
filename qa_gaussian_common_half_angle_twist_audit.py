#!/usr/bin/env python3
"""Exhaustive F2 audit of the M-87 common-twist representation."""
def main():
    images = set()
    for g2 in (0, 1):
        for g3 in (0, 1):
            for tau in (0, 1):
                r2 = g2 ^ tau
                r3 = g3 ^ tau
                images.add((r2, r3))
                assert (r2 ^ r3) == (g2 ^ g3)
                assert ((g2 ^ 1) ^ (tau ^ 1)) == r2
                assert ((g3 ^ 1) ^ (tau ^ 1)) == r3
    assert images == {(0, 0), (0, 1), (1, 0), (1, 1)}
    print("PASS: rank-two map from (Gaussian orientations, common twist) onto both unit half-angle residues.")
    print("PASS: kernel is exactly the simultaneous flip (1,1,1).")
    print("PASS: product of the two residues equals the M-42 torsion character.")
    print("LIMIT: this does not constrain tau_p across different primes.")

if __name__ == "__main__":
    main()
