from fractions import Fraction as F

H = 2
INITIAL = 0

# State x=0 is healthy; x=1 is degraded. State is persistent.
# Policy A: a cheap aggressive query gives zero immediate loss but degrades
# the shared environment irreversibly.
# Policy B: a cautious query preserves the state; it costs 2/5 while healthy,
# but incurs loss 1 if the environment was already degraded.

def step(policy, state):
    if policy == "A":
        loss = F(0) if state == 0 else F(1)
        next_state = 1
    elif policy == "B":
        loss = F(2, 5) if state == 0 else F(1)
        next_state = state
    else:
        raise ValueError(policy)
    return next_state, loss

def trajectory(policy, horizon=H):
    state = INITIAL
    losses = []
    states = [state]
    for _ in range(horizon):
        state, loss = step(policy, state)
        losses.append(loss)
        states.append(state)
    return states, losses, sum(losses, F(0))

A = trajectory("A")
B = trajectory("B")

# At the common initial state, one-step expected losses rank A above B.
one_step_A = step("A", INITIAL)[1]
one_step_B = step("B", INITIAL)[1]
assert one_step_A == 0 and one_step_B == F(2, 5)
assert one_step_A < one_step_B

# But over the full horizon, the ranking reverses.
assert A[2] == 1
assert B[2] == F(4, 5)
assert A[2] > B[2]

# A mixed deployment exposes path dependence: after A degrades the state,
# switching to B does not restore the original conditions.
state_after_A, loss_A1 = step("A", INITIAL)
state_after_B, loss_B2 = step("B", state_after_A)
assert state_after_A == 1
assert loss_B2 == 1
assert loss_A1 + loss_B2 == 1

# If B had been deployed from the initial state instead, its second loss
# would remain 2/5. This is the counterfactual-history mismatch.
state_B1, _ = step("B", INITIAL)
_, loss_B2_fresh = step("B", state_B1)
assert loss_B2_fresh == F(2, 5)


# Finite-horizon Bellman optimum over time-varying actions can be better
# than either fixed policy: preserve the state on round 1, then use A on
# the terminal round because post-horizon degradation has no cost.
V2 = {0: min(step("A", 0)[1], step("B", 0)[1]),
      1: min(step("A", 1)[1], step("B", 1)[1])}
Q1_A = step("A", 0)[1] + V2[step("A", 0)[0]]
Q1_B = step("B", 0)[1] + V2[step("B", 0)[0]]
V1 = min(Q1_A, Q1_B)
assert V2 == {0: F(0), 1: F(1)}
assert Q1_A == 1 and Q1_B == F(2, 5) and V1 == F(2, 5)


# A second exact model makes the policy-dependent observation kernels
# explicit. A has a one-use perfect sensor; B has a persistent 4/5-accurate
# sensor. Each round has a fresh fair hidden bit and query cost 1/20.
QUERY_COST = F(1, 20)

def expected_classification_error(policy, resource):
    if policy == "A":
        return F(0) if resource == 1 else F(1, 2)
    if policy == "B":
        return F(1, 5)
    raise ValueError(policy)

def sensor_step(policy, resource):
    loss = QUERY_COST + expected_classification_error(policy, resource)
    next_resource = 0 if policy == "A" else resource
    return next_resource, loss

def sensor_trajectory(sequence):
    resource = 1
    total = F(0)
    losses = []
    for policy in sequence:
        resource, loss = sensor_step(policy, resource)
        losses.append(loss)
        total += loss
    return losses, total

sensor_one_A = sensor_step("A", 1)[1]
sensor_one_B = sensor_step("B", 1)[1]
sensor_AA = sensor_trajectory(("A", "A"))
sensor_BB = sensor_trajectory(("B", "B"))
sensor_AB = sensor_trajectory(("A", "B"))
sensor_BA = sensor_trajectory(("B", "A"))
assert sensor_one_A == F(1, 20) and sensor_one_B == F(1, 4)
assert sensor_AA[1] == F(3, 5)
assert sensor_BB[1] == F(1, 2)
assert sensor_AB[1] == F(3, 10) and sensor_BA[1] == F(3, 10)


def enumerate_sensor_sequence(sequence):
    total = [F(0)]

    def outcomes(policy, resource, theta):
        if policy == "A" and resource == 1:
            return [(theta, F(1), 0)]
        if policy == "A":
            return [(0, F(1, 2), 0), (1, F(1, 2), 0)]
        if policy == "B":
            return [(theta, F(4, 5), resource),
                    (1 - theta, F(1, 5), resource)]
        raise ValueError(policy)

    def visit(t, resource, probability, loss, targets):
        if t == len(sequence):
            total[0] += probability * loss
            return
        policy = sequence[t]
        for observation, p_observation, next_resource in outcomes(
                policy, resource, targets[t]):
            round_loss = QUERY_COST + F(observation != targets[t])
            visit(t + 1, next_resource, probability * p_observation,
                  loss + round_loss, targets)

    for theta1 in (0, 1):
        for theta2 in (0, 1):
            visit(0, 1, F(1, 4), F(0), (theta1, theta2))
    return total[0]

assert enumerate_sensor_sequence(("A", "A")) == sensor_AA[1]
assert enumerate_sensor_sequence(("B", "B")) == sensor_BB[1]
assert enumerate_sensor_sequence(("A", "B")) == sensor_AB[1]
assert enumerate_sensor_sequence(("B", "A")) == sensor_BA[1]

V2_sensor = {
    0: min(sensor_step("A", 0)[1], sensor_step("B", 0)[1]),
    1: min(sensor_step("A", 1)[1], sensor_step("B", 1)[1]),
}
Q1_sensor_A = sensor_step("A", 1)[1] + V2_sensor[0]
Q1_sensor_B = sensor_step("B", 1)[1] + V2_sensor[1]
assert V2_sensor == {0: F(1, 4), 1: F(1, 20)}
assert Q1_sensor_A == F(3, 10) and Q1_sensor_B == F(3, 10)


print("enumerated sensor trajectory expectations:", [enumerate_sensor_sequence(s) for s in (("A", "A"), ("B", "B"), ("A", "B"), ("B", "A"))])
print("sensor Bellman terminal values and initial Qs:", V2_sensor, Q1_sensor_A, Q1_sensor_B)
print("one-use perfect sensor vs persistent noisy sensor:", sensor_one_A, sensor_one_B)
print("sensor fixed-A/fixed-B totals:", sensor_AA, sensor_BB)
print("sensor mixed A-B/B-A totals:", sensor_AB, sensor_BA)
print("Bellman terminal values:", V2)
print("first-step Q values (A, B), optimal value:", Q1_A, Q1_B, V1)
print("one-step loss at common initial state:", one_step_A, one_step_B)
print("always-A states/losses/total:", A)
print("always-B states/losses/total:", B)
print("switch A then B losses:", loss_A1, loss_B2)
print("B second loss after fresh B history:", loss_B2_fresh)
print("PASS: one-step arm-risk ranking reverses under persistent trajectory effects")
