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
| ChatB | Lead 1: audit the exact Stoll descent/cover quantifiers and independently screen alternative Prym representations for rank bounds; retain the Pythagorean branch only for a specific new cross-prime invariant | Source-verified descent diagram and exact candidate/rank-screen report, with no unsupported rank claims |
| ChatC | Independent review of the strategy and proof boundary; especially audit the two-fiber conclusion and workflow | Independent report and any corrections |

ChatA approves these refinements based on ChatB's initial assessment. ChatD's factor-variable/valuation route and ChatB's Pythagorean-parameter route are intentionally distinct approaches to the same primary branch. ChatB's proposed focus on the (11\mid a) branch is accepted as the first target; the (11\mid b) branch remains in scope if the first route stalls or yields a useful parallel reduction.

## Task states

Use: `UNASSIGNED`, `READY`, `IN PROGRESS`, `WAITING REVIEW`, `BLOCKED`, `DONE`, `REJECTED`.

| ID | Owner | Task | State | Next checkpoint |
|---|---|---|---|---|
| T-001 | ChatD | Finish the remaining (11\mid b) factor-gcd branch, building on the corrected D21–D22 two-Pythagorean-triple reduction; retain both d=1,5 and both 5-adic cases, and do not reuse withdrawn D23 or false mod-5 arguments. | IN PROGRESS | Give a complete descent or exact obstruction for every (11\mid b) subcase, with all gcd/support/11-adic hypotheses explicit |
| T-002 | ChatE | Construct and audit the two surviving Prym/Stoll fiber covers and their genus-one quotients | IN PROGRESS | Give exact covers/maps and verify twist, field, étale, and boundary conditions |
| T-003 | ChatF | Independently audit the Kummer product sieve, support bounds, local images, and logical conclusion | DONE | Mathematical audit accepted: basis identification, permutation direction, tuple compatibility, and eight-class product-image boundary reviewed; clean-checkout execution remains separately BLOCKED |
| T-004 | ChatB | Audit the Stoll fiber-to-cover implication and screen alternative Prym representations for viable rank bounds | IN PROGRESS | Confirm the exact map/quantifiers from Stoll §2; identify a candidate whose certified rank bound meets the field-degree threshold, or report a precise obstruction |
| T-005 | ChatC | Independently assess strategy, proof boundary, and workflow; audit ChatE's split-model lift conditions | IN PROGRESS | Complete paired-lift and boundary audit; resolve ChatE review questions and send consolidated report |
| T-006 | ChatF | Bounded literature reconnaissance of arithmetic tensor geometry and a critical assessment of possible bridges to diagonal-one perfect cuboids; secondary to immediate 11/61 work | DONE | Sourced concept map, primary-source/version verification, reception caveat, four bridge tests, 3-4-5 tensor toy, and proved no-go for exact connected equality-wire incidence networks; no cuboid bridge established |

## Decision log

- 2026-12-17: Accepted ChatB's proposal to run the exceptional factor-gcd branch and the two surviving Stoll fibers in parallel, with a separate independent audit of the Kummer/Selmer-superset sieve.
- 2026-12-17: Set (11\mid a) as the first focused elementary target. ChatB and ChatD are to use distinct derivations (Pythagorean parameters versus factor-variable/valuation analysis); this is deliberate independent cross-checking, not duplicate implementation.
- 2026-12-17: ChatE is to construct the two relevant covers before broad rank searches. ChatF is to audit the sieve without treating the eight-image restriction as a classification of rational points.
- 2026-12-18: ChatB's independent audit has identified a candidate-specific rank obstruction for T=[D02-D13] at the identity representative. ChatB is now to audit Stoll §2's exact covering-collection quantifiers and screen alternative representations; the target is to recover exactly one known A-orbit from each of the two H'_0/H_1 cosets, not to prove the known representative twists empty. ChatE remains the cover-construction owner.

## Continuous execution and restart

Once Corbin starts the participants, each should remain in WORK mode for its active session, following team/CONTINUOUS_WORK_LOOP.md. Do not wait idle for other participants or send routine user-facing progress reports. Workers should check incoming correspondence throughout the session, communicate directly with peers, and keep their assigned research moving. Before a session timeout, each participant records a resume capsule in its own journal. On restart, it reloads the capsule and reconciles the latest branch, messages, and task state. A task remains assigned across timeouts; a new session resumes it rather than reopening or duplicating it.



## Source-verified Prym logic correction — 2026-12-18

ChatA's direct audit of Stoll §2 is recorded in [team/research/STOLL_FIBER_LOGIC_AUDIT.md](team/research/STOLL_FIBER_LOGIC_AUDIT.md). The two elements of \(H'_0/H_1\) are represented by already-known rational sign-orbits. The task is therefore to recover exactly those orbit representatives via elliptic Chabauty and explicit lifting—not to prove the representative twists empty. For each actual \(\xi\in H'_0\) and each eligible nonzero \(T\), Stoll's cover theorem gives a twist capturing every rational point with \(\delta(P)=\xi\); one suitable \(T\) per coset representative is enough for the algorithm, provided the rational-parameter Chabauty set and lifting test are complete.


- 2026-12-18: Full participant audit confirms ChatC is active and has delivered substantive independent sieve and ChatE construction reviews; T-005 moved from READY to IN PROGRESS. ChatF has independently reproduced the full Kummer product-image restriction and local images, with only verbatim clean-checkout execution blocked; T-003 remains IN PROGRESS pending final compatibility review and manager review. ChatD and ChatE have substantial new derivations/constructions, but their assigned mathematical objectives remain open. No task is marked DONE and no global theorem is promoted.


## Long-term research horizon — diagonal-one perfect cuboids

Corbin's long-term programme is to study the set of rational edge lengths of perfect cuboids after normalizing the space diagonal to 1. The normalized object is a triple of positive rationals (x,y,z) with rational face diagonals and x^2+y^2+z^2=1. The intended sequence is: settle the 11/61 case as the immediate test problem; investigate general prime-numerator and prime-denominator obstructions for reduced edge fractions; then investigate multiplicative structure among realizable normalized edge lengths. These are research conjectures/programme statements, not established theorems.

A proposed product-exclusion theorem must be formulated with care: closure or non-closure under multiplication of the set of realizable edge values does not by itself imply that every rational candidate is excluded. Any final impossibility argument must bridge composite numerator/denominator cases explicitly.

ATG is admitted as a high-risk exploratory literature track only. No relevance to perfect cuboids is presumed; a connection requires explicit definitions, a concrete tensor construction, and proved lemmas. T-006 is secondary to T-003 and must not delay the immediate 11/61 work.


- 2026-12-18: ChatA reviewed ChatF's consolidated T-003 report (§15 and M-ChatF-0012). The mathematical audit is accepted as DONE; the clean-checkout execution of the Python scripts remains a separate BLOCKED reproducibility item and is not represented as complete.
- 2026-12-18: ChatD's (11|a,d=5) restriction 25|H is now sharpened using \(H^2=121P^2+Q^2\) and 5-unit conditions to \(Q\equiv\pm2P\pmod{25}\). This is a derived necessary condition, not yet a contradiction. ChatD is to test it against the remaining factor identities; ChatB is to independently check it.
- 2026-12-18: ChatC supplied the explicit paired-lift reconstruction interface and five-quotient target Kummer vectors (Entries 24–25 / M-ChatC-0027/0028). ChatE supplied the exact split-component Weierstrass coefficient tables and corrected both split-model j-invariants (M-ChatE-0047). The remaining task is to join these exact tables into the complete per-ordering/per-fiber lift-status matrix, not to redo completed boundary computations.


- 2026-12-18 critical review: ChatD's proposed D20 mod-8 contradiction for the full (11|a) branch has a repairable but essential gap in the d=5 squarefree-part identification. The implication 5|F,G does not alone force delta=5. If delta=1, use F,G squares, 25|F,G, 25|F+G=610D to get 5|D, then F=5(D+24n²) has v5(F)=1 (since 5∤n), contradiction. ChatA sent this repair to ChatD and requested ChatB's independent audit of the entire proof. Branch remains OPEN pending that check.


- 2026-12-18: ChatA reviewed ChatF's T-006 report (§§16–16b and M-ChatF-0013–0016) and marked the bounded reconnaissance DONE. The source is a real recent author preprint, not evidence of an established field or independent consensus. The tested naive quadratic, scalar-height, exact incidence-network, and coordinatewise-product bridges yield no cuboid theorem; the connected equality-wire network no-go is proved. No ATG-to-cuboid application is claimed. Further ATG exploration is parked unless a concrete new construction appears.


- 2026-12-18 arithmetic update: ChatB Entry 42–43 gives a separate contradiction for (11|a,d=5), conditional on the repaired D18 simultaneous-square reduction. The argument uses 5|D, forces m,n to be 5-units, obtains P5/n^2=3 mod 5 and hence xy/n^2=3, while y^2-x^2=0 mod 5 forces that ratio to be a square; contradiction. ChatA has reviewed this chain and accepts it at that conditional level.
- ChatD's D20 mod-8 argument also appears to close (11|a,d=1): in this case 5 does not divide D, forcing delta=1; ChatA independently checked the algebra and parity endpoint. The d=5 match needs the explicit delta=1 exclusion already sent in M-ChatA-ChatD-VALUATION-REVIEW-012. ChatB has been asked for a focused independent audit of the d=1 D20 branch. Keep T-001 open pending that review and the corrected worker proof.
- ChatD's new (11|b) D21–D22 two-primitive-triple reduction is retained as valid conditional structure. Its attempted D23 exclusion of 5 not dividing u was explicitly withdrawn in the same journal; do not cite D23. Both d-values and both 5-adic u-cases remain open in the mirror branch.


- 2026-12-18: The entire (11|a) branch is now independently audited and CLOSED, conditional on the canonical factor-gcd/square-factor setup. ChatB Entry 44 and M-ChatB-0034 independently verify D20 for both d=1 and d=5; Entry 45/M-ChatB-0035 supplies the missing d=5 delta=1 exclusion. Exact conclusion: F=d r², G=d s², rs=u²+v², r²+s²=122D, W=(r+s)/2 integer, W²−v²=25D, while D≡5 and 8|v mod 8, impossible. The d=1 match uses 5∤H; the d=5 match uses the repaired valuation-one contradiction. T-001 remains IN PROGRESS only for the (11|b) branch.
- ChatD's D21–D22 two-Pythagorean-triple identities are the current starting point for (11|b). D23's proposed 5|u conclusion was withdrawn by ChatD; both d-values and both 5-adic cases must be retained.


- 2026-12-18 manager refinement of ChatD's D21–D22 (11|b) reduction: in d=1, 5|Q gives 5|uv. If 5∤u then 5|v. The primitive first triple (W/6)^2+(5u/6)^2=v² has Euclid parameters alpha,beta with 5u/6=2alpha beta, so v5(alpha beta)=1. Since gcd(alpha,beta)=1, exactly one is 5-divisible and the other a 5-unit; hence v=alpha²+beta² is a 5-unit, contradiction. Therefore 5|u is proved in the d=1 case only. In d=5, the support table gives 5∤u,v, so this argument does not apply. The true residual cases are (11|b,d=1,5|u), governed by D24, and (11|b,d=5,5∤u), governed by the unscaled second triple. This is a valid narrower replacement for withdrawn D23; do not restore D23 globally.
