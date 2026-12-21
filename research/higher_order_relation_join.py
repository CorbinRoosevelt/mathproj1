"""Indexed higher-order relation composition with provenance.

The composition grammar is supplied. This module tests efficient joins over
typed relation roles; it does not learn the grammar or validate external truth.
"""

from collections import defaultdict
from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class RelationFact:
    subject: str
    predicate: str
    object: str
    provenance: str

    def __post_init__(self):
        if any(
            not isinstance(value, str) or not value
            for value in (self.subject, self.predicate, self.object, self.provenance)
        ):
            raise ValueError("fact fields must be nonempty strings")


@dataclass(frozen=True)
class DerivedRelation:
    subject: str
    predicate: str
    object: str
    premises: tuple[RelationFact, ...]

    @property
    def claim(self):
        return (self.subject, self.predicate, self.object)


@dataclass(frozen=True)
class CompositionResult:
    candidates: tuple[DerivedRelation, ...]
    pair_checks: int
    index_lookups: int


def _ordered_facts(facts):
    return tuple(sorted(
        facts,
        key=lambda f: (f.subject, f.predicate, f.object, f.provenance),
    ))


def _validate_rules(rules: Mapping):
    normalized = {}
    for key, result_predicate in rules.items():
        if (
            not isinstance(key, tuple) or len(key) != 2
            or any(not isinstance(part, str) or not part for part in key)
            or not isinstance(result_predicate, str) or not result_predicate
        ):
            raise ValueError("rules must map pairs of nonempty predicates to a predicate")
        normalized[key] = result_predicate
    return normalized


def indexed_compositions(facts, rules):
    """Join facts by first.object == second.subject and apply composition rules."""
    facts = _ordered_facts(facts)
    rules = _validate_rules(rules)
    by_subject = defaultdict(list)
    for fact in facts:
        by_subject[fact.subject].append(fact)

    candidates = []
    pair_checks = 0
    for first in facts:
        compatible = by_subject.get(first.object, ())
        for second in compatible:
            pair_checks += 1
            result_predicate = rules.get((first.predicate, second.predicate))
            if result_predicate is not None:
                candidates.append(DerivedRelation(
                    subject=first.subject,
                    predicate=result_predicate,
                    object=second.object,
                    premises=(first, second),
                ))
    candidates.sort(key=lambda c: (
        c.subject, c.predicate, c.object,
        tuple((f.subject, f.predicate, f.object, f.provenance) for f in c.premises),
    ))
    return CompositionResult(tuple(candidates), pair_checks, len(facts))


def naive_compositions(facts, rules):
    """All ordered fact-pair baseline for the same composition grammar."""
    facts = _ordered_facts(facts)
    rules = _validate_rules(rules)
    candidates = []
    pair_checks = 0
    for first in facts:
        for second in facts:
            pair_checks += 1
            if first.object != second.subject:
                continue
            result_predicate = rules.get((first.predicate, second.predicate))
            if result_predicate is not None:
                candidates.append(DerivedRelation(
                    subject=first.subject,
                    predicate=result_predicate,
                    object=second.object,
                    premises=(first, second),
                ))
    candidates.sort(key=lambda c: (
        c.subject, c.predicate, c.object,
        tuple((f.subject, f.predicate, f.object, f.provenance) for f in c.premises),
    ))
    return CompositionResult(tuple(candidates), pair_checks, 0)
