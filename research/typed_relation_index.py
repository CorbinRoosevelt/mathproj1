"""Typed inverted-index candidate generation for relation discovery.

This prototype assumes typed features have already been extracted. It tests
candidate-generation cost/recall, not the quality of feature extraction or
the truth of any proposed relation.
"""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations


@dataclass(frozen=True)
class InformationItem:
    item_id: str
    lexical_terms: tuple[str, ...] = ()
    structural_features: tuple[tuple[str, str], ...] = ()

    def __post_init__(self):
        if not isinstance(self.item_id, str) or not self.item_id:
            raise ValueError("item_id must be a nonempty string")
        if any(not isinstance(term, str) or not term for term in self.lexical_terms):
            raise ValueError("lexical terms must be nonempty strings")
        if len(set(self.lexical_terms)) != len(self.lexical_terms):
            raise ValueError("lexical_terms must be unique")
        if len(set(self.structural_features)) != len(self.structural_features):
            raise ValueError("structural_features must be unique")
        if any(
            not isinstance(feature, tuple) or len(feature) != 2
            or not all(isinstance(part, str) and part for part in feature)
            for feature in self.structural_features
        ):
            raise ValueError("structural features must be nonempty (kind, value) pairs")
        if any(kind == "lexical" for kind, _ in self.structural_features):
            raise ValueError("'lexical' is a reserved feature namespace")


@dataclass(frozen=True)
class Candidate:
    item_a: str
    item_b: str
    score: F
    shared_features: tuple[tuple[str, str], ...]

    @property
    def pair(self):
        return (self.item_a, self.item_b)


def _validate_items(items):
    items = tuple(items)
    ids = [item.item_id for item in items]
    if len(ids) != len(set(ids)):
        raise ValueError("item_id values must be unique")
    return items


def build_postings(items):
    """Return typed feature -> sorted item IDs."""
    items = _validate_items(items)
    postings = defaultdict(set)
    for item in items:
        for term in item.lexical_terms:
            postings[("lexical", term)].add(item.item_id)
        for feature in item.structural_features:
            postings[feature].add(item.item_id)
    return {
        feature: tuple(sorted(item_ids))
        for feature, item_ids in sorted(postings.items())
    }


def generate_candidates(items, max_df=None, feature_kinds=None):
    """Generate and rank pairs from shared typed features.

    Each shared feature contributes inverse-document-frequency weight 1/df.
    max_df optionally excludes postings that are too common. This can reduce
    candidate volume but can also suppress genuine broad mechanisms.
    """
    if max_df is not None and (
        not isinstance(max_df, int) or isinstance(max_df, bool) or max_df < 2
    ):
        raise ValueError("max_df must be an integer of at least 2 or None")
    if isinstance(feature_kinds, str):
        raise ValueError("feature_kinds must be an iterable of kind names")
    if feature_kinds is not None:
        feature_kinds = frozenset(feature_kinds)
        if any(not isinstance(kind, str) or not kind for kind in feature_kinds):
            raise ValueError("feature kinds must be nonempty strings")

    postings = build_postings(items)
    scores = defaultdict(F)
    shared = defaultdict(list)

    for feature, item_ids in postings.items():
        kind, _ = feature
        df = len(item_ids)
        if df < 2:
            continue
        if feature_kinds is not None and kind not in feature_kinds:
            continue
        if max_df is not None and df > max_df:
            continue
        weight = F(1, df)
        for item_a, item_b in combinations(item_ids, 2):
            pair = (item_a, item_b)
            scores[pair] += weight
            shared[pair].append(feature)

    candidates = [
        Candidate(
            item_a=pair[0],
            item_b=pair[1],
            score=score,
            shared_features=tuple(sorted(shared[pair])),
        )
        for pair, score in scores.items()
    ]
    return tuple(sorted(candidates, key=lambda c: (-c.score, c.pair)))


def all_pairs(items):
    """Naive pairwise baseline."""
    items = _validate_items(items)
    ids = sorted(item.item_id for item in items)
    return tuple(combinations(ids, 2))


def evaluate_candidates(candidates, positive_pairs):
    """Exact precision/recall for a candidate set against planted relations."""
    candidate_pairs = {candidate.pair for candidate in candidates}
    positives = {tuple(sorted(pair)) for pair in positive_pairs}
    true_positives = candidate_pairs & positives
    precision = (
        F(len(true_positives), len(candidate_pairs))
        if candidate_pairs else F(0)
    )
    recall = (
        F(len(true_positives), len(positives))
        if positives else F(1)
    )
    return {
        "candidate_count": len(candidate_pairs),
        "positive_count": len(positives),
        "true_positive_count": len(true_positives),
        "precision": precision,
        "recall": recall,
    }
