#!/usr/bin/env python3
"""Exact audit of selection bias in policy-dependent inquiry sampling."""
from fractions import Fraction as F


def weighted_prevalence(weights, prevalences):
    return sum((w * p for w, p in zip(weights, prevalences)), F(0))


def selected_prevalence(weights, prevalences, selection_rates):
    selected_mass = sum((w * s for w, s in zip(weights, selection_rates)), F(0))
    selected_temporary = sum(
        (w * s * p for w, s, p in zip(weights, selection_rates, prevalences)),
        F(0),
    )
    return selected_temporary / selected_mass


def direct_cost():
    return F(12, 5)


def probe_cost(p):
    return F(14, 5) - F(7, 10) * p


def choose_global_policy(p_hat):
    return "probe" if p_hat > F(4, 7) else "direct"


def main():
    # Two equally common observable strata with very different route prevalence.
    weights = (F(1, 2), F(1, 2))
    prevalences = (F(9, 10), F(1, 10))  # P(T|A), P(T|B)
    selection_rates = (F(9, 10), F(1, 10))  # probe A far more often than B

    population_p = weighted_prevalence(weights, prevalences)
    observed_p = selected_prevalence(weights, prevalences, selection_rates)
    assert population_p == F(1, 2)
    assert observed_p == F(41, 50)
    assert observed_p > F(4, 7) > population_p

    # A pooled estimate from selected observations selects global probing,
    # but that policy is worse than direct search on the actual population.
    assert choose_global_policy(observed_p) == "probe"
    assert probe_cost(population_p) == F(49, 20)
    assert probe_cost(population_p) > direct_cost()

    # If stratum X is observed and its conditional prevalence is estimated,
    # the task-conditional policy probes A and searches directly in B.
    stratified_cost = weights[0] * probe_cost(prevalences[0]) + weights[1] * direct_cost()
    assert stratified_cost == F(457, 200)
    assert stratified_cost < direct_cost() < probe_cost(population_p)

    # Positivity boundary: if B is never sampled, selected observations contain
    # no information about P(T|B); population prevalence is not identified.
    no_b_selection = (F(1), F(0))
    assert selected_prevalence(weights, prevalences, no_b_selection) == prevalences[0]
    alternative_prevalences = (prevalences[0], F(99, 100))
    assert selected_prevalence(weights, alternative_prevalences, no_b_selection) == prevalences[0]
    assert weighted_prevalence(weights, alternative_prevalences) != population_p

    print("PASS: exact population/selected prevalence distinction")
    print("PASS: pooled selected-sample estimate reverses global policy choice")
    print("PASS: observed-stratum conditional policy improves expected cost")
    print("PASS: zero-probability selection violates positivity and hides a stratum")
    print(f"population prevalence={population_p}; selected prevalence={observed_p}")
    print(f"naive global probe cost on population={probe_cost(population_p)}")
    print(f"direct global cost={direct_cost()}; stratified policy cost={stratified_cost}")


if __name__ == "__main__":
    main()
