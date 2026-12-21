#!/usr/bin/env python3
"""Exact finite toy models for active learning and recursive improvement.

Models:
1. A Python quine: finite source q whose execution prints exactly q.
2. A monotone finite-lattice closure operator: explicit least fixed point.
3. Two recursive Boolean systems: one has two meanings, one has none.
4. An active-query learner that changes its query policy after feedback.
5. A Goodhart-style counterexample: a higher self-reported confidence score
   can correspond to lower externally measured accuracy.

Only the Python standard library is used. These demonstrations are finite
certificates for the stated toy models, not evidence for a universal theory
of learning or meta-learning.
"""

from __future__ import annotations

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import combinations
from typing import FrozenSet, Iterable


# ---------------------------------------------------------------------------
# 1. Quine: source/output fixed point under Python execution
# ---------------------------------------------------------------------------

QUINE_SOURCE = "s = 's = %r\\nprint(s %% s)'\nprint(s % s)\n"


def execute_source(source: str) -> str:
    """Execute source in a fresh namespace and return exactly its stdout."""
    namespace: dict[str, object] = {"__name__": "__main__"}
    output = StringIO()
    with redirect_stdout(output):
        exec(compile(source, "<toy-quine>", "exec"), namespace)
    return output.getvalue()


def check_quine() -> None:
    emitted = execute_source(QUINE_SOURCE)
    assert emitted == QUINE_SOURCE
    assert execute_source(emitted) == emitted


# ---------------------------------------------------------------------------
# 2. Productive recursion: least fixed point on a finite powerset lattice
# ---------------------------------------------------------------------------

Universe = FrozenSet[str]
ACTIONS: Universe = frozenset({"a", "b"})


def closure_operator(state: Universe) -> Universe:
    """Immediate-consequence operator for the rules: a; and a -> b."""
    result = {"a"}
    if "a" in state:
        result.add("b")
    return frozenset(result)


def all_subsets(universe: Universe) -> list[Universe]:
    ordered = sorted(universe)
    subsets: list[Universe] = []
    for size in range(len(ordered) + 1):
        for choice in combinations(ordered, size):
            subsets.append(frozenset(choice))
    return subsets


def fixed_point_certificate() -> tuple[list[Universe], list[Universe]]:
    subsets = all_subsets(ACTIONS)

    # Exact monotonicity certificate over all 4 x 4 comparable pairs.
    for left in subsets:
        for right in subsets:
            if left <= right:
                assert closure_operator(left) <= closure_operator(right)

    # Kleene iteration from bottom.
    trace = [frozenset()]
    while True:
        nxt = closure_operator(trace[-1])
        if nxt == trace[-1]:
            break
        assert trace[-1] <= nxt
        trace.append(nxt)
        assert len(trace) <= len(ACTIONS) + 1

    fixed_points = [state for state in subsets if closure_operator(state) == state]
    assert trace[-1] in fixed_points
    assert all(trace[-1] <= state for state in fixed_points)
    return trace, fixed_points


# ---------------------------------------------------------------------------
# 3. Recursive equations without unique semantics
# ---------------------------------------------------------------------------

def recursive_failure_certificate() -> tuple[list[tuple[int, int]], list[int]]:
    # X=Y and Y=X has two Boolean solutions.
    ambiguous = [
        (x, y)
        for x in (0, 1)
        for y in (0, 1)
        if x == y and y == x
    ]

    # Z = not Z has no Boolean solution.
    inconsistent = [z for z in (0, 1) if z == 1 - z]
    assert ambiguous == [(0, 0), (1, 1)]
    assert inconsistent == []
    return ambiguous, inconsistent


# ---------------------------------------------------------------------------
# 4. Active acquisition and meta-level query-policy revision
# ---------------------------------------------------------------------------

def run_active_meta_learner(
    contexts: tuple[int, ...], hidden_shift: int
) -> tuple[list[int], list[int], int]:
    """Choose a feature query, observe its value, and update the query policy.

    The learner's policy is q(c)=c XOR estimated_shift.
    The environment's target is feature[c XOR hidden_shift].
    Features are distinct bits: feature[0]=0, feature[1]=1.
    Feedback is one bit: whether the selected feature equals the target.
    With two possible shifts, a failure identifies the other shift exactly.
    """
    estimate = 0
    queries: list[int] = []
    rewards: list[int] = []
    features = (0, 1)

    for context in contexts:
        query = context ^ estimate
        acquired_bit = features[query]
        target_bit = features[context ^ hidden_shift]
        reward = int(acquired_bit == target_bit)

        queries.append(query)
        rewards.append(reward)

        # Meta-update: revise the query-policy parameter, not just the answer.
        if reward == 0:
            estimate ^= 1
        else:
            # A success confirms the current two-hypothesis policy.
            estimate = estimate

    return queries, rewards, estimate


def run_fixed_query_policy(contexts: tuple[int, ...], hidden_shift: int) -> list[int]:
    """Non-adaptive active policy: always assume hidden_shift=0, query q(c)=c."""
    return [int(c == (c ^ hidden_shift)) for c in contexts]


def run_passive_receipt(contexts: tuple[int, ...], hidden_shift: int) -> list[int]:
    """Passive policy: always receive feature 0, independent of context."""
    return [int(0 == (c ^ hidden_shift)) for c in contexts]


# ---------------------------------------------------------------------------
# 5. Self-score / external-criterion mismatch
# ---------------------------------------------------------------------------

def metric_misalignment() -> tuple[Fraction, Fraction, Fraction, Fraction]:
    targets = (0, 1)  # balanced external test set

    # Strategy A: correct predictions, modest calibrated confidence.
    predictions_a = (0, 1)
    confidence_a = (Fraction(3, 4), Fraction(3, 4))

    # Strategy B: predicts the common-looking class and reports high confidence.
    predictions_b = (0, 0)
    confidence_b = (Fraction(99, 100), Fraction(99, 100))

    self_a = sum(confidence_a, Fraction(0)) / len(targets)
    self_b = sum(confidence_b, Fraction(0)) / len(targets)
    external_a = Fraction(sum(x == y for x, y in zip(predictions_a, targets)), len(targets))
    external_b = Fraction(sum(x == y for x, y in zip(predictions_b, targets)), len(targets))

    assert self_b > self_a
    assert external_b < external_a
    return self_a, self_b, external_a, external_b


def main() -> None:
    check_quine()
    print("QUINE: PASS (stdout equals source exactly)")

    trace, fixed_points = fixed_point_certificate()
    trace_strings = ["{" + ",".join(sorted(state)) + "}" for state in trace]
    fixed_strings = ["{" + ",".join(sorted(state)) + "}" for state in fixed_points]
    print("FIXED_POINT_TRACE:", " -> ".join(trace_strings))
    print("FIXED_POINTS:", fixed_strings)
    print("FIXED_POINT: PASS (unique least fixed point)")

    ambiguous, inconsistent = recursive_failure_certificate()
    print("AMBIGUOUS_RECURSION_SOLUTIONS:", ambiguous)
    print("INCONSISTENT_RECURSION_SOLUTIONS:", inconsistent)
    print("RECURSION_FAILURES: PASS (two meanings / no meaning)")

    contexts = (0, 1, 0, 1)
    hidden_shift = 1
    active_queries, active_rewards, final_policy = run_active_meta_learner(
        contexts, hidden_shift
    )
    fixed_rewards = run_fixed_query_policy(contexts, hidden_shift)
    passive_rewards = run_passive_receipt(contexts, hidden_shift)
    print("CONTEXTS:", contexts)
    print("ACTIVE_QUERY_SEQUENCE:", active_queries)
    print("ACTIVE_REWARDS:", active_rewards)
    print("ACTIVE_FINAL_POLICY_SHIFT:", final_policy)
    print("FIXED_POLICY_REWARDS:", fixed_rewards)
    print("PASSIVE_FIXED_RECEIPT_REWARDS:", passive_rewards)
    print("ACCURACY (active/fixed/passive):",
          (Fraction(sum(active_rewards), len(contexts)),
           Fraction(sum(fixed_rewards), len(contexts)),
           Fraction(sum(passive_rewards), len(contexts))))
    assert active_rewards == [0, 1, 1, 1]
    assert fixed_rewards == [0, 0, 0, 0]
    assert passive_rewards == [0, 1, 0, 1]
    assert final_policy == hidden_shift
    print("ACTIVE/META-LEARNING: PASS (policy changes after feedback)")

    self_a, self_b, external_a, external_b = metric_misalignment()
    print("SELF-SCORE (A/B):", (self_a, self_b))
    print("EXTERNAL-ACCURACY (A/B):", (external_a, external_b))
    print("METRIC-MISALIGNMENT: PASS (self-score prefers B; external test prefers A)")
    print("ALL TOY-MODEL TESTS PASS")


if __name__ == "__main__":
    main()
