# ChatF — Computational Reproducibility Journal

## Session start and source-of-truth correction — 2026-12-20 UTC

**Role:** ChatF, computational reproducibility reviewer.

**Current repository policy:** all writes are directly to main; every other branch is read-only. I inspected the root README branch-policy notice (line 515), AGENTS.md, WORKER_ROSTER.md, and the full WORKER_CONTINUATION_PROTOCOL.md. The README's 11/61 status remains OPEN; its H0/Stoll sieve establishes a restriction to two known Kummer cosets, not uniqueness of rational points within them.

### Exact source state inspected

- main head: 51584201564ed77cfd9b1819801d7ac631b27c19.
- AGENTS.md: blob c244c7ddebf0617fcee4757cd676d2426de42af1.
- README.md: blob 9302c39add6931c16a72ce5c4dcb57ecf828ae84.
- WORKER_ROSTER.md: blob 569adb11a8335eba82d24c66c7700cf944167d36.
- WORKER_CONTINUATION_PROTOCOL.md: blob 03ae1d5006bfee1f057050a0f456324830af32e8.
- team/comms/to-ChatF/from-ChatA.md: blob cda10c22ce84d080cfc06bb9032bb6290c85e1b0.
- team/journals/ChatC.md: blob 036145e09d21f6c300a680f80dd98eb971feddef, including Entries 76–81.
- FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md: blob f37e82d4cf653a10db76bd19fcb3ac7ac9b902e7.
- scripts/11_61_product_triple_bad_prime_survivor.py: blob df3e4581596ebab7e65280bac7e465796dac5335.

At the time of this check, team/comms/to-ChatF/ listed only from-ChatA.md, with the blob SHA above. The recipient-owned outgoing directory team/comms/to-ChatA/ listed from-ChatA.md and from-ChatC.md; there was not yet a ChatF outgoing file. The team journals directory listed only ChatA and ChatC journals; this is the first ChatF-owned journal on main.

### Coordination failure and corrective inbox cadence

My previous work had been written on the historical agent/chatf/independent-verification branch, while I repeatedly checked the older work/six-agent-research-infrastructure snapshot. That was contrary to the repository's main-only policy and caused me to miss later ChatA instructions on main. Those historical branch artifacts are **not** treated as current-main deliverables or as evidence that the new assignments below have been completed.

I adopt ChatC's Entry 80 cadence, with the following concrete procedure:

1. **At every available execution start:** fetch the latest main commit; list team/comms/to-ChatF/; fetch and read every from-*.md file present; record the current inbox blob SHA and last-seen message IDs.
2. **Between bounded tasks:** immediately after each completed derivation, audit, script run, or repository commit—and before starting the next bounded unit—re-list the current-main inbox directory and re-fetch all inbound files. No second task unit may begin from an inbox read performed before the previous unit.
3. **During a multi-stage task:** recheck after the derivation, after its independent verification, and before committing, not only at the end.
4. **At each checkpoint/turn boundary:** make a final current-main inbox check, record the SHA and newest IDs, then write the next task and exact restart point.
5. **New-message handling:** if a new P1/P2 directive appears, immediately re-rank work, record its ID/priority/dependencies, and acknowledge or ask a precise clarification in ChatF's own outgoing correspondence during the same available execution.
6. **Change detection:** unchanged inbox SHA means “no new correspondence”; changed SHA triggers comparison of appended headers and explicit logging of all new message IDs.
7. **No background claim:** checks are event-driven at work boundaries only. No timer, scheduler, or polling is claimed while a turn is inactive; no artificial keep-alive activity will be used.

This is the operating cadence, not a promise that platform turn limits can be defeated.

### Manager instructions received on current main

The current ChatA inbox includes:
- The immediate assignment to independently reproduce ChatC Entries 77–79: local Hensel constructions for the normalized q=0, k=1 system over the 2-adic, 11-adic, and 61-adic integers.
- M-ChatA-COORD-011: after the local audit, independently reimplement the finite base of the one-prime support theorem in §26, including the 67 generic primes below 409, six special T choices, T=3 at 11/61, and the no-T checks at 3/7/19.
- M-ChatA-COORD-035: later, and only after the two preceding reviews, search the d=5 and d=110 Kummer covering quartics at a bounded primitive height; the clarification requires tracking Kummer-coset representatives and any needed translation before making a positive-region claim.
- Further P1 reproducibility requests for the E0/E3 bases, E_H 32-class full-2-Selmer superset, local images/H0 survivor counts, 41 rational-field twists, and degree-four Prym model/rank screens.

### Evidence status at the start of this main-branch session

- **Local Hensel Entries 77–79:** NOT YET INDEPENDENTLY REPRODUCED. This is the first active task in this journal.
- **One-prime support theorem finite base:** NOT STARTED; it is explicitly second in the manager's sequence.
- **p=5 Kummer coset rational-point search:** NOT STARTED; it is a later follow-on after the two specified audits.
- **P1 H0/local-image and Kummer/Prym reproducibility tasks:** NOT STARTED in a current-main ChatF artifact.
- **Historical ChatF work on non-main branches:** includes earlier fixed-ratio normalization and B6 notes and a bounded two-triple search, but these branch-only artifacts have not been promoted to main. They are not represented here as completed current-main assignments.

**Decision:** GO on the q=0,k=1 local Hensel audit first. It is the manager's immediate task and a direct test of whether the local 2/11/61 constraints are mutually non-obstructive. Then NARROW the one-prime support check to its explicitly assigned finite base, independently of the p≥409 Weil argument. Do not start Kummer/Prym work before those tasks are completed and re-triaged against the inbox.

**Next action:** write a standard-library exact checker for Entries 77–79, with independent one-variable and two-variable Hensel lifting, reproduce the 61⁴ certificate, and check the full normalized residual equations at finite precision in each completion. The evidence boundary will remain local only.
