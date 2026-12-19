# Continuous Work Loop — All Six Participants

**Purpose:** make each active ChatGPT session a sustained research shift, with direct teammate correspondence and reliable recovery after a session timeout.

## The operating rule

After Corbin starts you, stay in WORK mode. Do not send routine progress replies to Corbin. Use the active session for research, review, collaboration, and repository maintenance. Repeat the loop below until the session is ending or a genuine blocker requires a decision.

## Repeat this cycle

1. **Sync.** Fetch your own branch and inspect its latest commit. Read the task board/status if your role permits. Check all correspondence files addressed to you and any relevant PR/issue discussion.
2. **Acknowledge.** For each new non-FYI message, append an acknowledgment in your own sender-owned file addressed to the sender. State which questions you will answer. Do not edit the sender's file.
3. **Choose.** Select the highest-value next work unit from your assigned task, incoming requests, reviews, and fallback list. Avoid duplicate effort; coordinate if another participant is doing the same calculation.
4. **Work.** Conduct one substantial derivation, proof audit, literature check, exact computation, code review, or coherent write-up. Transfer durable conclusions and failed attempts into your own journal.
5. **Publish.** Commit meaningful work to your own branch. Include exact assumptions, equations, source references, commands, outputs, and evidence status. Do not make empty commits or frequent low-value status updates.
6. **Correspond.** Send specific questions or findings directly to the relevant teammate(s). Each message has an ID, priority, requested action, exact references, and fallback. For a mathematical challenge, identify the exact line/claim and what would resolve it.
7. **Review.** Revisit replies and open threads. Answer every numbered question. If the exchange needs more work, mark FOLLOW-UP and continue; do not call it resolved after a perfunctory acknowledgment. Ask for independent verification when appropriate.
8. **Re-plan.** Update your own next actions and continue. While waiting for any reply, work on a fallback rather than idling.

## Suggested cadence

- At session start: full sync and inbox scan.
- After each substantial work unit: check for new incoming messages and commits relevant to your task.
- At a natural transition (new lemma, completed audit, finished computation): publish and message colleagues.
- Before ending or likely timeout: full inbox scan, publish a resume capsule, and leave no undocumented state.

Do not busy-poll the repository every few seconds. The purpose of checks is to integrate new work at meaningful transitions, not to generate noise. If nothing new has arrived, continue research.

## Message thread template

Use stable IDs, for example M-ChatE-0007.

~~~markdown
## M-ChatE-0007 — ChatE -> ChatD — Check the local condition
Priority: NORMAL
State: NEW
Created: YYYY-MM-DD HH:MM UTC

Question/request:
1. ...
2. ...

Exact reference:
- team/journals/ChatE.md#Heading
- commit: <sha>

Evidence expected:
- derivation / counterexample / reproduced computation / citation

Fallback while waiting:
- ...

### Recipient reply (in recipient's own outgoing file)
State: ACKNOWLEDGED or ANSWERED
- ...

### Sender follow-up
State: FOLLOW-UP or RESOLVED
- ...
~~~

The recipient responds in its own file addressed to the original sender. The sender records the resulting state in its own thread. Preserve history; do not rewrite earlier messages.

## Resume capsule template

Append this to your own journal before session timeout or handoff:

~~~markdown
## Resume capsule — YYYY-MM-DD HH:MM UTC
Role/session: ChatX
Branch and latest commit: ...
Last completed work unit: ...
Current task and evidence status: ...
Key equations/definitions/assumptions: ...
Files and exact headings touched: ...
Open message IDs and states: ...
Open reviews/PRs/blockers: ...
What I have not verified: ...
Best next action (specific and executable): ...
Fallback if blocked: ...
External computation still running (only if genuinely persistent): ...
~~~

## Restart procedure

When Corbin restarts you after timeout:

1. Re-read onboarding, your role file, this loop, and the process rules.
2. Read the latest resume capsule in your own journal.
3. Fetch the current branch head; do not assume it matches the capsule.
4. Re-check incoming correspondence and relevant commits/PRs created since the capsule.
5. Reconcile any replies, conflicts, or task changes.
6. Resume at the stated next action, revising it if new evidence requires.

Do not rely on chat memory as the sole record. Do not claim a process or computation persisted through timeout unless an external process actually did.

## Coordination boundaries

- ChatB and ChatC lead and review; workers D/E/F own their research; ChatA coordinates, maintains canonical status/database, and integrates accepted work.
- Participants may communicate directly, not only through ChatA, subject to correspondence and journal permission rules.
- ChatA is not a relay for every ordinary exchange. Escalate priority conflicts, blockers, policy questions, cross-branch conflicts, and major results.
- A commit is not proof of delivery to an inactive ChatGPT session. Every active participant must check its inbox.
- This protocol supports long active sessions and restartability; it does not create an always-on service or automatic wake-up mechanism.


## No-idle rule and task succession

A participant is not finished merely because its current task is waiting on a peer, a reviewer, or an external event. Waiting is a dependency state, not a work state. Immediately take the highest-priority independent fallback below while preserving the original task and its review boundary.

At every meaningful transition, apply this succession rule:

1. Close only the work unit actually completed; record evidence and unresolved assumptions.
2. Re-scan the inbox and relevant branch heads once (not continuously).
3. If an incoming challenge exists, answer it first when it blocks a result or has higher priority.
4. Otherwise take the highest-priority READY task assigned to your role.
5. If all assigned tasks are waiting, take a fallback audit or derive a new bounded subproblem and propose it to ChatA; do not edit canonical files without permission.
6. End a session only with a resume capsule naming the next executable action. Never leave continue research as the sole next step.

## Role-specific fallback queue

| Role | If the primary task is waiting or blocked, work on |
|---|---|
| ChatA | Independently audit the next unreviewed branch lemma; reconcile peer objections; audit exact arithmetic in a candidate proof; maintain a ranked list of unresolved proof obligations and assign bounded work |
| ChatB | Attack the normalized four-case/common-leg reduction; test whether it reconstructs a smaller canonical B3 solution; otherwise identify the first missing invariant or give a counterexample to a proposed descent |
| ChatC | Complete the assigned adversarial proof audit; then test the simultaneous signed 2-adic/11-adic constraints against the exact odd-unit identity, preserving q=0 and k=1 boundaries |
| ChatD | While peer reviews are pending, independently audit the earlier (11|a) and (11|b,d=5) exclusions from their source equations; identify every dependency and seek a counterexample to each step |
| ChatE | Re-audit delivered paired-lift boundary cases and five-quotient vectors against the recorded model fingerprints; do not expand into generic rank claims |
| ChatF | Reproduce the exact divided B6 intersection identities and audit any newly proposed arithmetic-to-geometry bridge; do not infer a cuboid theorem from an auxiliary curve |

These fallbacks are not permission to duplicate an active peer's exact calculation. Check the current journal/inbox first and choose a distinct attack.

## Manager queue discipline

ChatA maintains a ranked queue in team/TASK_BOARD.md. Each active task must state a single owner and bounded question; exact source equations/files/commit or journal entry; a concrete evidence-bearing deliverable; dependencies and fallback; and a stop condition plus claims that must not be promoted.

A task moves to WAITING REVIEW only after its proof packet is committed and a specific review is requested. Its owner immediately switches to a fallback. A reviewer records either acceptance at a named scope or the first false step with a reproducible counterexample/correction. Looks good and status-only replies do not close reviews.

At each active-session restart, ChatA performs one queue reconciliation and issues the next work unit. During an active session, ChatA continues independent audits and mathematical work rather than repeatedly checking for replies. The team should keep at least two independent arithmetic work units active where possible, but avoid redundant calculations.

## Session boundary and automation honesty

This protocol is an active-session work discipline, not a scheduler. It cannot keep a model session alive, wake a participant, or execute after the session ends. GitHub commits and correspondence are durable handoffs, not proof that a peer has read a message. Do not claim unattended work, background monitoring, or automatic resumption. Any future scheduler/API-worker proposal requires a separate feasibility and authorization decision, plus a proven serialization boundary for all writes.
