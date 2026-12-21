#!/usr/bin/env python3
"""Exact Bayesian active-query model with a target/objective mismatch.

Hidden state theta=(T,N) consists of two independent fair bits.
The task is to predict T. Two stochastic experiments are available:

A: reveal N exactly, and receive a noisy report of T with accuracy 3/5.
B: receive a noisy report of T with accuracy 9/10, learning nothing about N.

The checker enumerates the exact rational joint distributions and posterior
updates. Full-state mutual information prefers A, while Bayes accuracy for
the target T prefers B. Entropies are kept in exact symbolic form; their
strict ordering follows from 0 < H_b(1/10) and H_b(2/5) < 1.

This is a finite, fully specified Bayesian model, not a universal learning
principle.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


THETAS = tuple(product((0, 1), repeat=2))
PRIOR = {theta: Fraction(1, 4) for theta in THETAS}


def observations(action: str) -> tuple[object, ...]:
    if action == "A":
        return tuple(product((0, 1), repeat=2))  # (revealed_N, noisy_T)
    if action == "B":
        return (0, 1)  # noisy_T only
    raise ValueError(action)


def likelihood(action: str, theta: tuple[int, int], obs: object) -> Fraction:
    t, n = theta
    if action == "A":
        revealed_n, noisy_t = obs
        if revealed_n != n:
            return Fraction(0)
        return Fraction(3, 5) if noisy_t == t else Fraction(2, 5)
    if action == "B":
        noisy_t = obs
        return Fraction(9, 10) if noisy_t == t else Fraction(1, 10)
    raise ValueError(action)


def joint_distribution(action: str) -> dict[object, dict[tuple[int, int], Fraction]]:
    result: dict[object, dict[tuple[int, int], Fraction]] = {}
    for obs in observations(action):
        result[obs] = {
            theta: PRIOR[theta] * likelihood(action, theta, obs)
            for theta in THETAS
        }
    assert sum(
        sum(state_mass.values(), Fraction(0)) for state_mass in result.values()
    ) == 1
    return result


def posterior(
    state_mass: dict[tuple[int, int], Fraction]
) -> dict[tuple[int, int], Fraction]:
    total = sum(state_mass.values(), Fraction(0))
    assert total > 0
    return {theta: mass / total for theta, mass in state_mass.items() if mass}


def posterior_target_probabilities(
    posterior_state: dict[tuple[int, int], Fraction]
) -> tuple[Fraction, Fraction]:
    p0 = sum(
        probability for (t, _n), probability in posterior_state.items() if t == 0
    )
    return p0, 1 - p0


def expected_bayes_accuracy(action: str) -> Fraction:
    total = Fraction(0)
    for obs, state_mass in joint_distribution(action).items():
        obs_probability = sum(state_mass.values(), Fraction(0))
        post = posterior(state_mass)
        p0, p1 = posterior_target_probabilities(post)
        total += obs_probability * max(p0, p1)
    return total


def posterior_table_A() -> list[tuple[tuple[int, int], Fraction, int]]:
    table = []
    joint = joint_distribution("A")
    for obs in observations("A"):
        post = posterior(joint[obs])
        p0, _p1 = posterior_target_probabilities(post)
        revealed_n, noisy_t = obs
        assert sum(
            probability for (_t, n), probability in post.items()
            if n == revealed_n
        ) == 1
        table.append((obs, p0, revealed_n))
        assert p0 == (Fraction(3, 5) if noisy_t == 0 else Fraction(2, 5))
    return table


def posterior_table_B() -> list[tuple[int, Fraction, Fraction]]:
    table = []
    joint = joint_distribution("B")
    for obs in observations("B"):
        post = posterior(joint[obs])
        p0, p1 = posterior_target_probabilities(post)
        p_n0 = sum(
            probability for (_t, n), probability in post.items() if n == 0
        )
        table.append((obs, p0, p_n0))
        assert p_n0 == Fraction(1, 2)
        assert p1 == (Fraction(9, 10) if obs == 1 else Fraction(1, 10))
    return table


def repeated_B_update(signals: tuple[int, ...]) -> tuple[Fraction, Fraction]:
    weights = {}
    for t in (0, 1):
        weight = Fraction(1, 2)
        for signal in signals:
            weight *= Fraction(9, 10) if signal == t else Fraction(1, 10)
        weights[t] = weight
    total = weights[0] + weights[1]
    return weights[0] / total, weights[1] / total


def main() -> None:
    table_a = posterior_table_A()
    table_b = posterior_table_B()
    accuracy_a = expected_bayes_accuracy("A")
    accuracy_b = expected_bayes_accuracy("B")

    assert accuracy_a == Fraction(3, 5)
    assert accuracy_b == Fraction(9, 10)
    assert accuracy_b > accuracy_a

    # A reveals the nuisance bit N and gives a 3/5-accurate T signal:
    # I(theta;O_A)=2-H_b(2/5)>1.
    # B gives a 9/10-accurate T signal but leaves N unknown:
    # I(theta;O_B)=1-H_b(1/10)<1.
    # The exact inequalities use H_b(2/5)<1 and H_b(1/10)>0.
    print("PRIOR: P(T=t,N=n)=1/4 for each (t,n)")
    print("ACTION_A: reveal_N_exactly; report_T_correct_prob=3/5")
    print("ACTION_B: report_T_correct_prob=9/10; N_unobserved")
    print("POSTERIOR_A (obs=(N,signal); P(T=0|obs); revealed_N):", table_a)
    print("POSTERIOR_B (signal; P(T=0|signal); P(N=0|signal)):", table_b)
    print("BAYES_ACCURACY_FOR_TARGET_T:", (accuracy_a, accuracy_b))
    print("FULL_STATE_INFORMATION_GAIN_A: 2 - H_b(2/5) > 1")
    print("FULL_STATE_INFORMATION_GAIN_B: 1 - H_b(1/10) < 1")
    print("QUERY_BY_FULL_STATE_INFORMATION_GAIN: A")
    print("QUERY_BY_TARGET_ACCURACY: B")
    assert accuracy_b > accuracy_a
    print("REPEATED_B_SIGNALS_11_POSTERIOR_T:", repeated_B_update((1, 1)))
    print("REPEATED_B_SIGNALS_110_POSTERIOR_T:", repeated_B_update((1, 1, 0)))
    assert repeated_B_update((1, 1)) == (Fraction(1, 82), Fraction(81, 82))
    assert repeated_B_update((1, 1, 0)) == (Fraction(1, 10), Fraction(9, 10))
    print("ALL BAYESIAN ACTIVE-QUERY TESTS PASS")


if __name__ == "__main__":
    main()
