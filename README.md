# mathproj: perfect cuboid investigations

Computational and written work on whether a perfect cuboid exists (integer edges, face
diagonals and space diagonal). The question remains **open**; nothing here settles it.

- `docs/00_prior_findings.md`: handoff summary from an earlier research chat (unverified).
- `docs/01_verification_report.md`: independent re-check of those findings. **Start here for foundational verification.**
- `docs/30_research_handoff.md`: **fresh-session handoff**; read this first for the current map, distinctions between the two genus-five curves, evidence levels, and prioritized next tasks. `docs/research_handoff.pdf` is the rendered copy.
- `docs/20_status.md`: current mathematical state and global bottlenecks.
- `docs/01_verification_report.md`: foundational funnel and independent verification report.
- `docs/26_finite_length_routes.md`: detailed genus-five and master-fiber calculations, finite-length routes, corrections, and open gaps.
- `docs/27_research_operating_system.md`: standing research protocol.
- `docs/28_route_map.md` and `docs/02_literature.md`: literature/prior-art map.
- `docs/29_quarter_triangle_external_audit.md`: congruent-number, quarter-triangle, and external Lean audit.
- `docs/16_failure_modes_filter.md` and `docs/17_idea_ledger.md`: known failure mechanisms and research history.
- `cuboid/`: Python library (arithmetic in Q(i) and its completions, local solvability,
  Fermat layer, level-2 descent, mirror certificate).
- `scripts/run_funnel.py`: full twist-class funnel; `results/funnel60.json` is its record
  for c_j <= 60 (about 15 minutes).
- `scripts/level8_centralizer.py`: exhaustive check of the level-8 step of the non-isogeny theorem.
- `scripts/kummer8_symbolic.py`, `scripts/degree_one_curves.py`: symbolic checks.
- `tests/`: `test_local.py` (local solver vs brute force), `test_points_consistency.py`
  (every small point vs every layer).

Requirements: PARI/GP + cypari2, eclib (`mwrank`), SymPy. Run with `PYTHONPATH=.`.
The Lean/Mathlib project scaffold (`Mathproj/`) is unchanged.
