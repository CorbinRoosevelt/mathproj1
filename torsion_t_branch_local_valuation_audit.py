"""Finite sanity audit for the all-odd T-branch valuation lemma.

The mathematical proof is in TORSION_T_BRANCH_LOCAL_DENOMINATOR_ALLOCATION_2026-12-09.md.
This script does not prove an infinite statement; it checks the parity and
valuation-pattern deductions on a finite box of integer valuations.
"""

from itertools import product


def allowed_square_class_valuation(e: int) -> bool:
    """For p | N, nonzero v_p(t) must be odd; zero is allowed."""
    return e == 0 or e % 2 != 0


def compatibility_valuation_condition(exponents: tuple[int, int, int]) -> bool:
    """Necessary valuation condition for t1*t2+t1*t3+t2*t3 = 1.

    If the minimum pair-sum valuation is unique, it must be zero.
    If it is attained at least twice, it cannot be positive.
    """
    e1, e2, e3 = exponents
    pair_sums = (e1 + e2, e1 + e3, e2 + e3)
    minimum = min(pair_sums)
    multiplicity = pair_sums.count(minimum)
    if multiplicity == 1:
        return minimum == 0
    return minimum <= 0


def audit(bound: int = 15) -> tuple[int, int, int]:
    vals = range(-bound, bound + 1)
    checked = 0
    allowed = 0
    no_denominator_cases = 0

    for exponents in product(vals, repeat=3):
        if not all(allowed_square_class_valuation(e) for e in exponents):
            continue
        if sum(exponents) % 2 != 1:  # q/N is a square and v_p(N)=1
            continue
        checked += 1
        if not compatibility_valuation_condition(exponents):
            continue
        allowed += 1

        negative_count = sum(e < 0 for e in exponents)
        assert negative_count != 2

        if negative_count == 0:
            assert sorted(exponents).count(0) == 2
            assert sum(e > 0 for e in exponents) == 1
            no_denominator_cases += 1

        # If all three valuations are nonzero, compatibility forces one or
        # three negative entries; the odd-prime square-class argument then
        # excludes this entire case for p == 3 (mod 4).
        if all(e != 0 for e in exponents):
            assert negative_count in (1, 3)

    # The residue corollary is structural: for p == 3 (mod 4),
    # an all-nonzero triple would force (-1/p) = 1, impossible.

    return checked, allowed, no_denominator_cases


if __name__ == "__main__":
    checked, allowed, no_denominator_cases = audit()
    print(f"Parity-compatible triples checked: {checked}")
    print(f"Also satisfying the necessary compatibility valuation test: {allowed}")
    print(f"No-denominator cases (one positive, two zero): {no_denominator_cases}")
    print("All finite-box assertions passed.")
