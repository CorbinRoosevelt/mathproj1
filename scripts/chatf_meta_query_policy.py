#!/usr/bin/env python3
"""Exact Bayesian meta-learning of a query-channel selection policy.

There are two possible stationary environments:
H_A: query channel A has accuracy 9/10 and B has accuracy 3/5.
H_B: query channel B has accuracy 9/10 and A has accuracy 3/5.

The prior is uniform. The learner chooses A for two labelled calibration
experiments, observes exact correctness bits, updates P(H_A | outcomes),
then changes its held-out query policy to the channel with higher posterior
expected accuracy. The checker enumerates every calibration sequence exactly.

The held-out objective is expected prediction accuracy; calibration cost is
not included. This is a finite toy model, not a universal meta-learning claim.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


HYPOTHESES = ("H_A", "H_B")
ACTIONS = ("A", "B")
PRIOR = {hypothesis: Fraction(1, 2) for hypothesis in HYPOTHESES}
CALIBRATION_ROUNDS = 2


def accuracy(hypothesis: str, action: str) -> Fraction:
    if hypothesis == "H_A":
        return Fraction(9, 10) if action == "A" else Fraction(3, 5)
    if hypothesis == "H_B":
        return Fraction(3, 5) if action == "A" else Fraction(9, 10)
    raise ValueError(hypothesis)


def data_likelihood(hypothesis: str, outcomes: tuple[int, ...]) -> Fraction:
    result = Fraction(1)
    p_correct = accuracy(hypothesis, "A")
    for outcome in outcomes:
        result *= p_correct if outcome == 1 else 1 - p_correct
    return result


def posterior_h_a(outcomes: tuple[int, ...]) -> Fraction:
    weights = {
        h: PRIOR[h] * data_likelihood(h, outcomes)
        for h in HYPOTHESES
    }
    return weights["H_A"] / sum(weights.values(), Fraction(0))


def posterior_predictive_accuracy(p_h_a: Fraction, action: str) -> Fraction:
    return (
        p_h_a * accuracy("H_A", action)
        + (1 - p_h_a) * accuracy("H_B", action)
    )


def chosen_action(outcomes: tuple[int, ...]) -> str:
    p_h_a = posterior_h_a(outcomes)
    score_a = posterior_predictive_accuracy(p_h_a, "A")
    score_b = posterior_predictive_accuracy(p_h_a, "B")
    return "A" if score_a > score_b else "B"


def evidence_probability(outcomes: tuple[int, ...]) -> Fraction:
    return sum(
        PRIOR[h] * data_likelihood(h, outcomes)
        for h in HYPOTHESES
    )


def run_all_sequences() -> list[dict[str, object]]:
    rows = []
    for outcomes in product((0, 1), repeat=CALIBRATION_ROUNDS):
        p_h_a = posterior_h_a(outcomes)
        action = chosen_action(outcomes)
        best_accuracy = posterior_predictive_accuracy(p_h_a, action)
        rows.append({
            "outcomes": outcomes,
            "probability": evidence_probability(outcomes),
            "posterior_H_A": p_h_a,
            "policy": action,
            "heldout_accuracy": best_accuracy,
        })
    assert sum((row["probability"] for row in rows), Fraction(0)) == 1
    return rows


def main() -> None:
    rows = run_all_sequences()
    for row in rows:
        print(
            "OUTCOMES", row["outcomes"],
            "P(data)=", row["probability"],
            "P(H_A|data)=", row["posterior_H_A"],
            "policy=", row["policy"],
            "heldout_accuracy=", row["heldout_accuracy"],
        )

    # Aggregation by number of calibration successes in A.
    expected_policies = {
        0: (Fraction(1, 17), "B"),
        1: (Fraction(3, 11), "B"),
        2: (Fraction(9, 13), "A"),
    }
    for successes, (posterior_expected, policy_expected) in expected_policies.items():
        matching = [
            row for row in rows if sum(row["outcomes"]) == successes
        ]
        assert all(row["posterior_H_A"] == posterior_expected for row in matching)
        assert all(row["policy"] == policy_expected for row in matching)

    adaptive_accuracy = sum(
        row["probability"] * row["heldout_accuracy"] for row in rows
    )
    fixed_b_accuracy = (
        PRIOR["H_A"] * accuracy("H_A", "B")
        + PRIOR["H_B"] * accuracy("H_B", "B")
    )
    assert adaptive_accuracy == Fraction(327, 400)
    assert fixed_b_accuracy == Fraction(3, 4)
    assert adaptive_accuracy > fixed_b_accuracy

    print("ADAPTIVE_POLICY:", {0: "B", 1: "B", 2: "A"})
    print("EXPECTED_HELDOUT_ACCURACY_ADAPTIVE:", adaptive_accuracy)
    print("EXPECTED_HELDOUT_ACCURACY_FIXED_B:", fixed_b_accuracy)
    print("EXPECTED_GAIN:", adaptive_accuracy - fixed_b_accuracy)
    print("ALL META-QUERY POLICY TESTS PASS")


if __name__ == "__main__":
    main()
