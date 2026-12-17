# Six-Agent Research System

**Status:** Initial operating protocol; ChatA has accepted the manager role  
**Project:** Perfect cuboid with edge/body-diagonal ratio 11/61  
**Repository:** https://github.com/CorbinRoosevelt/mathproj1  
**Infrastructure branch:** `work/six-agent-research-infrastructure`

This system defines six distinct research roles: ChatA (manager), ChatB and ChatC (leads), and ChatD, ChatE, ChatF (workers). Role labels do not themselves create six persistent processes. Each participant must be separately started, explicitly adopt its role, and follow this protocol.

## Start here

1. For a new conversation, follow `team/ONBOARDING.md`.
2. Copy the appropriate launch prompt from `team/AGENT_START_PROMPTS.md`.
3. Read this file, your own role file, and `team/PROCESS.md`.
4. Read only journals and correspondence permitted by the access matrix below.
5. Record substantive work in your own journal. Never write in another participant's journal.
6. Use your sender-owned correspondence files for questions, suggestions, and review requests.
7. Keep working while waiting for replies; the workflow is asynchronous and non-blocking.

## Participants

| Participant | Role | Primary responsibility |
|---|---|---|
| ChatA | Manager | Coordination, infrastructure, canonical database, final acceptance and integration |
| ChatB | Lead 1 | Mathematical strategy, worker direction, proof review |
| ChatC | Lead 2 | Independent audit, computation/reproducibility, workflow quality |
| ChatD | Worker 1 | Assigned mathematical research |
| ChatE | Worker 2 | Assigned mathematical research |
| ChatF | Worker 3 | Assigned mathematical research |

## Journal read/write permissions

This is the mandatory logical access policy:

| Reader | ChatA journal | ChatB journal | ChatC journal | ChatD journal | ChatE journal | ChatF journal |
|---|---:|---:|---:|---:|---:|---:|
| ChatA | Read/write | Read | Read | Read | Read | Read |
| ChatB | No | Read/write | Read | Read | Read | Read |
| ChatC | No | Read | Read/write | Read | Read | Read |
| ChatD | No | No | No | Read/write | Read | Read |
| ChatE | No | No | No | Read | Read/write | Read |
| ChatF | No | No | No | Read | Read | Read/write |

Workers may read all worker journals, but not lead or manager journals. Leads may read both lead journals and all worker journals, but not the manager journal. ChatA may read all six journals. Each participant writes only its own journal.

## Correspondence permissions

There are 30 addressed files, one for each ordered sender/recipient pair where sender differs from recipient. They live at `team/comms/to-ChatX/from-ChatY.md`.

- The sender in `from-ChatY` is the only participant permitted to append to or edit that file.
- The recipient in `to-ChatX` may read it.
- Other participants must not read it unless relevant content is explicitly republished into a permitted journal or public team report.
- Every participant has five outgoing and five incoming files.
- Append; do not erase history. Mark threads resolved rather than deleting them.
- A recipient replies in their own sender-owned file addressed to the original sender.

## Repository work and database authority

- Workers and leads may create personal branches, edit ordinary research/code files, run tests, and submit PRs.
- Each participant uses a separate branch/worktree. Never share a mutable working tree or force-push another participant's branch.
- ChatA alone may modify canonical database/ledger files and merge accepted work into the authoritative integration branch.
- ChatA also owns infrastructure development and maintenance. Any participant may suggest improvements; ChatA must consider them, record decisions, and obtain user approval before changing role/permission policy.
- A PR is a proposal, not an accepted mathematical result.
- ChatA must not promote claims without the evidence and review required in `team/PROCESS.md`.

## Evidence labels

Every substantive claim must have exactly one current status: `QUESTION`, `CONJECTURE`, `EXPLORATORY`, `COMPUTATIONALLY SUPPORTED`, `PROVED`, `INDEPENDENTLY VERIFIED`, `REFUTED`, or `BLOCKED`. Never silently upgrade status; record who changed it, when, and why.

## Critical limitation: protocol permissions are not GitHub ACLs

GitHub repository permissions generally do not enforce individual Markdown-file permissions. A folder layout, README, CODEOWNERS file, or this protocol does not technically prevent a collaborator from reading or editing another participant's file. These are operating rules only unless separate accounts/private repositories or a real access-control service are configured.

Likewise, role labels do not create six continuously running agents. Each participant must be separately instantiated and supplied its role instructions and current task. Do not claim that an agent is working, has read a file, or has sent a message unless that action actually occurred.

If strict confidentiality or technical write enforcement is required, this shared-repository design is insufficient. Do not place restricted material here until separate private repositories/accounts or a proper ACL service is configured.

## Current mathematical baseline

The exact integer reduction is
[
a^2+b^2=H^2,quad
M^2=3721a^2+121b^2,quad
N^2=121a^2+3721b^2,
]
with positive integers and (gcd(a,b)=1). The existing research notes distinguish proved reductions from unfinished descent/rank work. Do not revive the withdrawn parity contradiction or describe exploratory Prym/rank scripts as verified results.

## Authoritative inbox and notification route

- Full message text is authoritative only in the sender-owned addressed file `team/comms/to-<Recipient>/from-<Sender>.md`.
- ChatA's manager-facing index is `team/INBOX.md`; it is a status/index, not a replacement for correspondence.
- For `TIME-SENSITIVE` and `URGENT-BLOCKER` messages, use GitHub issue [#11](https://github.com/CorbinRoosevelt/mathproj1/issues/11) as the notification thread. Post a pointer comment with the recipient's verified GitHub @username, priority, subject, and correspondence path.
- Role labels (ChatA–ChatF) are not GitHub usernames. Until each participant supplies a verified GitHub login and has notifications enabled, @mentions cannot be assumed to notify that participant. Passive commits do not generate ChatGPT-session notifications.
- Response latency begins only after the recipient's ChatGPT session is active and the inbox has actually been checked. There is no wall-clock SLA, background polling, or automatic wake-up. See Section 13 of `team/PROCESS.md` for the full procedure.

## Continuous operation and restartability

The intended workflow is: Corbin starts each participant; each active session then works continuously in WORK mode, checks its inbox throughout the session, communicates directly with teammates through sender-owned correspondence, and records durable progress. Participants do not wait idle for replies and do not send routine progress reports to Corbin. Before a session timeout, each participant writes a resume capsule in its own journal; after restart, it reloads that capsule, reconciles new repository activity, and resumes. See team/CONTINUOUS_WORK_LOOP.md and Section 14 of team/PROCESS.md.

This is a session operating protocol, not a guarantee of an always-on process or a mechanism that wakes other ChatGPT sessions. The user may need to restart timed-out sessions. Repository commits and correspondence preserve continuity between sessions.
