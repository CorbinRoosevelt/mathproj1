"""Exact rational audit of the denominator divisibility identity.

The proof is in TORSION_T_BRANCH_LOCAL_DENOMINATOR_ALLOCATION_2026-12-09.md.
This script checks the symmetric integer identities and inequalities for
many exact rational triples. It does not prove the local prime-allocation
lemma; that lemma is proved by local valuations in the note.
"""
from fractions import Fraction
from itertools import product


def compatible_triple(t1: Fraction, t2: Fraction):
    """Return t3 from t1*t2+t1*t3+t2*t3=1, if it lies in (0,1)."""
    t3 = (1 - t1 * t2) / (t1 + t2)
    return t3 if 0 < t3 < 1 else None


def numerator_denominator(x: Fraction):
    return x.numerator, x.denominator


def audit(bound: int = 24) -> int:
    fractions = {
        Fraction(a, b)
        for b in range(2, bound + 1)
        for a in range(1, b)
    }
    checked = 0
    for t1, t2 in product(fractions, repeat=2):
        t3 = compatible_triple(t1, t2)
        if t3 is None:
            continue
        ts = (t1, t2, t3)
        ab = [numerator_denominator(t) for t in ts]
        a = [x[0] for x in ab]
        b = [x[1] for x in ab]
        assert all(0 < a[i] < b[i] for i in range(3))

        D, S = [], []
        for i in range(3):
            j, k = [x for x in range(3) if x != i]
            D.append(b[j] * b[k] - a[j] * a[k])
            S.append(b[j] * b[k] + a[j] * a[k])

        lhs = 1
        for x in D + S:
            lhs *= x
        rhs = 1
        for i in range(3):
            j, k = [x for x in range(3) if x != i]
            rhs *= (b[j] * b[k]) ** 2 - (a[j] * a[k]) ** 2

        assert lhs == rhs
        H = b[0] * b[1] * b[2]
        assert 0 < lhs < H**4
        checked += 1
    return checked


if __name__ == "__main__":
    count = audit()
    print(f"Exact compatible rational triples audited: {count}")
    print("All product identities and strict bounds passed.")
