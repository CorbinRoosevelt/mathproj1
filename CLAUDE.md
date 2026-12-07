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
4. **Have I missed a pattern in recent searches?** Read the latest retrospective and the mode tally in
   `docs/17_idea_ledger.md`, not just memory. Look for repeated failure modes, repeated *kinds* of idea and
   wrong predictions. They may be new leads, or they may show that a direction is a dead end (barriers:
   `docs/14`; filter: `docs/16`). Record anything found.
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
   Final question for every idea: **does it say anything about the support of the twist class c (statement SC,
   docs/18)?** Every unconditional finiteness method needs SC, so an idea silent on SC cannot settle the problem.

7. **Ledger first.** Before computing, add a row to `docs/17_idea_ledger.md` with the filter verdicts and
   a **prediction with confidence**. Fill in the outcome afterwards.
8. **Stall trigger.** If the last 3 ledger rows all died by an *existing* mode, do not generate another
   idea of the same kind. Change the kind of work: study the region the filter leaves alive (docs/16), or
   sharpen the filter itself.

## End-of-run retrospective (do this every run, before the final commit)
Write a short retrospective in `docs/17_idea_ledger.md`:
- the tally of failure modes for this run's rows;
- every prediction that was wrong, and why;
- whether any idea could have been killed earlier, and which test would have done it;
- **one concrete change** to this file, docs/16 or the ledger rules, or an explicit
  "no change, because ...".
This step is what makes the process improve without outside reminders. Do not skip it.

## Balance principles (judgment, not metrics: never optimise a count or a score)
- **Reformulation vs reduction.** For any "reduction" A of the problem, ask whether the problem also
  implies A. If it does, A is a reformulation; say so and do not count it as progress.
- **The filter is a prior, not a gate.** Now and then, push a filter-killed idea one step further to
  check whether the filter was wrong. A filter that is never wrong is too strict.
- **Depth and breadth.** Mix sustained work on the best target with a small budget for new kinds of
  idea. Periodically question the framing itself (is B the right model? is the target true?).
- **Change the tool, keep the target.** When a line stalls, ask which auxiliary choice (cover, model,
  coordinates) caused it before abandoning the target. Build on what was done; do not re-walk its dead end.
- **Controls before claims.** A structural claim needs a control or an independent check before it is
  recorded as fact.
- **Process serves the mathematics.** Keep ledger rows and retrospectives short. If the bookkeeping
  grows faster than the mathematics, cut it.

## Conventions
- Develop on branch `ccr-92cf07cd-v02ct4`; commit and push work; no PRs unless asked.
- Report times in Idaho time (Boise, MST/MDT).
- Results and negative results go in `docs/` (numbered files).
