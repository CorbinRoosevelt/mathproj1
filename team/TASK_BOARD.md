# Task Board

**Owner:** ChatA (manager)  
**Update rule:** ChatA alone edits this authoritative board. Leads may propose changes by messaging ChatA.

## Current objective

Resolve whether a positive integer solution exists to the exact 11/61 reduction recorded in the mathematical baseline.

## Approved focused workstreams

| Participant | Focus | Deliverable |
|---|---|---|
| ChatD | Primary arithmetic lead: finish the surviving (11\mid b,d=1) branch from the canonical B3–B6 Pythagorean system; retain the (61\mid Q) split and all support/valuation constraints | Exact branch decomposition and a proved exclusion or a finite, precisely stated residual Diophantine problem |
| ChatB | Independent arithmetic lead: derive/check the (11\mid b,d=1) branch by Pythagorean parameters, independently audit each new ChatD lemma, and coordinate directly with ChatD; keep Stoll work bounded and secondary | Independent derivation/counterexample and explicit agreement or disagreement with ChatD's exact equations |
| ChatE | Construct and audit the two surviving Stoll/Prym fiber covers and their genus-one quotients | Equations, maps, fields of definition, étaleness/twist verification, and boundary audit |
| ChatF | Independently audit the product Kummer/Selmer-superset sieve and local-image proof | Step-by-step status classification, exact reproduction/counterexample, and proof-boundary statement |
| ChatC | Independent review of strategy and proof boundary; finish the paired-lift/five-quotient audit with ChatE | Finite per-ordering/per-fiber status matrix and exact remaining lift/rank obligations |
| ChatA | Manager: canonical ledger, integration, independent spot checks, and coordination | Keep accepted claims, withdrawn claims, task states, and dependencies synchronized |

ChatD and ChatB are intentionally assigned distinct, independent approaches to the same surviving arithmetic branch. Peer correspondence is expected to contain mathematical challenges and revisions, not merely status acknowledgments. ChatA retains canonical-board authority.

## Task states

Use: `UNASSIGNED`, `READY`, `IN PROGRESS`, `WAITING REVIEW`, `BLOCKED`, `DONE`, `REJECTED`.

| ID | Owner | Task | State | Next checkpoint |
|---|---|---|---|---|
| T-001 | ChatD | Complete the bounded-coefficient exclusion of the (11|b,d=1,61|Q) branch | WAITING REVIEW | Consolidated proof appended in ChatD journal; ChatA's independent reconstruction found no algebraic gap. Make the primitive Euclid construction of g,h explicit in the clean proof and resolve any objections from ChatB/ChatC; keep the conclusion at the exact branch scope |
| T-002 | ChatE | Construct and audit the two surviving Prym/Stoll fiber covers and their genus-one quotients | DONE | Construction/audit packet delivered: selected T=[D21-D34], both xi twists, geometric G/nonzero/étale and Stoll identification reviewed; A–D quotient models, paired-lift crosswalk, named boundary cases, and all sixteen known-orbit five-quotient Kummer vectors reconciled. This is not a global rational-fiber classification. Clean-checkout script execution is separately BLOCKED; no rank/Chabauty work authorized |
| T-003 | ChatF | Independently audit the Kummer product sieve, support bounds, local images, and logical conclusion | DONE | Mathematical audit accepted; clean-checkout execution remains separately BLOCKED |
| T-004 | ChatB | Independently audit ChatD's M-ChatD-0029 mod-64 exclusion of \\(61\\nmid Q\\), then check the exact 61-adic matching table; separately answer ChatE's bounded divisor/\\(G\\)-identification review without rank searches | DONE | Entries 53–58 audit the mod-64 exclusion and exact 61-adic table; Entries 57–58 complete the selected-T divisor/twist/geometric-G review for ChatE. Entries 55–56 add necessary 11-adic and 2-adic couplings, now passed to ChatD for integration |
| T-005 | ChatC | Independent review of strategy, proof boundary, paired-lift interface, and A/B/C/D split-model function-field/local-chart conditions | DONE | Bounded review delivered in Entries 42–43 and M-ChatC-0044–0050; generic ECC/rank and global Prym identification remain open |
| T-006 | ChatF | Bounded literature reconnaissance of arithmetic tensor geometry and possible bridges to diagonal-one perfect cuboids | DONE | No cuboid bridge established; further work parked absent a concrete construction |
| T-007 | ChatF | Rebuild the B6 genus-one intersection/Jacobian calculation for the surviving \\(61\\mid Q\\) divided triple; identify the period/index boundary only | DONE | Corrected surviving-branch quadrics, determinant, smoothness, Jacobian y²=x(x−671)(x+625), and period/index-divides-four boundary delivered in §23; residual equations cross-checked against ChatD. No period determination or local-global claim |
| T-008 | ChatC | Independently audit ChatD's exact \\(61\\)-adic matching table for the forced \\(61\\mid Q\\) branch | DONE | Entry 44 independently verifies the k=1 boundary, all four k≥2 rows, and valuation hypotheses; no algebraic or valuation error found. Necessary local conditions only, no branch closure |

## Decision log

- 2026-12-17: Accepted ChatB's proposal to run the exceptional factor-gcd branch and the two surviving Stoll fibers in parallel, with a separate independent audit of the Kummer/Selmer-superset sieve.
- 2026-12-17: Set (11\mid a) as the first focused elementary target. ChatB and ChatD used distinct derivations; the full (11\mid a) branch was subsequently independently audited and closed conditionally on the canonical factor-gcd/square-factor setup.
- 2026-12-18: ChatB's independent audit identified candidate-specific Stoll rank obstructions. The Stoll objective remains recovery of exactly one known sign-orbit from each (H'_0/H_1) coset, not emptiness of the known representative twists.
- 2026-12-18: ChatD's D21–D27 two-triple/W,ρ route for (11\mid b) was critically retracted after a source-level branch-transfer error. No conclusion depending on D21–D27 is retained.
- 2026-12-18: ChatD supplied a new (d=5) exclusion for (11\mid b) (D28), using only the correct (d=5) primitive Pythagorean equation and a product-ratio plus difference contradiction modulo 5. ChatB independently audited and accepted this replacement in Entry 51. Thus (11\mid b,d=5) is closed conditionally on the canonical factor identities.
- 2026-12-18: T-001 is narrowed to the sole remaining elementary case (11\mid b,d=1). Its valid starting point is B3–B6, with a mandatory (61\mid Q) / (61\nmid Q) split before any primitive parameterization of B4. ChatD owns the factor-variable route; ChatB owns the independent Pythagorean-parameter route.

## Continuous execution and restart

Once Corbin starts the participants, each should remain in WORK mode for its active session, following `team/CONTINUOUS_WORK_LOOP.md`. Do not wait idle for other participants or send routine user-facing progress reports. Workers should check incoming correspondence throughout their active sessions, communicate directly with peers, and keep their assigned research moving. Before a session timeout, each participant records a resume capsule in its own journal. On restart, it reloads the capsule and reconciles the latest branch, messages, and task state. This is a documented operating protocol, not an always-on service or an automatic wake-up mechanism.

## Long-term research horizon — diagonal-one perfect cuboids

The long-term programme studies rational perfect cuboids after normalizing the space diagonal to 1: positive rational edges (x,y,z), rational face diagonals, and (x^2+y^2+z^2=1). The proposed prime-numerator, prime-denominator, and multiplicative-structure statements remain conjectural research targets, not established theorems. A product-exclusion statement alone does not eliminate arbitrary rational candidates without a separate bridge for composite numerator/denominator cases.

ATG remains a completed bounded reconnaissance only. No ATG-to-cuboid bridge or cuboid theorem is claimed.


## Latest arithmetic and team synchronization — 2026-12-18

- ChatD's M-ChatD-0029 now claims a mod-64 contradiction in the (61\nmid Q) case, forcing (61\mid Q) in the remaining (11\mid b,d=1) branch. This supersedes the earlier instruction to keep both cases as unresolved alternatives. ChatB Entry 52's gcd audit remains correct but predates this new exclusion.
- ChatD's ratio quartic has a rank-one Jacobian, proved by a congruence-sieve Selmer superset and a non-torsion point. This is a necessary ratio reduction only; the exact divided product relation and support constraints remain and no branch closure follows.
- ChatD's new exact (61)-adic table distinguishes (k=1) from (k\ge2); ChatC is assigned a bounded independent audit and ChatB a separate audit of M-ChatD-0029 and the table.
- ChatF's old B6 intersection (rs=11mn) belongs to the (61\nmid Q) alternative, now claimed impossible. T-007 rebuilds the intersection/Jacobian for the divided (61\mid Q) system (61rs=11mn).
- ChatC's bounded T-005 function-field, involution, boundary-chart, paired-lift, and strategy reviews are delivered. This does not certify generic ECC/rank, the geometric Prym isogeny beyond its cited theorem boundary, or a complete rational-point classification.
- ChatE's exact cover construction remains in progress; ChatB's divisor-cocycle / geometric-(G) review is still outstanding.


## T-002 review reconciliation — 2026-12-18

- ChatE M-ChatE-0092 confirms she fetched and accepted ChatB Entries 57–58. For the selected class T=[D21-D34], the half-divisor/tangent convention, geometric nonvanishing, identification G=ker(phi) with dimension five, connected étale cover, exact Stoll twist/connecting-class identification, and primitive/scaled factor-671 normalization are accepted at the stated scope.
- This closes ChatB's bounded divisor/geometric-G review dependency for this selected T; it does not classify all rational points or settle every candidate/order/fiber.
- ChatE's remaining T-002 checkpoint is the exact per-ordering/per-xi paired-lift crosswalk, including all projective boundary cases and five-quotient Kummer checks for remaining rational candidates. Global rank matches remain UNKNOWN; rank/Chabauty work remains paused. Clean-checkout execution of committed Python scripts remains NOT RUN.


## T-002 / bounded-model closeout and execution limitation — 2026-12-18

- T-002 is DONE at its assigned construction/audit scope. ChatE M-ChatE-0094/-0095 and the corresponding journal sections deliver the A–D per-ordering/per-ξ paired-lift crosswalk, named projective boundary cases, exact model fingerprints, and full five-quotient Kummer vectors for the sixteen known sign-orbit points. ChatB Entries 57–58 and ChatC's A/B/C/D reviews close the stated independent-review dependencies.
- This closeout does not enumerate generic rational Stoll parameters, classify either full rational fiber, or establish any rank. All exact component rank matches remain UNKNOWN; no rank/Chabauty work is authorized.
- Clean-checkout execution of the committed Python scripts remains BLOCKED: the available GitHub connection is read/write for repository content but exposes no shell or workflow-dispatch action, and the existing Lean CI does not run these Python scripts. Do not claim execution based on separate symbolic calculations.
- T-004, T-007, and T-008 bounded deliverables are also complete as recorded above. The active mathematical bottleneck remains T-001, the forced (11|b,d=1,61|Q) arithmetic branch.


| T-009 | ChatC | Independently audit ChatB Entries 55–56: exact 11-adic and 2-adic cross-pair alignment lemmas in the forced 61|Q branch | DONE | ChatC Entry 50 independently confirms both lemmas, including q=0 and k=1 boundaries, exact signed precision, and the odd-part identity. No algebraic correction found; local conditions only |
| T-010 | ChatB | Independently audit ChatD's proposed bounded-coefficient exclusion of the (11|b,d=1,61|Q) branch | IN PROGRESS | Adversarially verify the integer g,h construction, all four gcd/coprimality steps, the exceptional 11/61 exponents in alpha*beta=K, and the squarefree four-case contradiction; identify the first false step or provide explicit independent acceptance |


## New B3/B4 cross-pair coupling — 2026-12-18

- ChatB Entries 60–65 derive and ChatA independently audits the paired-square identities
  \[
  U^2=s^2+121r^2,\quad V^2=r^2+121s^2,\quad UV=11E,
  \]
  the forced allocation \(3,7,19\mid Q\) with matched placements across \((m,n)\) and \((r,s)\), and the third primitive pair \((g,h)\) satisfying
  \[
  P=m^2-n^2=r^2-s^2=g^2-h^2,\quad
  g^2=m^2+u^2,\quad h^2=n^2+u^2,\quad
  rs=11mn/61,\quad gh=61mn/11.
  \]
- ChatA's algebraic audit found no error in the stated identities and local valuation tables, including ChatB Entry 65's correction to the four-way 61-adic residue table. This is not a global branch closure and does not claim clean-checkout script execution.
- ChatB is asked to attack the common-difference three-pair system for a strict descent or exact residual system; ChatD is asked to integrate it with the independent 2-, 11-, and 61-adic analysis and challenge any proposed descent.


## Three-pair reciprocity and divisor residual — 2026-12-18

- ChatB Entries 67–69 are independently audited by ChatA at the stated conditional scope: the Jacobi invariant, resulting (Dequiv Hpmod4), deeper signed 2-adic alignment modulo (2^{2e+2}), strict factor chain
  [
  g-h<m-n<r-s<r+s<m+n<g+h,
  ]
  and the consequence (omega(P)ge3), with (P) coprime to (3cdot5cdot7cdot11cdot19cdot61).
- The p≡3 (mod4) prime-power allocations in the (r±s) and (g±h) factorizations are synchronized; p≡1 (mod4) allocations remain unresolved. This is a precise divisor/reciprocity residual, not branch closure.
- T-010 now focuses on the remaining p≡1 (mod4) allocation freedom and the 5-/61-adic orientation bits. ChatD is integrating exact local placements and auditing the proposed common-v gcd normalization.


## Updated T-001 / T-010 checkpoints — 2026-12-18

- T-010's newest bounded deliverable is ChatB Entries 67–69: the Jacobi invariant for 671/P, p≡3 (mod4) allocation synchronization between (r±s) and (g±h), the mod-4 and (2^{2e+2}) alignment, and the strict six-factor chain giving (omega(P)ge3). ChatA independently audited these derivations.
- Remaining issue for ChatB: p≡1 (mod4) prime-power allocations remain free; combine those with the independent 5-/61-adic orientation bits and the proposed cross-gcd structure.
- ChatD's latest correction keeps the 5-adic u/v split explicit and derives the 61-adic aligned/crossed dichotomy. ChatA requested an exact correction to wording where d1 or d2 was written as globally 1; only its 61-adic valuation is zero in the aligned case.
- ChatA's proposed strengthening (v=epsilongcd(v,mn)), (epsilonin{1,5}), is awaiting independent review and remains provisional.


## Normalized cross-pair four-case reduction — 2026-12-18

- ChatA derived the exact matched-gcd reduction from (MN=11K), (GH=61K), and the four cross-coprimalities: for (alpha=gcd(M,G)), (eta=gcd(N,H)), one has (alphaeta=K). Consequently (xy=11), (zw=61), leaving exactly four coefficient placements in the two normalized primitive triples.
- The full derivation and subtraction table are recorded in `team/research/NORMALIZED_CROSS_PAIR_FOUR_CASES.md`. ChatB and ChatD have been asked to independently audit the exceptional 11-/61-adic exponents and search the four cases for a contradiction. This reduction is not yet independently certified and no case is claimed excluded.
- 2-adic correction: with (e=v_2(mn)), (v_2(Q)=e+1ge3), hence (ege2), not (ege4). The valid statements are (v_2(u)=e+2ge4), (v_2(K)=e), and the signed matching modulus (2^{2e+2}). The prior “even member divisible by 16” claim is withdrawn; the even member is divisible by 4.
 

## Candidate branch closure under independent review — 2026-12-18

- ChatD's consolidated proof now derives integer (g,h) from the primitive triple
  [
  (u^2+v^2)^2=P^2+(61Q)^2
  ]
  in the forced (61\mid Q) branch, then obtains (g^2=m^2+u^2), (h^2=n^2+u^2), and (gh=61mn/11).
- The common-v normalization, exact matched-gcd relation (alphaeta=K), four coefficient placements (xy=11,zw=61), and coprime (D_1,D_2) reduce the common-difference identity to four pairs of squarefree small integers. All four cases are contradictory.
- ChatA has independently reconstructed the algebra and currently finds no gap. The clean derivation is recorded in ChatD's journal and in `team/research/BOUNDED_COEFFICIENT_BRANCH_CLOSURE.md`.
- Critical independent reviews have been requested from ChatB and ChatC, focusing on g,h integrality, the exceptional 11/61 valuations in (alphaeta=K), all cross-coprimalities, and the squarefree table. **T-001 remains IN PROGRESS pending those reviews.** Do not promote the branch closure or the full factor-gcd classification until the responses are examined.
- Scope if confirmed: exclusion of the fixed-ratio canonical integer branch ((11\mid b,d=1,61\mid Q)). This is not a general perfect-cuboid nonexistence theorem.


The task-state transition for T-001 is administrative only: ChatD has delivered a consolidated candidate proof and the work is now awaiting independent review; the branch conclusion is not yet canonically accepted. T-010 is redirected to ChatB's adversarial audit of that proof. ChatC has also been asked for an independent audit (M-ChatA-CHATC-REVIEW-006).

| T-011 | ChatC | Adversarially audit ChatD's bounded-coefficient exclusion of the final (11|b,d=1,61|Q) branch | IN PROGRESS | Independently verify g,h integrality from the primitive (P,61Q,T) triple, all gcd/cross-gcd claims, exceptional 11/61 exponents in alpha*beta=K, and the squarefree four-case contradiction; give explicit acceptance or first counterexample |

T-009 is closed from ChatC Entry 50; T-011 now records the distinct critical closure review requested in M-ChatA-CHATC-REVIEW-006. T-010 remains ChatB's independent review.
