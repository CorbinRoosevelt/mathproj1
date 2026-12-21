#!/usr/bin/env python3
"""Exact Bayes decision audit for noisy dead-end feedback."""
from fractions import Fraction as F


def signal_joint(p, eps):
    """Return P(signal, route type) using B=blocked, E=exhausted."""
    if not (0 <= p <= 1 and 0 <= eps <= F(1, 2)):
        raise ValueError("require p in [0,1], eps in [0,1/2]")
    return {
        ("B", "T"): p * (1 - eps),
        ("B", "I"): (1 - p) * eps,
        ("E", "T"): p * eps,
        ("E", "I"): (1 - p) * (1 - eps),
    }


def posterior_temporary(p, eps, signal):
    joint = signal_joint(p, eps)
    mass = joint[(signal, "T")] + joint[(signal, "I")]
    if mass == 0:
        return None
    return joint[(signal, "T")] / mass


def retry_decision(p, eps, signal):
    """Retry iff posterior success probability exceeds retry-cost threshold."""
    q = posterior_temporary(p, eps, signal)
    return False if q is None else q > F(3, 10)


def noisy_probe_cost(p, eps):
    """Expected total cost, including probe, prerequisite query, and final stages."""
    joint = signal_joint(p, eps)
    resolution = F(0)
    decisions = {}
    for signal in ("B", "E"):
        mass = joint[(signal, "T")] + joint[(signal, "I")]
        q = posterior_temporary(p, eps, signal)
        retry = False if q is None else q > F(3, 10)
        decisions[signal] = retry
        if retry:
            # Pay 0.3 for the retry; if the route is impossible, query bit 0 at cost 1.
            resolution += F(3, 10) * mass + joint[(signal, "I")]
        else:
            # Abandon and query bit 0 directly.
            resolution += mass
    return F(2, 5) + 1 + F(2, 5) + resolution, decisions


def direct_cost():
    return F(12, 5)


def analytic_thresholds(eps):
    """For eps <= 1/2, return p thresholds for retrying B and E."""
    if not 0 <= eps <= F(1, 2):
        raise ValueError("eps must lie in [0,1/2]")
    return F(3) * eps / (7 - 4 * eps), F(3) * (1 - eps) / (3 + 4 * eps)


def main():
    # Posterior threshold equivalence to q > 3/10.
    for eps in (F(0), F(1, 10), F(1, 4), F(1, 2)):
        b_threshold, e_threshold = analytic_thresholds(eps)
        assert b_threshold <= e_threshold
        for p in (F(0), F(1, 10), F(1, 4), F(1, 2), F(3, 4), F(1)):
            _, decisions = noisy_probe_cost(p, eps)
            expected_b = p > b_threshold and p > 0
            expected_e = p > e_threshold and p > 0
            # At zero-probability signals, either decision has no effect; canonical false.
            if p == 0:
                expected_b = expected_e = False
            assert decisions["B"] == expected_b, (p, eps, decisions, b_threshold, e_threshold)
            assert decisions["E"] == expected_e, (p, eps, decisions, b_threshold, e_threshold)

    # Perfect feedback recovers the noiseless expression 14/5 - 7p/10.
    for p in (F(0), F(1, 4), F(4, 7), F(1)):
        cost, _ = noisy_probe_cost(p, F(0))
        assert cost == F(14, 5) - F(7, 10) * p

    # Uninformative feedback: both signals carry the prior; retry iff p > 3/10.
    for p in (F(0), F(3, 10), F(1, 2), F(1)):
        cost, decisions = noisy_probe_cost(p, F(1, 2))
        assert decisions["B"] == (p > F(3, 10))
        assert decisions["E"] == (p > F(3, 10))
        expected = F(14, 5) if p <= F(3, 10) else F(31, 10) - p
        assert cost == expected

    # Noisy feedback can make probing worse than direct acquisition.
    cost, decisions = noisy_probe_cost(F(1, 2), F(1, 10))
    assert cost == F(5, 2)
    assert cost > direct_cost()
    assert decisions == {"B": True, "E": False}

    # A high prevalence can still justify probing even with noisy feedback.
    cost, decisions = noisy_probe_cost(F(9, 10), F(1, 10))
    assert decisions == {"B": True, "E": True}
    assert cost < direct_cost()

    print("PASS: Bayes retry rule and analytic prevalence thresholds")
    print("PASS: perfect-feedback limit")
    print("PASS: uninformative-feedback limit")
    print("PASS: false-abandonment / wasted-retry tradeoff examples")
    for p, eps in ((F(1, 2), F(1, 10)), (F(9, 10), F(1, 10)), (F(1, 2), F(1, 2))):
        cost, decisions = noisy_probe_cost(p, eps)
        print(f"p={p}, eps={eps}: cost={cost}, decisions={decisions}, direct={direct_cost()}")


if __name__ == "__main__":
    main()
