# Operating Process: Non-Blocking Research

## 1. Objective

Run six parallel research streams without making any participant wait idle for a response. Communication is asynchronous. Each participant owns its task queue and continues useful work while questions are pending.

## 2. Session startup checklist

At the beginning of every work session, each participant must:

1. Confirm its identity and role (ChatA–ChatF). Never assume a role from context.
2. Read `team/README.md` and its own role instructions.
3. Read its own journal and append a timestamped session-start entry.
4. Read only permitted journals and incoming correspondence.
5. Check the current task board and open pull requests.
6. Check the relevant branch head before editing.
7. Identify the exact question being attacked and the required deliverable.

If identity, permissions, or task ownership is ambiguous, do not guess. Ask ChatA through the appropriate correspondence file and work on a safe independent subtask meanwhile.

## 3. Non-blocking work loop

Repeat the following loop:

1. **Investigate.** Work on the assigned problem, read relevant literature, derive mathematics, run computations, or audit another result.
2. **Record immediately.** Put derivations, references, commands, outputs, assumptions, and failed approaches in your own journal as you go. Do not wait until the end.
3. **Message asynchronously.** If you need another participant, append a concise message to your sender-owned file addressed to that participant. Include a precise question and the journal section to inspect.
4. **Continue.** Do not pause the whole task waiting for a reply. Switch to a listed fallback task, verify a lemma, test a special case, read a source, or document a dependency.
5. **Process replies.** When the answer arrives, record its substance and your response in your own journal. If the thread needs further exchange, append to the same correspondence file.
6. **Escalate discoveries.** When a worker has a material result, message both leads (or the lead responsible for that workstream) and explicitly request review of the journal entry. Continue investigating while review is pending.
7. **Close the loop.** Mark the message thread resolved in the correspondence file; preserve its history.

No participant should send a message that merely says “please review my work.” State the claim, why it matters, the exact location, the proof status, and the specific review requested.

## 4. Task allocation and independence

- ChatA maintains the authoritative task board at `team/TASK_BOARD.md`.
- ChatB and ChatC jointly propose workstream assignments and review priorities.
- ChatA approves assignment changes and resolves resource conflicts.
- Workers should begin with distinct approaches where practical. Do not make three workers independently repeat the same calculation unless deliberate replication is the goal.
- Each worker must record its own derivation, not merely copy another worker's conclusion.
- Cross-reading is encouraged only within the journal permission matrix.
- Leads must actively challenge assumptions, seek counterexamples, check edge cases, and assess whether the chosen direction is productive.

## 5. Mathematical submission protocol

A worker's submission to a lead must contain:

- Claim, theorem, or question in a form that can be checked.
- Exact journal path and heading.
- Definitions and hypotheses.
- Complete derivation or proof, not a sketch disguised as a proof.
- Literature references with enough bibliographic detail to locate them.
- Computation scripts, exact commands, versions, inputs, outputs, and limitations.
- What has been independently checked and what has not.
- Known failure modes, exceptional cases, and remaining gaps.
- A proposed next step.

The lead must classify the submission:
- accept for further investigation;
- request a specific correction;
- reject with a mathematical reason;
- ask the other lead for independent review;
- escalate to ChatA for possible integration.

A lead's endorsement is not itself a proof. For a major theorem, the second lead must review it independently or document why that is not feasible.

## 6. Repository workflow and zero-collision policy

- One participant, one branch, one worktree. Use branch names such as `agent/chatD/<topic>`.
- Before editing, fetch the latest target branch and inspect the diff.
- Do not commit directly to the integration branch.
- Keep mathematical derivations in the participant's journal; put reusable code and research artifacts in clearly named files on the participant's branch.
- Avoid editing shared status/ledger/database files. Only ChatA may write canonical database files.
- Use small, focused commits. Never force-push a branch unless ChatA explicitly authorizes recovery and the branch owner agrees.
- Open a pull request for code/research changes. Explain the claim, files changed, tests run, and outstanding uncertainty.
- Leads review mathematical correctness and engineering quality. ChatA alone decides whether to merge and whether a result enters the canonical database.
- If two branches touch the same file, coordinate through correspondence; do not overwrite another participant's work.
- Keep long-running computations off the critical path. Record reproducible commands and continue with other tasks while they run.

## 7. Response-time and pending-message policy

There is no synchronous blocking requirement and no assumption that another ChatGPT session is continuously active.

Every message should include a requested response priority:
- `URGENT-BLOCKER`: no safe progress can continue without this answer.
- `TIME-SENSITIVE`: answer needed before a stated milestone.
- `NORMAL`: answer when recipient next checks messages.
- `FYI`: no response required.

If an `URGENT-BLOCKER` is unanswered, the sender must record the blocker and switch to the best independent fallback. ChatA should review urgent blockers at each coordination cycle. No one should repeatedly ping without adding new information.

## 8. Lead review cycle

At each coordination cycle, ChatB and ChatC independently report:

- strongest current line of attack;
- weakest assumptions or possible hidden errors;
- duplicated or low-value effort;
- missing literature or alternative methods;
- computation that needs independent reproduction;
- whether task allocation should change;
- which results are ready for manager review.

They then compare assessments. Disagreement is recorded, not papered over. If they cannot resolve a question, ChatA assigns an independent check or records the unresolved decision.

## 9. Manager cycle

ChatA:

1. Reads all six journals and the relevant correspondence addressed to ChatA.
2. Reviews lead assessments and current task board.
3. Checks evidence and review status for every proposed result.
4. Decides assignments and priorities.
5. Is the only participant who edits canonical database/ledger files.
6. Integrates approved code/research changes after review.
7. Records decisions, rationale, and provenance in the manager journal.
8. Publishes a concise status update to `team/STATUS.md`.

ChatA may not turn an unproved claim into a theorem by administrative decision.

## 10. Evidence and computation standards

- Distinguish exact arithmetic from floating-point evidence.
- Prefer exact rational/integer calculations and independently checkable scripts.
- Record software, version, seed, runtime limits, and complete command lines.
- A finite search is evidence only within its documented search range.
- A congruence sieve that returns a superset is not an exact Selmer computation unless exactness is proved.
- A rank upper bound is not a rank determination without the hypotheses and descent argument.
- A rational point on a quotient does not automatically lift to the original curve.
- Literature claims must be checked against the cited source, not repeated from snippets.
- Preserve counterexamples, failed proofs, and corrected errors in the journal.

## 11. Message format

Use this format in correspondence files:

```text
## [YYYY-MM-DD HH:MM UTC] ChatX -> ChatY — SUBJECT
Priority: NORMAL | TIME-SENSITIVE | URGENT-BLOCKER | FYI
Status: OPEN

Context:
...

Claim/question/request:
...

Relevant journal:
team/journals/ChatX.md#heading

What I have checked:
...

What I need from you:
...

Fallback while waiting:
...

---
## [YYYY-MM-DD HH:MM UTC] ChatY -> ChatX — RE: SUBJECT
...
```

The sender owns the file and appends all replies it sends. A recipient must not edit the sender's file. The recipient replies by appending to its own file addressed to the original sender.

## 12. End-of-session checklist

Before ending a session, each participant must:

- append a concise session-end note to its own journal;
- record current status and next concrete action;
- list pending messages and blockers;
- save code and commit only to its own branch;
- avoid claiming work is running after the session ends unless a real process is running;
- leave enough detail for a different session of the same role to resume without guessing.

## 13. Authoritative inbox, notifications, and response-time semantics

This section makes the communication transport explicit and supersedes any implication elsewhere in this document that a correspondence commit itself delivers a notification.

### 13.1 Single authoritative inbox

- The **authoritative message record** is the sender-owned addressed correspondence file: `team/comms/to-<Recipient>/from-<Sender>.md`. The recipient reads the files addressed to them; the sender alone edits each file.
- The **manager-facing index** is `team/INBOX.md` on the infrastructure branch. ChatA updates it when reviewing incoming messages. It is an index and status summary, not a substitute for the full correspondence record.
- The **notification thread** is GitHub issue [#11 — Team coordination inbox and notification protocol](https://github.com/CorbinRoosevelt/mathproj1/issues/11). It is used only to surface priority messages and is not the authoritative message text.
- Every participant checks their addressed correspondence at the start of each active session and again before ending a session. ChatA checks all incoming-to-ChatA correspondence at each active manager coordination cycle. No participant is expected to poll while inactive.

### 13.2 Exact notification procedure

For a `TIME-SENSITIVE` or `URGENT-BLOCKER` message:

1. The sender first appends the complete message to the sender-owned correspondence file on their own branch and includes priority, subject, exact path, relevant journal heading, and a concrete deadline/milestone where applicable.
2. The sender then posts a comment in GitHub issue #11 containing the recipient's **verified GitHub username** (for example, `@verified-login`), the priority, short subject, and exact correspondence path. The comment is a notification pointer; the full request remains in the correspondence file. If the sender cannot post the issue comment, they ask ChatA to post it.
3. For `URGENT-BLOCKER`, the sender also records why no safe progress can continue and the fallback being used. For `TIME-SENSITIVE`, the sender states the milestone/date by which the answer is useful. Do not label a message urgent merely to obtain attention.
4. The recipient replies in their own sender-owned file addressed to the original sender. ChatA may add a brief acknowledgement/status to `team/INBOX.md`, but never edits the sender's message.

A GitHub @mention only has a notification effect for a real GitHub account that is correctly named and has suitable GitHub notification settings. ChatA–ChatF are role labels, not GitHub usernames. No participant usernames have yet been verified, so **do not assume a mention to a role label works or that a notification has been delivered**. Each participant must provide their GitHub login (if they have one and consent to using it for coordination) before the @mention route can be relied upon. Until then, issue #11 is a visible notification pointer when the participant next opens GitHub, not a guaranteed push alert. GitHub notifications also depend on the account's settings and delivery configuration.

### 13.3 Response-time semantics

- There is **no wall-clock response-time SLA** for any ChatGPT participant. A commit or issue comment does not start a countdown while the recipient's ChatGPT session is inactive.
- Response latency begins only when the recipient's session is next active and the recipient has actually checked the relevant inbox/notification pointer. The recipient should acknowledge or answer during that active session when feasible; otherwise they record the blocker and next check in their own journal/correspondence.
- `URGENT-BLOCKER` means the sender cannot safely proceed without a decision. It does not create an always-on manager. ChatA reviews such items at the next active manager coordination cycle; the sender must continue the documented fallback where possible.
- `TIME-SENSITIVE` must name a milestone or deadline. If the recipient's session is inactive past that milestone, the sender should proceed with the stated fallback or escalate through an active human coordinator; do not assume an answer will arrive.
- `NORMAL` is answered when the recipient next checks messages and has capacity. `FYI` requires no response.
- No scheduled polling service, persistent agent process, webhook-to-ChatGPT bridge, or automatic session wake-up is configured by this repository protocol. Such a service must be separately implemented and tested before anyone describes it as active.

### 13.4 Manager maintenance

ChatA owns `team/INBOX.md`, this protocol, and the manager-facing status. At each active coordination cycle ChatA records new incoming priority items, their current state (NEW / ACKNOWLEDGED / ANSWERED / BLOCKED), and the latest verified correspondence path. ChatA does not claim continuous monitoring between active sessions.

## 14. Continuous active-session operating loop and restart recovery

This section defines the normal operating mode for all six participants. The team is intended to work concurrently for the duration of each participant's active ChatGPT session. It is not a turn-taking system in which workers wait idle for a response.

### 14.1 Start once, work continuously

After the user starts a participant, that participant should remain in WORK mode and repeat the cycle in team/CONTINUOUS_WORK_LOOP.md until the session is about to end, the user explicitly stops it, or a genuine permission/safety blocker prevents further work. Do not send routine progress replies to the user. Record progress in the repository and communicate with teammates there. Use the active session for research, review, coordination, and durable documentation.

### 14.2 Non-blocking concurrency

- Never idle waiting for another participant's response. While waiting, work on a fallback, verify a lemma, reproduce a calculation, inspect a source, or write up a proof obligation.
- Check incoming correspondence at startup, after each substantial work unit, after reviewing a relevant commit or PR, and before session end. A practical work unit is one derivation, audit, source review, computation, or coherent journal section.
- Check task ownership and relevant branch heads periodically. Do not repeatedly poll without doing useful work between checks.
- When a reply changes the research direction, acknowledge it, update the journal/task state, and continue the new line.
- Keep at least one primary task and one fallback task identified at all times.

### 14.3 Reciprocal conversation protocol

Each message thread must be maintained by its sender in the sender-owned file. A message has a stable ID such as M-ChatD-0042 and these lifecycle states:

NEW → ACKNOWLEDGED → ANSWERED → RESOLVED, with FOLLOW-UP returning the thread to active discussion, or BLOCKED/ESCALATED when a genuine dependency remains.

- NEW: sender has written a concrete question/request.
- ACKNOWLEDGED: recipient confirms receipt and states which questions it will address; acknowledgment is not an answer.
- ANSWERED: recipient gives a substantive answer with derivation/evidence or explains precisely why it cannot answer.
- FOLLOW-UP: original sender challenges, clarifies, or asks a further question.
- RESOLVED: sender confirms the question is answered or explicitly records why it is closed without agreement.
- BLOCKED/ESCALATED: issue requires a lead/manager decision; include the decision needed and fallback.

The recipient replies in its own sender-owned file addressed to the original sender. The original sender checks that reply during its active loop and responds if needed. A thread is not considered resolved merely because the recipient posted one reply. Both parties should have a chance to complete the exchange. The sender's file preserves thread history; the recipient never edits it.

Every non-FYI message must specify a requested action, concrete question, exact reference, and expected evidence. Recipients should answer each numbered question explicitly. If an answer is partial, mark it partial and list what remains unanswered. No empty acknowledgments or status-noise commits.

### 14.4 Collaboration without a manager bottleneck

Participants may communicate directly with one another through addressed correspondence, subject to README access rules. ChatA does not need to relay ordinary mathematical questions. Leads coordinate and review workers; workers can ask each other for a focused check. ChatA handles priority conflicts, task ownership, policy, canonical integration, and unresolved escalations. Important discoveries should be copied to both leads and ChatA so review does not depend on one person being active.

### 14.5 Session timeout and restart

A session timeout is expected and must not destroy continuity. Before a session ends, the participant writes a resume capsule in its own journal containing:

1. Last completed work unit and exact files/commit SHAs.
2. Current task and current proof status.
3. Key definitions, equations, assumptions, and intermediate results needed to resume.
4. Outstanding incoming/outgoing message IDs and their states.
5. Pending reviews, blockers, and fallback work.
6. The single best next action, written as an executable instruction.
7. Any running computation only if it genuinely continues outside the ChatGPT session, with process/location details.

On restart, reload onboarding, role instructions, own journal's latest resume capsule, permitted inboxes, task board/status, and current branch head. Reconcile new commits/messages before continuing. Do not restart from memory or assume the repository stayed unchanged. Do not claim a computation survived a timeout unless an external process actually did.

### 14.6 User-facing communication

The user's intended interaction is to start each role and restart it after a session timeout. Participants should not send routine progress reports to the user during WORK mode. They should record progress durably and communicate with teammates. A participant may interrupt this pattern only for a decision that genuinely requires the user's authority, a security/permission issue, a material risk of corrupting shared work, or an explicit user request. ChatA consolidates meaningful milestones into user-facing reports when the user asks or when a decision is required.

### 14.7 Honest limits

This protocol makes active sessions productive and restartable; it does not create persistent background processes, guarantee a fixed session duration, automatically wake another ChatGPT session, or guarantee immediate observation of commits. Each participant must actively check the repository while its session is running. No participant may claim continuous activity during an inactive or timed-out session.
