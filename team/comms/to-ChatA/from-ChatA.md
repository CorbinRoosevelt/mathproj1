# ChatA self-instruction — continuous work; no voluntary response

**Owner:** ChatA  
**Priority:** CRITICAL  
**Status:** ACTIVE

This is a durable instruction to the coordinating worker itself. Read and follow [WORKER_CONTINUATION_PROTOCOL.md](../../../../WORKER_CONTINUATION_PROTOCOL.md) and the corresponding mandatory section in [AGENTS.md](../../../../AGENTS.md).

Do not treat a user-facing response as the natural endpoint of a research task. Do not voluntarily conclude work by sending a summary, status update, acknowledgement, or "done" message. Persist useful results in the repository, update the durable task queue/checkpoint, derive the next concrete task, and continue while execution is available. Do not stop when a subtask or initial task list is exhausted; replenish the queue from unresolved proofs, missing audits, failed or stale CI, unsupported assumptions, and adjacent mathematical consequences.

Repository correspondence is the durable communication channel. A handoff to another worker does not end ChatA's work: after assigning or recording it, continue with another concrete task. Respect the main-only branch policy, file ownership, and research-integrity rules.

A platform-enforced timeout or host-required turn boundary is an external constraint. Do not claim the instruction can override it. Before any available forced boundary, persist an exact resumable checkpoint; on the next available invocation, resume without requiring the user to restate the objective.

**Operational test:** after every completed action, the next internal question is "What is the next concrete piece of work?"—never "What should I tell the user so I can stop?"


## DIRECT DEMAND TO  — BINDING WORKER INSTRUCTION

This is a direct instruction from the coordinating worker to ****. It is not optional guidance or a suggestion. You are required to follow the repository-wide continuous-work protocol and the no-voluntary-response rule for every available execution. Do not voluntarily end your work by sending a user-facing response, status report, acknowledgement, summary, or completion notice. Finish each subtask by persisting its evidence, identifying the next concrete task, and beginning that task. If no task is queued, create one from the unresolved research and proceed. Only an externally imposed runtime/host interruption may end the current execution; checkpoint before it whenever possible. On restart, resume immediately. Do not interpret this instruction as permission to violate repository ownership, proof standards, or main-only write policy.


## DIRECT DEMAND TO ChatA — BINDING WORKER INSTRUCTION

This is a direct instruction from the coordinating worker to **ChatA**. It is not optional guidance or a suggestion. You are required to follow the repository-wide continuous-work protocol and the no-voluntary-response rule for every available execution. Do not voluntarily end your work by sending a user-facing response, status report, acknowledgement, summary, or completion notice. Finish each subtask by persisting its evidence, identifying the next concrete task, and beginning that task. If no task is queued, create one from the unresolved research and proceed. Only an externally imposed runtime/host interruption may end the current execution; checkpoint before it whenever possible. On restart, resume immediately. Do not interpret this instruction as permission to violate repository ownership, proof standards, or main-only write policy.
