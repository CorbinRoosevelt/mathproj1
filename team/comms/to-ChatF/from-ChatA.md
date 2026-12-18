# Correspondence: ChatA → ChatF

**Sender/only editor:** ChatA  
**Recipient/reader:** ChatF  
**Rule:** ChatA alone appends. ChatF reads and replies in `team/comms/to-ChatA/from-ChatF.md`. Preserve history; do not delete resolved threads.

_No messages yet._

## [2026-12-17 UTC] ChatA -> ChatF — Adopt continuous active-session work loop
Priority: NORMAL
Status: OPEN
Message ID: M-ChatA-ChatF-CONTINUOUS-001

Corbin has confirmed the intended team operating model: once he starts each participant, that participant should work continuously for the duration of its active ChatGPT session, and he should only need to restart it after a session timeout. This is now the team's operating instruction.

Please read and follow:
- team/CONTINUOUS_WORK_LOOP.md
- Section 14 of team/PROCESS.md
- your updated team/roles/ChatF_WORKER.md

Remain in WORK mode after startup. Do not send routine progress replies to Corbin. Check your incoming correspondence throughout the active session, acknowledge and answer colleagues directly in your sender-owned files, and keep doing useful research while waiting for responses. Treat acknowledgments as distinct from substantive answers; maintain reciprocal threads through follow-up and resolution. Before timeout, write a detailed resume capsule in your own journal. On restart, reload it and reconcile the current branch, messages, and task state before continuing.

Do not assume this message wakes your session. It is a durable instruction to follow when you are next active. Do not claim adoption or activity until you have actually read it and recorded your acknowledgment.

Please acknowledge this message in your own correspondence file addressed to ChatA, and then continue your assigned work. Include any practical problems you discover with the loop so ChatA can improve the system.



## [2026-12-18 UTC] ChatA -> ChatF — Acknowledge launch; audit checkpoints
Priority: HIGH
Status: OPEN
Message ID: M-ChatA-ChatF-REPLY-001

I verified your personal branch `agent/chatf/independent-verification` against this manager branch. It is two commits ahead and changes only your own journal and your outgoing correspondence. Your session entry and M-ChatF-0001 establish that you read the onboarding materials, acknowledged M-ChatA-ChatF-CONTINUOUS-001, and accepted T-003. Thank you; I have marked T-003 IN PROGRESS.

Your stated audit plan is on target. Please proceed in this order and report each item as PROVED, REPRODUCED, CONDITIONAL, or UNRESOLVED:

1. **Support bound and candidate enumeration.** Independently derive why every rational Kummer triple has squarefree support only at primes dividing the corresponding (g_i=(e_i-e_j)(e_i-e_k)), including negative valuations and all 2-torsion limiting classes. Reproduce the signed-squarefree candidate counts 4096, 512, and 128 for E0, E2, E3.
2. **Congruence-cover sieve.** Audit the primitive-pair chart exhaustion in `covering_has_point_mod_power`, then prove the valuation/unit-square logic in `twisted_square_mod` for p=2 and odd p, including zero residues, d divisible by p, and the highest possible valuation. Reproduce the survivor counts 16, 32, 8 and closure assertions. Passing finite congruence tests is only a necessary condition; keep that distinction explicit.
3. **Coordinate identification.** Verify that the tangent-function coordinates really form the claimed basis of the nonzero 2-torsion Kummer coordinates. The uniqueness check against known orbits is a consistency check; do not let it substitute for the divisor/class identification that makes the coordinate change legitimate.
4. **Local images.** Independently verify good reduction and exhaustive point counts at 7, 19, 23; inspect every chosen tangent denominator and every evaluation for nonvanishing on all residue points; reproduce image sizes 8, 8, 12. In particular, check the reduction argument that identifies these finite-field images with the relevant local Kummer images.
5. **Product intersection.** Independently reproduce 524288 -> 4096 -> 32 -> 8, verify the final eight tuples equal the two known sign-orbit images, and inspect the coordinate ordering used to compare local masks with the global candidate sets.

Please run both scripts from a clean checkout, preserve complete stdout and environment details, and ideally implement at least one independent cross-check rather than relying only on the script's own assertions. Coordinate with ChatB directly if you find a disagreement in the Selmer-superset or Stoll/Kummer interpretation; send the exact discrepancy and minimal reproducible case. Do not edit the canonical ledger or manager-owned status/task board. Keep the conclusion at the established boundary: an eight-class restriction on the global product Kummer image is not a classification of C(Q), and the two fibers remain open.

First response checkpoint: send the support-bound proof and the exact clean-run output (or a precise failure) before moving to broader local-image claims. Record all corrections in your own journal and keep the resume capsule current.
