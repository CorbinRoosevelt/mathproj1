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
4. **Have I missed a pattern in recent searches?** Look back over the recent searches, computations and
   literature checks for patterns you may have missed. They may be new leads, or they may show that a
   direction is a dead end (see `docs/14_patterns_and_dead_ends.md` for the known barriers). Record
   anything found.
5. **No valid leads left?** Then attempt something that is (1) **random**, (2) **not found in the
   literature** (check, and record the check as in step 1) and (3) **not obviously a dead end** (check it
   against the barriers in `docs/14`). It may work, or it may reveal a new type of dead end; either outcome
   clarifies what the problem is about. Record the result, including any new barrier, in `docs/14`.
6. **Pre-flight filter (before computing anything).** Run the idea through the six kill tests in
   `docs/16_failure_modes_filter.md` (F1 other-field test, F2 near-miss data, F3 per-instance finiteness,
   F4 re-encoding, F5 missing structure on X, F6 special locus). If it fails F1, F3 or F5, do not compute;
   record it in one line and pick another. When an idea dies anyway, ask which failure mode it was. If it
   was none of F1–F6, add the new mode to docs/16. Before using a search as a probe, compute its expected
   number of hits under a random model; if that is ≪ 1, a null result is uninformative, so do not run it.

## Conventions
- Develop on branch `ccr-92cf07cd-v02ct4`; commit and push work; no PRs unless asked.
- Report times in Idaho time (Boise, MST/MDT).
- Results and negative results go in `docs/` (numbered files).
