#!/usr/bin/env python3
"""Exact modular residue test for forced edge divisors of a perfect cuboid.

For a prime p, let S be the quadratic residues modulo p, including zero.
A perfect cuboid with edge-square residues a,b,c in S must have
a+b, a+c, b+c, and a+b+c in S.  If every such unordered triple contains
zero, then p divides at least one edge.

This script scans primes up to a user-selected bound.  A finite scan is
exploratory only: it does not prove that no further forced primes exist.
It uses only Python's standard library and exact integer bit operations.
"""

from __future__ import annotations

import argparse


def primes_up_to(limit: int) -> list[int]:
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for q in range(2, int(limit**0.5) + 1):
        if sieve[q]:
            start = q * q
            sieve[start : limit + 1 : q] = b"\x00" * (
                (limit - start) // q + 1
            )
    return [q for q in range(2, limit + 1) if sieve[q]]


def rotate_residue_mask(mask: int, shift: int, p: int, full: int) -> int:
    """Circularly shift a p-bit residue set by shift modulo p."""
    shift %= p
    if shift == 0:
        return mask
    return ((mask << shift) & full) | (mask >> (p - shift))


def forced_by_square_residues(p: int) -> bool:
    """Return True iff this local square-residue test forces p | xyz."""
    squares = {n * n % p for n in range(p)}
    values = sorted(squares)
    mask = sum(1 << n for n in squares)
    nonzero_mask = mask & ~1
    full = (1 << p) - 1

    for a in values:
        if a == 0:
            continue
        for b in values:
            if b == 0 or (a + b) % p not in squares:
                continue

            # Bit c survives exactly when c, c+a, c+b, c+a+b
            # are all quadratic residues modulo p.
            candidates = (
                nonzero_mask
                & rotate_residue_mask(mask, -a, p, full)
                & rotate_residue_mask(mask, -b, p, full)
                & rotate_residue_mask(mask, -a - b, p, full)
            )
            if candidates:
                return False
    return True


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=5000)
    args = parser.parse_args()
    if args.limit < 3:
        raise SystemExit("--limit must be at least 3")

    forced = [
        p for p in primes_up_to(args.limit)
        if p != 2 and forced_by_square_residues(p)
    ]
    print(f"prime limit: {args.limit}")
    print("forced by this local test:", ", ".join(map(str, forced)))


if __name__ == "__main__":
    main()
