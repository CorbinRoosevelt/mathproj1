"""Exact feature-extraction noise models for typed relation candidate generation.

The expected-count model assumes independent detections across endpoints and
channels. A separate function compares independent versus common item-level
dropout. These are analytical toy models, not empirical extractor estimates.
"""

from fractions import Fraction as F
from math import comb
from functools import reduce
from operator import mul


def _rates(values, name):
    values = tuple(F(value) for value in values)
    if not values:
        raise ValueError(f"{name} must contain at least one channel")
    if any(value < 0 or value > 1 for value in values):
        raise ValueError(f"{name} values must lie in [0,1]")
    return values


def _combine_pair_probabilities(rates, mode):
    pair_probabilities = tuple(rate * rate for rate in rates)
    if mode == "union":
        return 1 - reduce(mul, (1 - value for value in pair_probabilities), F(1))
    if mode == "intersection":
        return reduce(mul, pair_probabilities, F(1))
    raise ValueError("mode must be 'union' or 'intersection'")


def compare_dropout_dependence(detection_rate, dropout_rate, channels):
    """Compare independent versus item-level common dropout across channels."""
    p = F(detection_rate)
    c = F(dropout_rate)
    if not 0 <= p <= 1 or not 0 <= c <= 1:
        raise ValueError("detection and dropout rates must lie in [0,1]")
    if not isinstance(channels, int) or isinstance(channels, bool) or channels < 1:
        raise ValueError("channels must be an integer >= 1")

    one_channel = ((1 - c) * p) ** 2
    independent_dropout = 1 - (1 - one_channel) ** channels
    common_dropout = (1 - c) ** 2 * (1 - (1 - p ** 2) ** channels)
    return {
        "one_channel": one_channel,
        "independent_dropout_union": independent_dropout,
        "common_dropout_union": common_dropout,
    }


def expected_candidate_counts(
    n_items,
    n_positive_pairs,
    true_detection_rates,
    false_positive_rates,
    mode="union",
):
    """Expected TP/FP counts and ratio-of-expectations precision proxy.

    For a true pair, each channel detects its shared feature on each endpoint
    independently with probability p_j. For an unrelated pair, each endpoint
    receives a spurious shared feature with probability q_j. A pair is proposed
    if any channel matches (union) or all channels match (intersection).
    """
    if not isinstance(n_items, int) or isinstance(n_items, bool) or n_items < 2:
        raise ValueError("n_items must be an integer >= 2")
    total_pairs = comb(n_items, 2)
    if (
        not isinstance(n_positive_pairs, int)
        or isinstance(n_positive_pairs, bool)
        or not 0 <= n_positive_pairs <= total_pairs
    ):
        raise ValueError("n_positive_pairs must be an integer in [0, total pairs]")

    true_rates = _rates(true_detection_rates, "true_detection_rates")
    false_rates = _rates(false_positive_rates, "false_positive_rates")
    if len(true_rates) != len(false_rates):
        raise ValueError("true and false rate lists must have equal length")

    true_pair_probability = _combine_pair_probabilities(true_rates, mode)
    false_pair_probability = _combine_pair_probabilities(false_rates, mode)
    expected_true_positives = n_positive_pairs * true_pair_probability
    expected_false_positives = (
        total_pairs - n_positive_pairs
    ) * false_pair_probability
    total_expected_candidates = expected_true_positives + expected_false_positives
    ratio_of_expectations = (
        expected_true_positives / total_expected_candidates
        if total_expected_candidates else F(0)
    )

    return {
        "mode": mode,
        "total_pairs": total_pairs,
        "true_pair_candidate_probability": true_pair_probability,
        "false_pair_candidate_probability": false_pair_probability,
        "expected_true_positives": expected_true_positives,
        "expected_false_positives": expected_false_positives,
        "expected_candidate_count": total_expected_candidates,
        "ratio_of_expected_counts": ratio_of_expectations,
    }
