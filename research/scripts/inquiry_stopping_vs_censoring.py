#!/usr/bin/env python3
"""Exact audit: policy stopping versus outcome censoring."""
from fractions import Fraction as F


def independent_censoring_ipw():
    # Y~Bernoulli(1/2), C~Bernoulli(1/2) independent.
    # Observed indicator C and Y only when C=1.
    p_y1 = F(1, 2)
    g = F(1, 2)
    observed_y1_mass = p_y1 * g
    observed_y0_mass = (1 - p_y1) * g
    estimate = observed_y1_mass / g
    assert observed_y0_mass / g == 1 - p_y1
    return estimate


def informative_censoring_worlds():
    # World 1: Y prevalence 1/2; observation probability 1/2 for either Y.
    w1 = {
        ("observed", 1): F(1, 4),
        ("observed", 0): F(1, 4),
        ("missing", None): F(1, 2),
    }
    # World 2: Y prevalence 1/4; observation depends on Y.
    # P(C=1,Y=1)=1/4*1=1/4; P(C=1,Y=0)=3/4*1/3=1/4.
    w2 = {
        ("observed", 1): F(1, 4),
        ("observed", 0): F(1, 4),
        ("missing", None): F(1, 2),
    }
    mean1, mean2 = F(1, 2), F(1, 4)
    assert w1 == w2
    assert mean1 != mean2
    return w1, mean1, mean2


def policy_stopping_law():
    # The policy chooses STOP with probability 1/3 and QUERY with probability 2/3.
    # STOP is an observed action, not an unobserved reward.
    p_stop = F(1, 3)
    p_query = F(2, 3)
    assert p_stop + p_query == 1
    return {"STOP": p_stop, "QUERY": p_query}


def main():
    assert independent_censoring_ipw() == F(1, 2)
    observed, mean1, mean2 = informative_censoring_worlds()
    assert observed[("observed", 1)] == F(1, 4)
    assert observed[("observed", 0)] == F(1, 4)
    assert observed[("missing", None)] == F(1, 2)
    assert mean1 == F(1, 2) and mean2 == F(1, 4)
    stopping = policy_stopping_law()
    assert stopping == {"STOP": F(1, 3), "QUERY": F(2, 3)}
    print("PASS: known independent-censoring weights recover outcome mean")
    print("PASS: informative unlogged censoring gives observationally identical worlds")
    print("PASS: deliberate STOP is represented as an observed policy action")
    print(f"independent-censoring recovered mean={independent_censoring_ipw()}")
    print(f"same observed law, distinct latent means={mean1} vs {mean2}")
    print(f"logged stopping action law={stopping}")


if __name__ == "__main__":
    main()
