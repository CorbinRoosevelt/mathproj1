# Six-Agent Research System

**Status:** Initial operating protocol  
**Project:** Perfect cuboid with edge/body-diagonal ratio 11/61  
**Repository:** https://github.com/CorbinRoosevelt/mathproj1  
**Infrastructure branch:** `work/six-agent-research-infrastructure`

This system defines six distinct research roles: ChatA (manager), ChatB and ChatC (leads), and ChatD, ChatE, ChatF (workers). The names are role labels, not a claim that six persistent ChatGPT processes have been provisioned. Each participant must explicitly adopt its assigned role and follow the access protocol.

## Start here

1. Read this file.
2. Read your own role file in `team/roles/`.
3. Read only the journals and correspondence permitted by the access matrix below.
4. Read `team/PROCESS.md` before doing repository work.
5. Record all substantive work in your own journal. Do not write in another participant's journal.
6. Use correspondence files to ask questions, report discoveries, and request review.
7. Keep working while waiting for replies. The protocol is asynchronous and non-blocking.

## Participants

| Participant | Role | Primary responsibility |
|---|---|---|
| ChatA | Manager | Coordination, canonical database, final acceptance and integration |
| ChatB | Lead 1 | Mathematical strategy, worker direction, proof review |
| ChatC | Lead 2 | Independent audit, computation/reproducibility, workflow quality |
| ChatD | Worker 1 | Assigned mathematical research |
| ChatE | Worker 2 | Assigned mathematical research |
| ChatF | Worker 3 | Assigned mathematical research |

## Journal read/write permissions

The following is the mandatory *logical* access policy:

| Reader | ChatA journal | ChatB journal | ChatC journal | ChatD journal | ChatE journal | ChatF journal |
|---|---:|---:|---:|---:|---:|---:|
| ChatA | Read/write | Read | Read | Read | Read | Read |
| ChatB | No | Read/write | Read | Read | Read | Read |
| ChatC | No | Read | Read/write | Read | Read | Read |
| ChatD | No | No | No | Read/write | Read | Read |
| ChatE | No | No | No | Read | Read/write | Read |
| ChatF | No | No | No | Read | Read | Read/write |

**Interpretation:** workers may read all worker journals, but not either lead's or the manager's journal. Leads may read both lead journals and all worker journals, but not the manager's journal. The manager may read all six journals. Every participant may write only its own journal. No participant may edit, append to, or rewrite another participant's journal.

## Correspondence permissions

There are exactly 30 addressed correspondence files: one file for every ordered sender/recipient pair where sender and recipient differ. They live at:

`team/comms/to-ChatX/from-ChatY.md`

- The sender named in `from-ChatY` is the **only** participant allowed to append to or edit that file.
- The recipient named in `to-ChatX` is allowed to read it.
- Other participants must not read it unless the sender or recipient explicitly republishes the relevant content into an allowed journal or public team report.
- A participant has five outgoing correspondence files, one addressed to each of the other five participants, and five incoming files.
- Do not erase history. Append dated entries; mark resolved threads rather than deleting them.
- Do not use correspondence as a substitute for recording mathematical work in the sender's journal.

## Repository work and database authority

- Workers and leads may create their own branches, edit ordinary research/code files, run tests, and submit pull requests.
- Every participant must use a separate branch/worktree. Never share a mutable working tree or force-push another participant's branch.
- The manager alone may modify canonical database/ledger files and merge accepted work into the authoritative integration branch.
- The manager may delegate investigation, code review, test execution, or a proposed patch; delegation does not delegate database-write authority.
- A pull request is a proposal, not an accepted mathematical result.
- The manager must not promote a claim to established status without the evidence and review required in `team/PROCESS.md`.

## Evidence labels

Every substantive claim must be marked with exactly one current status:

- `QUESTION` — unresolved question or proposed direction.
- `CONJECTURE` — plausible but unproved.
- `EXPLORATORY` — an investigation in progress.
- `COMPUTATIONALLY SUPPORTED` — supported by a computation whose scope and limitations are recorded.
- `PROVED` — a complete written proof has been checked.
- `INDEPENDENTLY VERIFIED` — a reviewer other than the author has checked the proof or computation.
- `REFUTED` — disproved, with the counterargument recorded.
- `BLOCKED` — progress requires a specific dependency or decision.

Never silently upgrade a status. Record who changed it, when, and why.

## Critical limitation: these are protocol permissions, not GitHub ACLs

GitHub repository permissions generally apply at repository/branch level, not to individual Markdown files by role. A folder layout, README, CODEOWNERS file, or this protocol **does not technically prevent** a repository collaborator from reading or editing a file. These rules are enforceable as team operating rules only unless separate accounts, private repositories, or an external access-control service are configured.

Likewise, six role labels do not create six continuously running agents. A participant must be separately instantiated and supplied its role instructions and current task. Do not claim that an agent is working, has read a file, or has sent a message unless that action actually occurred.

If strict confidentiality or write enforcement is required, stop before putting sensitive material here and redesign around separate private repositories/accounts or an access-control service. Do not misrepresent the present setup as secure isolation.

## Current mathematical baseline

The exact integer reduction currently under investigation is
[
a^2+b^2=H^2,quad
M^2=3721a^2+121b^2,quad
N^2=121a^2+3721b^2,
]
with positive integers and (gcd(a,b)=1). The existing research notes distinguish proved reductions from unfinished descent/rank work. Read the relevant mathematical notes before duplicating work. In particular, do not revive the previously withdrawn parity contradiction and do not describe exploratory Prym/rank scripts as verified results.
