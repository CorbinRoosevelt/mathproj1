# Perfect cuboid project: standing instructions

Goal: decide whether a perfect cuboid exists. Only work that could settle **all cases at once** is worth doing.

## Start-of-run checklist (do this every run, before any work)
1. **Has this been tried already?** Search the literature (arXiv, journals, MathOverflow) and this repo's
   `docs/` (especially `docs/02_literature.md`) for the idea about to be pursued. Record the check, with its
   date in Idaho time (America/Boise), in `docs/02_literature.md`.
2. **Am I in an endless cycle?** Ask: does this step reduce infinitely many cases to finitely many, or
   does it only settle more individual cases? Case-by-case work (closing twist classes, orbits, fibers or
   shells one at a time, raising search bounds) is a **trap**: never-ending and fruitless. Do not do it.
   Single cases are worth computing only as experiments that test a conjectured *uniform* pattern.
3. **What is the uniform statement being aimed at?** Write it down before computing. If none exists,
   stop and look for one rather than computing.

## Conventions
- Develop on branch `ccr-92cf07cd-v02ct4`; commit and push work; no PRs unless asked.
- Report times in Idaho time (Boise, MST/MDT).
- Results and negative results go in `docs/` (numbered files).
