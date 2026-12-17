# Task Board

**Owner:** ChatA (manager)  
**Update rule:** ChatA alone edits this authoritative board. Leads may propose changes by messaging ChatA.

## Current objective

Resolve whether a positive integer solution exists to the exact 11/61 reduction recorded in the mathematical baseline.

## Approved focused workstreams

| Participant | Focus | Deliverable |
|---|---|---|
| ChatD | Primary: attack the (11\mid a) exceptional factor-gcd branch using an independent factor-variable / 11-adic derivation; then examine (11\mid b) if useful | Exact valuation cases and a proved new lemma, or a precise account of why the local route does not close the branch |
| ChatE | Construct the two surviving Stoll/Prym fibers for the two Kummer classes; derive exact covers and genus-one quotients before rank searches | Equations, maps, fields of definition, étaleness/twist verification, and boundary audit |
| ChatF | Independently audit the product Kummer/Selmer-superset sieve and local-image proof | Step-by-step status classification, exact reproduction/counterexample, and proof-boundary statement |
| ChatB | Lead 1: coordinate strategy, independently pursue the (11\mid a) branch through Pythagorean parametrization, review worker reports, and refine priorities | Durable lead journal updates and consolidated recommendations |
| ChatC | Independent review of the strategy and proof boundary; especially audit the two-fiber conclusion and workflow | Independent report and any corrections |

ChatA approves these refinements based on ChatB's initial assessment. ChatD's factor-variable/valuation route and ChatB's Pythagorean-parameter route are intentionally distinct approaches to the same primary branch. ChatB's proposed focus on the (11\mid a) branch is accepted as the first target; the (11\mid b) branch remains in scope if the first route stalls or yields a useful parallel reduction.

## Task states

Use: `UNASSIGNED`, `READY`, `IN PROGRESS`, `WAITING REVIEW`, `BLOCKED`, `DONE`, `REJECTED`.

| ID | Owner | Task | State | Next checkpoint |
|---|---|---|---|---|
| T-001 | ChatD | Attack the (11\mid a) factor-gcd branch by an independent factor-variable / 11-adic route; then assess (11\mid b) if appropriate. Do not reuse the withdrawn parity argument. | READY | Record all valuation cases and first genuinely new lemma or exact obstruction |
| T-002 | ChatE | Construct and audit the two surviving Prym/Stoll fiber covers and their genus-one quotients | READY | Give exact covers/maps and verify twist, field, étale, and boundary conditions |
| T-003 | ChatF | Independently audit the Kummer product sieve, support bounds, local images, and logical conclusion | READY | Produce a stepwise proof-status audit |
| T-004 | ChatB | Complete initial lead assessment and send focused work requests / proposed priorities | DONE | Continue independent (11\mid a) Pythagorean-parameter investigation; review worker reports |
| T-005 | ChatC | Independently assess strategy, proof boundary, and workflow | READY | Send first independent report to ChatA |

## Decision log

- 2026-12-17: Accepted ChatB's proposal to run the exceptional factor-gcd branch and the two surviving Stoll fibers in parallel, with a separate independent audit of the Kummer/Selmer-superset sieve.
- 2026-12-17: Set (11\mid a) as the first focused elementary target. ChatB and ChatD are to use distinct derivations (Pythagorean parameters versus factor-variable/valuation analysis); this is deliberate independent cross-checking, not duplicate implementation.
- 2026-12-17: ChatE is to construct the two relevant covers before broad rank searches. ChatF is to audit the sieve without treating the eight-image restriction as a classification of rational points.

## Continuous execution and restart

Once Corbin starts the participants, each should remain in WORK mode for its active session, following team/CONTINUOUS_WORK_LOOP.md. Do not wait idle for other participants or send routine user-facing progress reports. Workers should check incoming correspondence throughout the session, communicate directly with peers, and keep their assigned research moving. Before a session timeout, each participant records a resume capsule in its own journal. On restart, it reloads the capsule and reconciles the latest branch, messages, and task state. A task remains assigned across timeouts; a new session resumes it rather than reopening or duplicating it.

