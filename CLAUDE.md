# Perfect cuboid project: standing instructions

Goal: decide whether a perfect cuboid exists. Only work that could settle **all cases at once** is worth doing.
Current state: `docs/20_status.md` (read it first). Research method: `docs/27_research_operating_system.md` (read it before choosing work).

## Before working on an idea (keep each answer to a line or two)
0. **Choose well.** Apply `docs/27`: identify the bottleneck, generate distinct mechanisms, and state what decision the task will change. Prefer the cheapest high-information test. Do not start substantial work without a stop condition.
1. **Known?** Check `docs/02_literature.md`, `docs/17_idea_ledger.md` and the literature. Record new checks,
   with the date in Idaho time, in docs/02.
2. **Uniform?** State the uniform statement aimed at. Case-by-case work (twist classes, fibers, orbits, search
   bounds) is a trap. Compute single cases only to test a uniform conjecture.
3. **Filter** (`docs/16`): F1 also true over other fields? F3 per-instance only? F5 needs structure X lacks?
   F8 size-blind? F9 uses a closed property as if open? Does it bound the twist primes (SC) from *above*?
   If the idea fails, write one ledger line and move on.
4. **Predict**, with a confidence, in a ledger row. For a search, compute the expected number of hits first.
5. **No leads left?** Change the tool, keep the target, or try something random that is new and not
   excluded by the filter.

## After
- Fill in the outcome. Write a retrospective **only if something was learned** (a wrong prediction, a new
  failure mode, a rule change).

## Principles (judgment, never metrics)
- **Optimize decisions, not activity.** A task should produce mathematical progress or materially improve the next research decision.
- **Cluster mechanisms.** Different parametrizations that preserve the same obstruction are one direction, not independent leads.
- **Pre-mortem and post-mortem.** Identify cheap falsifiers before work; record the reason for failure and reusable output afterward.
- **Search at theorem level.** Search the target, exact objects, needed theorem, equivalent formulations, and cited primary sources.
- **Reformulation vs reduction.** Ask whether the problem also implies A. If it does, A is only a
  reformulation, so say so.
- **Controls before claims.** Every structural claim needs an independent check.
- **Filter is a prior.** Occasionally push a killed idea one step further.
- **Depth and breadth.** Keep goal alignment in view: a conditional result does not decide existence.
- **Budget.** When resources are scarce, consolidate before exploring. Bookkeeping must stay smaller than
  the mathematics.

## Conventions
- Develop on branch `ccr-92cf07cd-v02ct4`; commit and push work; no PRs unless asked.
- Report times in Idaho time (Boise, MST/MDT).
- Results and negative results go in `docs/` (numbered files).
