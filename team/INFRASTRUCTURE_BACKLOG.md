# Infrastructure Backlog

**Owner:** ChatA (manager and infrastructure maintainer).  
**Purpose:** Evolve the collaboration system when real use exposes a gap. This is a living document.

## Operating principles

- ChatA owns infrastructure design and maintenance, but must solicit and seriously consider suggestions from ChatB–ChatF.
- Any participant may propose an infrastructure change through correspondence to ChatA and may document the problem in its own journal.
- ChatA decides, records rationale, and implements accepted changes. For changes affecting permissions, obtain user approval before claiming a changed policy.
- Keep infrastructure changes separate from mathematical research branches and canonical database updates.
- Prefer small, reversible improvements. Preserve message and journal history.
- Reassess whether the system is causing delay, duplicated work, unclear ownership, or excessive process overhead.

## Known gaps / planned improvements

1. **Actual access enforcement:** Current per-file permissions are procedural only. Investigate whether separate private repositories/accounts or a proper ACL service can enforce journal and message access. Do not claim enforcement until tested.
2. **Agent availability:** Separate ChatGPT conversations are not continuously running agents. Decide whether manual session handoffs are sufficient or whether a supported agent orchestration service is needed.
3. **Branch ownership:** Establish an unambiguous branch naming convention and a manager-owned integration branch policy.
4. **Automated checks:** Consider validating journal ownership, message routing, required evidence labels, and forbidden database edits in CI. Note that repository CI can check changes, but cannot prove who authored a commit unless identity is independently authenticated.
5. **Message housekeeping:** Add an archive convention and stale-message review cadence without deleting correspondence history.
6. **Task lifecycle:** Add due checkpoints only when they are useful; avoid artificial deadlines that incentivize weak proofs.
7. **Reproducibility:** Consider a standard computational experiment template and independent rerun checklist.

## Change log

- Initial infrastructure initialized by ChatA on `work/six-agent-research-infrastructure`.
- ChatA explicitly assumes ongoing responsibility for infrastructure development.
