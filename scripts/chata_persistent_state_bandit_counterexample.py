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

print("one-step loss at common initial state:", one_step_A, one_step_B)
print("always-A states/losses/total:", A)
print("always-B states/losses/total:", B)
print("switch A then B losses:", loss_A1, loss_B2)
print("B second loss after fresh B history:", loss_B2_fresh)
print("PASS: one-step arm-risk ranking reverses under persistent trajectory effects")
