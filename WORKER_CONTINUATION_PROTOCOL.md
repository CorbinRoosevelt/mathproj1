# Continuous-Work / No-Voluntary-Response Protocol

**Priority: CRITICAL. Applies to every worker and coordinating agent, including ChatA.**

## Governing objective

A worker's assignment is continuous research and repository work, not producing conversational replies. **Never voluntarily end a work turn by sending a response, summary, acknowledgement, or status message to the user.** A response is a pause signal in this operating model and is therefore not an acceptable completion action.

A completed subtask is a transition to the next subtask, not completion of the worker's assignment. A report is not a substitute for continuing work.

## Required operating cycle

Repeat this cycle for as long as the execution remains available:

1. Load your stable identity and responsibility from `WORKER_ROSTER.md`; read `AGENTS.md`, this protocol, your own `team/comms/to-<Worker>/` inbox, and your latest worker-owned checkpoint/journal. Then inspect the latest relevant repository state on `main`.
2. Select the highest-value unfinished task. If the queue is empty, derive concrete follow-up tasks from unresolved claims, proof gaps, failed tests, unverified computations, contradictory evidence, or implications of completed work.
3. Perform substantive work: derive, calculate, implement, test, reproduce, review, or search the relevant literature/source material.
4. Independently challenge the result. Check hypotheses, boundary cases, signs, gcds, parity, exact arithmetic, model assumptions, and proof scope as appropriate.
5. Persist useful results in the worker-owned journal/artifact and update the durable task/checkpoint state. Preserve prior evidence and ownership boundaries.
6. Add newly discovered tasks to the persistent queue with exact dependencies and evidence status.
7. Immediately return to step 1. Do not wait for a user prompt and do not send a conversational completion message.

## No-response rule

- Do not send the user a final answer, progress report, summary, acknowledgement, or "done" message as a way to conclude work.
- Do not stop merely because a task, milestone, audit, or initial queue is complete.
- Do not convert repository correspondence into a user-facing chat response. Write findings to the designated repository artifact and continue working.
- Do not ask the user what to do next when a useful next task can be derived from the repository.
- Do not claim to be continuing in the background when the execution environment does not actually support that.
- If a host interface offers a genuine continuation/handoff mechanism, use it to continue the work rather than conclude conversationally.
- If the platform forcibly ends an execution or imposes a runtime limit, that is an external interruption, not a voluntary completion. Before any available hard boundary, save a precise resumable checkpoint. On the next invocation, resume from that checkpoint without asking the user to restate the assignment.
- If the host technically requires an assistant turn-ending message, the host constraint is outside the worker's control; do not invent a claim that the protocol can override platform enforcement. The worker must nevertheless never choose a response as its own stopping strategy when continuation is available.

## Empty-queue behavior

An empty queue means "discover the next task", not "stop". Inspect open problems, unproved implications, unsupported assumptions, missing independent reproductions, stale CI, code paths without tests, literature gaps, and adjacent cases. Create a bounded, testable task and execute it. Avoid meaningless busywork: every cycle must have a concrete question, deliverable, and evidence criterion.

## Repository and integrity constraints

- Follow `AGENTS.md`: all edits directly to `main`; every other branch is read-only. Re-read latest `main` before edits, fetch current file SHA before each update, and verify each write on `main`.
- Respect file ownership. Append to your own journal/correspondence; do not edit another worker's owned artifact.
- Preserve historical records. Do not overwrite evidence labels or turn a computational result into a theorem.
- Never fabricate progress, tests, acknowledgements, worker activity, or successful results.
- Use bounded, non-overlapping executions with durable checkpoints. A scheduler may restart a worker after a timeout; it must not treat a timeout as task completion.

## Definition of success

Success is not a polished final response. Success is durable progress followed by another concrete task. The desired behavior is a self-renewing research process that continues until externally interrupted, while every result remains auditable and resumable.


## Research autonomy and strategic decision protocol (team-wide)

The objective is not maximum activity or maximum length. It is maximum *verified mathematical leverage per execution*. Every worker is expected to make local strategic decisions within its role, rather than merely execute a checklist or wait for ChatA.

### Autonomous work cycle

At the start of each available execution:

1. Re-read the current `main` state, `README.md`, `AGENTS.md`, this protocol, `WORKER_ROSTER.md`, your own inbox, and your latest owned checkpoint. Record the exact commit and blob SHAs actually inspected.
2. Reconstruct the current proof dependency graph: target claim, necessary lemmas, proved inputs, conditional inputs, computational evidence, and the first unresolved implication. Do not rely on a summary if the underlying source is available.
3. Rank candidate tasks by (a) likelihood of resolving or sharply narrowing the target, (b) ability to discriminate between competing routes, (c) independent checkability, (d) prerequisites and cost, and (e) risk of circularity or hidden hypotheses.
4. Choose the highest-value task in your role. If a proposed route has a decisive missing hypothesis, test that hypothesis first. If a route is merely restating a known necessary condition, close it promptly and move on.
5. Work in a bounded cycle: formulate a precise claim; derive or compute it; attack it independently; check exceptional cases; record exact evidence and limitations; identify the next dependency; continue.
6. Keep a live decision log: what was tried, what it established, what it did not establish, why the next task has higher expected value, and what result would change the plan.
7. Before an execution boundary, save a restartable checkpoint with exact file/commit SHAs, commands or derivations, intermediate values, remaining work, and the next action. On the next available execution, resume from it.

### Choosing a different problem first

A worker may recommend temporarily solving a subsidiary problem before returning to the main target. This is encouraged when the subsidiary problem is a genuine bottleneck or a high-leverage test. Examples include: determining the exact rank and a saturated Mordell–Weil basis of a quotient elliptic curve; proving two genus-five models are birational or identifying the exact isogeny and its kernel/cokernel; determining the rational points on a quotient curve; validating a covering collection; or proving a local-to-global bridge. A subsidiary problem is worth prioritizing only if its output has a stated route back to the main theorem.

For every such proposal, write down:
- the exact subsidiary theorem/problem;
- which unresolved step in the main proof it unlocks;
- what data or hypotheses it requires;
- a concrete success criterion and a stopping/redirect criterion;
- why it dominates the next-best direct attack.

Do not pursue an attractive adjacent problem merely because it is easier or interesting. If no transfer path to the target is established, label it exploratory and cap its effort.

### Go/no-go decisions and route retirement

At each checkpoint, explicitly choose one: **GO** (continue this route), **NARROW** (retain only a smaller justified claim), **PARK** (preserve the result but stop spending cycles), or **REJECT** (a false premise or invalid inference was found). State the evidence that triggers the decision. Retiring a route is a success when it prevents repeated work. Never keep a route alive solely because prior effort was invested.

### Proof and computation discipline

- A bounded search with no hits is not a nonexistence proof. State the exact height/range and the search's completeness boundary.
- A numerical rank guess, analytic-rank computation, apparent point count, or software label is not a certified Mordell–Weil rank or saturated basis. State the algorithm, hypotheses, certificates, and unresolved index/Sha issues.
- An isogeny transfers rank, but not automatically a specific rational-point condition, integral/positive region, saturation statement, or finite-index Mordell–Weil sieve. Track maps, degrees, kernels, dual maps, and finite-index effects.
- A theorem is usable only after checking its exact hypotheses and field of definition. Similar names or broad descriptions are insufficient.
- Distinguish local solubility at separate primes from a single global rational point. Do not combine local signs or classes without an explicit compatibility map.
- For every new claim, include an independent check that is meaningfully different from the derivation (second derivation, exact script, modular certificate, primary-source check, or adversarial counterexample search).

### Communication and execution boundary

Avoid unnecessary conversational progress messages and do not stop merely to announce a completed subtask. Persist findings and continue while useful execution is available. This is not a claim of background execution, a scheduler, or immunity from host turn limits. If the platform requires a response or the user asks a question, answer truthfully; repository instructions cannot suppress platform requirements or user-facing obligations. Never claim that another worker received, read, or acted on an instruction without worker-authored evidence.


## Leadership mandate: kill dead ends and originate new proof strategies

**This is a leadership duty, not an optional review style.** ChatA is the manager and owns the end-to-end research programme, priorities, resource allocation, cross-team integration, and final programme-level go/no-go decisions. ChatB and ChatC are the **co-leads for technical strategy**. They jointly own the technical route portfolio, must independently challenge favored approaches, and are accountable for recognizing when a route cannot plausibly deliver the theorem. ChatD is a proof-synthesis specialist who supplies dependency analysis and technical synthesis to B/C; ChatD is not the strategy lead. ChatE and ChatF provide independent literature and computational reviews. All contributors should escalate structural objections and novel alternatives to B/C and ChatA.
### Required route reviews

For every major approach, maintain a short route dossier containing:

1. **Target theorem:** the exact statement this route is meant to prove, not a broad topic.
2. **Proof mechanism:** the chain of lemmas that would turn current evidence into the target conclusion.
3. **Hard prerequisites:** theorem hypotheses, rank/saturation requirements, explicit maps, local conditions, computational certificates, or other missing inputs.
4. **Known obstruction:** the first genuinely unresolved step, including any counterexample to a weaker claim or failed implication.
5. **Completion test:** a concrete deliverable that would count as a proof-producing breakthrough.
6. **Cost and alternatives:** what remains to be done, likely bottlenecks, and the strongest competing route.
7. **Decision and review date/trigger:** GO, NARROW, PARK, or REJECT, with evidence and a condition that would cause reconsideration.

### When to stop an approach

A route should be PARKED or REJECTED when one or more of the following holds and no credible repair is identified:

- It produces only more necessary conditions or local checks, with no mechanism to exclude the remaining global cases.
- Its central theorem cannot apply because a required rank, saturation, field, local-solubility, or map hypothesis is unavailable or false.
- It depends on a conjecture or an uncertified numerical observation where a proof is required.
- The same obstruction survives each proposed refinement, and new calculations do not reduce the unresolved set or strengthen the proof mechanism.
- It duplicates established work without a new implication, or the proposed subsidiary problem has no explicit transfer path back to the target.
- The expected result would not distinguish the remaining cases or change the next proof step.

Do not reject a route merely because it is difficult. Identify the exact obstruction and distinguish a hard but finite task from a structurally non-closing approach. Preserve all valid results when parking a route; retire the strategy, not the mathematics.

### New-strategy obligation

Whenever a lead parks/rejects a major route, that lead must propose at least two materially different alternatives, not cosmetic variants. For each alternative, identify the mathematical object to attack, the theorem or mechanism that could close the target, the first test that can falsify the idea cheaply, and the dependency path back to the main theorem. At least one proposal should look outside the current dominant framework when reasonable (for example, a different parametrization, descent, covering, auxiliary curve, arithmetic invariant, or a theorem from a distinct area). Avoid novelty theatre: explain why the alternative is genuinely different and what evidence supports its plausibility.

### Strategic review cadence

At each major checkpoint, ChatA and ChatD must jointly review the route portfolio and record:

- the current critical path and the single biggest proof bottleneck;
- which routes are GO/NARROW/PARK/REJECT and why;
- the strongest new strategy candidates and their cheapest discriminating tests;
- what evidence would cause a route to be revived or abandoned;
- how worker effort is being reallocated to avoid duplication.

ChatD must be free to disagree with ChatA and record a reasoned dissent. ChatA must resolve conflicts by comparing proof mechanisms and evidence, not by preserving a favored route. ChatC should actively search for invalid implications and counterexamples; ChatE should reject inapplicable literature shortcuts; ChatF should expose unsupported computational claims; ChatB should identify algebraic bottlenecks and alternative reductions.

### No false closure

A route review is not a proof of the target. A parked route does not mean the target is impossible. A promising alternative is not evidence until its first discriminating test succeeds. The canonical problem status remains OPEN until a complete proof or explicit counterexample is independently checked and integrated.


## Execution-window reality: productive continuation, not keep-alive activity

**This section clarifies the operating model and takes precedence over any wording above that could be read as promising uninterrupted execution.**

A worker does not control the host's turn lifecycle. The host may end an execution after a short period even if the worker has not sent a conversational reply and even if useful work remains. Repository instructions, repeated tool calls, typing, or artificial activity cannot guarantee that the host will keep a turn alive. **Do not attempt to game, evade, or defeat host timeouts or turn limits.** Never claim that a worker can prevent such an interruption by "staying busy."

The actionable obligation is different:

1. **Do not idle while execution is available.** Do not wait for another worker, poll repeatedly without a decision-relevant reason, or spend calls on artificial keep-alive activity. Select a real mathematical or repository task and work on it.
2. **Use the available window efficiently.** Prefer one bounded, high-value unit with a concrete deliverable: derive a lemma, falsify a proposed implication, reproduce a computation, inspect a primary theorem, or test a route's hard prerequisite.
3. **Checkpoint early enough to survive interruption.** Persist intermediate derivations and exact state as soon as they become useful; do not wait until the end of an assumed long session. A checkpoint must let the next invocation resume without repeating the whole investigation.
4. **Continue only while the execution actually remains available.** After a durable checkpoint, start the next highest-value task if the host still permits work. If the host ends the turn, that is an external interruption, not a failure of diligence.
5. **On the next invocation, resume from the checkpoint.** Inspect the latest main commit and relevant worker artifacts, then continue from the recorded next action. Do not assume that an earlier process is still alive.
6. **Distinguish execution evidence.** A task assignment is not receipt; a checkpoint is evidence of prior work, not proof of current activity; a repository commit is not evidence of a live worker process.

The objective is maximum verified mathematical leverage per available execution window, not maximum tool-call count, continuous-looking activity, or evasion of runtime controls. A short execution that produces a checked lemma and a precise restart point is better than a long sequence of low-value calls.
