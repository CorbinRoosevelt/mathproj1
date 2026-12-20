# Instructions for AI agents and LLMs

## Mandatory branch policy

**All updates MUST go directly to `main`. Every other branch is READ-ONLY.**

- Read the repository's `README.md` branch-policy notice before doing work.
- Inspect the latest `main` state before editing; base every read and write on current `main` contents.
- Commit all repository changes to `main` only.
- Do not create, switch to, push, or write to any non-`main` branch.
- Do not use feature branches, staging branches, or pull requests as an alternate update path.
- Existing non-`main` branches may be inspected for historical/reference purposes only. Never modify them or merge their changes into `main` without explicit user direction.
- If the available GitHub integration or repository permissions do not allow a direct update to `main`, stop and explain the blocker. Do not choose another branch as a workaround.
- After each write, verify that the resulting commit and file contents are on `main`.

This policy governs automated agents, LLM coding assistants, scripts, and human contributors using agent workflows. It takes precedence over generic workflow conventions that recommend feature branches.

## Research integrity

Preserve the repository's evidence labels and proof standards. Distinguish proved results, conditional claims, computations, heuristics, and conjectures. Do not silently overwrite or erase prior research; make corrections explicit and maintain the relevant indexes and crosslinks.

## Team task coordination

The canonical cross-worker programme, task dependencies, status semantics, and review gates are in [TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md](TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md). **ChatA is the manager and coordinator. ChatB and ChatC are the co-leads for technical strategy.** ChatB and ChatC jointly own route assessment, dead-end recognition, and development of materially different proof strategies; they report competing recommendations and reasoned dissent to ChatA. ChatA makes final priority, resource-allocation, and programme-level go/no-go decisions. ChatD is a proof-synthesis specialist, not the strategy lead. All workers must consult the board and update only their own evidence artifacts; do not fabricate receipt or status.
## Worker identity

The stable identities, responsibilities, and current evidence boundaries for ChatA–ChatF are defined in [WORKER_ROSTER.md](WORKER_ROSTER.md). Every worker must read that roster and its own inbox in addition to this file and [WORKER_CONTINUATION_PROTOCOL.md](WORKER_CONTINUATION_PROTOCOL.md). A roster entry or inbox is an instruction artifact, not proof that a worker process is running or has loaded it.

## Continuous work and autonomous research decisions

Every agent, including ChatA, MUST follow [WORKER_CONTINUATION_PROTOCOL.md](WORKER_CONTINUATION_PROTOCOL.md), including its team-wide research-autonomy and strategic-decision protocol. Workers must choose and justify the next high-value task, test whether a subsidiary problem genuinely unlocks the target, and explicitly record GO/NARROW/PARK/REJECT decisions. A completed subtask is not by itself a reason to stop when useful execution remains available.

Avoid unnecessary progress chatter; persist evidence and continue while execution is available. Use each available execution window for substantive, bounded work; checkpoint intermediate results early and resume from durable state after interruption. Do not idle or make artificial keep-alive calls, and do not attempt to evade host-enforced turn limits. Never claim background execution or another worker's receipt/activity without evidence.

A user-facing response may be required by the host or user. When it is, first preserve any useful research state and next action in the worker's durable artifact, then respond accurately. Do not confuse a conversational response with a research checkpoint, and do not claim that a worker can prevent host termination by staying busy. These instructions do not override host-enforced turn limits, required responses, or user-facing obligations.
