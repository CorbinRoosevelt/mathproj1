#!/usr/bin/env python3
"""Losslessness and alias-coverage audit for the 2026-12-10 M consolidation.

Run from any directory:
    python audit_m_theorem_consolidation.py

This checks registry/archive integrity and source-reference preservation. It
does not re-prove mathematical statements.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CURRENT = ROOT / "research" / "claims.json"
ORIGINAL = ROOT / "archive" / "M_CLAIMS_PRECONSOLIDATION_2026-12-10.json"
FIRST_PASS = ROOT / "archive" / "M_THEOREM_FAMILIES_PRESECOND_CONSOLIDATION_2026-12-10.json"
SECOND_PASS = ROOT / "archive" / "M_THEOREM_FAMILIES_PRETHIRD_CONSOLIDATION_2026-12-10.json"


def mclaims(registry: dict) -> list[dict]:
    return [c for c in registry["claims"] if c["id"].startswith("M-")]


def check_exact_cover(expected: set[str], observed: list[str], label: str) -> None:
    duplicates = sorted({x for x in observed if observed.count(x) > 1})
    missing = sorted(expected - set(observed))
    unknown = sorted(set(observed) - expected)
    assert not duplicates, f"{label}: duplicate aliases {duplicates}"
    assert not missing, f"{label}: missing aliases {missing}"
    assert not unknown, f"{label}: unknown aliases {unknown}"
    assert len(observed) == len(expected), f"{label}: alias count mismatch"


def main() -> None:
    current = json.loads(CURRENT.read_text(encoding="utf-8"))
    original = json.loads(ORIGINAL.read_text(encoding="utf-8"))
    first = json.loads(FIRST_PASS.read_text(encoding="utf-8"))
    second = json.loads(SECOND_PASS.read_text(encoding="utf-8"))

    active = mclaims(current)
    first_families = mclaims(first["registry"])
    second_families = mclaims(second["registry"])
    original_components = mclaims(original["registry"])

    assert len(active) == 7, f"expected 7 active families, got {len(active)}"
    assert len(first_families) == 12, (
        f"expected 12 first-pass families, got {len(first_families)}"
    )
    assert len(second_families) == 8, (
        f"expected 8 second-pass families, got {len(second_families)}"
    )
    assert len(original_components) == 54, (
        f"expected 54 original components, got {len(original_components)}"
    )

    check_exact_cover(
        {c["id"] for c in second_families},
        [x for c in active for x in c.get("legacy_component_ids", [])],
        "active-to-second-pass",
    )
    check_exact_cover(
        {c["id"] for c in first_families},
        [x for c in second_families for x in c.get("legacy_component_ids", [])],
        "second-to-first-pass",
    )
    check_exact_cover(
        {c["id"] for c in original_components},
        [x for c in first_families for x in c.get("legacy_component_ids", [])],
        "first-pass-to-original",
    )

    # The flattened original IDs on active claims must also cover each original
    # component exactly once, independently of the intermediate alias chain.
    check_exact_cover(
        {c["id"] for c in original_components},
        [x for c in active for x in c.get("component_claim_ids", [])],
        "active-to-original-flat",
    )

    active_sources = {
        path for family in active for path in family.get("source_files", [])
    }
    original_sources = {
        path for component in original_components
        for path in component.get("source_files", [])
    }
    missing_sources = sorted(original_sources - active_sources)
    assert not missing_sources, (
        "original supporting-file references not carried forward: "
        f"{missing_sources}"
    )

    print("M-theorem consolidation audit: PASS")
    print("active theorem families: 7")
    print("intermediate families: 8 + 12")
    print("original component claims: 54")
    print("all alias layers are exact covers; source references are preserved")
    print("This metadata audit does not check mathematical proofs.")


if __name__ == "__main__":
    main()
