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
