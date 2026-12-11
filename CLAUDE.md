# Perfect cuboid project: standing instructions

Goal: decide whether a perfect cuboid exists. Keep the global goal in view, but intermediate work is worthwhile when it has a credible path to the goal, tests an important uncertainty, or produces reusable mathematics.
Current state: `docs/20_status.md` (read it first). Research method: `docs/27_research_operating_system.md` (read it before choosing work).

## Before working on an idea (keep each answer to a line or two)
0. **Choose well.** Apply `docs/27`: identify the bottleneck, consider distinct mechanisms, and explain why the task is worthwhile. Prefer cheap high-information tests when available, but do not let short-term feedback crowd out deep work with credible upside. Set a review point, not an inflexible stop condition.
1. **Known?** Check `docs/02_literature.md`, `docs/17_idea_ledger.md` and the literature. Record new checks,
   with the date in Idaho time, in docs/02.
2. **Scope?** State whether the goal is global or deliberately local. Per-instance results are not a global solution, but can reveal structure, supply lemmas, falsify conjectures, or unlock a uniform theorem. Do not mistake a growing list of cases for a uniform argument.
3. **Filter** (`docs/16`): F1 also true over other fields? F3 per-instance only? F5 needs structure X lacks?
   F8 size-blind? F9 uses a closed property as if open? Does it bound the twist primes (SC) from *above*?
   If the idea fails, record the precise failure and reusable output. Redirect when the mechanism is genuinely blocked; do not discard a broader direction solely because one formulation failed.
4. **Predict**, with a confidence, in a ledger row. For a search, compute the expected number of hits first.
5. **No leads left?** Re-examine the target, assumptions, and bottleneck. Try a different mathematical lens or a deliberately exploratory idea; do not generate novelty for its own sake.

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

## Repository write policy

**Mandatory: write directly to `main` only. Every other branch is READ-ONLY.**

- Before working, read root `AGENTS.md` and the branch-policy notice in `README.md`.
- Inspect the latest `main` and base all edits on its current contents.
- Never create, switch to, write to, push, stage on, or merge from another branch.
- Do not use a feature/staging branch or pull request as a workaround.
- If direct writes to `main` are blocked, stop and report the blocker.
- Verify every resulting commit and file on `main`.

This policy overrides any older branch-specific instruction in this file or historical documentation.

## Conventions
- Report times in Idaho time (Boise, MST/MDT).
- Results and negative results go in `docs/` (numbered files).
