#!/usr/bin/env python3
"""Exact finite-horizon stateful inquiry: pathwise change of measure."""
from fractions import Fraction as F


HORIZON = 3


def behavior_action_prob(state, action):
    p_one = F(1, 3) if state == 0 else F(2, 3)
    return p_one if action == 1 else 1 - p_one


def target_action_prob(state, action):
    chosen = 1 if state == 0 else 0
    return F(1) if action == chosen else F(0)


def observation_prob(state, action, observation):
    # A common environment kernel, independent of which policy selected action.
    p_one = F(1, 4) if (state + action) % 2 == 0 else F(3, 4)
    return p_one if observation == 1 else 1 - p_one


def trajectory_reward(path):
    # Normalized cumulative number of positive query actions.
    return F(sum(step[1] for step in path), HORIZON)


def enumerate_paths(policy, state=0, depth=0, prob=F(1), path=()):
    if depth == HORIZON:
        yield path, state, prob
        return
    for action in (0, 1):
        pa = (
            behavior_action_prob(state, action)
            if policy == "behavior"
            else target_action_prob(state, action)
        )
        if pa == 0:
            continue
        for observation in (0, 1):
            po = observation_prob(state, action, observation)
            next_state = (state + action + observation) % 2
            step = (state, action, observation, next_state)
            yield from enumerate_paths(
                policy, next_state, depth + 1, prob * pa * po, path + (step,)
            )


def policy_value(policy):
    return sum(
        (prob * trajectory_reward(path)
         for path, state, prob in enumerate_paths(policy)),
        F(0),
    )


def weighted_behavior_value():
    total = F(0)
    for path, terminal_state, pb in enumerate_paths("behavior"):
        ratio = F(1)
        for state, action, observation, _ in path:
            pi = target_action_prob(state, action)
            b = behavior_action_prob(state, action)
            if pi == 0:
                ratio = F(0)
                break
            ratio *= pi / b
        total += pb * ratio * trajectory_reward(path)
    return total


def main():
    behavior_mass = sum((p for _, _, p in enumerate_paths("behavior")), F(0))
    target_mass = sum((p for _, _, p in enumerate_paths("target")), F(0))
    assert behavior_mass == target_mass == 1

    target = policy_value("target")
    weighted = weighted_behavior_value()
    assert weighted == target

    # Every target action has positive behavior probability at its reached state.
    for state in (0, 1):
        target_action = 1 if state == 0 else 0
        assert behavior_action_prob(state, target_action) > 0

    # If behavior removes action 1 at state 0, target-relevant histories lose support.
    zero_support_behavior_prob = F(0)  # modified b_1(A_1=1)=0
    assert target_action_prob(0, 1) == 1 and zero_support_behavior_prob == 0
    print("PASS: behavior and target path laws normalize")
    print("PASS: three-step stateful sequential weighting identity")
    print("PASS: target-action positivity on reached states")
    print(f"target policy value={target}")
    print(f"weighted behavior estimate in expectation={weighted}")


if __name__ == "__main__":
    main()
