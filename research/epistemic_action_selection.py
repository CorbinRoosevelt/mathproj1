"""Exact finite counterexample: information gain is not decision value."""

from fractions import Fraction as F
from itertools import product

STATES = tuple(product((0, 1), range(4)))
COST_A = F(1, 5)      # reveals the decision-relevant bit theta
COST_B = F(1, 100)    # reveals the independent nuisance variable z


def optimal_guess_value(states):
    if not states:
        raise ValueError("empty state set")
    p_one = F(sum(theta for theta, _ in states), len(states))
    return max(p_one, 1 - p_one)


def query_partition_value(states, coordinate):
    outcomes = sorted({state[coordinate] for state in states})
    total = F(0)
    for outcome in outcomes:
        cell = tuple(state for state in states if state[coordinate] == outcome)
        total += F(len(cell), len(states)) * optimal_guess_value(cell)
    return total


def information_bits(coordinate):
    outcomes = {state[coordinate] for state in STATES}
    count = len(outcomes)
    if count == 0 or count & (count - 1):
        raise ValueError("this exact bit-count helper requires a power-of-two outcome count")
    return count.bit_length() - 1


def evaluate():
    baseline = optimal_guess_value(STATES)
    value_a = query_partition_value(STATES, 0)
    value_b = query_partition_value(STATES, 1)
    gross_a = value_a - baseline
    gross_b = value_b - baseline
    net_a = gross_a - COST_A
    net_b = gross_b - COST_B
    result = {
        "baseline_decision_value": baseline,
        "query_A_information_bits": information_bits(0),
        "query_B_information_bits": information_bits(1),
        "query_A_post_query_value": value_a,
        "query_B_post_query_value": value_b,
        "query_A_gross_decision_gain": gross_a,
        "query_B_gross_decision_gain": gross_b,
        "query_A_net_value": net_a,
        "query_B_net_value": net_b,
    }
    assert result["query_B_information_bits"] > result["query_A_information_bits"]
    assert gross_a == F(1, 2) and gross_b == 0
    assert net_a == F(3, 10) and net_b == -F(1, 100)
    assert net_a > net_b
    return result


if __name__ == "__main__":
    for key, value in evaluate().items():
        print(f"{key}={value}")
