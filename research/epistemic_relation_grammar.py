"""Finite relation grammar with provenance-aware bounded verification."""
from dataclasses import dataclass
from typing import Optional


RELATIONS = ("XOR", "EQUAL", "IMPLIES", "AND")


@dataclass(frozen=True)
class PairEvidence:
    left: int
    right: int
    provenance: str
    status: str = "OBSERVED"  # OBSERVED or CENSORED

    def __post_init__(self):
        if self.left not in (0, 1) or self.right not in (0, 1):
            raise ValueError("relation evidence must be binary")
        if not self.provenance:
            raise ValueError("provenance is required")
        if self.status not in ("OBSERVED", "CENSORED"):
            raise ValueError("invalid evidence status")


def relation_value(name: str, left: int, right: int) -> bool:
    if name == "XOR":
        return bool(left ^ right)
    if name == "EQUAL":
        return left == right
    if name == "IMPLIES":
        return (not bool(left)) or bool(right)
    if name == "AND":
        return bool(left and right)
    raise ValueError(f"unknown relation schema: {name}")


def verify_relation(name: str, evidence, declared_complete: bool):
    """Return CONFIRMED, COUNTEREXAMPLE, or UNRESOLVED.

    CONFIRMED is only relative to a declared finite verification domain.
    It is not a claim of universal truth outside that domain.
    """
    if name not in RELATIONS:
        raise ValueError("relation must belong to the finite grammar")
    observed = []
    censored = []
    for item in evidence:
        if item.status == "CENSORED":
            censored.append(item)
            continue
        observed.append(item)
        if not relation_value(name, item.left, item.right):
            return {
                "status": "COUNTEREXAMPLE",
                "relation": name,
                "counterexample": (item.left, item.right),
                "provenance": item.provenance,
            }
    if not observed and not censored:
        return {
            "status": "UNRESOLVED",
            "relation": name,
            "reason": "no verification evidence",
            "declared_complete": declared_complete,
        }
    if censored or not declared_complete:
        return {
            "status": "UNRESOLVED",
            "relation": name,
            "observed_count": len(observed),
            "censored_provenance": tuple(item.provenance for item in censored),
            "declared_complete": declared_complete,
        }
    return {
        "status": "CONFIRMED",
        "relation": name,
        "checked_count": len(observed),
        "provenance": tuple(item.provenance for item in observed),
        "scope": "declared finite verification domain only",
    }
