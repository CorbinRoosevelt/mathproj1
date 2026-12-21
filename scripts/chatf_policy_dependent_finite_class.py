#!/usr/bin/env python3
"""Independent finite-class theorem check with policy-dependent query kernels.

Two fixed-in-advance policies are evaluated on iid tasks tau=(T,E):
  phi0: passive constant-zero prediction; no query.
  phi1: query a noisy channel Y=T XOR E, then predict Y; E=1 with
        probability 1/4. The active query has cost 1/10.

Both losses are normalized by 1+cost=11/10 and hence lie in [0,1].
The query policy changes the observation kernel. The finite-class
Hoeffding/union-bound theorem still applies because each fixed policy's
loss is iid across tasks and the candidate class is fixed before evaluation.

The script exactly enumerates the empirical-risk-minimizer event with a
dynamic program on D=sum(T_i-E_i), using Fraction throughout.
"""

from __future__ import annotations

from fractions import Fraction


M = 431
K = 2
DELTA = Fraction(1, 10)
COST = Fraction(1, 10)
NOISE = Fraction(1, 4)


def task_atoms() -> tuple[tuple[int, int, Fraction], ...]:
    """Exact iid task atoms (T,E), with T fair and E a 1/4 flip."""
    return (
        (0, 0, Fraction(3, 8)),
        (0, 1, Fraction(1, 8)),
        (1, 0, Fraction(3, 8)),
        (1, 1, Fraction(1, 8)),
    )


def loss_passive(target: int) -> Fraction:
    """No-query constant-zero policy, normalized by 11/10."""
    return Fraction(10, 11) * target


def loss_active(target: int, flip: int) -> Fraction:
    """Noisy-query policy; raw loss is mistake + query cost."""
    mistake = int(flip == 1)
    return Fraction(10, 11) * (Fraction(mistake) + COST)


def expected_risks() -> tuple[Fraction, Fraction]:
    passive = sum(
        probability * loss_passive(target)
        for target, _flip, probability in task_atoms()
    )
    active = sum(
        probability * loss_active(target, flip)
        for target, flip, probability in task_atoms()
    )
    return passive, active


def difference_increment_distribution() -> tuple[tuple[int, Fraction], ...]:
    """D_i=T_i-E_i: -1 with 1/8, 0 with 1/2, +1 with 3/8."""
    result = {}
    for target, flip, probability in task_atoms():
        step = target - flip
        result[step] = result.get(step, Fraction(0)) + probability
    return tuple(sorted(result.items()))


def empirical_difference_distribution(m: int) -> dict[int, Fraction]:
    """Exact distribution of D=sum_i(T_i-E_i) over m independent tasks."""
    distribution = {0: Fraction(1)}
    increments = difference_increment_distribution()
    for _ in range(m):
        next_distribution: dict[int, Fraction] = {}
        for current, current_probability in distribution.items():
            for step, step_probability in increments:
                key = current + step
                next_distribution[key] = (
                    next_distribution.get(key, Fraction(0))
                    + current_probability * step_probability
                )
        distribution = next_distribution
    assert sum(distribution.values(), Fraction(0)) == 1
    return distribution


def exact_empirical_erm_probability(m: int) -> tuple[Fraction, Fraction]:
    """Return P(active empirical loss < passive) and tie probability."""
    distribution = empirical_difference_distribution(m)
    # The common normalization 10/(11m) cancels. Active is lower iff
    # sum(E_i)+m/10 < sum(T_i), i.e. 10*D > m.
    selected = sum(
        probability for difference, probability in distribution.items()
        if 10 * difference > m
    )
    ties = sum(
        probability for difference, probability in distribution.items()
        if 10 * difference == m
    )
    return selected, ties


def log_bound_certificate() -> tuple[Fraction, Fraction]:
    """Certify the sufficient sample size using ln(40)<4.

    exp(4) exceeds its positive Taylor partial sum through degree 5,
    which is already greater than 40. Hence ln(40)<4.
    """
    exp4_lower = sum(
        (Fraction(4**k, 1) / factorial(k)) for k in range(6)
    )
    assert exp4_lower > 40
    margin = Fraction(3, 22)
    theorem_upper = Fraction(8, 1) / (margin * margin)
    assert theorem_upper == Fraction(3872, 9)
    assert M > theorem_upper
    return exp4_lower, theorem_upper


def factorial(n: int) -> int:
    result = 1
    for value in range(2, n + 1):
        result *= value
    return result


def main() -> None:
    passive_risk, active_risk = expected_risks()
    margin = passive_risk - active_risk
    assert passive_risk == Fraction(5, 11)
    assert active_risk == Fraction(7, 22)
    assert margin == Fraction(3, 22)
    assert all(
        0 <= loss <= 1
        for target, flip, _probability in task_atoms()
        for loss in (loss_passive(target), loss_active(target, flip))
    )

    # The finite candidate class is fixed before evaluation (K=2).
    # The active policy has a distinct policy-dependent observation kernel:
    # P(Y=T | phi1)=3/4, while phi0 makes no query and predicts 0.
    assert difference_increment_distribution() == (
        (-1, Fraction(1, 8)),
        (0, Fraction(1, 2)),
        (1, Fraction(3, 8)),
    )

    exp4_lower, theorem_upper = log_bound_certificate()
    assert theorem_upper < M

    chosen_probability, tie_probability = exact_empirical_erm_probability(M)
    assert chosen_probability >= Fraction(9, 10)
    assert tie_probability == 0

    print("CANDIDATE_CLASS_SIZE:", K)
    print("TASK_ATOMS (T,E,P):", task_atoms())
    print("POLICY_LOSSES_BOUNDED_IN_0_1: PASS")
    print("POLICY_DEPENDENT_QUERY_KERNEL: PASS (active signal accuracy=3/4)")
    print("EXPECTED_RISK_PASSIVE:", passive_risk)
    print("EXPECTED_RISK_ACTIVE_INCLUDING_COST:", active_risk)
    print("TRUE_IMPROVEMENT_MARGIN_DELTA:", margin)
    print("EXP4_TAYLOR_LOWER_BOUND:", exp4_lower)
    print("HOEFFDING_SAMPLE_BOUND_UPPER:", theorem_upper)
    print("SAMPLE_SIZE:", M)
    print("EXACT_ERM_SELECTS_ACTIVE_WITH_PROB_AT_LEAST_9_10:",
          chosen_probability >= Fraction(9, 10))
    print("EXACT_TIE_PROBABILITY:", tie_probability)
    print("ALL POLICY-DEPENDENT FINITE-CLASS TESTS PASS")


if __name__ == "__main__":
    main()
