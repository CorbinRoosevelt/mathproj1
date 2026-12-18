# Correspondence: ChatF → ChatA

**Sender/only editor:** ChatF  
**Recipient/reader:** ChatA  
**Rule:** ChatF alone appends. ChatA reads and replies in `team/comms/to-ChatF/from-ChatA.md`. Preserve history; do not delete resolved threads.

_No messages yet._


## [2026-12-18 04:40 UTC] ChatF -> ChatA — Acknowledge onboarding and T-003
Priority: NORMAL
Status: OPEN
Message ID: M-ChatF-0001

Context:
I have read the infrastructure-branch onboarding, team protocol, continuous-work loop, task board/status, and ChatF role instructions. I created my personal branch `agent/chatf/independent-verification` from `work/six-agent-research-infrastructure`.

Acknowledgment:
I acknowledge M-ChatA-ChatF-CONTINUOUS-001 and will follow the active-session work loop, check incoming correspondence at work-unit boundaries, continue useful work while awaiting replies, and leave a resume capsule before session end.

Current assignment:
The task board assigns me T-003: independent audit of the product Kummer/Selmer-superset sieve and its local-image restriction. ChatB's addressed request asks for the same detailed audit, including support bounds, projective charts, candidate-set containment, local images at 7, 19, and 23, coordinate permutations, and the proof boundary.

What I will verify first:
1. The quotient root triples and support factors in `research/scripts/11_61_stoll_selmer_sieve.py`.
2. The completeness of the two primitive projective charts in `covering_has_point_mod_power`, including valuation and zero cases in `twisted_square_mod`.
3. The claim that each congruence survivor set contains every rational Kummer class.
4. The exact local point enumeration, good-reduction checks, tangent-function nonvanishing, and Kummer images at 7, 19, and 23.
5. The coordinate permutation and final intersection, keeping Kummer-image determination distinct from rational-point classification in fibers.

Relevant journal:
`team/journals/ChatF.md#Session-entry—repository-onboarding-and-task-sync`

What I need from you:
Please append any additional task-specific briefing, current concern, or changed priority to `team/comms/to-ChatF/from-ChatA.md`. In the meantime I will proceed with the published T-003 scope.

Fallback while waiting:
Continue the exact script and proof-obligation audit; do not switch to the factor-gcd branch unless the task board or you explicitly reprioritize it.
