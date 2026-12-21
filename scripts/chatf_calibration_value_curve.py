#!/usr/bin/env python3
"""Exact calibration-value curve for a two-state hidden channel regime.

The one-calibration/one-exploitation model from chatf_calibrate_or_exploit_dp.py
is solved symbolically for every regime-flip probability rho in [0,1].

At prior p=P(H_A)=1/2, one A-calibration gives posteriors 3/5 after success
and 1/5 after failure. The hidden regime then flips with probability rho.
The exact optimal future exploitation value is
    3/4 + (9/200)*abs(1-2*rho).
Thus calibration is worthwhile iff cost c is below this information value.

All calculations are rational and exact.
"""

from __future__ import annotations

from fractions import Fraction


def accuracy(p: Fraction, action: str) -> Fraction:
    if action == "A":
        return Fraction(3, 5) + Fraction(3, 10) * p
    if action == "B":
        return Fraction(9, 10) - Fraction(3, 10) * p
    raise ValueError(action)


def best_exploit(p: Fraction) -> tuple[Fraction, str]:
    value_a = accuracy(p, "A")
    value_b = accuracy(p, "B")
    if value_a > value_b:
        return value_a, "A"
    if value_b > value_a:
        return value_b, "B"
    return value_a, "TIE"


def transition(p: Fraction, rho: Fraction) -> Fraction:
    return rho + (1 - 2 * rho) * p


def calibration_value(rho: Fraction) -> tuple[Fraction, Fraction, str, str]:
    prior = Fraction(1, 2)
    p_success = Fraction(3, 4)
    post_success = Fraction(3, 5)
    post_failure = Fraction(1, 5)

    p_next_success = transition(post_success, rho)
    p_next_failure = transition(post_failure, rho)
    value_success, action_success = best_exploit(p_next_success)
    value_failure, action_failure = best_exploit(p_next_failure)
    future = (
        p_success * value_success
        + (1 - p_success) * value_failure
    )
    immediate, _ = best_exploit(prior)
    return future, future - immediate, action_success, action_failure


def main() -> None:
    cost = Fraction(1, 40)
    print("COST_PER_CALIBRATION:", cost)
    print("RHO | P_AFTER_SUCCESS | P_AFTER_FAILURE | FUTURE_VALUE | VALUE_OF_INFO | ACTIONS | DECISION")
    for numerator in range(11):
        rho = Fraction(numerator, 10)
        p_s = transition(Fraction(3, 5), rho)
        p_f = transition(Fraction(1, 5), rho)
        future, value_info, action_s, action_f = calibration_value(rho)
        formula = Fraction(3, 4) + Fraction(9, 200) * abs(1 - 2 * rho)
        assert future == formula
        assert value_info == Fraction(9, 200) * abs(1 - 2 * rho)
        decision = "CALIBRATE" if value_info > cost else "EXPLOIT"
        print(rho, p_s, p_f, future, value_info,
              f"{action_s}/{action_f}", decision)

    # Persistence and deterministic alternation are equally informative.
    assert calibration_value(Fraction(0))[1] == Fraction(9, 200)
    assert calibration_value(Fraction(1))[1] == Fraction(9, 200)
    # At a 50% flip probability the calibration signal predicts nothing
    # about the next regime, so its value is exactly zero.
    assert calibration_value(Fraction(1, 2))[1] == 0
    assert calibration_value(Fraction(1, 4))[1] == Fraction(9, 400)
    assert calibration_value(Fraction(3, 4))[1] == Fraction(9, 400)
    print("EXACT_VALUE_FORMULA: 3/4 + (9/200)*abs(1-2*rho)")
    print("BREAK_EVEN_CALIBRATION_COST: (9/200)*abs(1-2*rho)")
    print("ALL CALIBRATION-CURVE TESTS PASS")


if __name__ == "__main__":
    main()
