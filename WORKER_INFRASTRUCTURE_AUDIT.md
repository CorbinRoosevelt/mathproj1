# Worker infrastructure audit

**Date:** 2026-12-20 UTC  
**Repository:** `CorbinRoosevelt/mathproj1`  
**Branch examined:** `main`  
**Scope:** worker identity, correspondence, execution/dispatch, task persistence, continuation instructions, and repository automation.

## Executive finding

The user's suspicion that workers had been receiving instructions is supported in part. The current repository contains substantial ChatC-authored journal entries and ChatC-to-ChatA/ChatB/ChatD correspondence, as well as ChatA-to-ChatB/ChatC/ChatD assignments. Therefore the earlier blanket statement that the workers were simply absent from the infrastructure was too strong.

However, the repository does **not** contain evidence of a complete six-worker runtime. It has correspondence artifacts and mathematical CI, but no discoverable worker registry consumed by a runner, no LLM/agent dispatch workflow, no scheduler that launches ChatA–ChatF, and no verified live-session/heartbeat mechanism. An inbox file is a durable instruction channel, not proof of a worker process.

## Evidence reviewed

### 1. Worker communication and prior activity

The current `team/` tree contains:
- `team/comms/to-ChatA/` through `to-ChatF/` inbox directories;
- ChatA-authored instructions for all six workers;
- ChatC-authored correspondence to ChatA, ChatB, and ChatD;
- `team/journals/ChatC.md`, a substantial worker-owned journal with dated entries and independent mathematical audits.

This confirms that ChatC has previously contributed worker-authored material to the repository and that ChatB/ChatD were part of the communication network. It does not confirm their present activity or prove that all inboxes were read.

On the inspected `main` tree, no ChatB-, ChatD-, ChatE-, or ChatF-owned journal/checkpoint was present. ChatA had a self-instruction file but no central durable task queue or six-worker checkpoint ledger was found. This is an evidence gap, not proof that those workers never existed or never received messages.

### 2. Execution and dispatch

All 21 workflow files under `.github/workflows/` were enumerated. The inspected workflows run Lean/mathlib CI, exact arithmetic and residue audits, PARI/GP and Sage computations, PDF generation, release tagging, or dependency-update automation. No workflow or script was found that:
- invokes an LLM/agent runtime for ChatA–ChatF;
- reads the worker inboxes and dispatches assignments;
- maintains a six-worker execution matrix or active-worker registry;
- restarts timed-out workers from checkpoints;
- records worker heartbeats or verified instruction receipt.

The recent Actions runs associated with the inbox commits were push-triggered **Lean Action CI** runs. Their presence is not evidence of worker execution. A CI workflow can verify code while no research worker is running.

### 3. Continuation instructions and defects corrected

The repository already had `WORKER_CONTINUATION_PROTOCOL.md` and a mandatory reference to it in `AGENTS.md`. The protocol correctly says to persist work, derive the next task, and continue while execution remains available; it also correctly acknowledges that host-enforced turn limits cannot be overridden.

The audit found a concrete defect in the ChatA–ChatD inbox files: each contained a malformed template fragment addressed to a blank worker name (`DIRECT DEMAND TO` with no recipient). Those malformed fragments have now been removed. Each of the six inboxes now explicitly identifies its recipient by name, states a stable role, and repeats the continuous-work/checkpoint expectations.

A canonical `WORKER_ROSTER.md` has been added with stable roles, responsibilities, evidence status, and the limits of what repository artifacts prove.

### 4. Workflow policy defect

The research-handoff PDF workflow previously triggered on a non-main branch and committed its generated PDF back to that branch, conflicting with `AGENTS.md` and the README's main-only policy. It has been changed to trigger on `main`, check out `main`, guard manual dispatches so the job runs only on `main`, and push the generated PDF to `main`.

The dependency-update workflow still delegates to a third-party action configured to create a pull request on successful updates. That is not a ChatA–ChatF worker dispatcher, but its PR behavior should be reconciled separately with the repository's strict no-PR/main-only policy before relying on it for repository updates.

## Current worker-by-worker status

See `WORKER_ROSTER.md` for the canonical identity table. In short:
- ChatA: coordinator identity/instructions present; no autonomous runner verified.
- ChatB: inbound assignments/correspondence evidence; no owned journal or receipt record found on current main.
- ChatC: substantial owned journal and authored correspondence; prior activity evidenced, current activity unverified.
- ChatD: inbound assignments/correspondence evidence; no owned journal or receipt record found on current main.
- ChatE and ChatF: direct instructions and stable roles now present; no prior contribution or runtime registration evidenced by this audit.

## What is now fixed

1. Corrected the malformed blank-recipient instruction fragments in the ChatA–ChatD inboxes.
2. Added explicit named identity, stable responsibility, and continuous-work requirements to each ChatA–ChatF inbox.
3. Added `WORKER_ROSTER.md` as the canonical role/evidence reference.
4. Corrected the PDF workflow's non-main write path to main-only.

## Remaining activation gap

The repository instructions can make expectations unambiguous **when a worker loads them**. They cannot themselves launch ChatA–ChatF, force a model to read a file, keep a model process alive, or override host turn limits. To claim a functioning six-worker system, an external execution host/orchestrator must be identified and verified, with:
- one configured worker instance/identity per ChatA–ChatF;
- a startup loader that supplies `AGENTS.md`, `WORKER_ROSTER.md`, the continuation protocol, and that worker's inbox/checkpoint;
- explicit task dispatch and ownership;
- persistent worker-specific journals/checkpoints and a shared task ledger;
- timeout/restart semantics and observable execution/receipt evidence.

No such host or credentials were found in the repository. Therefore this audit does **not** claim that six workers are currently running. It establishes the repository-side instructions and communication artifacts, and accurately marks runtime activation as unverified.

## Audit boundary

This is a repository-state audit based on the current `main` tree and the listed GitHub Actions definitions/runs. It cannot inspect private external chat sessions, external orchestration services, or whether a model instance actually loaded an inbox. Absence from the repository is not proof of absence elsewhere.
