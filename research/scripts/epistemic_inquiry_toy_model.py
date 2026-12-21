#!/usr/bin/env python3
"""Exact finite inquiry environment for search, linking, hypothesis generation,
dead-end recognition, and resource-aware method selection.

Standard-library only. Run:
    python research/scripts/epistemic_inquiry_toy_model.py

The environment is deliberately small and fully specified; it is a model
witness, not an empirical claim about human or machine learners.
"""
from fractions import Fraction
from itertools import product

TARGETS = tuple(product((0, 1), repeat=2))
PROBE_COST = Fraction(2, 5)       # 0.4
QUERY_COST = Fraction(1, 1)       # 1.0
RETRY_COST = Fraction(3, 10)      # 0.3
LINK_COST = Fraction(1, 10)       # 0.1
GENERATE_COST = Fraction(1, 10)   # 0.1
VERIFY_COST = Fraction(1, 5)      # 0.2


def finish_inquiry(facts, target, log, cost):
    """Integrate facts, generate the consistent hypothesis class, and verify."""
    assert set(facts) == {0, 1}
    parity = facts[0] ^ facts[1]
    log.append(("link", "bit0 XOR bit1", parity))
    cost += LINK_COST

    candidates = tuple(
        candidate for candidate in TARGETS
        if all(candidate[index] == value for index, value in facts.items())
    )
    log.append(("generate", candidates))
    cost += GENERATE_COST

    # Deterministic proposal rule; with both bits observed the class is a singleton.
    proposal = candidates[0]
    correct = proposal == target
    log.append(("verify", proposal, correct))
    cost += VERIFY_COST
    assert correct and len(candidates) == 1
    assert parity == (target[0] ^ target[1])
    return cost, log


def run_episode(policy, target, route_type):
    """Run one deterministic episode. route_type is 'temporary' or 'impossible'."""
    if target not in TARGETS or route_type not in ("temporary", "impossible"):
        raise ValueError("invalid task")
    facts = {}
    log = []
    cost = Fraction(0)

    if policy == "direct":
        # Fixed search: acquire both primitive facts directly.
        facts[0], facts[1] = target[0], target[1]
        log.extend((("query", 0, facts[0]), ("query", 1, facts[1])))
        cost += 2 * QUERY_COST

    elif policy in ("calibrated_probe", "retry_every_failure", "abandon_every_failure"):
        # Probe a route before satisfying its prerequisite. The feedback type matters:
        # BLOCKED means potentially useful after prerequisite; EXHAUSTED means no route.
        feedback = "BLOCKED" if route_type == "temporary" else "EXHAUSTED"
        log.append(("probe_route", feedback))
        cost += PROBE_COST

        facts[1] = target[1]
        log.append(("query", 1, facts[1]))
        cost += QUERY_COST

        if policy == "calibrated_probe":
            retry = feedback == "BLOCKED"
        elif policy == "retry_every_failure":
            retry = True
        else:
            retry = False

        if retry and route_type == "temporary":
            facts[0] = target[0]
            log.append(("retry_route", "SUCCESS", facts[0]))
            cost += RETRY_COST
        elif retry:
            # Retrying a route already identified as impossible wastes resources.
            log.append(("retry_route", "STILL_EXHAUSTED", None))
            cost += RETRY_COST
            facts[0] = target[0]
            log.append(("query", 0, facts[0]))
            cost += QUERY_COST
        else:
            facts[0] = target[0]
            log.append(("query", 0, facts[0]))
            cost += QUERY_COST

    else:
        raise ValueError("unknown policy")

    return finish_inquiry(facts, target, log, cost)


def expected_cost(policy, temporary_probability):
    """Exact expected cost under uniform targets and P(route=temporary)=p."""
    p = Fraction(temporary_probability)
    if not 0 <= p <= 1:
        raise ValueError("probability must lie in [0,1]")
    temporary_costs = [run_episode(policy, t, "temporary")[0] for t in TARGETS]
    impossible_costs = [run_episode(policy, t, "impossible")[0] for t in TARGETS]
    c_temp = sum(temporary_costs, Fraction(0)) / len(TARGETS)
    c_impossible = sum(impossible_costs, Fraction(0)) / len(TARGETS)
    return p * c_temp + (1 - p) * c_impossible


def posterior_mean_temporary(successes, failures):
    """Beta(1,1) posterior mean for route prevalence after observed tasks."""
    if successes < 0 or failures < 0:
        raise ValueError("counts must be nonnegative")
    return Fraction(successes + 1, successes + failures + 2)


def selected_meta_policy(successes, failures):
    """Choose the lower predicted-cost policy using the posterior mean."""
    p_hat = posterior_mean_temporary(successes, failures)
    return "calibrated_probe" if p_hat > Fraction(4, 7) else "direct"


def main():
    # Exhaustive correctness: every target and both route types.
    for target, route_type in product(TARGETS, ("temporary", "impossible")):
        for policy in ("direct", "calibrated_probe",
                       "retry_every_failure", "abandon_every_failure"):
            cost, log = run_episode(policy, target, route_type)
            assert cost >= 0
            assert any(event[0] == "link" for event in log)
            assert any(event[0] == "generate" for event in log)
            assert any(event[0] == "verify" and event[2] for event in log)

    # Exact policy costs.
    direct = expected_cost("direct", Fraction(1, 2))
    calibrated_half = expected_cost("calibrated_probe", Fraction(1, 2))
    retry_half = expected_cost("retry_every_failure", Fraction(1, 2))
    assert direct == Fraction(12, 5)              # 2.4
    assert calibrated_half == Fraction(49, 20)    # 2.45
    assert retry_half == Fraction(13, 5)          # 2.6

    # The calibrated probe costs 2.8 - 0.7p; direct search costs 2.4.
    for p in (Fraction(0), Fraction(1, 2), Fraction(4, 7), Fraction(1)):
        assert expected_cost("calibrated_probe", p) == Fraction(14, 5) - Fraction(7, 10) * p
    assert expected_cost("calibrated_probe", Fraction(4, 7)) == direct
    assert expected_cost("calibrated_probe", Fraction(1)) == Fraction(21, 10)

    # A learned method is distribution-sensitive: a posterior trained under p=1
    # selects probing, but if deployment shifts to p=0 that choice is worse than direct.
    assert selected_meta_policy(20, 0) == "calibrated_probe"
    assert expected_cost("calibrated_probe", 0) > expected_cost("direct", 0)
    assert selected_meta_policy(0, 20) == "direct"

    print("PASS: exhaustive deterministic episode checks")
    print("PASS: typed relation, singleton hypothesis generation, and verification")
    print("PASS: exact threshold p*=4/7")
    print("PASS: task-prior shift counterexample")
    for p in (Fraction(0), Fraction(1, 2), Fraction(4, 7), Fraction(1)):
        print(
            f"p={p}: direct={expected_cost('direct', p)}, "
            f"calibrated={expected_cost('calibrated_probe', p)}, "
            f"retry_all={expected_cost('retry_every_failure', p)}"
        )


if __name__ == "__main__":
    main()
