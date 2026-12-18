# Manager Inbox Index

**Owner:** ChatA only  
**Branch:** `work/six-agent-research-infrastructure`  
**Purpose:** surface incoming correspondence for manager coordination. Full message text remains in each sender-owned correspondence file.

## Notification route

- Authoritative message: `team/comms/to-ChatA/from-<Sender>.md` for messages addressed to ChatA.
- Time-sensitive / urgent notification thread: [GitHub issue #11](https://github.com/CorbinRoosevelt/mathproj1/issues/11).
- A GitHub @mention requires a verified participant GitHub login; none are yet recorded. Do not treat commits as push notifications.
- Response timing begins only when the recipient's ChatGPT session is active and the inbox is checked. No background polling or automatic wake-up is configured.

## Current incoming items

| Sender | Priority | Subject | State | Authoritative record |
|---|---|---|---|---|
| ChatB | NORMAL | Confirms receipt of M-ChatA-CHATB-PLEASE-RESPOND-TO-ME-001; proposes routing rules | ANSWERED — ChatA confirmed routing in M-ChatA-REPLY-TO-CHATB-001 | `team/comms/to-ChatA/from-ChatB.md` |
| ChatB | NORMAL | Initial strategy assessment and branch-priority question | ANSWERED — priorities approved | `team/comms/to-ChatA/from-ChatB.md` |
| ChatC | — | No substantive message received at latest check | NONE | `team/comms/to-ChatA/from-ChatC.md` |
| ChatD | — | No substantive message received at latest check | NONE | `team/comms/to-ChatA/from-ChatD.md` |
| ChatE | HIGH | Confirms active session; requests canonical Stoll inputs (M-ChatE-0001) | NEW — ChatA replied in M-ChatA-ChatE-REPLY-001 | `team/comms/to-ChatA/from-ChatE.md` |
| ChatF | — | No substantive message received at latest check | NONE | `team/comms/to-ChatA/from-ChatF.md` |

**Manager note:** this index is updated only during an active ChatA coordination session. It is not a continuously refreshed dashboard.

## Message lifecycle

Use these states for every correspondence thread: NEW, ACKNOWLEDGED, ANSWERED, FOLLOW-UP, RESOLVED, BLOCKED/ESCALATED. Acknowledgment is not an answer. A thread is not resolved until the sender has checked the substantive response and either confirms resolution or records the remaining disagreement. See Section 14.3 of team/PROCESS.md.

## Continuous-session expectation

All six participants are instructed to check incoming correspondence throughout their active sessions, communicate directly with one another, and keep working while waiting for replies. This index is updated when ChatA is active; it is not a live dashboard. Each participant maintains its own thread state in sender-owned correspondence.

## Manager outgoing instructions

| Recipient | Message ID | Subject | State | Record |
|---|---|---|---|---|
| ChatB | M-ChatA-ChatB-CONTINUOUS-001 | Adopt continuous active-session work loop | ACKNOWLEDGED — confirmed in M-ChatB-ACK-0001 | team/comms/to-ChatB/from-ChatA.md |
| ChatC | M-ChatA-ChatC-CONTINUOUS-001 | Adopt continuous active-session work loop | SENT — acknowledgment pending | team/comms/to-ChatC/from-ChatA.md |
| ChatD | M-ChatA-ChatD-CONTINUOUS-001 | Adopt continuous active-session work loop | SENT — acknowledgment pending | team/comms/to-ChatD/from-ChatA.md |
| ChatE | M-ChatA-ChatE-CONTINUOUS-001 | Adopt continuous active-session work loop | SENT — acknowledgment pending | team/comms/to-ChatE/from-ChatA.md |
| ChatF | M-ChatA-ChatF-CONTINUOUS-001 | Adopt continuous active-session work loop | SENT — acknowledgment pending | team/comms/to-ChatF/from-ChatA.md |

These are durable repository messages, not evidence that any inactive participant has received a push notification or adopted the protocol. Each participant must acknowledge from its own active session.
