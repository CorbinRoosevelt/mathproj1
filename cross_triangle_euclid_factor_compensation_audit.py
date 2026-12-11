#!/usr/bin/env python3
"""Exhaustive F2 audit of the M-85 cross-triangle Euclid-factor code.

This checks the finite sign/parity table only. The valuation identities and
Euclid parametrization are proved in the accompanying note.
"""
def main():
    checked = 0
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        for negative in (False, True):
            sign_pairs = ((1, -1), (-1, 1)) if negative else ((1, 1), (-1, -1))
            for sj, sk in sign_pairs:
                chi = [0, 0, 0]
                chi[i] = int(negative)
                chi[j] = int(sj == -1)
                chi[k] = int(sk == -1)
                assert sum(chi) % 2 == 0
                assert chi[i] == int(negative)
                assert (chi[j] ^ chi[k]) == int(negative)
                if negative:
                    assert sum(chi) == 2
                else:
                    assert sum(chi) in (0, 2)
                checked += 1
    assert checked == 12
    print("PASS: all 12 index/sign/unit-residue states satisfy the M-85 code.")
    print("PASS: negative selected valuation gives exactly two odd C-factor valuations.")
    print("PASS: positive selected valuation gives zero or two odd C-factor valuations.")
    print("LIMIT: this audits the F2 consequence, not global realization or Gaussian gluing.")

if __name__ == "__main__":
    main()
