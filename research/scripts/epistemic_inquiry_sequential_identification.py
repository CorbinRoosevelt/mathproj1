#!/usr/bin/env python3
"""Exact sequential inquiry audit: selection, positivity, and randomized exploration.

This finite model separates the task population, the policy-selected sample,
and the counterfactual value of alternative inquiry policies.
"""
from fractions import Fraction as F
from itertools import product


STRATA = ("A", "B")
P_X = {"A": F(1, 2), "B": F(1, 2)}
P_TEMP = {"A": F(9, 10), "B": F(1, 10)}
PROPENSITY = {"A": F(9, 10), "B": F(1, 10)}
DIRECT = F(12, 5)


def population_prevalence():
    return sum(P_X[x] * P_TEMP[x] for x in STRATA)


def selected_prevalence():
    numerator = sum(
        P_X[x] * PROPENSITY[x] * P_TEMP[x] for x in STRATA
    )
    denominator = sum(P_X[x] * PROPENSITY[x] for x in STRATA)
    return numerator / denominator


def observed_law():
    """Exact joint mass of (stratum, selected, temporary-route indicator)."""
    law = {}
    for x in STRATA:
        e = PROPENSITY[x]
        p = P_TEMP[x]
        law[(x, 1, 1)] = P_X[x] * e * p
        law[(x, 1, 0)] = P_X[x] * e * (1 - p)
        law[(x, 0, None)] = P_X[x] * (1 - e)
    assert sum(law.values(), F(0)) == 1
    return law


def horvitz_thompson_prevalence():
    """E[ I(probe)*T/e(X) ], exactly under the randomized design."""
    law = observed_law()
    estimate = F(0)
    for (x, selected, outcome), mass in law.items():
        if selected:
            estimate += mass * F(outcome, 1) / PROPENSITY[x]
    return estimate


def conditional_prevalence(x):
    """Identified from probed observations in stratum x when e(x)>0."""
    if PROPENSITY[x] == 0:
        raise ZeroDivisionError("positivity fails in this stratum")
    return P_TEMP[x]


def probe_cost(p):
    return F(14, 5) - F(7, 10) * p


def optimal_stratified_policy_cost():
    total = F(0)
    choices = {}
    for x in STRATA:
        p = conditional_prevalence(x)
        choices[x] = "probe" if p > F(4, 7) else "direct"
        total += P_X[x] * (probe_cost(p) if choices[x] == "probe" else DIRECT)
    return total, choices


def positivity_failure_demo():
    no_b = {"A": F(1), "B": F(0)}
    selected_mass = sum(P_X[x] * no_b[x] for x in STRATA)
    selected_temp = sum(P_X[x] * no_b[x] * P_TEMP[x] for x in STRATA)
    observed = selected_temp / selected_mass
    alternative = {"A": F(9, 10), "B": F(99, 100)}
    alternative_population = sum(P_X[x] * alternative[x] for x in STRATA)
    assert observed == F(9, 10)
    assert alternative_population == F(189, 200)
    assert population_prevalence() == F(1, 2)
    return observed, alternative_population


def main():
    p_pop = population_prevalence()
    p_selected = selected_prevalence()
    assert p_pop == F(1, 2)
    assert p_selected == F(41, 50)
    assert p_selected != p_pop

    # The exact randomized propensity-weighted expectation recovers the
    # population prevalence even though selection is strongly unequal.
    assert horvitz_thompson_prevalence() == p_pop

    # Conditional estimates recover each stratum's route rate and support
    # a better task-conditional policy than either pooled global action.
    assert conditional_prevalence("A") == F(9, 10)
    assert conditional_prevalence("B") == F(1, 10)
    stratified_cost, choices = optimal_stratified_policy_cost()
    assert choices == {"A": "probe", "B": "direct"}
    assert stratified_cost == F(457, 200)
    assert stratified_cost < DIRECT

    # If B is never probed, observed data cannot distinguish two B prevalences.
    observed, alternative_population = positivity_failure_demo()
    assert observed == F(9, 10)
    assert alternative_population != p_pop

    print("PASS: population and selected-observation laws are distinct")
    print("PASS: known-propensity weighting recovers population prevalence in expectation")
    print("PASS: conditional estimates identify stratum-specific method choice")
    print("PASS: zero-propensity stratum is not identified")
    print(f"population prevalence={p_pop}; selected prevalence={p_selected}")
    print(f"HT expected prevalence={horvitz_thompson_prevalence()}")
    print(f"stratified policy={choices}; expected cost={stratified_cost}")
    print(f"zero-overlap observed A prevalence={observed}; alternative population={alternative_population}")


if __name__ == "__main__":
    main()
