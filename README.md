# mathproj: perfect cuboid investigations

Computational and written work on whether a perfect cuboid exists (integer edges, face
diagonals and space diagonal). The question remains **open**; nothing here settles it.

- `docs/00_prior_findings.md`: handoff summary from an earlier research chat (unverified).
- `docs/01_verification_report.md`: independent re-check of those findings. **Start here for foundational verification.**
- `docs/20_status.md`: current mathematical state and bottlenecks.
- `docs/27_research_operating_system.md`: standing protocol for selecting, testing, auditing, and improving research directions.
- `docs/16_failure_modes_filter.md` and `docs/17_idea_ledger.md`: known failure modes and the prediction/outcome feedback loop.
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
