#!/usr/bin/env python3
"""Exact active query for detecting a missing parity interaction term.

Task family:
    f_(w1,w2,lam)(x1,x2)
      = w1*x1 XOR w2*x2 XOR lam*(x1*x2),
with (w1,w2,lam) uniform over 8 hypotheses.

Queries e1=(1,0), e2=(0,1) reveal w1,w2 but cannot reveal lam.
After those two observations, the posterior contains two functions that
disagree only at x=(1,1). An active learner queries that disagreement point,
identifies lam, and generalizes perfectly.

The script compares the Bayes accuracy before/after the third query, checks
that querying an uninformative point does not help, and computes the exact
incremental query-cost threshold.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product


BITS = (0, 1)
HYPOTHESES = tuple(product(BITS, repeat=3))
INPUTS = tuple(product(BITS, repeat=2))
E1 = (1, 0)
E2 = (0, 1)
INTERACTION = (1, 1)


def target(h, x):
    w1, w2, lam = h
    x1, x2 = x
    return (w1 * x1 + w2 * x2 + lam * x1 * x2) % 2


def posterior(queries, labels):
    return tuple(
        h for h in HYPOTHESES
        if all(target(h, x) == y for x, y in zip(queries, labels))
    )


def bayes_prediction(hypotheses, x):
    votes = sum(target(h, x) for h in hypotheses)
    if 2 * votes > len(hypotheses):
        return 1
    return 0


def average_accuracy(queries):
    correct = total = 0
    all_hypotheses = len(HYPOTHESES)
    for h in HYPOTHESES:
        labels = tuple(target(h, x) for x in queries)
        post = posterior(queries, labels)
        assert post
        for x in INPUTS:
            prediction = bayes_prediction(post, x)
            correct += int(prediction == target(h, x))
            total += 1
    assert total == all_hypotheses * len(INPUTS)
    return Fraction(correct, total)


def disagreement_points(hypotheses):
    return tuple(
        x for x in INPUTS
        if len({target(h, x) for h in hypotheses}) > 1
    )


def main():
    after_basis = (E1, E2)
    after_informative = (E1, E2, INTERACTION)
    after_uninformative = (E1, E2, (0, 0))

    acc_basis = average_accuracy(after_basis)
    acc_informative = average_accuracy(after_informative)
    acc_uninformative = average_accuracy(after_uninformative)

    assert acc_basis == Fraction(7, 8)
    assert acc_informative == 1
    assert acc_uninformative == Fraction(7, 8)

    # After querying e1,e2, any realised observation pair pins w1,w2
    # but leaves lambda free. The two posterior hypotheses disagree only at 11.
    sample_h = (1, 0, 0)
    sample_labels = tuple(target(sample_h, x) for x in after_basis)
    post = posterior(after_basis, sample_labels)
    assert len(post) == 2
    assert disagreement_points(post) == (INTERACTION,)

    third_query_value = acc_informative - acc_basis
    assert third_query_value == Fraction(1, 8)
    cost_worthwhile = Fraction(1, 16)
    cost_too_high = Fraction(1, 4)
    assert third_query_value - cost_worthwhile == Fraction(1, 16)
    assert third_query_value - cost_too_high == Fraction(-1, 8)

    print("HYPOTHESES:", HYPOTHESES)
    print("AFTER_E1_E2_POSTERIOR_EXAMPLE:", post)
    print("DISAGREEMENT_QUERY_POINTS:", disagreement_points(post))
    print("ACCURACY_AFTER_E1_E2:", acc_basis)
    print("ACCURACY_AFTER_E1_E2_AND_QUERY_11:", acc_informative)
    print("ACCURACY_AFTER_E1_E2_AND_QUERY_00:", acc_uninformative)
    print("INCREMENTAL_ACCURACY_VALUE_OF_QUERY_11:", third_query_value)
    print("NET_VALUE_AT_COST_1_16:", third_query_value - cost_worthwhile)
    print("NET_VALUE_AT_COST_1_4:", third_query_value - cost_too_high)
    print("ALL INTERACTION-DIAGNOSTIC QUERY TESTS PASS")


if __name__ == "__main__":
    main()
