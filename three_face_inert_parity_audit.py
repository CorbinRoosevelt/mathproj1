#!/usr/bin/env python3
"""Finite sign-table audit for M-97; the proof is in the companion note."""

from itertools import permutations


def sign(x):
    assert x != 0
    return 1 if x > 0 else -1


def check():
    size_cases = 0
    for A, B, C in permutations((2, 3, 5)):
        vandermonde = sign((A - B) * (A - C) * (B - C))
        # eta=+1 means v2(B)<v2(C); eta=-1 means v2(C)<v2(B).
        for eta in (-1, 1):
            # The three face orientation signs:
            # AC face: sign(A-C); AB face: sign(A-B);
            # BC face: eta * sign(B-C).
            face_product = (
                sign(A - C) * sign(A - B) * eta * sign(B - C)
            )
            assert face_product == eta * vandermonde
            # By M-96, each face's 7-mod-8 valuation parity is 1
            # exactly when its signed leg-difference is negative.
            face_negative_count = (
                int(A < C) + int(A < B) + int(eta * (B - C) < 0)
            )
            assert (-1) ** (face_negative_count % 2) == eta * vandermonde
            size_cases += 1

    assert size_cases == 12
    return {"size_and_2adic_orientation_cases": size_cases,
            "all_assertions_passed": True}


if __name__ == "__main__":
    print(check())
