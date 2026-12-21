#!/usr/bin/env python3
"""Finite parity-learning toy: active queries, memorization, and misspecification.

Unknown target in the model class:
    f_w(x1,x2) = w1*x1 XOR w2*x2,  w in {0,1}^2 uniformly.

An active learner queries the basis e1,e2, identifies w, and generalizes.
A passive learner chooses two basis queries uniformly with replacement.
A memorizer caches queried labels and defaults to zero elsewhere.

A final adversarial target adds an interaction term x1*x2. The parity learner
still infers w from the basis queries but now extrapolates incorrectly at 11;
the simple memorizer can outperform the misspecified structural model.

All input spaces, hypotheses, query sequences, and task averages are exact.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


BITS = (0, 1)
WEIGHTS = tuple(product(BITS, repeat=2))
INPUTS = WEIGHTS
E1 = (1, 0)
E2 = (0, 1)
BASIS_QUERIES = (E1, E2)


def parity_target(w: tuple[int, int], x: tuple[int, int]) -> int:
    return (w[0] * x[0] + w[1] * x[1]) % 2


def interaction_target(w: tuple[int, int], x: tuple[int, int]) -> int:
    return parity_target(w, x) ^ (x[0] & x[1])


def observe(w, x, target=parity_target) -> int:
    return target(w, x)


def posterior_weights(observations: tuple[tuple[tuple[int, int], int], ...]):
    return tuple(
        w for w in WEIGHTS
        if all(parity_target(w, x) == y for x, y in observations)
    )


def bayes_predict(observations, x) -> int:
    posterior = posterior_weights(observations)
    assert posterior
    votes = sum(parity_target(w, x) for w in posterior)
    return 1 if 2 * votes > len(posterior) else 0


def average_accuracy_for_query_sequence(query_sequence) -> Fraction:
    correct = 0
    total = 0
    for w in WEIGHTS:
        observations = tuple((x, observe(w, x)) for x in query_sequence)
        for x in INPUTS:
            correct += int(bayes_predict(observations, x) == parity_target(w, x))
            total += 1
    return Fraction(correct, total)


def average_over_sequences(sequences) -> Fraction:
    return sum(
        average_accuracy_for_query_sequence(seq) for seq in sequences
    ) / len(sequences)


def memorizer_predict(observations, x) -> int:
    cache = dict(observations)
    return cache.get(x, 0)


def average_memorizer_accuracy(target=parity_target) -> Fraction:
    correct = total = 0
    for w in WEIGHTS:
        observations = tuple((x, target(w, x)) for x in BASIS_QUERIES)
        for x in INPUTS:
            correct += int(memorizer_predict(observations, x) == target(w, x))
            total += 1
    return Fraction(correct, total)


def model_predict_from_basis(w, x) -> int:
    """The structural learner infers w1,w2 from labels at e1,e2."""
    inferred = (observe(w, E1), observe(w, E2))
    return parity_target(inferred, x)


def average_structural_accuracy(target) -> Fraction:
    correct = total = 0
    for w in WEIGHTS:
        for x in INPUTS:
            correct += int(model_predict_from_basis(w, x) == target(w, x))
            total += 1
    return Fraction(correct, total)


def main() -> None:
    active_accuracy = average_accuracy_for_query_sequence((E1, E2))
    passive_sequences = tuple(product(BASIS_QUERIES, repeat=2))
    passive_accuracy = average_over_sequences(passive_sequences)
    memorizer_accuracy = average_memorizer_accuracy(parity_target)
    structural_correct = average_structural_accuracy(parity_target)
    structural_misspecified = average_structural_accuracy(interaction_target)
    memorizer_misspecified = average_memorizer_accuracy(interaction_target)

    assert active_accuracy == 1
    assert passive_accuracy == Fraction(7, 8)
    assert memorizer_accuracy == Fraction(7, 8)
    assert structural_correct == 1
    assert structural_misspecified == Fraction(3, 4)
    assert memorizer_misspecified == Fraction(7, 8)

    print("HYPOTHESES:", WEIGHTS)
    print("INPUT_DOMAIN:", INPUTS)
    print("ACTIVE_BASIS_QUERY_ACCURACY:", active_accuracy)
    print("PASSIVE_RANDOM_BASIS_QUERY_ACCURACY:", passive_accuracy)
    print("MEMORIZER_ON_CORRECT_PARITY_FAMILY:", memorizer_accuracy)
    print("STRUCTURAL_LEARNER_ON_CORRECT_PARITY_FAMILY:", structural_correct)
    print("STRUCTURAL_LEARNER_ON_INTERACTION_MISSPECIFICATION:", structural_misspecified)
    print("MEMORIZER_ON_INTERACTION_MISSPECIFICATION:", memorizer_misspecified)
    print("ALL FINITE PARITY-LEARNING TESTS PASS")


if __name__ == "__main__":
    main()
