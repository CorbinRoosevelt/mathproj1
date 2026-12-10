#!/usr/bin/env python3
"""Losslessness and alias-coverage audit for the 2026-12-10 M-theorem consolidation.

Run from any directory:
    python audit_m_theorem_consolidation.py

This checks registry/archive integrity and source-file preservation. It does not
re-prove any mathematical theorem.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLAIMS = ROOT / "research" / "claims.json"
ARCHIVE = ROOT / "archive" / "M_CLAIMS_PRECONSOLIDATION_2026-12-10.json"


def main() -> None:
    current = json.loads(CLAIMS.read_text(encoding="utf-8"))
    archived = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    active = [c for c in current["claims"] if c["id"].startswith("M-")]
    legacy = [
        c for c in archived["registry"]["claims"]
        if c["id"].startswith("M-")
    ]

    aliases = [
        old_id
        for family in active
        for old_id in family.get("legacy_component_ids", [])
    ]
    expected = {c["id"] for c in legacy}
    observed = set(aliases)
    duplicates = sorted({x for x in aliases if aliases.count(x) > 1})
    missing = sorted(expected - observed)
    unknown = sorted(observed - expected)

    assert len(active) == 12, f"expected 12 active M families, got {len(active)}"
    assert len(legacy) == 54, f"expected 54 archived M components, got {len(legacy)}"
    assert not missing, f"unassigned legacy IDs: {missing}"
    assert not unknown, f"unknown legacy aliases: {unknown}"
    assert not duplicates, f"duplicate legacy aliases: {duplicates}"
    assert len(aliases) == len(expected), "alias map is not a bijection"

    # Every old supporting file must remain named by at least one active family.
    active_sources = {
        path
        for family in active
        for path in family.get("source_files", [])
    }
    legacy_sources = {
        path
        for component in legacy
        for path in component.get("source_files", [])
    }
    missing_sources = sorted(legacy_sources - active_sources)
    assert not missing_sources, (
        "legacy source files not carried into active family references: "
        f"{missing_sources}"
    )

    # Confirm the original pre-consolidation registry is retained as a full object.
    assert "claims" in archived["registry"]
    assert archived.get("original_claims_sha"), "missing original registry SHA"

    print("M-theorem consolidation audit: PASS")
    print(f"active theorem families: {len(active)}")
    print(f"archived component claims: {len(legacy)}")
    print(f"legacy aliases covered exactly once: {len(aliases)}")
    print(f"distinct supporting files retained in active references: {len(legacy_sources)}")
    print("No mathematical proof is rechecked by this metadata audit.")


if __name__ == "__main__":
    main()
