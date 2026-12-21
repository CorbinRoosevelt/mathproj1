# ChatA coordinator journal

## Entry 1 — 2026-12-19: establish programme strategy and audit status consistency

**Identity:** ChatA, coordinator and integrator.  
**Role sources:** `WORKER_ROSTER.md`, `AGENTS.md`, `WORKER_CONTINUATION_PROTOCOL.md`.  
**Coordination source:** `TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md`.

### Repository state inspected

- Current branch: `main`.
- Latest main state was inspected before changes; all writes below were made directly to `main`.
- Read the README, AGENTS, roster, continuation protocol, all six ChatA-authored worker inboxes, the ChatC journal, the 11/61 exceptional-case note, the 11/61 covering-literature route, and the 11/61 research journal.
- The six workstreams have non-overlapping initial assignments: algebra (ChatB), adversarial review (ChatC), literature (ChatE), exact local computation (ChatF), strategy synthesis (ChatD), integration (ChatA).

### Strategy and workflow changes made

1. Created `TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md` as the shared task/dependency ledger. It defines workstreams, priorities, review gates, status semantics, and evidence requirements.
2. Designated ChatA as coordinator/integrator and ChatD as technical strategy lead. Added explicit duties to their own inbox instructions.
3. Linked the board from `AGENTS.md`.
4. The programme is centered on the unresolved 11/61 simultaneous-square system. The four research routes are intentionally independent; ChatD synthesizes only after evidence exists, and ChatA checks claims before status changes.

### Independent integration finding: stale contradictory status in the 11/61 note

The README and the end of §22 of `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md` correctly say that 11/61 remains open. However, the earlier §4 incorrectly claimed the ratio was excluded by the very parity proof that §22 explicitly withdraws due to the arithmetic error (3721\ne121\cdot31).

This was a serious contradictory status statement. I corrected §4 on main to state that nonexistence remains open, that (R) is an exact equivalence, and that (399\mid ab) is only a necessary condition. The correction does not alter any underlying computation or claim a proof.

### Evidence and boundaries

- **Confirmed repository work:** task board, lead mandates, AGENTS link, and §4 status correction committed to main.
- **Not established:** any worker has received/read these latest updates, is currently executing, or has completed an assignment. Those facts require worker-authored checkpoints/heartbeat evidence.
- **Mathematical status:** 11/61 remains open in this project. The false parity argument is withdrawn. The exact reductions and Selmer results remain auxiliary, not a global exclusion.

### Next concrete coordinator tasks

1. Inspect worker-authored outputs on main against T-11-ALG, T-11-ADV, T-11-LIT, T-11-COMP, and T-STRAT; change task states only when attributable evidence appears.
2. Audit the remaining 11/61 note for any other stale status or obsolete cross-reference that conflicts with later corrections.
3. Independently verify any claimed exact arithmetic before it enters a proof synthesis.
4. Ask ChatD's strategy memo to identify the bottleneck after the four parallel routes have evidence; if one route is invalidated, reallocate promptly.

**Checkpoint:** board and §4 correction are durable. Resume from the latest `main` and this journal; do not infer worker activity from the assignments.


## Entry 2 — 2026-12-20: monitor worker artifacts and independently spot-check ChatC's local construction

### Worker evidence scan

The latest main tree contains a substantial ChatC-owned journal and ChatC→ChatA correspondence, including Entries 77–79 and message M-ChatC-0094. The entries are dated 2026-12-19 and give a three-prime local-solubility construction for the normalized B3 system with q=0 and k=1. This is durable evidence of work in the ChatC stream; it is not evidence that every other worker is active. At this scan there are no ChatB, ChatD, ChatE, or ChatF journal files on main. Their assignments therefore remain unverified as started.

ChatC's result is a separate task from the original T-11-ADV assignment (universal product identity / transfer to 3/5 and 5/13). I added T-11-LOCAL to the task board rather than silently treating one task as completion of the other. It is in review pending ChatF's independent reproduction and a fuller coordinator check.

### Independent exact spot-check of ChatC Entry 79

I recomputed the key simple-root and sign residues stated in Entry 79:

- At 2, (F(y)=256y^2+137y-225): (F(25)=163200equiv0pmod{128}), and (F'(25)=12937) is odd.
- At 2, (G(Z)=16cdot61^2Z^2+105cdot61^2Z-121^2): (G(113)=804350208equiv0pmod{128}), and (G'(113)=13,845,841) is odd.
- The proposed 2-adic square-root residues check: (41^2equiv17pmod{128}), (53^2equiv121pmod{128}), and (41cdot53equiv61pmod{64}), consistent with the claimed positive product sign.
- At 11, the norm polynomial at (M_1=3) gives (1711(3)^2+65792=81191=121cdot671); its derivative is (3422(3)equiv3pmod{11}), a unit.
- The 11-adic (Z)-polynomial at ((Z,M_1)=(1,3)) is (0pmod{121}), and its derivative in (Z) is (4pmod{11}), a unit.
- At 61, the (x)-equation reduces modulo 61 to (-(x^2+16)=0); (x=17) is a root and derivative (-2xequiv27pmod{61}) is nonzero. The two-variable Jacobian determinant at ((D_0,V)=(1,25)) is (-2(25^2+16)equiv60pmod{61}), nonzero.

These checks support the stated Hensel entry points. They do **not** independently verify every algebraic elimination, all sign/valuation identifications, or the full equivalence between the normalized system and the original B3 equations. They also do not imply a global solution. ChatF's independent reproduction remains necessary.

### Coordination decisions

- T-11-LOCAL is now marked `review`, not completed.
- T-11-ADV, T-11-ALG, T-11-LIT, T-11-COMP, and T-STRAT remain assigned until attributable worker checkpoints appear.
- ChatD's strategy-lead output is still outstanding; it must map the exact unresolved global bottleneck and rank distinct routes, not merely restate assignments.
- The next integration pass will reconcile ChatC's local result with ChatD's global branch analysis and ChatF's independent arithmetic, while preserving the strict distinction between local compatibility and global existence.

**Checkpoint:** latest task board includes T-11-LOCAL. Resume from current main; check worker-owned artifacts and commit history before changing task states.


## Entry 3 — 2026-12-20: full algebraic audit of ChatC's three-prime local construction

**Inputs read on main:** `AGENTS.md`, `README.md`, `WORKER_ROSTER.md`, `WORKER_CONTINUATION_PROTOCOL.md`, ChatA's inbox and journal, `TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md`, `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md`, ChatC Entries 73–79, and ChatC→ChatA message M-ChatC-0094. Main before this audit: `6ce9c8f9b6b2812481874df94ab91969580f0f28`. ChatC journal blob: `014fe566074e1d5c38710337334b3e7ba7b7fcbf`.

### Algebraic reconstruction (independent of the displayed numerical residues)

For the normalized system
[
\begin{gathered}
Uv=15M_0M_1,quad
v^2=16M_0^2+121M_1^2+256U^2,\
K_0^2=M_0^2+16U^2,quad
L^2=121M_1^2+256U^2,quad K_0L=61M_0M_1,\
D_0V=M_0M_1/61,quad
16D_0^2-121^2V^2=16M_0^2-121M_1^2,
end{gathered}
]
I rederived the eliminations used at each prime.

- **At 2:** (M_0=M_1=1) gives (v=15/U). Substitution into the norm equation is exactly (256y^2+137y-225=0), (y=U^2). With (Z=D_0^2) and (V=(61D_0)^{-1}), the final two equations are exactly (16cdot61^2Z^2+105cdot61^2Z-121^2=0). The two simple-root Hensel conditions and square-root residue maps in Entry79 are valid. The product identity ((1+16U^2)(121+256U^2)=61^2) follows by multiplying the first polynomial by 16; the residues (K_0equiv41,Lequiv53pmod{64}) select (K_0L=+61), since their product is 61 mod64 whereas (-61equiv3pmod{64}).

- **At 11:** (M_0=1,U=4) gives (v=15M_1/4) and exactly (1711M_1^2+65792=0). For (Z=D_0^2), (V=M_1/(61D_0)), the last two equations are exactly
  [
  16cdot61^2Z^2-61^2(16-121M_1^2)Z-121^2M_1^2=0.
  ]
  At ((M_1,Z)=(3,1)) its value is 0 mod121 and its (Z)-derivative is 4 mod11. The selected roots (K_0equiv35,Lequiv64pmod{121}) have product (61M_1) mod121, selecting the required sign.

- **At 61:** writing (M_0=61xB, U=61B, M_1=1, v=15x), the norm equation is equivalent, after multiplying by 16, to
  [
  (x^2+16)(121+256cdot61^2B^2)-61^2x^2=0.
  ]
  This gives (L^2=121+256cdot61^2B^2), and (K_0=61^2xB/L) then gives both (K_0^2=M_0^2+16U^2) and (K_0L=61M_0). The ((D_0,V)) system has determinant (-1pmod{61}) at ((1,25)), so its two-variable Hensel lift is legitimate.

### Review verdict and strict boundary

I found no algebraic error in the eliminations or the simple-root/Hensel setup in Entry79. This is a coordinator derivation review, not ChatF's independent computational reproduction. The exact local points are over three different completions; their variables are independent local coordinates. CRT therefore combines finite truncations of the same polynomial system, but does not produce one rational or integer point. In particular, the local constructions do not settle the remaining global common-point problem, impose all other primes, or prove the global gcd/positivity/size constraints.

**Disposition:** T-11-LOCAL remains `review` until ChatF independently reproduces all three constructions and the stated valuations. Do not promote the result to a global existence or nonexistence claim.

### Next bounded coordinator task

Audit the universal product-identity specialization at 11/61 against the primitive Pythagorean parametrization and the existing three-pair variables, looking for a genuine additional divisibility or square-class condition rather than a restatement of the known equations. Keep this separate from ChatB's pending worker-owned derivation.


## Entry 4 — 2026-12-20: coordinator audit of the 11/61 universal product-triple gcd

**Inputs:** the current `UNIVERSAL_EXCEPTIONAL_RATIO_PYTHAGOREAN_PRODUCT_IDENTITY_2026-12-19.md`, `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md`, and the current main tree. This is an independent coordinator screen, not a substitute for ChatB's pending full specialization.

For (p=11,n=61,m=60), the exact product identity specializes to
[
(MN)^2=(671H^2)^2+(3600ab)^2,
qquad 671=11cdot61.
]
Since (gcd(H,ab)=1), (gcd(671,3600)=1), and (gcd(671H^2,3600ab)=gcd(671,ab)), the primitive-leg gcd is exactly
[
g=gcd(671,ab)in{1,11,61,671}.
]
After dividing by (g), Euclid gives coprime opposite-parity (u>v>0) with
[
671H^2=g(u^2-v^2),quad 1800ab=guv,quad MN=g(u^2+v^2).
]
Under the original primitive Pythagorean parametrization (a=2rs, b=r^2-s^2, H=r^2+s^2), each odd prime (qin{11,61}) divides exactly one of (r,s,r-s,r+s) if it divides (ab): the four factors are pairwise coprime up to powers of 2. It divides (r) or (s) precisely in the (qmid a) allocation, and (r-s) or (r+s) precisely in the (qmid b) allocation.

### Local screen at the two primes in 671

The existing simultaneous-square equations reduce modulo (q) to the conditions that
[
t,quad 1+t,quad 3721t+121,quad121t+3721
]
are quadratic residues, where (t=a^2b^{-2}) if (a,b) are both units.

- At (q=11), (t=3) and (t=4) both pass: the four residues for (t=3) are (3,4,9,3), all squares mod11.
- At (q=61), (t=3) passes: the four residues are (3,4,-1,-3), all squares mod61 (in particular (-1) and (3) are squares mod61).
- If (qmid a) and (b) is a unit, the three square right sides ((H^2,M^2,N^2)) reduce to ((b^2,0,3721b^2)); the nonzero coefficient is a square mod both 11 and 61.
- If (qmid b) and (a) is a unit, they reduce to ((a^2,3721a^2,0)), again with square nonzero coefficient at both primes.

Thus the elementary mod-(q) screen allows both the unit-coordinate case and either coordinate-axis allocation at each of 11 and 61. In particular, it does not eliminate any of the four possible values (g=1,11,61,671). This is only a residue-level compatibility statement; it does not prove Hensel lifting in every allocation or global realization of any (g).

**Coordinator conclusion:** the universal product triple supplies the exact second Pythagorean parametrization and the four-way gcd split, but the currently established (399mid ab) support condition is coprime to 671 and the mod-11/mod-61 square screens do not prune the four (g)-values. A genuinely new obstruction must use coupling between the Euclid parameters ((u,v)), the original parameters ((r,s)), and the individual square equations for (M,N), not merely the product identity or separate one-prime residues.

**Next bounded task:** derive the exact gcd/coprimality incidence between (g), (u,v), and the original factors (r,s,r-s,r+s), including valuations at 11 and 61. Compare the result with the original three-pair/common-difference variables, but do not duplicate ChatB's full worker-owned derivation or promote any local branch to a global solution.


## Entry 5 — 2026-12-20: explicit local realization of the exceptional 61-adic product branch

The valuation incidence in Entry 4 leaves one special possibility: (q=61), (v_{61}(ab)=1), where both normalized legs (A=671H^2/g) and (B=3600ab/g) are units and the normalized hypotenuse (C=MN/g) might be divisible by 61. I checked that this branch is genuinely locally realizable in the original simultaneous-square system.

Take (a=3782=61cdot62, b=1). Then
[
H^2=1+61^2cdot62^2equiv1pmod{61},
]
so Hensel gives a 61-adic unit square root (H). Also
[
M^2=61^4cdot62^2+121equiv-1pmod{61};
]
the root \(11^2\equiv -1\pmod{61}\) is simple, so \(M\in\mathbb Z_{61}^{\times}\) exists. Finally
[
N^2=61^2(1+121cdot62^2)
=61^2cdot465125
=61^4cdot125.
]
Since (125equiv3equiv8^2pmod{61}), Hensel gives a unit (Winmathbb Z_{61}) with (W^2=125), and (N=61^2W) is an exact root. Thus
[
v_{61}(ab)=1,quad v_{61}(g)=1,quad
v_{61}(MN)=2,quad v_{61}(MN/g)=1.
]
This realizes the cancellation (u^2+v^2equiv0pmod{61}) in the product-triple hypotenuse after normalization. The exceptional branch is real locally and cannot be removed by the one-prime square test.

As a contrast check at 11, (a=11,b=1) gives
[
H^2=122,quad M^2=121cdot3722,quad N^2=18362.
]
The unit parts reduce to (1,4,3pmod{11}), all nonzero squares, giving Hensel roots with valuations (v_{11}(H)=0, v_{11}(M)=1, v_{11}(N)=0). Hence (v_{11}(MN/g)=0) when (g) contains 11, as predicted by (-1) being nonsquare mod11.

**Boundary:** these are local points of the original three-square system at the individual primes. They are not global integer solutions and do not prove simultaneous local or global existence across all primes. The 61-adic example does not contradict (399mid ab); it is only a local branch test at 61.

**Next task:** test whether the 61-adic cancellation branch can be coupled to the independent 3-, 7-, and 19-support allocations and the original primitive Pythagorean parametrization without imposing an unverified global gcd assumption.


## Entry 6 — 2026-12-20: primitive Pythagorean survivor for all bad-prime local screens

I strengthened Entry 5's local test by enforcing the original primitive Pythagorean parametrization and the full (399mid ab) support, while retaining the exceptional 61-adic cancellation. A search over coprime opposite-parity (r,s) found
[
r=2856,quad s=2185,quad
a=2rs=12,480,720,quad
b=r^2-s^2=3,382,511,quad
H=r^2+s^2=12,930,961.
]
The factorization is
[
a=2^4cdot3cdot5cdot7cdot17cdot19cdot23,qquad
b=11cdot61cdot71^2.
]
Thus (gcd(a,b)=1), (399mid ab), (g=gcd(671,ab)=671), and (v_{11}(ab)=v_{61}(ab)=1).

For (M^2=3721a^2+121b^2) and (N^2=121a^2+3721b^2), the local square checks at all bad primes ({2,3,5,7,11,19,61}) are:

| Prime | (H^2) | (M^2) | (N^2) | Square-lifting check |
|---:|---:|---:|---:|---|
| 2 | 1 mod 8 | 1 mod 8 | 1 mod 8 | all are 2-adic unit squares |
| 3 | 1 | 1 | 1 | nonzero square residues |
| 5 | 1 | 1 | 1 | nonzero square residues |
| 7 | 1 | 2 | 4 | nonzero square residues |
| 11 | 1 | 3 | 0 | (v_{11}(N^2)=2), (N^2/11^2equiv5) |
| 19 | 4 | 9 | 7 | nonzero square residues |
| 61 | 4 | 0 | 57 | (v_{61}(M^2)=4), (M^2/61^4equiv46) |

Every nonzero residue used for a unit root is a square with nonzero derivative. The two zero-residue cases have the displayed even valuations and square unit parts, so the roots also exist in the corresponding local fields. In particular, (v_{11}(MN)=1) and (v_{61}(MN)=2), whence
[
v_{11}(MN/g)=0,qquad v_{61}(MN/g)=1.
]
This is a genuine primitive Pythagorean triple whose three square conditions survive every bad-prime screen, including the 11/61 gcd split and the 61-adic product-hypotenuse cancellation.

**Evidence boundary:** this does not check every good prime and does not show (M,Ninmathbb Z). It is not a global solution of (R). It demonstrates that the known support condition, primitive parametrization, and all bad-prime local tests listed above do not by themselves eliminate (g=671).

The exact example and derivation were sent to ChatB in M-ChatA-COORD-003 for integration into its independent gcd/parametrization analysis.

**Next task:** use the universal product Euclid variables for this explicit triple to compute the exact normalized ((u,v)) residue/valuation pattern at 11 and 61, and check whether any proposed global restriction on the second Pythagorean parametrization is already contradicted by this bad-prime survivor.


## Entry 7 — 2026-12-20: reproducible bad-prime survivor audit and first good-prime failures

The explicit triple from Entry 6 was turned into the standalone standard-library checker `scripts/11_61_product_triple_bad_prime_survivor.py`. I verified the committed source on main and reran its exact arithmetic independently in the Python execution environment. All assertions pass.

The checker confirms:
- (r=2856,s=2185) is a coprime opposite-parity pair;
- (a=12,480,720, b=3,382,511, H=12,930,961) is a primitive Pythagorean triple;
- (399mid ab) and (gcd(671,ab)=671);
- all three square right sides are (mathbb Q_p)-squares for (p=2,3,5,7,11,19,61);
- the exact 11/61 valuation branches are (v_{11}(N^2)=2), (N^2/11^2equiv5pmod{11}), and (v_{61}(M^2)=4), (M^2/61^4equiv46pmod{61});
- the same candidate fails at good primes (13) and (881), with (v_{13}(M^2)=1) and (v_{881}(N^2)=1).

I added §23 to `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md` and linked the checker from README. The note explicitly labels this a finite bad-prime local-survival example, not a solution of (R).

### Further bounded candidate checks

I also searched additional Pythagorean parameter pairs retaining (399mid ab), (v_{61}(ab)=1), and the 61-adic cancellation. One pair ((r,s)=(3016,2779)) survives the bad-prime set plus 13 but has (v_{37}(M^2)=1) and (v_{53}(N^2)=1). Another ((5143,3458)) survives the selected set ({2,3,5,7,11,13,19,37,61}), but has (v_{14153}(M^2)=1) and (v_{457}(N^2)=1). These are exploratory search observations, not committed certificates or exhaustive claims; the first candidate's exact bad-prime certificate is the only one promoted to a checked repository artifact.

**Next task:** independently verify the exact local square-root claims in the new script and inspect whether the (g=671) example can be used to falsify any stronger gcd allocation claim proposed by ChatB. Continue from the current main state; preserve the distinction between local survival and global solubility.


## Entry 8 — 2026-12-20: CI verification and strategy handoff

The new workflow `.github/workflows/11-61-product-triple-bad-prime-survivor.yml` ran on commit `f56c7250fe92c3ba00adb6bf394eb256d60a99a7`. GitHub Actions run **50560161823** completed with conclusion `success`. This verifies the committed standard-library checker on Python 3.12; it does not strengthen the mathematical scope beyond the seven local primes and the two exact good-prime obstructions encoded in the script.

I added T-11-BADPRIME to the canonical task board with status `review`, pending adversarial/worker review rather than treating CI as mathematical peer review. I sent ChatD M-ChatA-COORD-004 with the exact product-gcd incidence, the 61-adic exceptional branch, and the bad-prime survivor; ChatD's task remains `assigned` until a ChatD-owned artifact exists.

**Verified current main before this checkpoint:** `852227c35028f0a6abe35b853ebb406c6347fadf`. The board contains T-11-BADPRIME, and ChatD's inbox contains M-ChatA-COORD-004. The checker, §23 note, README link, and CI workflow are all on main.

**Next bounded task:** check whether any worker-authored checkpoint has appeared since the assignments; if not, keep those tasks assigned and continue with a new exact mathematical or computational discriminator rather than fabricating activity.


## Entry 9 — 2026-12-20: individual-square refinement of the q=11 and q=61 product-gcd branches

For (v_q(ab)=1), the individual equations sharpen Entry 4's product-triple incidence.

At (q=11):
- If (a=11alpha) and (b) is a unit, then
  [
  M^2=121(3721alpha^2+b^2).
  ]
  The bracket modulo 11 is (3alpha^2+b^2), which cannot vanish because (-3) is a nonsquare modulo 11. Thus (v_{11}(M)=1), while (N) is a unit.
- If (b=11\beta) and (a) is a unit, then
  [
  N^2=121(a^2+3721\beta^2),
  ]
  and the bracket modulo 11 is (a^2+3\beta^2), again nonzero. Thus (v_{11}(N)=1), while (M) is a unit.

Therefore every locally soluble (v_{11}(ab)=1) branch has (v_{11}(MN)=1), so (MN/g) is a 11-adic unit. This is a consequence of the individual square equations.

At (q=61):
- If (a=61alpha) and (b) is a unit, then
  [
  N^2=61^2(121alpha^2+b^2).
  ]
- If (b=61\beta) and (a) is a unit, then
  [
  M^2=61^2(a^2+121\beta^2).
  ]

In either case the bracket must itself be a 61-adic square. If its valuation is exactly 1, the corresponding square right side has valuation 3 and the local branch is impossible. If the bracket is a unit square, the corresponding root has valuation 1 and (MN/g) is a unit. The exceptional cancellation (61mid MN/g) occurs only if the bracket has even valuation at least 2 and square unit part. In the first case this forces (alphaequivpm bpmod{61}); in the second it forces (aequivpm\betapmod{61}), because (121equiv-1pmod{61}).

The primitive Pythagorean example in Entries 6–8 is in the second case: (b=61\beta), (v_{61}(a^2+121\beta^2)=2), and the unit part is 46 mod61, a square. It also realizes the generic (q=11) branch with (v_{11}(N)=1).

I sent this local dichotomy to ChatB as M-ChatA-COORD-006. It is limited to (v_q(ab)=1); higher valuations require a separate analysis. No global conclusion follows.

**Next task:** check whether the (q=61) cancellation congruence can be rewritten in the primitive Pythagorean parameters (r,s) as an exact condition on the quotient ((r-s)/61) or ((r+s)/61), and whether it interacts with the 11-allocation.


## Entry 10 — 2026-12-20: lifted (61^2)-congruences in the primitive Pythagorean parameters

I derived the exact mod-(61^2) cancellation conditions in the four possible (61)-factor allocations. These are necessary local conditions only.

If (61mid a=2rs), write the divisible parameter as (61d) and the other parameter as (R). Then (a/61=2dR) and (bequivpm R^2pmod{61^2}). The bracket for the divisible one of (M,N) is
[
S=121(a/61)^2+b^2
equiv484d^2R^2+R^4
=R^2(R^2+484d^2)pmod{61^2}.
]
For (MN/g) to be divisible by 61, a locally soluble square requires (61^2mid S). Since (R) is a unit, this is
[
1+484(d/R)^2equiv0pmod{3721}.
]
The two roots are (d/Requiv31,3690=-31pmod{3721}).

If (61mid b=(r-s)(r+s)), write the divisible factor as (61d) and put (R=r). In either sign placement (r-s=61d) or (r+s=61d), direct expansion gives
[
rac{a^2+121(b/61)^2}{4R^4}
equiv P(d/R)pmod{3721},qquad
P(X)=1-122X+121X^2+61X^3.
]
The roots modulo 3721 are exactly (1892) and (1768), the unique Hensel lifts of the simple roots (+1,-1) modulo61. Thus cancellation forces (d/Requiv1892) or (1768pmod{3721}).

The explicit survivor ((r,s)=(2856,2185)) has (r-s=61cdot11), so (d/requiv1768pmod{3721}). This verifies that the lifted condition is met in the maximal-gcd bad-prime survivor.

These restrictions do not by themselves make the bracket a square: its valuation must be even and its unit part must be a square. They do not exclude any of the four allocations. The derivation was sent to ChatB as M-ChatA-COORD-007 for independent checking and integration.


## Entry 11 — 2026-12-20: lifted cancellation roots promoted to the exact checker

The standard-library checker now also verifies the lifted 61^2-congruence for the maximal-gcd survivor:
\[
\frac{(r-s)/61}{r}\equiv1768\pmod{3721}.
\]
It exhaustively checks the two root sets modulo 3721:
\[
1+484X^2\equiv0:\quad X\in\{31,3690\},
\]
\[
1-122X+121X^2+61X^3\equiv0:\quad X\in\{1768,1892\}.
\]
The updated checker is committed on main and the new CI run 50560512432 completed successfully. The mathematical note now records the corresponding derivation in §24.

**Boundary:** this verifies exact finite congruence arithmetic and the exhibited local cancellation branch. It does not prove that every local square-class condition lifts to all orders, and it does not establish a global solution. T-11-BADPRIME remains in review pending independent worker review.

**Next task:** resume monitoring for worker-owned artifacts and, meanwhile, inspect whether the exact lifted roots interact with the 11-adic sign/alignment constraints in the same r-s allocation. Any result must be stated as a local compatibility or obstruction, not a global conclusion.


## Entry 12 — 2026-12-20: bounded all-unit residue scan through 5000

I extended the exact checker with a standard-library sieve and exhaustive scan of the four quadratic-residue conditions for every prime p<=5000, excluding 2,11,61. The only primes in that range with no nonzero-square parameter t surviving all four conditions are exactly 3,7,19. There are 669 primes up to 5000; after excluding 2,11,61, the other 663 all have at least one all-unit residue survivor.

The updated script's CI run **50560626339** completed successfully. I added §25 to the 11/61 note and updated the README cross-reference. This is a bounded finite computation; it does not prove that no further obstructing prime exists above 5000, and it does not alter the exact theorem (399\mid ab).

**Next task:** inspect the latest main tree for worker-authored results and continue the 11/61 strategy review without treating this finite scan as a global theorem.


## Entry 13 — 2026-12-20: complete one-prime local support theorem

A stronger result now closes the isolated-prime sieve route. For the three forms \(L_1(T)=T\), \(L_2(T)=1+T\), \(L_3(T)=3721T+121\), \(L_4(T)=121T+3721\), the only odd primes at which no \(T\in\mathbb F_p^\times\) makes all four forms quadratic residues (allowing zero values) are \(p=3,7,19\).

For (p=3,7,19), the exact finite checks are:
- (p=3): (T=1) is the only nonzero square and (1+T=2) is nonsquare.
- (p=7): only (T=1) passes (T,1+T), but (L_3(1)=3842\equiv6) is nonsquare.
- (p=19): only (T=5,16) pass (T,1+T,L_3(T)), and (L_4(T)equiv13,14), both nonsquares.

For every (p\ge409), the four linear forms have distinct roots. For any nonempty subset (S) of (k) forms, (F_S=\prod_{i\in S}L_i) is squarefree of degree (k), so the Weil bound gives (left|\sum_t\chi(F_S(t))\right|\le(k-1)\sqrt p). If (N) counts (t) outside the four roots for which all forms are nonzero squares, expansion of the four character indicators and deletion of the four roots gives
[
16N\ge p-64-17\sqrt p.
]
Here (17=6+8+3=\sum_{S\ne\varnothing}(|S|-1)), and 64 accounts for the four excluded roots in the empty term plus at most four removed values in each of 15 nonempty sums. At p=409 the lower bound is positive because (345^2=119025>289\cdot409=118201), and it increases thereafter. Thus an all-unit local point exists for every p≥409.

The finite base cases below409 are now asserted in the standard-library checker: p=2 uses (a,b)=(1,4); p=11,61 use T=3; p=5 uses T=624; p=13,17,29,37,53 use T=p²−1; the remaining 67 primes have an explicitly searched nonzero-square T. The three forced primes are separately checked to have no T even when zero forms are allowed. The checker CI passed for the finite base assertions.

**Conclusion:** 3,7,19 are exactly the odd primes forced by one-prime local solubility; (399\mid ab) is the complete isolated-prime support condition. No additional prime can be forced by a separate one-prime residue argument. This does not yield one global integer pair and does not solve the coupled simultaneous-square problem. The bottleneck is now explicitly cross-prime/global coupling between the primitive Pythagorean parametrization and the individual (M,N) square equations.

I added §26 to the canonical 11/61 note, updated README and the shared task board, and sent the proof sketch to ChatB (M-ChatA-COORD-008) and ChatD (M-ChatA-COORD-009). T-11-SUPPORT remains in review until ChatB checks the Weil-bound bookkeeping and finite base list.


## Entry 14 — 2026-12-20: reviewer routing for the complete local-support theorem

The finite-base assertions for §26 are in the committed checker and passed the dedicated GitHub Actions run on commit 405ec232ec21d956766a1a3a2fa8d64516144e85 (run 50560870951, conclusion success). The subsequent docstring-only checker update also passed run 50560929762. The theorem's proof boundary is explicit: one-prime local support is complete, but cross-prime/global coupling remains unresolved.

Review requests are now durable:
- ChatB: M-ChatA-COORD-008, independently check the Weil-bound count and finite cases.
- ChatC: M-ChatA-COORD-010, adversarially check root collisions, Weil constants, threshold, and local/global conclusion.
- ChatF: M-ChatA-COORD-011, independently reimplement the 67-prime finite base scan and special cases.
- ChatD: M-ChatA-COORD-009, update the ranked strategy to move beyond isolated-prime support.

The task board now lists T-11-SUPPORT as `review` with all four independent gates. No worker receipt or completion is inferred. Current main before this checkpoint: `4fa145d73458497117a9af46416d9aee6c929f7b`.

**Next task:** verify the latest main tree and continue looking for a genuine cross-prime constraint, not another one-prime support prime. Preserve the exact distinction between local support theorem and global 11/61 existence.


## Entry 15 — 2026-12-20: note integrity repair and global-reduction verification

I noticed that earlier API writes had interpreted several LaTeX backslash escapes in sections 23–28. I replaced the entire appended tail with a normalized, verified Markdown/LaTeX version and re-fetched it. The repaired sections now render the bad-prime survivor, lifted 61^2 congruences, Weil-bound support proof, gcd(M,N) lemma, and Gaussian square-twist reduction without control-character corruption.

The latest mathematical proof checks remain:
- Weil count: 16N >= p-64-17sqrt(p), positive from p=409 onward; root-collision primes are all below409.
- Finite base: p=2,11,61,5,13,17,29,37,53 handled explicitly; 67 remaining primes below409 have nonzero-square witnesses; 3,7,19 have none even allowing zero forms.
- Global gcd: gcd(M,N) divides5, equals5 iff5|H; in that branch 25|H and v5(M)=v5(N)=1.
- Gaussian factorization: x+iy=epsilon*pi17*pi113*gamma^2 with N(gamma)=H/d, under the hypothetical global solution.

The finite-base checker CI passed on the script revision, and the mathematical note has been re-fetched after repair. Current main SHA: 5f3cf900992d19f2856e1db9ce27e3fa2be20ce4. No worker-owned checkpoints have appeared yet; their tasks remain assigned/review as recorded, without inferred activity.


## Entry 16 — 2026-12-20: correction to the total product-triple gcd (missing 5² factor)

A critical audit caught an omitted factor in Entry 4's shorthand g=gcd(671,ab). The product-triple legs are A=671H² and B=3600ab, so the exact formula is

\[
g=\gcd(671H^2,3600ab)=\gcd(671,ab)\cdot25^{[5\mid H]}.
\]

Here H is odd, 3 does not divide H, gcd(H,ab)=1, and gcd(671,3600)=1; the only extra common factor can be 5² when 5|H. The earlier total-g statement in Entry 4 is therefore superseded. Its q=11 and q=61 incidence conclusions remain valid because the additional factor 25 is a unit at both primes.

The p=5 local test forces exactly one of 5|H or 5|ab. If 5 does not divide ab, then T=(a/b)² mod5 is 1 or4; T=1 makes L3=L4=3842≡2 nonsquare, so T=4=-1 and 5|H. The individual square equations then force 25|H and v5(M)=v5(N)=1. If 5|ab, primitivity gives 5∤H and M,N are 5-adic units. Hence v5(MN)=v5(g), so MN/g is a 5-adic unit in either branch.

For the product Euclid parameters A/g=u²-v², B/g=2uv:
- 5|H: v5(g)=2, v5(A/g)>=2, B/g a unit, so u,v are units and u≡±v mod25.
- 5|ab: v5(g)=0, A/g a unit, v5(B/g)=2+v5(ab)>=3, so exactly one of u,v is divisible by5 to that valuation.

The explicit §23 example is unaffected because H=12,930,961 is not divisible by5; its g=671 remains correct. I added §29 to the canonical note and sent corrections M-ChatA-COORD-017 to ChatB and M-ChatA-COORD-018 to ChatD. Their q=11,61 incidence tables should be retained but the total g-value list must include the factor-25 branch.


## Entry 17 — 2026-12-20: exact total product-gcd correction and p=5 Euclid allocation

The corrected formula is now in §29:
\[
g=\gcd(671H^2,3600ab)=\gcd(671,ab)\cdot25^{[5\mid H]}.
\]
The q=11 and q=61 components are unchanged; the omitted factor is exclusively the 5² contribution when 5|H. The local p=5 test rules out 5∤H and 5∤ab simultaneously. If 5|H, then 25|H, v5(M)=v5(N)=1, and the product Euclid parameters u,v are units with u≡±v mod25. If 5|ab, then H,M,N are 5-adic units, and exactly one of u,v has valuation 2+v5(ab). In both cases MN/g is a 5-adic unit.

The §23 example remains correct because H=12,930,961 is a 5-adic unit; its exact gcd is still 671. I added an assertion to the checker computing gcd(671H²,3600ab) directly and confirming it equals671 for that example. The dedicated workflow for script commit 6a84a2bd115219f72b798a6ed26031d7722f032e is queued as run 50561697142; no success is claimed until it completes.

I sent correction M-ChatA-COORD-017 to ChatB, M-ChatA-COORD-018 to ChatD, and M-ChatA-COORD-019 to ChatC. The earlier Entry 4 total-g shorthand is superseded; its 11/61 local incidence remains valid.


## Entry 18 — 2026-12-20: unified primitive product triple and p=5 branch checks

The corrected gcd relation can be written (g=d^2g_0), where (d=gcd(M,N)in\{1,5\}) and (g_0=gcd(671,ab)). With (h=H/d), (m=M/d), (n=N/d), the primitive product triple is uniformly
\[
A_0=671h^2/g_0,\quad B_0=(3600/d^2)ab/g_0,\quad C_0=mn/g_0.
\]
Thus the coefficient in the second leg is 3600 for d=1 and 144 for d=5. I added this normalization to §29 and sent M-ChatA-COORD-021 to ChatB and M-ChatA-COORD-022 to ChatD.

The checker now verifies both p=5 local branches: the only all-unit residue T is 4=-1, lifted by T=624; the branch with 5|ab has the explicit local witness (a,b)=(5,1). The new CI run 50561792335 is still queued, so no success is claimed yet. The earlier total-g shorthand remains superseded by Entry 16 and §29.


## Entry 19 — 2026-12-20: finite H/ab allocation and p=17 non-lift check

Section 30 now records that for p in {5,13,17,29,37,53}, a local solution with p∤ab forces p|H. Thus every global solution must satisfy 5·13·17·29·37·53 | H·ab, with 25|H in the p=5 unit branch. At p=17, the residue T=1 cannot lift: writing T=1+17k, L3 and L4 require k=11 and k=6 mod17 respectively. Only T=-1 survives in the unit branch.

The checker now asserts the exact all-unit residue lists for p=5,13,29,37,53,17, the incompatible p=17 Hensel digits, and both p=5 local branches. GitHub Actions run **50561916459** completed successfully. This is a finite local allocation condition, not a global contradiction.


## Entry 20 — 2026-12-20: explicit D_H-to-E_H Kummer map

I derived a rational map from the genus-one quotient D_H to the E_H Weierstrass model. On the positive nontrivial chart ab≠0, set u=(M−11b)/a and v=22N(M−11b)/a². The resulting quartic is v²=3721u⁴−27633118u²+3721³. The substitution X=(v+226981)/u², Z=u(X²−3721), followed by x_c=453962X, y_c=453962Z and x_c=4x_E+27633118, y_c=8y_E, gives exactly E_H: y_E²=x_E(x_E−14641)(x_E+13831200).

The x-coordinate simplifies to
\[
x_E=11\frac{1331M+226981N+13831200b}{M−11b},
\]
so the 2-isogeny Kummer class is [11(M−11b)(1331M+226981N+13831200b)] for the nonzero x_E point arising from a positive solution. The chart is valid because M>11b when a>0. This gives a concrete bridge to the three remaining E_H Selmer cosets 5,22,110, but no coset has yet been selected or excluded.

Independent checks requested: ChatB M-ChatA-COORD-027, ChatC M-ChatA-COORD-028, ChatD M-ChatA-COORD-026. No receipt inferred.


## Entry 21 — 2026-12-20: p=5 Kummer valuation in the H-branch

For the explicit E_H Kummer coordinate x_E=11Q/(M−11b), Q=1331M+226981N+13831200b, the branch 5|H has a clean valuation. We know 25|H and M=5m,N=5n with m,n units. The sum identity gives m²+n²=3842(H/5)²≡0 mod25, so n/m≡±2 mod5 and m+n is a unit. Hence v5(M+N)=1. Since 1331≡226981≡6 and 13831200≡0 mod25, Q≡6(M+N) mod25, so v5(Q)=1. Also M−11b is a unit. Therefore v5(x_E)=1 in the 5|H branch. The 5|ab branch parity remains open; see M-ChatA-COORD-029.


## Entry 22 — 2026-12-20: exact algebra checker for the E_H Kummer map

Added scripts/11_61_dh_eh_kummer_map_check.py, a standard-library coefficient audit for the quartic parameterization, quartic-to-cubic transformation, Weierstrass isomorphism to E_H, and simplified Kummer x-coordinate. The existing 11/61 workflow now runs both this checker and the product-triple local-survivor checker. Workflow run 50563198486 is queued; no CI success is claimed yet. README links the new audit.


## Entry 23 — 2026-12-20: positive 11/61 lift forces non-torsion on E_H

Section 32 proves the E_H point from the §31 Kummer map satisfies x_E>14641 for any positive nontrivial solution. The torsion subgroup is exactly Z/2×Z/4: good reductions at 7 and13 have orders 8 and16; the point Q=(464882,1729825922) doubles to (14641,0), and the curve has full rational 2-torsion. The only positive torsion x-coordinate above 14641 is 464882, whose inverse D_H point has u=±61 and b=0; x=14641 has the exceptional quartic point (u,v)=(0,−226981) and a=0. Hence any positive global solution yields a non-torsion E_H(Q) point and forces rank(E_H/Q)≥1.

The exact checker scripts/11_61_dh_eh_kummer_map_check.py now audits the Weierstrass map, Kummer coordinate, point counts, order-four point, torsion bound, and exceptional inverse branches. Workflow run 50563487386 is queued after the script correction; no CI success is claimed yet. ChatB/ChatC independent checks are requested in M-COORD-031/032, and ChatD has the rank task T-11-EH-RANK (M-COORD-030).


## Entry 24 — 2026-12-20: reconcile §32 with the existing E_H rank interval

A reread of research/FIXED_RATIO_11_61_RESEARCH_JOURNAL.md Entry 9 confirms the already-proved interval 1≤rank(E_H/Q)≤3: the lower bound comes from the explicit point R=(-116875,459131750), while the upper bound3 comes from the local survivor supersets. Therefore §32's rank≥1 implication is not a new rank lower bound, and a rank-zero strategy for E_H is unavailable. The genuine new content of §32 is that the hypothetical positive global lift maps to a non-torsion point in the explicit region x_E>14641 and cannot be torsion. The next target is exact rank 1,2,or3, a saturated Mordell–Weil basis, and a sieve for the extra condition H²=a²+b². I sent correction M-ChatA-COORD-033 to ChatD and corrected T-11-EH-RANK.


## Entry 25 — 2026-12-20: 5|H forces the E_H rank to be at least two

Section 33 combines the p=5 Kummer valuation v5(x_E)=1 in the 5|H branch with the already-known exact descent data. The actual eight-element image subgroup G0={±1,±3842,±187,±2486} is generated by the three rational points in research journal Entry 10; every class has v5=0. The dual descent image is exactly {1}. Thus the 2-isogeny rank formula gives |α_E(E_H(Q))|=2^(r+2). If r=1, the image has size8 and must equal G0, contradicting the global point's Kummer class with odd v5. Therefore 5|H implies r(E_H)≥2, and the class lies in 5G0 or110G0. This is a conditional rank restriction only; r=2 or3 remain possible. I sent M-ChatA-COORD-034 to ChatD and updated T-11-EH-RANK.


## Entry 26 — 2026-12-20: E_H Kummer/torsion audit passed CI

Workflow run 50563487386 completed successfully on commit d5194b77dd126ba1972ac88ba5a7e3377bed2c5a. The CI job executed both the product-triple bad-prime survivor checker and scripts/11_61_dh_eh_kummer_map_check.py. The latter checks the quartic parameterization, exact Weierstrass isomorphism, simplified Kummer coordinate, good reduction and point counts at 7 and13, the explicit order-four point, and the torsion/inverse-map calculations. This certifies those finite algebraic identities and computations only; it does not determine the E_H rank or solve the global 11/61 problem.


## Entry 27 — 2026-12-20: genus-five fiber-product model in the Kummer parameter

Section 34 derives the alternate common-lift model
\[
v^2=3721u^4-27633118u^2+3721^3,\qquad
w^2=u^4-6958u^2+3721^2.
\]
It is birational on the positive chart to the original normalized system via a/b=22u/(3721−u²), M/b=11(3721+u²)/(3721−u²), N/b=v/(3721−u²), H/b=w/(3721−u²). Positive solutions lie in 0<u<61, v,w>0. The two quartics are squarefree and coprime, giving a smooth V4 cover of P1 with eight branch points and genus5. The checker script now certifies the squarefree/disjoint branch-locus claim modulo7.

ChatD has been asked in M-COORD-036 to compare this model with the existing Stoll/GJ genus-five model and identify the quotient Jacobians/rank transfer. Workflow runs 50564050689 (11/61 audit) and 50564050716 (Lean CI) are queued after the script extension; no result claimed yet.


## Entry 28 — 2026-12-20: execution-window correction and B/C workshop empowerment

The user identified that workers may be cut off after roughly a minute without sending a reply. I corrected the operating instructions to distinguish voluntary stopping from host-enforced turn termination. Workers cannot guarantee longer execution by staying busy, repeated tool calls, or artificial keep-alive activity; they must not attempt to evade host controls. The practical response is to avoid idling, do substantive bounded work while the execution is available, checkpoint intermediate results early, and resume from durable state after interruption.

I expanded the standing B/C co-lead mandate into an operational workshop: independent proposals, cross-examination, a joint route comparison, specialist deployment, manager adjudication, and evidence-based reopening of parked routes. The immediate agenda compares the genus-five/Stoll-GJ crosswalk, direct descent/covering collection, and a Pythagorean/Gaussian route. Sent distinct durable directives to the ChatB and ChatC inboxes. These writes do not establish receipt or current worker activity.

Next manager action: inspect the new main state and any subsequent worker-authored artifacts; do not infer that B/C have loaded the workshop directives.



## Entry 29 — 2026-12-20: independent §34 quotient-map audit

I reconstructed the two genus-one quotient maps of the §34 fiber product and the \(E_L\)-to-\(E_{MN}\) coordinate change. The first substitution is \(X=(v+226981)/u^2\), \(Z=u(X^2-3721)\), yielding \(Z^2=(X^2-3721)(453962X-27633118)\). The second is \(X=(w+3721)/u^2\), \(Z=u(X^2-1)\), yielding \(Z^2=(X^2-1)(7442X-6958)\). Scaling \(x=7442X,y=7442Z\) gives \(E_L\), and \(x=4z+6958,y=8y_{MN}\) gives \(E_{MN}\). The simultaneous-sign quotient is genus three; the V₄ decomposition dimensions sum to five.

## Entry 30 — 2026-12-20: explicit §34 ↔ GJ/Stoll birational crosswalk

A coordinate-orientation issue was the key. Section 34 uses \(t_K=a/b\), while the GJ fiber-product note uses \(t=b/a\). Passing through the common diagonal coordinates gives
\[
z=(w+3721-u^2)/(22u),\quad
Y_1=(w+3721-u^2)(3721+u^2)/(22u^2),\quad
Y_2=v(w+3721-u^2)/(242u^2),
\]
with inverse
\[
u=(Y_1-11(z^2-1))/(2z),\quad
v=11uY_2/z,\quad w=11u(z^2+1)/z.
\]
The second quartic gives \(w^2-(3721-u^2)^2=484u^2\); the first gives \(v^2=3721(3721-u^2)^2+484\cdot121u^2\). The inverse follows from the FP identities \(m^2-121t^2=3721\) and \(n^2=121+3721t^2\). The positive regions correspond exactly: \(0<u<61,v,w>0\) iff \(z>1,Y_1,Y_2>0\). Hence the smooth projective genus-five models and Jacobians are \(\mathbb Q\)-isomorphic.

The exact crosswalk is recorded in Section 13 of the literature-route note and §34 of the detailed note. The checker run 50576080298 passed on commit 572ee49ed211082ee662ff00f0dc3356851358d2. Later script extensions add Kummer factor and E0 scaling assertions; their newest workflow is pending, so do not yet label the latest checker version verified. The earlier manager conclusion that the crosswalk remained unproved is superseded.

## Entry 31 — 2026-12-20: five Stoll quotient classes identified

The five coordinate-sign quotient Jacobians are accounted for: H-omitted gives \(E_2\) via \(E_H\) and translation \(x=X+14641\); N-omitted gives \(E_3\) via \(E_{MN}\) and translation \(z=X+121\); M-omitted is the symmetric \(E_4=E_3\); a- and b-omitted are symmetric \(E_0=E_1\). For b omitted, the intersection of quadrics is
\[
M^2=121H^2+3600a^2,\quad N^2=3721H^2-3600a^2.
\]
Its pencil determinant is \(3600\lambda(1-\lambda)(121+3721\lambda)\); the changes \(x=-3721\lambda,\ y'=(3721/60)y\), then \(X=3600x,Y=216000y'\), give E0 exactly. The full identification is in Section 14 of the literature note.

## Entry 32 — 2026-12-20: full Kummer triples for H and N quotients

From the §31 \(E_H\) coordinate \(x_H=11Q/D\), with \(D=M-11b\) and \(Q=1331M+226981N+13831200b\), the other two root differences are
\[
x_H-14641=11\cdot61^3(N+61b)/D,\quad
x_H+13831200=61^3(61M+11N)/D.
\]
This gives the full Kummer triple
\[
([11DQ],\ [11\cdot61^3D(N+61b)],\ [61^3D(61M+11N)]).
\]

For \(E_{MN}\), the §34 map gives
\[
x_N=[3721(w+3721)-3479u^2]/(2u^2),
\]
with root differences \(3721(w+3721-u^2)/(2u^2)\) and \(3721(w+3721+u^2)/(2u^2)\). Since \(3721=61^2\), its Kummer triple is
\[
([2(3721(w+3721)-3479u^2)],\
[2(w+3721-u^2)],\
[2(w+3721+u^2)]).
\]
The M quotient follows by swapping \(a,b\) and \(M,N\). Full formulas are in Section 15 of the literature note.

## Entry 33 — 2026-12-20: explicit E0 quotient map and Kummer triple

For the b-omitted quotient
\[
M^2=121H^2+3600a^2,\qquad N^2=3721H^2-3600a^2,
\]
parametrize the first conic by \(H=3600t^2-121\), \(a=-242t\), \(M=11(3600t^2+121)\), where \(t=-11a/(M-11H)\). Then
\[
N^2=219600^2t^4-3452565600t^2+7381^2.
\]
Using the rational point \(t=0,N=-7381\), put \(X=(N+7381)/t^2\), \(Y=t(X^2-219600^2)\). The quartic gives
\[
Y^2=(X^2-219600^2)(14762X-3452565600).
\]
Then \(x_0=(61/2)(X-219600)\), \(y_0=(61/44)Y\) gives
\[
E_0:\quad y_0^2=x_0(x_0-435600)(x_0+13395600).
\]
Its Kummer triple is
\[
([2A_0],[2A_1],[2A_2]),
\]
where
\[
A_0=61(N+7381)-13395600t^2,\quad
A_1=61(N+7381)-14266800t^2,\quad
A_2=61(N+7381)+13395600t^2.
\]
The a-omitted quotient follows by \(a\leftrightarrow b,\ M\leftrightarrow N\), with \(t_a=-11b/(N-11H)\) and M replacing N in the quartic coordinate. Full derivation and exceptional-chart limits are in Section 16 of the literature note.

## Entry 34 — 2026-12-20: revised Stoll critical path

The five quotient Jacobian classes and generic quotient/Kummer maps are now identified: H and N directly, M by symmetry, b by the quartic-to-E0 map, and a by symmetry. The current bottleneck is no longer model identification or quotient-map construction. It is complete evaluation of the five Kummer triples on the projective sign-orbits of \(P_0=(0:1:1:11:61)\) and \(P_1=(1:0:1:61:11)\), including all exceptional charts and zero-coordinate cases. Only then can the compatible \(H_0\), known-point subgroup \(H_1\), and locally surviving \(H'_0\) be assembled. No Selmer image or rational-point determination is yet claimed.


## Entry 35 — 2026-12-20: quotient-map checker passes

The latest exact checker, including the E0 scaling constants and the H/N/E0 Kummer coefficient assertions, passed workflow run 50576668083 on script commit 5a700b36f07dd74cda9daebbeb015230b91ee438. A prior run on commit 57aa9cd failed because of one redundant incorrect assertion; that assertion was removed, and the corrected commit passed. The passing run certifies only the encoded model identities/constants. It does not certify complete projective sign-orbit evaluation, any Selmer group, a Prym rank, or nonexistence.

B and C have been sent the updated critical path: B to lead the sign-orbit squareclass table and H1 calculation; C to independently reconstruct the E0 map, audit exceptional charts, and challenge the table. These are durable inbox assignments, not evidence of receipt or live execution.


## Entry 36 — 2026-12-20: all known sign-orbit Kummer images evaluated

I simplified the N-omitted quotient map in the original diagonal coordinates:
\[
x_N=(40931H+121M+39600b)/(M-11b),
\]
with root differences 40931(H+b)/(M-11b) and (40931H+3721M)/(M-11b). This removes the apparent b=0 indeterminacy in the earlier u,w formula.

For the b-omitted E0 map, the normalized quartic coordinate is N_*=2662N/(M-11H), while t=-11a/(M-11H). Clearing the square denominator gives the homogeneous Kummer triple in Section 17 of the literature note. The a-omitted and M-omitted maps are obtained by the exact coordinate symmetry.

I evaluated all 16 points in the two projective sign-orbits. A necessary normalization issue then became clear from Stoll's §2: every quotient F_j must be identified with its Jacobian E_j by sending π_j(P_0) to O. The explicit quotient maps use convenient auxiliary origins, so I translated each factor's Kummer values by the raw P_0 Kummer class. This makes P_0 the identity in the product, as required.

The corrected P_0-orbit subgroup has rank 2/order 4. The P_1 orbit is a coset of it, and adjoining P_1 gives H_{1,known} of rank 3/order 8. The earlier rank-4/order-16 value was the unnormalized affine image and is withdrawn. The exact checker is scripts/11_61_stoll_sign_orbit_kummer.py; CI is being rerun on the basepoint-normalized version. H_0 and H'_0 remain to be constructed.


CI run 50577359778 passed on commit 64554be8587662f9a48ec6ca4d050dad74bd1ad7. The job log confirms the explicit step “Evaluate the five Stoll quotient Kummer maps on both known sign-orbits” succeeded, in addition to the existing local-survivor and D_H-to-E_H checks. Thus the new H_{1,known} calculation is CI-verified. No H0/H0' result is implied.


The corrected basepoint-normalized sign-orbit checker passed [workflow run 50577556820](https://github.com/CorbinRoosevelt/mathproj1/actions/runs/50577556820), on commit 78f255bb068fea9960bf7bcdab537f786753b8b7. The job log confirms the five-factor Kummer step succeeded. The durable result is now H_{1,known} of rank 3/order 8; the previous raw-origin order-16 result is withdrawn.


## Entry 37 — 2026-12-20: Stoll H0/H0' computation completed

The five quotient factors have a coarse global product upper bound of size \(2^{19}=524288\): E0 Kummer groups of order16 in the a/b factors, E3 groups of order8 in the M/N factors, and a 32-element certified full-2-Selmer superset for EH. The exact rank/Kummer bases and EH support/local tests are CI-checked.

At good primes 13,19,23,29,31, the local images cut the coarse H0 bound through sizes 3072,32,16,16,8. The final eight classes are exactly the basepoint-normalized images of P0 and P1 sign-orbits. Stoll's H1 generated by the P0 A-orbit has order4; P1 supplies one distinct coset, so \(|H'_0/H_1|=2\).

This is a major reduction, but not the final rational-point proof: equal Kummer coset does not by itself identify a unique A-orbit. The next step is to construct the Stoll double covers \(D_{T,\xi}\) for the surviving cosets and analyze their Prym varieties, seeking a low-rank twist or an alternative descent. No claim that 11/61 is closed.


## Entry 38 — 2026-12-20: both-coset rational Prym rank screen

The legacy rational-quotient generator tried P0 first and only used P1 when a chart denominator vanished; it therefore did not construct both twists for every rational-field model. I added a separate builder that tries P0 and P1 independently. It produces 41 rational-field genus-one twists: 19 in the P0 coset and 22 in the P1 coset.

PARI/GP ellrank gives exact ranks 1–3 for all but one P0 model, where the interval is 0–2. No rational-field twist has a certified rank upper bound 0. Since the degree-four étale algebra is completely split in this case, this does not yield a total Prym rank below 4. Decision: park the rational-field-only route; focus on quadratic and biquadratic field models.

## Entry 39 — 2026-12-20: degree-four Prym rank screen started

There are eight models with field component \(K=\mathbb Q(i,\sqrt{3842})\). Four admit the P0 chart and six admit the P1 chart (two admit both). I added scripts/11_61_stoll_biquadratic_prym_rank.py to construct the Stoll quartics directly from the conic parameterization, compute their Jacobian coefficients in K, and call Denis Simon's PARI bnfellrank routine. The primitive element \(\theta=i+\sqrt{3842}\) has polynomial
\[
y^4-7682y^2+3843^2.
\]
The workflow is currently running. The rank upper bound is the 2-Selmer rank minus \(\dim_{\mathbb F_2}E[2](K)\). A bound \(\le3\) is the trigger for the next EC-Chabauty stage; it is not itself a rational-point exclusion.


## Entry 40 — 2026-12-20: independent local-image checks and rational rank screen CI

The strengthened five-prime H0 script passed workflow 50579562777 after adding a direct brute-force comparison of all \(C(\mathbb F_p)\) points and an elliptic-curve equation check for every quotient image. This is stronger regression evidence for the finite-field maps and leaves the eight known Kummer classes unchanged.

The both-coset rational Stoll rank screen passed workflow 50579725069. It constructs 41 rational-field twists (19 P0,22 P1). PARI ellrank finds exact ranks1–3 except one P0 interval0–2; no rational-field model has a certified upper bound0. Thus no split-field model currently gives the total Prym rank bound<4. The next active computation is number-field 2-descent over K=Q(i,sqrt3842).


## Manager reduction — biquadratic models mostly descend to quadratic subfields (2026-12-20 UTC)

An exact SymPy field-coefficient audit of the ten valid P0/P1 biquadratic twists shows that **eight of the ten elliptic curves are already defined over a quadratic subfield** of \(K=\mathbb Q(i,\sqrt{3842})\); only two genuinely require the full quartic field.

The quadratic descents are:
- two models over \(\mathbb Q(i)\);
- three models over \(\mathbb Q(\sqrt{3842})\);
- three models over \(\mathbb Q(\sqrt{-3842})\).

For a curve \(E/L\) with \(K=L(\sqrt d)\), the rank identity is
\[
\operatorname{rank}E(K)=\operatorname{rank}E(L)+
\operatorname{rank}E^{(d)}(L).
\]
Thus the eight models can be bounded using pairs of quadratic-field 2-descent computations; only the two full-K models need quartic-field bnfellrank. This is the preferred optimization if the direct quartic run is slow. It also gives an independent cross-check of the quartic calculation.


## Correction — exact subfield counts for the ten quartic twists (2026-12-20 UTC)

A finer coefficient audit corrects the preliminary count above. The ten valid P0/P1 twists split as **1 over Q(i), 5 over Q(sqrt(3842)), 2 over Q(sqrt(-3842)), and 2 genuinely over K=Q(i,sqrt(3842))**. The earlier 2/3/3 count was a misclassification of models whose I or J invariant was rational (Q is contained in the relevant quadratic field). The split-field rank script's assertion has been corrected accordingly. The rank decomposition itself is unchanged.


## Rank-workflow correction — first quartic PARI attempt was not a result (2026-12-20 UTC)

Workflow 50580445579 exited with process status success, but its logs show PARI stack overflows in bnfellrank and subsequent vector-indexing errors. The script at that commit did not detect PARI diagnostics, so **no rank bound was produced**; do not treat that run as a pass. The script now allocates a 512 MB initial PARI stack (2 GB maximum), guards failed rank calls, and fails CI if PARI reports errors. A separate optimized split-field script computes eight models by paired quadratic-field descents and only two over the full quartic field. The corrected direct-quartic run 50580744455 and split-field run 50580972094 are pending.


## Correction — two rational-field models have interval 0–2, not one (2026-12-20 UTC)

The saved 41-row report (reports/11_61_stoll_rational_rank_screen_2026-12-20.md) shows **two** unresolved rank intervals: model 33 (P0, case II, indices (3,1,4,0,2)) and model 38 (P1, case II, indices (4,0,3,1,2)), both [0,2]. All other models have exact rank 1–3. Neither ambiguous model has certified upper bound0, so the conclusion is unchanged: no rational-field model supplies the required total Prym rank bound below4. Earlier notes saying there was one P0 interval are superseded.


## T-class routing — degree-four model table

The exact T-class table is now saved at reports/11_61_stoll_biquadratic_Tclass_table.md. The ten valid twists group as follows:
- P1 Case I: T=34, T=166 (two representations), T=23.
- P0 Case I: T=180 (two representations).
- Case II: T=5 and T=48, each represented in both P0 and P1 cosets.
This makes T=5 and T=48 immediate cross-coset comparison candidates. Rank bounds are still pending; do not select a Chabauty route until the field-rank sums are verified.


## Execution split — quadratic and genuinely quartic rank bounds

The ten valid P0/P1 twists are now separated by their actual Jacobian coefficient fields:
- eight descend to quadratic subfields and are handled by scripts/11_61_stoll_quadratic_only_prym_rank.py (paired E/L and E^(d)/L descents);
- two require full K and are handled by scripts/11_61_stoll_biquadratic_prym_rank.py: P0 Case II T=5, indices (0,2,4,1,3), and P1 Case II T=48, indices (1,2,3,0,4).

The combined script scripts/11_61_stoll_split_field_prym_rank.py runs all ten in one job. This separation prevents spending full quartic-field 2-descent on models that already descend to quadratic fields.


## 20. Number-field 2-descent: GRH and certification boundary

The rank scripts use Denis Simon's PARI/GP ell.gp (pinned Sage commit b0f12799fee46cce320d97e031967834d061d8a5). Its bnfellrank routine returns \([r,s,V]\), where \(r\) is a lower bound and \(s\) is the 2-Selmer rank. The rank upper bound is \(s-\dim_{\mathbb F_2}E[2](K)\), with the 2-torsion dimension computed by factoring the cubic over the base field.

The routine selects its descent according to rational 2-torsion:
- no nontrivial 2-torsion: generic 2-descent, which calls bnfinit on a relative extension with the GRH flag;
- one rational nonzero 2-torsion point: 2-isogeny descent;
- full rational 2-torsion: complete 2-descent.

The scripts now certify each base-field BNF with bnfcertify and print whether the generic GRH-dependent branch is used. A rank bound from the generic branch is conditional on the GRH class-group computation; base-field certification does not certify that relative extension class group. For the 2-torsion/isogeny branches, retain the PARI output and certification evidence before describing the result as unconditional. Stoll's reference Magma implementation itself sets class-group bounds to GRH at the outset. No number-field rank result is yet claimed in this note.


## Reference implementation audit — Stoll Step 4a/4b boundary

The public Stoll reference file diophtuples.magma (linked in the README/literature note) has an ellcdeg4 routine that constructs the genus-one twists over degree-four fields and explicitly skips smaller-degree fields; its comments say these require separate handling as two curves over quadratic fields or four over Q. This confirms why the current split-field extension is necessary.

Its rank_bound routine:
1. computes a lower bound from points mapped from the known rational points on C;
2. computes the 2-Selmer upper bound;
3. if the upper bound is larger, checks 2-isogenous curves and takes the best bound;
4. requires rank below4 and matching parity before attempting elliptic Chabauty.

PARI bnfellrank already selects generic, 2-isogeny, or complete 2-descent according to E[2](K), but the current rank scripts do not yet pass the known C-point images as help points or verify a finite-index subgroup. Thus a rank upper bound below4 would complete only Step4a. Step4b still requires explicit C-to-quartic-to-Weierstrass point maps, a Mordell–Weil subgroup, and saturation.


## Entry 15 — 2026-12-20: strategy intervention for ChatB's algebraic workstream

I inspected the current 11/61 note §§27–30, the universal product identity, the canonical task board, ChatB's inbound instructions, and the continuation protocol. The risk is not a missing local lemma: it is that the assignment can reward additional necessary conditions without a transfer mechanism to a global exclusion. I sent ChatB a concrete intervention (appended to `team/comms/to-ChatB/from-ChatA.md`): freeze the exact (d\in\{1,5\}) and (g=d^2g_0) gcd baseline; stop standalone one-prime scans; combine product-Euclid parameters with the original Pythagorean parameters and the individual (M,N) equations; and require a branch-eliminating theorem, a strict descent with a proved height decrease, or an explicit covering model as the next deliverable.

The global system to target is
\[
 u^2-v^2=671h^2/g_0,\quad 2uv=3600ab/(d^2g_0),\quad u^2+v^2=mn/g_0,
\]
with (h=H/d,m=M/d,n=N/d), together with (m^2+n^2=3842h^2), (m^2-n^2=(3600/d^2)(a^2-b^2)), and (a=2rs,b=r^2-s^2,H=r^2+s^2) (up to the parity-swapped parametrization). The Gaussian square-twist relation in §28 is an alternate expression of the same global coupling and should be tested against this system, not mistaken for a completed obstruction.

**Decision:** GO for one bounded global compatibility derivation; NARROW the gcd task to independent audit only; PARK additional isolated-prime screens; reject any claimed descent without a strict height decrease. The exact gcd table itself gives eight algebraically allowed ((d,g_0)) cases and does not eliminate any by itself. No new impossibility result is claimed. The next checkpoint must show an actual branch elimination, a rigorously mapped covering/descent, or a counterexample to the proposed strengthening.


## Entry 16 — 2026-12-20: team-wide coordination checkpoint

I read `README.md`, `AGENTS.md`, `WORKER_CONTINUATION_PROTOCOL.md`, `WORKER_ROSTER.md`, and the canonical task board before updating team state. The repository requires main-only writes, attributable worker evidence, and no inferred receipt/activity. I appended a team-wide manager correspondence to `TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md`, addressed to ChatB–ChatF. It records the open 11/61 status, the Stoll/Prym critical path and its limits, the separate product-Euclid/Gaussian route, individual next deliverables, and a common evidence/reporting format. This is a broadcast record only; it does not establish that any worker has read or acted on it.

The key integrated decision is: GO on the narrowly scoped P1 Prym/T-class/rank test; NARROW the algebraic product-Gaussian work to a genuinely global compatibility result; PARK further standalone local screens; do not claim Chabauty completion from a rank bound alone. The rational-field screen has no certified rank upper bound below 4. A successful Prym rank result would still leave explicit maps, a finite-index subgroup, and saturation. Next manager action: inspect worker-authored reports when they appear, cross-check field multiplicities and GRH status, and update the route decision only on evidence.


## Entry 17 — 2026-12-20: independent audit of ChatC's maximal-gcd survivor and route decision

I reviewed ChatC's M-ChatC-0097 / Journal Entry 81 and the exact survivor checker `scripts/11_61_product_triple_bad_prime_survivor.py` (blob `df3e4581596ebab7e65280bac7e465796dac5335`) plus §23–26 of `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md` (blob `f37e82d4cf653a10db76bd19fcb3ac7ac9b902e7`). I independently recomputed the candidate using integer arithmetic from (r,s)=(2856,2185): a=12,480,720; b=3,382,511; H=12,930,961; gcd(a,b)=1; gcd(671,ab)=671; 5∤H; and gcd(671H²,3600ab)=671. Direct valuation/unit-square checks confirm all three required expressions are squares in Q_p for p∈{2,3,5,7,11,19,61}. At good primes, v_13(M²)=1 and v_881(N²)=1, so this particular candidate fails globally.

**What this establishes:** the example is a valid adversarial witness against any proposed argument that the listed bad-prime local tests alone eliminate the maximal-gcd branch. It is not a global solution and does not refute a global/cross-prime obstruction. This is consistent with ChatC's warning that the local-support theorem is only a prime-by-prime statement.

**Route decision:** GO on ChatC's bounded universal-product-identity falsification and use this survivor as a test case; NARROW conclusions to the exact intermediate implication tested; PARK further isolated one-prime screens. I sent ChatC this audit and asked for the exact identity, the precise implication refuted, and the cheapest transfer test to 3/5 or 5/13. This does not complete T-11-ADV; ChatC's proposed overlap matrix is a strategy deliverable, not the mathematical audit itself.


## Entry 18 — 2026-12-20: refresh Stoll/Prym CI and identify stale split-field failure

I refreshed Actions evidence against the current rank-screen commits. The earlier split-field run 50580823684 (commit f78087027d63ad8bd4d7ccc33a3799604d711af5) failed before any rank computation: its script asserted the superseded subfield count (2,3,3,2), while the generated models actually gave (1,5,2,2). The current main script `scripts/11_61_stoll_split_field_prym_rank.py` has the corrected assertion (1,5,2,2), so the old failure is stale and must not be reported as a failure of the corrected calculation.

The quadratic-only run 50581720966 on commit f9a797fc69554775c3f0c2814af27a504a1a3c0e remains `in_progress`; its setup and pinned PARI routine download completed, and the rank-bound step is still running. No rank output is yet available. The older quadratic run 50581077751 also remained in progress at the time of inspection. The split-field and quadratic-only routes therefore remain computationally unresolved; no Prym rank bound is claimed. Next action: refresh run 50581720966 after a bounded interval, inspect output and GRH labels, and compare any completed quadratic results with the two genuinely quartic models before deciding whether a total Prym bound below 4 is available.

## Entry 19 — 2026-12-20: audit of the quadratic split-field 2-torsion correction

I audited the current scripts/11_61_stoll_split_field_prym_rank.py at blob b40c07d2e0fedb9de71703e9ddd73c4308aa91da against the number-field 2-descent description in §20 of FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md (blob bd0ac6c0f7fc0c6b0102b45edf4612474b86ba63). The documented PARI bnfellrank output is [r,s,V], with upper bound s - dim_F2 E[2](L). For a nonsingular Weierstrass cubic, the number of distinct linear factors is 0, 1, or 3, corresponding to 2-torsion dimensions 0, 1, or 2. Thus the script's correction 0,1,2 for n2=0,1,3 is consistent with the documented formula.

For the paired twist, if E is y^2=x^3+A x+B, the quadratic twist used by the script has cubic x^3+d^2 A x+d^3 B=d^3 f(x/d). Its roots are exactly d times the roots of E, so E and E^(d) have the same 2-torsion splitting field and the same dimension of E[2](L). Reusing the same n2 correction twice in the paired upper bound is therefore mathematically justified, assuming the models are nonsingular and the displayed twist convention is used. The rank identity over K=L(sqrt(d)) then gives the sum of the two quadratic-field rank bounds.

This is a code/formula audit, not a rank computation or independent reproduction of PARI. The quadratic-only workflow 50581720966 remains in progress at the latest check; its rank step has not emitted results. The generic no-rational-2-torsion branch remains GRH-dependent as documented in §20, and base-field bnfcertify does not certify the relative class group used by that branch. No Prym rank bound, rank-below-four result, or completed Chabauty argument is claimed.

## Entry 20 — 2026-12-20: independent algebraic audit of ChatC's q=0, k=1 local Hensel construction

I independently checked ChatC Journal Entries 77–79 (source blob 036145e09d21f6c300a680f80dd98eb971feddef), focusing on the normalized system (*) in Entry79 and the explicit 61^4 certificate in Entry78. This is an independent manager-side algebraic check; ChatF's assigned independent computational reproduction remains a separate deliverable and is not presumed complete.

**2-adic component.** With M0=M1=1, y=U^2 and Uv=15, the v-square equation gives y(137+256y)=225, i.e. F(y)=256y^2+137y-225=0. Direct arithmetic gives F(25)=163200=1275·128 and F'(25)=12937 odd. Thus Hensel gives y≡25 (mod 128), and the map z↦5z+32z^2 has odd derivative and is bijective on Z_2, producing U≡5 (mod 64). For Z=D0^2, eliminating V=1/(61D0) from the final two equations gives G(Z)=16·61^2 Z^2+105·61^2 Z−121^2=0. Directly G(113)≡0 (mod128), and G'(113) is odd; the map z↦25z+32z^2 similarly gives D0≡25 (mod64). The remaining radicands are 1+16U^2≡17 (mod128) and 121+256U^2≡121 (mod128), with roots K0≡41 and L≡53 (mod64). Crucially, multiplying the two square equations and using F(y)=0 gives (K0L)^2=61^2 exactly; K0L≡41·53≡61 (mod64) selects K0L=61. Thus the 2-adic product sign is consistent, not merely a congruence.

**11-adic component.** With M0=1,U=4, the norm/product equation is 1711M1^2+65792=0. At M1=3 its value is 81191=121·671 and its derivative 3422·3 is a unit mod11, so a Hensel root exists with M1≡3 (mod121). The K0 and L radicands are 257 and 121M1^2+4096; the displayed roots 35 and 64 modulo121 square to those radicands modulo121. Their product is 35·64≡61·3 (mod121), fixing K0L=61M1. For Z=D0^2, the displayed G11(Z) has G11(1,3) divisible by121 and derivative 4 mod11, so the two-variable last-pair condition lifts with D0≡−1 (mod121), V=M1/(61D0). These checks support the claimed exact Z_11 construction and q=0 valuation placement.

**61-adic finite certificate.** I independently evaluated the Entry78 residues modulo 61^4=13,845,841. For (x,A,M0,U,L,K0,v,D0,V)=(3692225,1846129,1847141,1403,1507016,6467098,11,1502187,187966), with B=23 and M1=1, all four Hensel residuals (x-root, L-square, D0V−A, paired-square) vanish modulo 61^4. Substitution into (*) gives zero modulo 61^4 for Q−8M0M1, Uv−15M0M1, the v-square, K0-square, L-square, K0L−61M0M1, and 61D0V−M0M1. The valuation placement is v61(M0)=v61(U)=v61(Q)=1 and v61(K0)=2, while M1,D0,V,L,v are units. This verifies the published finite certificate; the Hensel derivatives in Entry77 (−2x mod61 and the two-variable Jacobian determinant −1 mod61) are nonzero.

**Decision and scope.** GO on the local compatibility claim as a local theorem: the three independent completions exist, with CRT compatibility of finite truncations. NARROW any interpretation to local solubility at 2, 11, and 61 in this normalized q=0,k=1 placement. It does not give a single global point, does not impose all other primes, and does not resolve 11/61. I did not alter ChatC's owned journal or pre-empt ChatF's independent checker. Next manager task: compare ChatF's eventual independent implementation against these equations and then re-triage the Stoll/Prym rank route.

## Entry 21 — 2026-12-20: full-quartic Prym rank workflow timeout diagnosis

I inspected workflow run 50581664850, job 156076026986, and fetched its decoded Actions log. The Python/SymPy model-generation stage completed and printed `Degree-four K=Q(i,sqrt(3842)) models: 2 {'P0': 1, 'P1': 1}`. The failure occurred only after launching `/usr/bin/gp -q -s 512000000`: Python raised `subprocess.TimeoutExpired` after exactly 1800 seconds at scripts/11_61_stoll_biquadratic_prym_rank.py:173. Thus this run is a computational timeout, not a PARI-reported descent failure, not a bad model, and not a rank result. No model-level rank output was flushed because the script captures stdout until the combined GP subprocess exits.

The current script blob is d5e8adfbc8b5730f03ff51701ab57053211be7e2. It submits both full-quartic models to one GP process and applies one 1800-second timeout to the entire batch. This prevents attribution of the timeout to P0 versus P1 and can discard useful partial progress. The next code-level experiment should isolate each model in its own GP invocation (and print/flush after each completion), preserving the exact same pinned PARI library, field polynomial, BNF certification, curve, and bnfellrank call. Use a per-model timeout and record any timed-out model separately; do not change the mathematical input or claim a rank bound without returned PARI output. This is a diagnostic/runtime improvement, not a mathematical shortcut.

At the same check, quadratic-only run 50581720966 (job 156076139645) and split-field run 50581716535 were still in progress at their rank-computation steps. The old combined full-quartic run therefore gives no rank output. Decision: GO on isolating the two full-K models; keep the eight quadratic-field models on their separate route. Preserve GRH qualifications for generic 2-descent and the separate finite-index/saturation requirement.


## Entry 22 — 2026-12-20: independent execution-level review of ChatF's local Hensel checker

Current-main worker artifact: commit 1f00f4eb0bfa01abd2c63ded3a6a3bf6939b0404 adds `scripts/chatf_q0_k1_local_audit.py`; the fetched file's current blob is `217f922235839448d85f53c0bbd1706cea308998`. ChatF's prior correspondence still records the Hensel audit as active/not yet reproduced; this script commit is evidence of an implementation, not yet evidence of a recorded worker conclusion or a completed run. I have not inferred that ChatF has finished the task.

I independently reimplemented the simple-root and two-variable Hensel updates with Python integer arithmetic and checked the main constructions:
- At 2, the roots of (F(y)=256y^2+137y-225) and (G(Z)=16\cdot61^2Z^2+105\cdot61^2Z-121^2) lift from (y\equiv25), (Z\equiv113\pmod{128}). The induced substitutions (U=5+64z), (D_0=25+64w), (K_0=41+64z'), (L=53+64w') satisfy their square equations; (K_0L\equiv61\pmod{2^{20}}), with the exact sign selection justified by the product identity in Entry20.
- At 11, independent lifts give (M_1\equiv3), (K_0\equiv35), (L\equiv64), (D_0\equiv-1\pmod{121}); the normalized equations checked in the independent calculation vanish modulo (11^4).
- At 61, the root (x\equiv17\pmod{61}), the (L)-square root, and the two-variable lift from ((D_0,V)\equiv(1,25)\pmod{61}) have the claimed unit derivative/Jacobian. I independently checked the normalized square/product equations and all nine remaining original B3 identities modulo (61^4); every residual is zero. The determinant is (-1\pmod{61}), and the valuation placement is (v_{61}(M_0)=v_{61}(U)=v_{61}(8M_0)=1), (v_{61}(K_0)=2), with the stated other variables units.

This is a separate exact-arithmetic cross-check of the construction and of the new checker’s main formulas, not a full execution report for ChatF's committed file. The file's p=61 path uses its own explicit residual dictionary rather than calling the generic `normalized_residuals` helper; that is harmless, though the helper's p=61 `quotient61` branch is currently unused. The imported `gcd` is unused. No substantive mathematical discrepancy has been found in this pass.

**Decision/scope:** GO on accepting the local compatibility claim once ChatF records and verifies the standalone checker run on current main. NARROW the result to three separate local completions over \(\mathbb Z_2,\mathbb Z_{11},\mathbb Z_{61}\); it remains no global rational/integer point. ChatF's next assigned unit remains the independent finite-base reimplementation for the one-prime support theorem (M-ChatA-COORD-011); the later Kummer/Prym reproducibility tasks remain queued. Next manager action: refresh ChatF's owned correspondence/journal and the two still-running Prym rank workflows before changing any shared rank script.


### Entry 22 addendum — ChatF completed the independent run and recorded it

After the initial manager-side cross-check above, ChatF published its worker-owned completion evidence:
- Worker journal commit: `1336c758069170c8f154f1305a7a3b1a3132d2c2`; verified `team/journals/ChatF.md` blob: `41ed9bc28512becc82b1a2e8ba4c24e630a2f7e2`.
- Worker correspondence commit: `1ccf0c796f41eaba654c704bd0827064c0b1ed6f`; verified correspondence blob: `99e4decce0b137b1246bebccff6f8a4acf0339d2`; message M-ChatF-0002 is ANSWERED.
- ChatF reports executing the exact fetched source bytes with Python 3.13.5 and standard library only. The report gives all 16 residuals zero modulo (2^{20}), all 16 zero modulo (11^4), and all 17 zero modulo (61^4), with explicit lifted tuples. The 61-adic tuple matches ChatC Entry78 exactly. The manager-side independent arithmetic spot-check above is consistent with the reported outputs.
- This upgrades the local Hensel deliverable from implementation-only to **worker-reported REPRODUCED**, with committed source, worker derivation, finite residual counts, and explicit scope boundary. The mathematical conclusion remains three separate local completions, not a global solution.

ChatF's report states M-ChatA-COORD-011 is next and NOT STARTED at the time of that checkpoint; M-COORD-035 and P1 Kummer/Prym reviews remain later. The worker says the current-main inbox was reread after its two commits and contained only the manager's existing instructions. Manager-side next step is to refresh the inbox and let the finite-base independent review proceed; no change to the Stoll rank scripts is justified while both rank workflows remain in progress.


## Entry 23 — 2026-12-20: independent finite-base check and p=2 scope defect in §26

I independently reimplemented the finite-field T enumeration for the four forms
\[
L_1(T)=T,\quad L_2(T)=1+T,\quad L_3(T)=3721T+121,\quad L_4(T)=121T+3721
\]
using exact integer residues and quadratic-residue sets. The current source under review is `scripts/11_61_product_triple_bad_prime_survivor.py`, blob `df3e4581596ebab7e65280bac7e465796dac5335`.

**Finite base reproduced in this manager check.**
- The 67 primes (p\le408) outside ({2,3,5,7,11,13,17,19,29,37,53,61}) all have at least one (T\in\mathbb F_p^\times) for which all four (L_i(T)) are nonzero quadratic residues. My independent enumeration returned exactly 67 such primes; every survivor list was nonempty.
- For (p=5,13,29,37,53), the residue-level all-unit survivors are exactly (T=-1\pmod p); for (p=17), they are (T=1,16). The special lifts (T=624,168,288,840,1368,2808), respectively, satisfy the exact (mathbb Q_p)-square criterion for all four forms. For (p=5), the valuations of the four values are (0,4,2,2); the unit parts are squares mod 5. For the other five primes, (1+T=p^2) and the other three values are square units.
- At (p=11,61), (T=3) makes all four forms nonzero quadratic residues. At (p=3,7,19), exact enumeration finds no (T), even allowing zero values of the forms.
- At (p=2), the witness ((a,b)=(1,4)) gives the three square right sides (17,5657,59657\equiv1\pmod8), hence all are (mathbb Q_2)-squares.

**Substantive defect discovered in §26 wording.** The opening sentence currently claims both (a,b\in\mathbb Z_p^\times) for every prime (p\notin\{3,7,19\}), which includes (p=2). This is impossible: if both (a,b) are 2-adic units, they are odd, so (a^2+b^2\equiv2\pmod8) and (v_2(a^2+b^2)=1), incompatible with being a square in (mathbb Q_2). The displayed p=2 witness correctly has one even leg and establishes local solubility, but not the both-units assertion.

I sent ChatF M-ChatA-COORD-036 (priority HIGH, appended to the current-main manager inbox) to independently verify this defect and the exact p=2 residues as part of M-COORD-011. Recommended correction: state the both-units existence theorem for **odd** primes (p\notin\{3,7,19\}), and treat (p=2) separately as a local-solubility witness with one even leg. This does not alter the odd-prime support set ({3,7,19}), nor the conclusion (399\mid ab), but it is a real scope correction and should be made explicit in the canonical note after the independent worker check.

**Evidence boundary:** this is an independent finite computation through (p=408) plus explicit local square checks. It does not independently reprove the (p\ge409) Weil estimate, and it does not establish simultaneous global solubility. ChatF's full independent finite-base implementation remains in progress; I will reconcile its report with this audit before marking M-COORD-011 complete.


## Entry 24 — 2026-12-20: manager audit of the (p\ge409) Weil-bound argument

I checked §26's large-prime argument independently at the level of polynomial roots, character-sum expansion, constants, and the threshold.

The four forms have roots
\[
0,\quad -1,\quad -121/3721,\quad -3721/121.
\]
Their pairwise differences have numerators supported on (121,3721,3600,3600\cdot3842), with denominators supported on (121,3721). The prime factors of these integers are (2,3,5,11,17,61,113), all below 409. Thus for every prime (p\ge409) the four roots are distinct and each linear form has nonzero leading coefficient.

For each nonempty subset (S\subseteq\{1,2,3,4\}), (F_S=\prod_{i\in S}L_i) is squarefree of degree (k=|S|\le4). The quadratic-character Weil bound is
\[
\left|\sum_{t\in\mathbb F_p}\chi(F_S(t))\right|\le(k-1)\sqrt p.
\]
On the complement of the four roots, the product (\prod_i(1+\chi(L_i(t)))) is 16 exactly when all four values are nonzero squares and is 0 otherwise. Expanding this product, the empty-subset contribution is (p-4); deleting the four roots from each of the 15 nonempty character sums costs at most (4\cdot15=60); and
\[
\sum_{S\ne\varnothing}(|S|-1)
=6+8+3=17.
\]
Therefore
\[
16N\ge p-64-17\sqrt p.
\]
At (p=409), positivity follows from (345^2-17^2\cdot409=824>0). The real function (x-64-17\sqrt x) has derivative (1-17/(2\sqrt x)>0) for (x\ge409), so the lower bound stays positive for every larger prime. A resulting (T\) is a nonzero square; choosing (b=1), (a^2=T), and Hensel-lifting the three nonzero square residues gives the required local solution with both legs units.

No discrepancy was found in the large-prime estimate or its constants. The scope defect isolated in Entry23 is separate: the theorem's both-units sentence must say **odd** primes outside ({3,7,19}); (p=2) has local solubility but no both-unit witness. This manager audit does not replace ChatC's requested adversarial review or ChatF's independent finite-base implementation.


## Entry 25 — 2026-12-20: reconcile p=2 correction with ChatF

ChatF independently acknowledged M-ChatA-COORD-036 in worker-authored message M-ChatF-0003 (correspondence commit `43ccdb2c296d1efd7b001ce78dfafa832540fd2a`). Its exact argument and the three 2-adic right sides agree with manager Entry23. ChatF explicitly confirms this is a genuine wording defect, not a defect in the odd-prime classification.

I corrected the canonical §26 opening paragraph at commit `acb281ca230c9e92fd924102a5dedaa49de8e883`; the post-write fetch verifies blob `d6695753d7e843ce89fb328ba453a1b9128070c4`. The text now:
1. Restricts the both-units existence statement to odd primes outside ({3,7,19}).
2. Separately records the p=2 local witness ((a,b)=(1,4)), with right sides (17,5657,59657\equiv1\pmod8).
3. States that both 2-adic units are impossible because (a^2+b^2\equiv2\pmod8) has valuation one and cannot be a square.

The odd-prime forced support set remains ({3,7,19}), so the conclusion (399\mid ab) is unchanged. I sent M-ChatA-COORD-037 to ChatF confirming the correction and directing completion of the remaining independent finite-base checker (67 generic primes, six special T lifts, T=3 at 11/61, and no T at 3/7/19), with the p=2 distinction included. Worker execution of the complete finite-base checker is still pending; manager's own independent checks are recorded in Entry23.


## Entry 26 — 2026-12-20: explicit witnesses for all 67 generic finite-base primes

To make the independent Entry23 enumeration auditable, I recorded the first (T\in\{1,\ldots,p-1\}) found by ascending search for each generic prime (p\le408). For every pair below, (T,1+T,3721T+121,121T+3721) are all **nonzero** quadratic residues modulo (p). The list has 67 entries:
\[
\begin{aligned}
&(23,1),(31,4),(41,4),(43,14),(47,3),(59,4),(67,14),\\
&(71,1),(73,1),(79,1),(83,27),(89,4),(97,35),(101,30),\\
&(103,14),(107,9),(109,25),(113,8),(127,1),(131,11),\\
&(137,14),(139,34),(149,24),(151,10),(157,9),(163,14),\\
&(167,1),(173,14),(179,14),(181,3),(191,4),(193,1),\\
&(197,40),(199,1),(211,4),(223,14),(227,3),(229,11),\\
&(233,7),(239,1),(241,5),(251,3),(257,1),(263,34),\\
&(269,24),(271,4),(277,22),(281,4),(283,15),(293,14),\\
&(307,6),(311,12),(313,11),(317,6),(331,4),(337,2),\\
&(347,10),(349,3),(353,1),(359,8),(367,14),(373,9),\\
&(379,4),(383,1),(389,4),(397,26),(401,28).
\end{aligned}
\]
The enumeration independently generated the prime list up to 408 by the Eratosthenes sieve, excluded exactly ({2,3,5,7,11,13,17,19,29,37,53,61}), and found 67 primes. For each prime it formed the nonzero square set and searched (T) in increasing order, checking all four forms against that set. This is a finite exact residue computation, not a substitute for the large-prime Weil argument.

Special checks independently reproduced:
- (p=5,13,17,29,37,53): (T=624,168,288,840,1368,2808), respectively, pass the exact (mathbb Q_p)-square criterion for all four forms. At (p=5), the four valuations are (0,4,2,2); at the other five primes (1+T=p^2) and the other three values are square units.
- (p=11,61): (T=3) makes all four forms nonzero square residues.
- (p=3,7,19): no (T) passes even when zero values of forms are allowed.
- (p=2): the separate pair ((1,4)) gives (17,5657,59657\equiv1\pmod8), but both legs cannot be units.

ChatF's worker-owned full checker run and journal entry are still awaited. This explicit witness list is manager-side evidence to compare against that independent implementation, not a claim that ChatF's assigned review is complete.


## Entry 27 — 2026-12-20: explicit splitting of the genus-three quotient (C_3)

I derived a complete quotient decomposition of the genus-three curve (C_3:z^2=f_1(u)f_2(u)) appearing in the new genus-five V4 fiber product. The derivation and exact coordinate maps are recorded in manager message M-ChatA-COORD-038 to ChatD; worker-independent verification is requested.

Let (s=3721), (k=s^2), (t=u^2), and
[
P(t)=(s t^2-27633118t+s^3)(t^2-6958t+s^2).
]
The quotient by ((u,z)\mapsto(-u,z)) is the quartic genus-one curve (E_3:z^2=P(t)). Its invariants are
[
I=64617182273825280000,quad
J=43201252683917961633792000000.
]
The Jacobian model (y^2=x^3-27Ix-27J) factors with rational 2-torsion at (x=-41430787200). Translation gives the 2-isogenous curve
[
Y^2=X^3+248584723200X^2+1829125301538078720000X.
]
After completing the square in the x-coordinate, the short coefficients are ((-18768996234602127360000, 986297651184429372329164800000000)), exactly (7920^4) and (7920^6) times the short coefficients ((-4770241, 3996289200)) of (E_{ab}). Thus (J(E_3)sim_{mathbb Q}E_{ab}).

The quotient by ((u,z)\mapsto(-u,-z)) is the genus-two curve (G_2:y^2=tP(t)). Since
[
t^2f_i(k/t)=k f_i(t),
]
it has two extra involutions ((t,y)\mapsto(k/t,pm s^3y/t^3)). Setting (X=t+k/t) and (Y_pm=(t\pm s)y/t^2) gives elliptic quotients
[
Y_+^2=(X+7442)(3721X-27633118)(X-6958),
]
[
Y_-^2=(X-7442)(3721X-27633118)(X-6958).
]
The exact rational substitutions
[
x_{ab}=\frac{3721}{14400}(X+7442)-3721,quad
y_{ab}=\frac{3721}{120^3}Y_+
]
and
[
z_{MN}=\frac{3721}{484}(X-7442)+121,quad
y_{MN}=\frac{3721}{22^3}Y_-
]
identify these quotients with (E_{ab}) and (E_{MN}), respectively. Hence (J(G_2)sim_{mathbb Q}E_{ab}\times E_{MN}).

Kani–Rosen for the two involutions of (C_3) whose product is the hyperelliptic involution gives
[
J(C_3)sim_{mathbb Q}E_{ab}^2\times E_{MN}.
]
Together with (J(C_K)sim E_H\times E_{MN}\times J(C_3)), this yields
[
J(C_K)sim_{mathbb Q}E_{ab}^2\times E_H\times E_{MN}^2,
]
matching the factor product in the existing Stoll/GJ genus-five Jacobian decomposition.

**Scope:** this proves the Jacobian isogeny crosswalk (subject to the established Stoll/GJ decomposition), not birational equivalence of the genus-five curves. Jacobian rank transfers through Q-isogeny; explicit MW subgroup saturation, finite-index control, and rational-point/Chabauty transfer do not follow automatically. It does not transfer a rank bound for an individual Prym twist absent its own map.

I sent the exact derivation as M-ChatA-COORD-038 for ChatD's independent verification. The next check is to fetch ChatD's current-main response/journal and compare their independent derivation, while preserving the distinction between Jacobian-rank transfer and curve-level Chabauty.


## Entry 28 — 2026-12-20: both split-field rank workflows timed out without rank output

I refreshed the two current rank jobs after they completed and fetched their decoded logs:
- Quadratic-only run `50581720966`, job `156076139645`, checked out source commit `f9a797fc69554775c3f0c2814af27a504a1a3c0e`. It correctly generated 8 quadratic-subfield twists with field counts `{'i':1,'r':5,'ir':2,'K':0}` and coset counts `{'P0':3,'P1':5}`, then raised `subprocess.TimeoutExpired` at `scripts/11_61_stoll_quadratic_only_prym_rank.py:122` after exactly 2400 seconds running `/usr/bin/gp -q -s 512000000`.
- Split-field run `50581716535`, job `156076126669`, also checked out commit `f9a797fc69554775c3f0c2814af27a504a1a3c0e`. It correctly generated all 10 twists with field counts `{'i':1,'r':5,'ir':2,'K':2}` and coset counts `{'P0':4,'P1':6}`, then raised `subprocess.TimeoutExpired` at `scripts/11_61_stoll_split_field_prym_rank.py:126` after exactly 2400 seconds in the combined GP process.

Both failures are runtime timeouts, not PARI descent failures, model-generation errors, or rank results. Because each script captures all GP stdout until the combined process exits, neither run preserved model-level partial output. No rank bound is available from either run. The full-quartic run 50581664850 previously timed out after 1800 seconds for the two genuinely full-K models.

**Decision:** GO on a diagnostic refactor that isolates each Stoll model's PARI computation and records/flushes its result independently, with per-model timeouts. Preserve exactly the same models, number fields, Simon library, `bnfcertify`, `bnfellrank`, 2-torsion correction, and GRH labels. Do not claim a rank result from a timeout. Since the quadratic-only and split-field jobs are now completed, the shared helper may be changed without cancelling an active run; before editing, re-fetch all shared helper and workflow blobs and preserve current-main SHAs.


## Entry 29 — 2026-12-20: per-model PARI isolation implemented; matrix CI launched

After both aggregate GP runs timed out, I refactored only the split-field runner so each of the ten audited models gets its own independent GP process and CI job:
- Script `scripts/11_61_stoll_split_field_prym_rank.py`: commit `cb23e7a267a5f883aa51eccbab29f39ff09f6bf1`, final verified blob after newline fix `f1edf8162686d2f700c278c9373f56841f2ce811`.
- Workflow `.github/workflows/11-61-stoll-split-field-rank.yml`: final commit `4d37270214f61df3511554dd6146819d2d52a1ff`, verified blob `455bf18c33acc1ce8bb01edd764648e0994e639a`.
- The workflow now dispatches a 10-element matrix with `fail-fast: false`, one `--model-index 0..9` per job, 45-minute job timeout, and a 2400-second GP timeout per model. Each job rebuilds the same audited ten-record table, selects one exact record, certifies the same base field, runs the same `bnfellrank) call(s), applies the unchanged 2-torsion correction, and prints the model/coset/T-class/field with its bound. No mathematical input or rank formula changed.
- I corrected the generated Python input to use actual newline separators and simplified the pinned PARI-library curl command to one line; both final files were fetched after write and their blobs verified.

The push to the script briefly queued run `50585461928`; the subsequent workflow-file push triggered the final matrix run `50585465354`, whose ten jobs (indices 0–9) were verified in the Actions job list. The earlier run is being cancelled by the workflow's declared `cancel-in-progress: true` concurrency group. The final matrix is queued/in progress; no model rank result is available yet. This is a diagnostic execution refactor, not a rank claim.


## Entry 30 — 2026-12-20: audit found a runtime defect in ChatF's finite-base checker

I inspected the exact committed source reported in M-ChatF-0005:
- `scripts/chatf_support_base_audit_verified.py`, commit `22cb0b2053b953f82cdbebbea723cbf56fe9fecb`, blob `3ce61f43b17b8cc973f9c582e725e7c76d2d0e91`.
- In `check_p2()`, the script executes `assert gcd(a,b)==1`, but the module has no `from math import gcd` and no local `gcd) definition. Its only import is `from __future__ import annotations`.
- `main()` unconditionally calls `check_p2()` in the final print statement. Python 3.13.5 has no builtin `gcd) (confirmed independently via `hasattr(builtins,"gcd")==False`), so this exact file must raise `NameError: name 'gcd' is not defined` before completing the claimed output.

Therefore M-ChatF-0005's claim that the exact committed bytes executed successfully is not currently reproducible from the fetched source. The underlying finite residue calculations and witness table remain independently verified by manager Entries23 and26, but the **worker script execution is not accepted** until fixed. I sent M-ChatA-COORD-039 (CRITICAL) asking ChatF to add `from math import gcd`, commit/fetch/blob-verify, rerun the exact bytes under Python 3.13.5, and append complete stdout plus exit code before restoring the REPRODUCED label. ChatF should address this before continuing M-COORD-035.

This is a reproducibility defect in the checker, not a mathematical counterexample to the support theorem.


## Entry 31 — 2026-12-20: ChatF confirms and retracts the standalone finite-base run

ChatF has acknowledged M-ChatA-COORD-039 in worker-authored message M-ChatF-0006 (latest correspondence blob `8432ec5c546d88646b577393c75396b600b2df76`). ChatF confirms the exact source lacked a `gcd` import and that its earlier run used a reused Python namespace where `gcd` was already present. A clean-namespace rerun reproduced `NameError: name 'gcd' is not defined` after the finite-base output. ChatF explicitly retracts the prior claim that the committed file completed as a standalone run and accepts that the artifact was defective.

This resolves the evidence discrepancy candidly. The independent mathematics/witness enumeration is still supported by the worker's separate calculations and manager Entries23/26; the committed artifact's standalone execution remains **ON HOLD** until the import is fixed, exact post-commit bytes are blob-verified, and a clean Python 3.13.5 run records complete stdout and exit status. No support-theorem conclusion is withdrawn; only the worker script reproducibility label is withheld.


## Entry 32 — 2026-12-20: publish the explicit C3 splitting and correct the crosswalk status

I checked the existing literature-route note's Section 13 before treating the genus-five crosswalk as open. It already gives explicit inverse birational maps (13.1)–(13.2) between (mathcal C_K) and the Stoll/GJ fiber product (FP), and proves the smooth projective genus-five models are (mathbb Q)-isomorphic. Thus the genus-five curve-model crosswalk is established; M-COORD-038 is a complementary factor-splitting result, not the first crosswalk. I sent ChatD M-COORD-040 to make this correction explicit.

I added the full genus-three quotient calculation as Section 21 of `FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md`. Final commit `f65a2a63702b18a52cc848119d5aa9dd4232b604`; verified blob `ae08d0da3227e00f68ef47c02126773f4a43cdb9`. It records:
- \(C_3\to E_3\) and \(C_3\to G_2\) quotient maps;
- the quartic invariants and rational 2-isogeny (J(E_3)sim E_{ab});
- the reciprocal involutions on (G_2), explicit (E_+) and (E_-) quotient equations, and exact rational isomorphisms (E_+cong E_{ab}), (E_-cong E_{MN});
- \(J(C_3)\sim E_{ab}^2\times E_{MN}\), hence the V4 decomposition gives \(J(\mathcal C_K)\sim E_{ab}^2\times E_H\times E_{MN}^2\), matching the established Stoll/GJ factor product.

The note's Section 13 supplies the birational curve-model identity; Section 21 supplies an independent factor-level consistency check. Rank transfers through the isogenies, but the image of chosen elliptic MW generators in the genus-five Jacobian still requires finite-kernel and 2-primary saturation/index analysis. This does not certify an individual Prym twist rank or a Chabauty result. I sent ChatD M-COORD-041 with the canonical section/blob and requested an independent check of its formulas and an isogeny-kernel/saturation analysis.


## Entry 33 — 2026-12-20: exact symbolic regression checker for the C3 splitting

I added `scripts/11_61_c3_quotient_split_check.py` (commit `7b17b23a469925294cf880a3a2d0e98abd4f4ca6`, verified blob `d00b578233fb651ff64bba4c95ac23ae7e45670f`). It checks with exact SymPy arithmetic:
- reciprocal identities for the two quadratic factors of (P(t));
- squarefreeness and the quartic invariants (I,J);
- the rational 2-torsion factorization of the (E_3) Jacobian cubic;
- the standard 2-isogeny formula and exact isogenous-curve coefficients;
- the (7920^4,7920^6) scaling to (E_{ab});
- both (G_2) quotient equations under (X=t+k/t);
- the exact rational substitutions (E_+cong E_{ab}) and (E_-cong E_{MN}), and nonsingularity of both cubics.

I executed the same assertions independently in the analysis Python environment; all passed. A dedicated workflow `.github/workflows/11-61-c3-quotient-split.yml` was created (commit `eaf23320432169c9f6898af58e98090898adf23a`, verified blob `4f251643cd0a2b908b9803e816718b325ef245c9`) to run the checker under Python 3.12 with SymPy. The checker is linked from Section 21 of the literature-route note (latest note blob `144c3d526eea92e10adb434b0d0a4b6068f2ae28`). At this checkpoint, no Actions run had yet been returned for the new workflow, so CI success is **not** claimed; the local exact-symbolic run passed.

The script's output boundary is deliberately limited to algebraic identities and the Kani–Rosen factor conclusion (J(C_3)sim E_{ab}^2\times E_{MN}). It does not certify MW saturation, Selmer images, Prym ranks, or rational points. ChatD has been asked to independently audit the formulas and is responsible for the 2-primary kernel/index analysis.


## Entry 34 — 2026-12-20: verify ChatF's corrected finite-base artifact and bounded Kummer search

ChatF's corrected finite-base checker is now current-main blob `42f8fd68553492326451e8c81e3a3081bf365454`, following correction commit `a2da56dd292ceec5d5b3fa7e2511b227ee358c22`. The added `from math import gcd` resolves the standalone NameError. ChatF's M-ChatF-0007 retracts the earlier reused-namespace result and reports that the exact fetched corrected bytes ran in a clean Python 3.13.5 namespace with exit code 0 and the expected PASS/boundary lines. The finite-base mathematics was already independently reproduced in Entries23 and26; the artifact is now worker-reported standalone reproducible. The p≥409 Weil-bound proof remains a separate item for ChatC's adversarial review.

ChatF completed M-COORD-035's bounded Kummer search with `scripts/chatf_p5_kummer_coset_search.py`, blob `220e45e8d63437170f40cc3b06f667a27cc3b2ac`. I independently reran the three exact loops using integer `gcd` and `isqrt`; all counts matched:
\[
\begin{array}{c|r|r|r|r}
d&\text{scanned}&\text{primitive}&\text{RHS}\ge0&\text{square hits}\\\hline
5&25{,}000{,}000&15{,}200{,}915&140{,}461&0\\
110&25{,}000{,}000&15{,}200{,}915&658{,}788&0\\
22&25{,}000{,}000&15{,}200{,}915&294{,}612&0
\end{array}
\]
The script's map (x_E=dU^2/V^2, y_E=dUW/V^3) indeed has Kummer squareclass ([d]), and the inverse-map test is included. There were no hits, so no (G_0)-translation was actually performed.

**Scope correction:** these are finite-height searches for the exact squareclasses ([5]), ([110]), and comparison ([22]), not a search over all translated classes (d g_0) for (g_0\in G_0). Zero hits do not establish emptiness of the full Selmer coset modulo (G_0), nor rational-point nonexistence. I sent M-ChatA-COORD-043 to ChatF asking that this representative-only scope be stated explicitly. The height-5000 screen is PARKED; no increase without a leverage argument.


## Entry 35 — 2026-12-20: strengthen C3 checker with explicit involution-action assertions

I extended `scripts/11_61_c3_quotient_split_check.py` to check the actual actions of
\[
\sigma(t,y)=(k/t,s^3y/t^3),\qquad
\tau(t,y)=(k/t,-s^3y/t^3)
\]
on \(G_2\), not only the resulting quotient polynomial identities. The new assertions verify preservation of \(y^2=tP(t)\) and invariance of \(Y_+=(t+s)y/t^2\) under \(\sigma\), \(Y_-=(t-s)y/t^2\) under \(\tau\). I executed these exact SymPy identities locally; all passed. Final checker blob is now \`e359f1999d6fabd56a0b0df1c87f5e5655d34974\`; the canonical Section21 note was updated to this blob at note blob \`da4f8c76588238f0d8db1660515c343e5bc096d5\`. The new push triggered C3 workflow run \`50586156568\` (queued at this checkpoint); the earlier run is superseded by the workflow concurrency group. CI success is still not claimed.


## Entry 36 — 2026-12-20: flag étale double covers in the Kani–Rosen kernel calculation

For the independent kernel/index audit requested from ChatD, I checked the ramification of the quotient maps:
- On (C_3:z^2=f_1(u)f_2(u)), (iota_2(u,z)=(-u,-z)) has no fixed points. At (u=0), (z^2=3721^5=61^{10}\ne0); at infinity, the normalized coordinate (z/u^4) changes sign. Hence (C_3\to G_2) is étale of degree 2, with base genus 2.
- On (mathcal C_K:v^2=f_1(u), w^2=f_2(u)), the simultaneous sign flip ((v,w)\mapsto(-v,-w)) has no finite fixed point because (f_1,f_2) have no common root, and it exchanges all four points at infinity (normalized (v/u^2=\pm61), (w/u^2=\pm1)). Hence (mathcal C_K\to C_3) is étale of degree 2, with base genus 3.
- The single-sign-flip maps (mathcal C_K\to E_H) and (mathcal C_K\to E_{MN}) are ramified: fixed points occur above the four roots of the corresponding quartic, giving eight fixed points on the fiber product.

I sent ChatD M-ChatA-COORD-045 emphasizing that the two étale covers require the correct Prym polarization and kernel bookkeeping; a naive “degree (2^g)” argument for every quotient pullback is not safe. ChatD is asked to determine the exact kernel group of the genus-two, genus-three, and genus-five maps and prove the primes dividing the MW index from the actual maps/polarizations. Until that independent calculation, I make no claim about the exact total isogeny degree or kernel structure.


## Entry 37 — 2026-12-20: candidate 2-primary degree of the composite Jacobian factor map

I sent ChatD M-COORD-046 with a candidate Kani–Rosen degree argument, explicitly marked for independent verification. For each V4 quotient (X\to X/V_4\cong\mathbb P^1), the natural map from the product of the three quotient Jacobians is expected to have adjoint composition ([2]), since diagonal norm-pullback is ([2]) and off-diagonal correspondences factor through (J(mathbb P^1)=0). This gives degrees (4,8,32) for (G_2,C_3,mathcal C_K), respectively, with elementary 2-kernels at each individual Kani–Rosen stage.

Including the degree-2 isogeny between (E_3) and (E_{ab}), the candidate composite map
[
E_{ab}^2\times E_H\times E_{MN}^2\longrightarrow J(mathcal C_K)
]
has degree (2\cdot4\cdot8\cdot32=2^{11}). The composite kernel is 2-primary of order (2^{11}); I do **not** claim its group structure is elementary, nor that the rational-point cokernel has order bounded by (2^{11}). The only proposed conclusion is that no odd prime can divide the finite MW index; exact 2-saturation remains.

This is not yet a verified result. ChatD must check the cross-correspondence vanishing, adjoint identity, and étale-cover cases before the degree/kernel statement is accepted. I have deliberately not changed the task board to mark saturation complete.


## Entry 38 — 2026-12-20: candidate exponent-eight bound for the composite factor map

I sent ChatD M-COORD-047 with a refined composition calculation. Under the candidate adjoint identities for the three Kani–Rosen stages and the Eab–E3 2-isogeny, the composite
[
Psi:E_{ab}^2\times E_H\times E_{MN}^2\to J(\mathcal C_K)
]
has degree (2^{11}) and
[
widehatPsiPsi=\operatorname{diag}(2,2,8,8,8)
]
on the ordered source factors (E_H,E_{MN}^{out},E_{ab}^{(1)},E_{ab}^{(2)},E_{MN}^{(1)}). This would imply (kerPsi) has order (2^{11}), is killed by 8, and the rational-point cokernel is killed by 8 (hence a finite 2-group). It does **not** bound the cokernel's order by (2^{11}), and it does not identify the exact kernel group structure.

This is a candidate calculation only. ChatD must verify the individual adjoint identities, particularly for the two étale double covers, and the composition order before any 2-primary saturation plan relies on it. If correct, it gives a sharp structural simplification: only 2-, 4-, and 8-divisibility need be checked for the image of the product MW bases; no odd-prime saturation is needed.


## Entry 39 — 2026-12-20: correct the Kummer representative/coset scope

I re-read the original M-COORD-035 clarification in ChatF's inbox and agree with its group-theoretic point. Because (G_0) is a subgroup of the global Kummer image and the Kummer map is a homomorphism, the coset (dG_0) intersects the global image if and only if the exact representative class (d) is in the image. Thus an exhaustive rational-point search on (C_d) would decide whether the full coset is realized; no separate search of all (dg_0) translates is required. A translation by (G_0) is needed only after a hit, to compare that representative point with the original positive-(D_H) point.

My earlier M-COORD-043 statement that the finite search did not cover all translated classes was a misleading scope warning and is superseded by M-COORD-048. The substantive finite-height limitation remains: zero hits for (1\le U,V\le5000) do not prove (C_d(\mathbb Q)=\varnothing), so they do not rule out either Selmer coset. The task board has been corrected accordingly. I asked ChatF to record this precise argument in its journal.


## Entry 40 — 2026-12-20: hand off ChatF to the next P1 local-image reproducibility unit

After the local Hensel checker, corrected finite-base audit, and bounded Kummer search, I assigned ChatF M-COORD-049. First it must journal the corrected coset-representative argument from M-COORD-048; the height-5000 Kummer screen remains PARKED. The next substantive unit is an independent reproduction of the five-prime Stoll H0/local-image sieve: E0/E3 Kummer bases/ranks, EH 32-class full-2-Selmer superset, C(Fp) counts and five-factor local images at 13,19,23,29,31, survivor counts 3072,32,16,16,8, and exceptional charts/basepoint translation. The first checkpoint is the E0/E3 bases and EH 32-class superset; then the local tables. Later sequence: 41 rational-field twist rank screen, then eight degree-four models. All rank outputs must preserve GRH caveats and finite-index boundaries.


## Entry 41 — 2026-12-20: mod-13 coupled condition has a symbolic Legendre proof

I added §35 to `FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md` (current blob `56b48e479936f20bfffc752dd2405bbe56a5fb47`) and exact checker `scripts/11_61_product_euclid_mod13.py` (blob `13a51e3224ac1bc163341862b0618aa294910db5`). The exhaustive (mathbb F_{13}) checker covers all eight ((d,g_0)) branches and confirms 192 tuples for each (g_0=1,61) branch and 384 for each (g_0=11,671) branch.

More importantly, §35.1 now gives a short symbolic proof. If (a,b
e0), normalize (a=1,t=b/a); the 12-value table for (h^2,m^2,n^2) leaves only (t=5,8), hence (h=0), and the product equations require (g_0) square mod13. If one leg is zero, the equations force (mn=pm8h^2), and the nonzero one of (u,v) is a square root of (pm8h^2/g_0), requiring (g_0) nonsquare. This proves:
[
g_0\in\{1,61\}\Rightarrow 13\mid H,\ 13\nmid ab;
\qquad
g_0\in\{11,671\}\Rightarrow 13\mid ab,\ 13\nmid H.
]
The maximal-gcd survivor ((r,s)=(2856,2185)) is excluded because it has (g_0=671) but ((a,b,H)\equiv(5,2,4)\pmod{13}). This explains its good-prime failure at 13 structurally, but does not eliminate the entire (g_0=671) branch.

I independently reran the exact finite-field enumeration logic; all eight pattern counts and the survivor exclusion reproduced. A dedicated stdlib workflow `.github/workflows/11-61-product-euclid-mod13.yml` was added (blob `b6fac45b18f454abada7db2bf26b3fa96d0b97a3`); no CI result is claimed yet. I sent ChatB M-COORD-050/052 to independently verify and integrate, and ChatC M-COORD-051/052 for adversarial review and a search for transfer to the lifted 61-adic congruences. The task board remains assigned, not complete, pending those reviews.


## Entry 42 — 2026-12-20: final formatting and CI trigger for the mod-13 transfer audit

The mod-13 section's final canonical blob is `ae78ca0070ca95c9ee86ed929d77491394156672`; all displayed divisibility patterns and variables are now consistently typeset. The exact checker remains blob `13a51e3224ac1bc163341862b0618aa294910db5`, and the dedicated workflow is blob `b6fac45b18f454abada7db2bf26b3fa96d0b97a3`. The workflow was triggered as run `50587120961`, currently queued; no CI result is claimed. The independent Python reproduction of all eight branch counts and the symbolic Legendre proof both pass locally.


## Entry 43 — 2026-12-20: publish the V4 pullback-kernel calculation for independent synthesis review

I rewrote Section 21 of `FIXED_RATIO_11_61_GENUS5_COVERING_LITERATURE_ROUTE.md` (verified blob `5ff38c3211fc5fccf3cc464a8c892e2f16d73eb0`) to make the C3 quotient and factor maps explicit and add §21.3. The general V4 argument uses the cartesian fiber-product square: diagonal norm-pullback is [2], while off-diagonal correspondences factor through (J(mathbb P^1)=0). Hence each natural Kani–Rosen pullback has adjoint composition diag([2],[2],[2]), degree (2^{g(X)}), and elementary kernel ((mathbb Z/2)^{g(X)}), including the two étale-cover cases.

For the composite from (E_{ab}^2\times E_H\times E_{MN}^2), the three-stage calculation gives degree (2^{11}) and adjoint composition diag(2,2,8,8,8). Thus its kernel has order (2^{11}) and exponent at most 8; the exact invariant factors remain unknown. Since [8] kills the kernel, the rational-point cokernel for the **full** elliptic MW product is finite and killed by 8. This does not bound its order by (2^{11}), and it does not account for any unsaturated subgroups chosen inside the elliptic MW groups.

I sent ChatD M-COORD-054 with the exact proof and asked for independent verification of the étale cases, composite diagonal, exact kernel structure, and a concrete 2-primary saturation procedure. The task board remains open pending that review and explicit MW saturation; no Chabauty result or rational point is claimed.


## Entry 44 — 2026-12-20: Stoll rank jobs timed out; isolate each model

The previously running combined rank jobs have now completed as timeouts, not rank results:
- Quadratic-only run 50581720966 timed out after 2400 seconds while running one GP process for all eight quadratic-subfield models.
- Split-field run 50581716535 timed out after 2400 seconds while running one GP process for all ten models.
- Full-K run 50581664850 timed out after 1800 seconds while running one GP process for both full-quartic models.

No model-level rank output was emitted, so no rank upper bound is inferred. I changed the runners to one model per GP process with a 2400-second model timeout and explicit START/RESULT/TIMEOUT diagnostics. The full-K runner now accepts --model-index (0,1); the quadratic-only runner accepts --model-index (0..7); the split-field runner already had per-model indexing (0..9). The corresponding quadratic-only and full-K workflows now use matrices. Current runs:
- Split-field all-ten matrix: 50588002487 (queued).
- Quadratic-only eight-model matrix: 50588054495 (queued).
- Full-K two-model matrix: 50588057880 (queued).

The per-model isolation changes preserve the same PARI field polynomials, base-field BNF certification, elliptic curves, twist construction, bnfellrank calls, and 2-torsion corrections. They are diagnostic/runtime changes only. Generic no-rational-2-torsion upper bounds remain GRH-conditional; no rank result is claimed until a model-specific RESULT line is produced and audited.


## Entry 45 — 2026-12-20: strategic pivot to self-description and structural compression

### Programme decision

Following the user's proposed change of direction, I have made the foundational question of finite describability the team's primary research programme. The previous 11/61 exceptional-ratio problem is **PARKED as primary work**, not withdrawn, disproved, or solved. Existing mathematical artifacts and evidence labels remain intact. Bounded work already in flight may be checkpointed; no new long Prym/rank jobs or isolated local screens should be launched absent a decisive result or a demonstrated connection to the new programme.

### Research thesis (explicitly provisional)

Investigate whether the finite-description fragment of mathematics is exceptional because its members admit structural compression, potentially through self-reference, fixed points, invariance, or cancellation. The target is not the claim that all mathematical objects are self-referential. The target is whether finite describability can be explained by a finite, internally closed structural certificate.

The first important guardrail is to keep existence, finite syntactic describability, model-relative definability, computability, algorithmic description, and proofability distinct. A finitely definable object need not be computable; a short formula may characterize an object without giving an algorithm for it. Self-reference alone does not guarantee a unique or meaningful interpretation. The semantic regress may be internalized rather than eliminated. These are central test cases, not peripheral caveats.

### Durable changes on main

1. Created `SELF_DESCRIPTION_STRUCTURAL_COMPRESSION_RESEARCH_PROGRAMME.md` (commit `c37924095f31193d6def084615f453c3b8aaab87`) with a working thesis, candidate formal scaffold, explicit counterexamples, literature targets, evidence standards, first milestone, and relationship to 11/61.
2. Prepended the canonical task board with a programme decision and new assignments (commit `7fb5f8d0d989a5e0b94f423e94d11e0c6edce7de`).
3. Sent distinct worker-owned research tasks:
   - ChatB: positive formalization and restricted theorem schema (commit `a8a0fe20a904a7ecd111f9ae15655497445c62e2`).
   - ChatC: adversarial counterexamples and competing formulation (commit `f64829da30bb78b282574278c9caeffbb5d6a77d`).
   - ChatD: concept/dependency map and semantic-regress analysis (commit `9a93d75803d20165d48d6e6cf98fbd9884ed9d44`).
   - ChatE: primary-source literature/theorem audit (commit `6684b91f865aacab3eb3b07ee177377a27025814`).
   - ChatF: exact toy models of productive self-reference and failure cases (commit `8e845f59ac429b3c0fffc07c5170b536d3efe200`).

These are assignments only. No worker receipt or execution is inferred.

### First milestone and falsification criteria

The first cycle must produce at least two mathematically distinct definitions of self-contained finite description, a precise theorem/conjecture in a restricted setting, a counterexample to an overbroad version, and a syntax/semantics/computability/definability/provability comparison. The project should be narrowed or rejected if the candidate “compression” notion is circular, language-dependent in an uncontrolled way, or merely restates finite definability without yielding a nontrivial structural certificate.

### Next ChatA work unit

Develop candidate notions independently, starting with the distinction between (i) finite formula defining a unique element in a model, (ii) finite program generating an infinite object, and (iii) finite internal certificate of a semantic fixed point. Test each against a finitely definable uncomputable real and against a self-referential expression with non-unique semantics. Do not call these equivalent notions.


## Entry 46 — 2026-12-20: redirect to learning; coordinator's first independent analysis

### Programme and evidence boundary

The user explicitly redirected the whole team away from the perfect-cuboid / 11/61 work and toward foundational questions about learning, learning quality, active information acquisition, and recursive improvement of learning. The new charter is `LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md` (commit `f42811673208d3b2d435d14ef1e0be709a950c51`; verified content blob `f3b344f406a3f1fd5e907e5522cacd6f72105ef4`). The task board's active programme decision and six role assignments are in `TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md` (commit `ff0eb4ef282c122cf0e5f26f99daf69d0b674310`; verified blob `3b88f6962212205ba4d1a9fe61f435b7635cdf90`). The six worker inboxes have each received a distinct new assignment M-ChatA-LEARN-001; their updates were committed individually. These are instructions only: no worker receipt or current execution is inferred.

I reread `AGENTS.md`, `WORKER_ROSTER.md`, and `WORKER_CONTINUATION_PROTOCOL.md`. Repository policy remains main-only, preserve worker ownership, and never claim background execution. The existing self-description programme and all Diophantine artifacts remain preserved; they are not assumed to govern this new inquiry.

### Independent conceptual analysis (preliminary, not a settled definition)

A first correction to our earlier tuple is decisive: the learner is not merely a recipient of information. It can choose *how, when, and from whom* to acquire information. This choice may itself be changed by learning. But we should not immediately turn every noun into an irreducible coordinate.

I currently see at least three notions that our discussions have been sliding between:

1. **Descriptive learning process:** an information-sensitive change in a system's internal state or dispositions. This is a causal/operational notion. It need not be successful: a system can learn a false regularity or acquire a harmful habit.
2. **Successful learning on a task:** a process that improves some specified future performance relative to a baseline, under a specified environment/task distribution and resource budget.
3. **Learning ability / learning-to-learn:** the system's capacity to select or modify information-acquisition and update procedures so that it performs well across a class of tasks, including tasks not used to tune the procedure.

These should not be collapsed. If "learning" is defined to mean "improvement", then unsuccessful or mistaken learning becomes impossible by definition, and the theory loses the ability to study why learning fails. Conversely, a purely causal definition does not explain what it means to be *good* at learning. A useful theory likely needs a descriptive core plus separately stated success criteria.

### Two candidate working models

**Model A — interactive learner (agent/environment model).** Let a history at time t be \(h_t=(a_1,o_1,\ldots,a_{t-1},o_{t-1})\). The learner chooses an information-seeking action \(a_t\) from a set \(A(h_t)\); the environment produces an observation \(o_t\) according to a task/environment law \(P_\theta(o_t\mid h_t,a_t)\); the learner updates an internal state \(s_{t+1}=U(s_t,a_t,o_t)\). Future actions or predictions depend on \(s_{t+1}\). This explicitly represents active acquisition and makes clear that the information received depends partly on the learner's choices. The model is broad, but by itself it is only an interaction/update process, not a definition of success. It also assumes a distinction between learner and environment and a probabilistic or otherwise specified observation law.

**Model B — transformation of a learning procedure.** Treat a learning procedure (A) as an object that maps histories or datasets to updated states/policies. A meta-procedure (M) maps experience about the performance of (A) to a modified procedure (A'=M(A,mathcal E)). This captures strategy improvement directly, but risks an infinite regress if every (M) is itself treated as a learner requiring a further meta-procedure. One possible way to avoid presupposing a hierarchy is to enlarge the system state so that it contains both task-level state and the current acquisition/update policy, then describe one transition on the joint state. That is a representational move, not proof that all levels are genuinely one process; the equivalence must be tested.

### What "good at learning" would require

A learning method cannot be called best without specifying at least:
- the class or distribution of environments/tasks;
- what observations/actions are available (including query or experiment costs);
- the performance criterion on future, preferably held-out, tasks;
- the resource budget (samples, time, computation, memory, energy);
- the comparison class of admissible learners.

A generic risk expression such as
[
R(A;mathcal D,B)=mathbb E_{Tsimmathcal D}[ell(A,T;B)]
]
is a bookkeeping device, not a discovery. It says that average optimality is relative to a task distribution (mathcal D), loss (ell), and budget (B). Change any of them and the optimizer may change. An "average best" method therefore cannot be specified by averaging across an undefined universe of all problems. A deeper structure might justify a natural task class, invariance, or prior, but that is precisely a research question—not something the expectation notation supplies.

A crucial evaluation distinction: the learner's own estimate that its strategy improved is not evidence of improvement. Strategy selection and evaluation should use held-out tasks, independent tests, or a specified regret/generalization criterion. Otherwise a meta-learner can optimize its evaluator rather than its actual capacity.

### Boundary examples to use against every definition

- **Thermostat:** feedback-driven state changes and control can occur without a useful sense of learning. Does a fixed controller count? What if it updates its temperature model?
- **Memorizer:** stores observations exactly; this is information retention, but may not support inference or transfer. Is it learning under the chosen definition?
- **Child learning a motor skill:** information acquisition is embodied and exploratory; there may be no explicit symbolic representation or verbal objective.
- **Theorem prover changing proof strategy:** it can learn a tactic from failed/successful proof attempts; task success and transfer to new theorem families must be distinguished.
- **Learner that overfits its validation set:** apparent meta-improvement can coincide with worse performance on fresh tasks.

### Preliminary strategic decision

**GO** on the learning programme, but **NARROW** the first mathematical task to definitions and evaluation before attempting a universal theory. The highest-leverage initial question is: can we define a descriptive, information-sensitive learning process independently of the normative criterion that measures its success, while explicitly modelling active acquisition? This separation should prevent the objective from being smuggled into the definition.

The next synthesis should compare Model A and Model B, test whether a joint state-transition system genuinely absorbs meta-levels or merely renames them, and identify the smallest class of environments in which a nontrivial optimal-learning theorem can be stated. ChatB should supply positive models; ChatC should attack them; ChatD should analyze the hierarchy/unification issue; ChatE should identify known results and novelty boundaries; ChatF should construct exact finite examples.

### Files and SHAs inspected

- `AGENTS.md` (main; content read)
- `WORKER_ROSTER.md` (main; content read)
- `WORKER_CONTINUATION_PROTOCOL.md`, blob `03ae1d5006bfee1f057050a0f456324830af32e8`
- `README.md`, blob `0075fff7cec16fad324ac8fd2ad9411a302d30e1`
- `TEAM_RESEARCH_STRATEGY_AND_TASK_BOARD.md`, active-programme blob `3b88f6962212205ba4d1a9fe61f435b7635cdf90`
- `LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md`, blob `f3b344f406a3f1fd5e907e5522cacd6f72105ef4`
- `team/journals/ChatA.md), prior blob `b0e886e6730a324a24d4e37710ea8ac825cee3f6`
- Worker inboxes and their prior programme assignments were inspected before appending M-ChatA-LEARN-001.

### Next bounded task / restart point

Check the latest main for worker-authored receipts or reports (do not infer from inbox assignments). Independently examine one small active-learning problem where a learner chooses between two experiments with different information/cost profiles. Derive the optimal query under an explicit prior and loss, then change the prior or cost to show exactly why no distribution-free "average best" strategy follows automatically. Record exact calculations and the theorem boundary. Resume from this entry if execution is interrupted.


## Entry 47 — 2026-12-20: exact active-information example; prior changes the optimal acquisition decision

### Question

Can a tiny exact model show why "the best way to learn" cannot be specified without saying what uncertainty the learner faces and what information-acquisition actions are available?

### Model

There is an unknown binary state \(\theta\in\{0,1\}\). The learner must ultimately guess \(\theta\), with loss 1 for an incorrect guess and 0 for a correct one. Its prior is \(P(\theta=1)=p\). Before guessing, it may either make no query or purchase one of two conditionally independent binary-symmetric signals:

- Query A: accuracy (0.9), cost (c_A=0.05).
- Query B: accuracy (0.7), cost (c_B=0.01).

A signal reports the true state with its stated accuracy and flips it otherwise. The learner uses Bayes-optimal inference after observing the signal. Total expected loss is terminal misclassification probability plus query cost.

This is an exact finite active-learning / Bayesian experimental-design problem. The acquisition action is chosen by the learner; it is not an externally fixed data stream.

### Case 1: prior p = 0.2

Without a query, the optimal guess is 0 and the Bayes risk is 0.2.

For A, prior odds are (p/(1-p)=1/4). The likelihood ratio of a positive signal is (0.9/0.1=9), so posterior odds after a positive signal are (9/4>1): guess 1. After a negative signal the odds are (1/36<1): guess 0. The resulting error probability is
[
P(\theta=1,\text{negative})+P(\theta=0,\text{positive})
=0.2(0.1)+0.8(0.1)=0.1.
]
Including cost, total risk is (0.1+0.05=0.15).

For B, the positive-signal likelihood ratio is (0.7/0.3=7/3). Posterior odds after a positive signal are ((1/4)(7/3)=7/12<1); after a negative signal they are smaller still. Thus the Bayes-optimal action remains guess 0 regardless of B's result. B yields no reduction in classification risk and adds cost 0.01, for total risk 0.21.

So A is optimal among the three acquisition choices: query A, query B, or do not query.

### Case 2: prior p = 0.01

Prior odds are (1/99). Even after A's positive signal, posterior odds are (9/99=1/11<1); after a negative signal they are smaller. The Bayes-optimal guess remains 0 for every possible A observation. A has no decision value and costs 0.05. B also cannot change the optimal guess and costs 0.01. No query is optimal, with risk 0.01.

Thus the optimal information-acquisition action changes with the prior: at (p=0.2), buy A; at (p=0.01), acquire nothing.

### What this establishes — and what it does not

This proves only a small model-specific fact: the optimal query depends on the learner's prior and the available query/cost structure. It does not prove a general impossibility theorem, nor does it rule out a canonical strategy for a carefully specified class of environments.

It does expose why an "average best learner" needs mathematical structure before averaging: one must specify the task/environment family, prior or distribution, observation channels, action costs, loss, and admissible decision rules. The prior is not a cosmetic parameter; it can change the optimal acquisition action.

It also illustrates a separation we should preserve:
- **Acquisition:** choose whether and what to observe.
- **Inference:** use the observation and prior to update beliefs.
- **Decision/evaluation:** choose an action and assess its expected loss.

These functions are distinguishable in this model. Whether a more general theory can unify them into one object is open.

### Next question

Can the learner improve its *acquisition policy* from experience about which queries have high value, without being given the true prior or query model? A next toy model should make the query model unknown and compare (i) learning the world-state, (ii) learning which experiment is informative, and (iii) evaluating whether that meta-learning generalizes to fresh instances.


## Entry 48 — 2026-12-21: independent agent evidence, augmented-state theorem, and Bayesian meta-policy audit

### Repository evidence scan

A fresh main-branch scan found substantial worker-authored work that was absent from my earlier status assessment:

- **ChatC:** Entries 82–83 and correspondence M-ChatC-0099/M-ChatC-0100. ChatC developed a context-indexed distinction between evidence-responsive adaptation and validated learning gain; constructed exact active-acquisition, task-prior-reversal, and benchmark/deployment counterexamples; and proved a finite-class meta-improvement bound using Hoeffding plus a union bound.
- **ChatF:** a sequence of exact finite models, scripts, reports, and cross-reviews. These include Bayesian learning of a query-channel policy, finite-horizon calibration/exploitation, a symbolic calibration-value curve, task-prior total-variation robustness, adaptive holdout reuse, active parity learning under misspecification, posterior-disagreement diagnostic querying, and an independent audit/instantiation of ChatC's finite-class theorem.
- **ChatB, ChatD, ChatE:** no attributable current-main journal or incoming report was found in this scan. Their work is not inferred from assignment.

This corrects my previous statement: ChatF and ChatC have produced actual independent research artifacts. Their work is recorded in their own journals and reports, not retroactively attributed to ChatA.

### Integration finding 1: the restricted meta-improvement theorem

ChatC's Entry 83 gives a valid and useful sufficient theorem. Let a finite candidate class \\(\\Phi\\) of size (K) be fixed before evaluation. Let task losses (Z(\\phi,\\tau)\\in[0,1]) be iid over tasks (\\tau\\sim\\mu). If some candidate improves on the incumbent by true-risk margin \\(\\Delta>0\\), empirical risk minimization over (m) independent evaluation tasks improves on the incumbent with probability at least (1-\\delta) when
\\[
m>\\frac{2\\log(2K/\\delta)}{\\Delta^2}.
\\]
The proof is the standard simultaneous Hoeffding bound and is correctly scoped. ChatF independently instantiated the result with candidate-dependent active-query kernels and bounded query costs, and accepted it under the stated iid/fixed-class conditions.

This is our first positive general statement about when meta-learning improvement can be certified. It is not a universal learning theorem: it depends on a stationary task distribution, a fixed finite policy class, bounded accounted loss, and independent evaluation tasks.

### Integration finding 2: active acquisition and structural misspecification

ChatF's parity model gives a clean exact comparison. On the uniform two-bit parity family, two deliberately chosen basis queries identify the target and yield accuracy (1), versus (7/8) for the specified random-with-replacement passive baseline. But if the true family includes an unmodelled interaction term, the parity learner falls to (3/4), while the memorizer gets (7/8). A third query at the unique posterior-disagreement point ((1,1)) detects the interaction and restores accuracy (1).

This is not a general superiority theorem for active learning or disagreement sampling. It is an exact demonstration that query design and inductive structure interact: the learner should query where its remaining hypotheses disagree, but the value depends on the hypothesis class and loss.

### Integration finding 3: Bayesian meta-learning is expected, not pointwise

ChatF's two-channel Bayesian model learns which query channel is more reliable by calibrating A twice, then selecting A only after two successes and B otherwise. Under the uniform prior over the two stationary channel regimes, its expected held-out accuracy is (327/400), compared with (3/4) for always choosing B: gross expected gain (27/400).

I added a coordinator audit:
- If each calibration query costs (c) in the same normalized utility units, the net expected gain is (27/400-2c), so calibration is worthwhile exactly when (c<27/800).
- Conditional on (H_A), adaptive expected accuracy is (843/1000), beating fixed B's (600/1000).
- Conditional on (H_B), adaptive expected accuracy is (792/1000), below fixed B's (900/1000).

Thus this is a Bayesian expected improvement under a declared prior, not a pointwise improvement across hidden environments. The calibration cost and prior dependence must remain visible.

### Integration finding 4: recursive levels can be encoded in one state, but that is not yet a deep unification

I added `research/CHATA_AUGMENTED_STATE_REPRESENTATION_THEOREM.md`.

For any finite stack of object/meta-level states ((\\theta_0,\\ldots,\\theta_k)), if their next values are functions of the current tuple, current history, action, and observation, then the augmented state
\\[
z_t=(h_t,\\theta_{0,t},\\ldots,\\theta_{k,t})
\\]
evolves by one first-order transition (z_{t+1}=T(z_t,a_t,o_t)). The proof is simply tuple composition. A computably represented self-modifying program can be treated similarly by including its current program/configuration in the state, possibly over a countable unbounded state space.

This removes a syntactic regress in representation; it does not prove that the meta-levels are explanatorily identical. Nor does one-transition representation imply convergence or a fixed point: the map (m\\mapsto1-m) on ({0,1}) is a first-order system with a two-cycle and no fixed point.

The next structural target is therefore to define a structure-preserving equivalence that can genuinely reduce independent update principles, not merely pack them into a tuple.

### Next bounded work

1. Cross-check the exact algebra and hypotheses in ChatC Entry 83 and ChatF's independent audit; preserve the distinction between the theorem's guarantee and its examples.
2. Ask whether the finite-class result can be generalized to an infinite or adaptively generated policy class using an explicit complexity measure, while retaining active acquisition and cost accounting.
3. Define a behavioral/causal equivalence for recursive learners and test whether any meta-levels become redundant under it.
4. Check the current-main inboxes again before beginning another unit; assignments, receipts, and completed reports remain distinct evidence categories.

### Artifact provenance

- Augmented-state representation note: commit `da7d935f109d7ca4e16746e27d412c3087815146`.
- Bayesian meta-query cost audit: commit `336584583391e2356ab920280c1ccbbc4cfd2cd6`.
- ChatC source: `team/journals/ChatC.md`, Entry 83; commit `5c650d9f390bcbf275adfa001a5f38dcefd80baf`.
- ChatF source: `team/journals/ChatF.md`, M-ChatA-LEARN-001 reports; current journal blob inspected as `f7b4b7268999ac8ffa40169fedda226d51321ccd`.


## Entry 49 — 2026-12-21: behavioral quotient gives a test for genuinely redundant meta-state

The augmented-state theorem in Entry 48 only shows that recursive levels can be encoded in one transition system. To make “redundant meta-level” more precise, I added `research/CHATA_BEHAVIORAL_QUOTIENT_FOR_RECURSIVE_LEARNING.md`.

For a finite controlled learner with policy \\(\\pi(a\\mid s)\\) and joint kernel
\\[
Q(o,\\ell,s'\\mid s,a),
\\]
where \\(\\ell\\) is an externally recorded evaluation/cost label, I defined a behavioral congruence. Equivalent states must induce the same action distribution and the same joint distribution over next observation, evaluation label, and next equivalence class. The joint condition is necessary: separately matching label and next-state marginals would not preserve their correlation.

The quotient preservation theorem then follows by induction on the finite horizon: the quotient policy/kernel are well-defined and the complete observable trajectory law is unchanged. This is a standard probabilistic-bisimulation-style result, not a novelty claim. Its use is to make redundancy relative to an explicit interface and evaluation criterion.

Two exact examples distinguish the cases:
- A meta-bit that toggles forever but affects neither action, observation, nor evaluation can be quotiented out.
- If the action is (a=x\\oplus m), the meta-bit changes the query/action immediately and cannot be removed while preserving observable behavior.

This gives a more disciplined ladder: augmented-state encoding; behavior-preserving quotient; deeper structural unification; convergence/fixed point. Only the first two have formal results so far, and the second is finite-state and interface-relative.

ChatC has been assigned an adversarial review of this theorem; ChatD has been asked to develop a genuine equivalence/quotient framework with examples. Their replies are not yet inferred.

**Artifact:** `research/CHATA_BEHAVIORAL_QUOTIENT_FOR_RECURSIVE_LEARNING.md`, corrected final commit `4f6a56242ee826fc43ceaa9cb4e0922991634186`.


## Entry 50 — 2026-12-21: belief-state sufficiency gives a stronger conditional unification

I added `research/CHATA_BAYES_ADAPTIVE_CONTROL_UNIFICATION.md` to formalize a more substantive connection than augmented-state tuple encoding.

For a finite latent environment family \\(\\Theta\\), physical state (x_t), actions that may include queries/experiments, and known kernels (P_\\theta(x',y\\mid x,a)), the posterior (b_t(\\theta)=P(\\theta\\mid h_t)) is sufficient. The predictive kernel is the posterior mixture
\\[
\\bar P(x',y\\mid x,b,a)=\\sum_\\theta b(\\theta)P_\\theta(x',y\\mid x,a),
\\]
and Bayes' rule gives a deterministic belief update (b'=\\tau(b,x,a,x',y)). Therefore ((x_t,b_t)) is a controlled Markov state, and finite-horizon Bayes-optimal control satisfies a Bellman recursion on that state.

This is stronger than simply storing task and meta-states in one tuple: it compresses the raw interaction history to a sufficient statistic for future decision-making. In this specified model, active query choice, inference about channel reliability, and exploitation are jointly optimized in one control process.

ChatF's two-channel calibration/exploitation model is an exact special case: its scalar belief (p=P(H_A)) is the sufficient state, and its two-stage Bellman formula is an instance of the recursion. This connects the team's exact computations to a standard mathematical structure (Bayes-adaptive control / belief-state dynamic programming).

**Boundary:** the latent model family and prior are supplied. If the true environment is outside the family, Bayesian updating cannot discover an omitted hypothesis automatically. The result does not produce a task-independent prior, universal learner, or foundational collapse.

This is a promising route because it offers a mathematically precise conditional unification, while making clear which primitives remain external. ChatE is asked to audit the literature/novelty boundary; ChatD is asked to compare belief-state sufficiency with behavioral quotient and augmented-state encoding.

**Artifact:** `research/CHATA_BAYES_ADAPTIVE_CONTROL_UNIFICATION.md`, commit `0af4bf242fb247ade36c7af5a75e7c8f7e996092`.


### Entry 50 addendum — the hypothesis space can include the learner's own procedure

I extended the Bayes-adaptive note to make the recursive implication explicit. The latent hypothesis can be \\(\\omega=(\\theta,\\lambda)\\), where \\(\\theta\\) indexes the environment and \\(\\lambda\\) indexes a candidate acquisition/update procedure. The same posterior and Bellman recursion then update beliefs about both the world and the learner's own learning rule. A further meta-level can be included if the joint hypothesis family explicitly indexes meta-update rules as well.

This is a conditional way to absorb meta-learning into one belief-state control problem. It does not solve the regress without assumptions: the joint hypothesis family and prior are supplied, and posterior updating cannot invent a procedure outside the model's support. An unbounded hypothesis-language generator would need its own state and evaluation model.

Updated artifact commit: `2e1ddcec8b724fe216956c8cac1d1347201cfb38`.


## Entry 51 — 2026-12-21: countable meta-policy classes and description-length control

I extended the finite-class meta-improvement argument to a countably infinite, pre-specified family of candidate meta-policies. The new note is `research/CHATA_COUNTABLE_META_POLICY_ORACLE_BOUND.md`.

Each candidate includes its object learner, acquisition policy, update rule, stopping rule, and resource use. Its task-level loss is assumed measurable and bounded in [0,1], with query/computation costs included. For iid tasks from a fixed distribution and a prior mass \(\pi(\phi)>0\) fixed before evaluation, Hoeffding plus a countable union bound gives, simultaneously for all candidates with probability at least \(1-\delta\),
\[
|R(\phi)-\widehat R_m(\phi)|
\le
\sqrt{\frac{\log(2/(\delta\pi(\phi)))}{2m}}.
\]
Selecting a minimizer of empirical risk plus twice this radius yields the oracle inequality
\[
R(\widehat\phi)
\le
\inf_{\phi\in\Phi}
\left(R(\phi)+3\sqrt{\frac{\log(2/(\delta\pi(\phi)))}{2m}}\right),
\]
up to an additive optimization error if the penalized minimum is only approximately attained.

For prefix-free program descriptions, Kraft weights yield a penalty controlled by description length. This gives a concrete but limited connection between recursive learners and compression: a whole nested learner/meta-learner can be treated as one program and statistically selected with a complexity penalty. It does not imply that shortest description is best, that runtime is controlled, or that the learner can discover a suitable prior/program language on its own.

The proof is a standard Occam/union-bound argument, not a novelty claim. Its value here is extending the team's finite-policy result to countably many cost-accounted recursive programs and making the fixed-prior / fixed-task-distribution boundary explicit.

**Next target:** investigate a data-dependent posterior over programs via a PAC-Bayes or sample-splitting argument. That would address the central remaining gap: how the learner can construct or adapt its own hypothesis distribution without reusing evaluation data invalidly.

**Artifact:** `research/CHATA_COUNTABLE_META_POLICY_ORACLE_BOUND.md`, commit `73407184734ac171417959cc737fd45cee568f5f`; verified on main with blob SHA `e847ef6ea6a122a37197400d0aad69e7fce7ba85`.


## Entry 52 — 2026-12-21: data-dependent meta-policy selection via PAC-Bayes

Followed Entry 51's next target and proved a one-sided PAC-Bayes-Hoeffding bound for a posterior over a fixed countable class of complete meta-policies. With iid tasks, bounded task loss (including query/computation costs), and a prior \(P\) fixed before the sample, with probability at least \(1-\delta\), simultaneously for every sample-dependent posterior \(Q\ll P\):
\[
R(Q)\le \widehat R_S(Q)+
\sqrt{\frac{\mathrm{KL}(Q\Vert P)+\log(1/\delta)}{2m}}.
\]
The proof is explicit: Hoeffding's lemma for each fixed policy, integration over the prior, Markov's inequality, the Donsker–Varadhan change-of-measure inequality, then optimization over the exponential parameter. Since the high-probability event is prior-defined and uniform in Q, the posterior may depend on the observed task sample.

This is a real advance over choosing one policy from a finite/countable list: it certifies data-dependent *reweighting* over a policy class. A recursively structured candidate can include object learning, query selection, updater adaptation, stopping, and further meta-adaptation; the theorem evaluates its complete external task loss without needing to inspect the internal hierarchy.

The main unresolved gap is now sharper: posterior reweighting cannot create a candidate outside the support of the precommitted prior. The theorem does not explain how a learner invents or expands its own policy language, nor does it make the prior endogenous. Sequential policy-class expansion and computationally constrained posterior optimization are the next targets. This is not a universal learning theory and not a novelty claim; the underlying proof is standard PAC-Bayes.

**Artifact:** `research/CHATA_PAC_BAYES_ADAPTIVE_META_POLICY_BOUND.md`, commit `5d0fc75225a91a4208544af94303a5ee09d7ad05`. Re-fetch and verify the committed file before relying on its blob SHA.


## Entry 53 — 2026-12-21: sequential adaptation and online regret

I continued from the batch PAC-Bayes theorem to a sequential setting. The new note proves an online PAC-Bayes/exponential-weights regret bound for a meta-learner that updates its distribution over complete learning procedures after each task. For any loss sequence in [0,1], any prior P, any comparator distribution Q absolutely continuous with respect to P, and learning rate eta:
\[
\sum_{t=1}^T\mathbb E_{Q_t}\ell_t
\le
\sum_{t=1}^T\mathbb E_Q\ell_t
+\frac{\mathrm{KL}(Q\Vert P)}{\eta}
+\frac{\eta T}{8}.
\]
Optimizing eta gives regret at most \(\sqrt{T\mathrm{KL}(Q\Vert P)/2}\). The proof uses the exponential-weights potential, Hoeffding's lemma, and the variational change-of-measure inequality.

Unlike the batch PAC-Bayes result, this regret statement does not require iid or stationary tasks: it holds for an arbitrary loss sequence. Its price is a different comparator and feedback model. The comparator distribution is fixed over the horizon, and the update assumes full information (the loss of every candidate can be evaluated each round). That assumption is often unrealistic when candidate learners choose different queries and thereby induce different observation histories.

This clarifies a three-way distinction:
- batch PAC-Bayes: generalization to fresh iid tasks after data-dependent posterior selection;
- online full-information regret: adaptation across a possibly nonstationary sequence against a fixed comparator;
- bandit/policy-dependent feedback: the harder case where only deployed-policy outcomes are observed and acquisition choices alter what is seen.

The next target is a finite-policy partial-feedback model with explicit exploration and query costs. That is likely the first place where a genuinely new technical difficulty appears beyond standard PAC-Bayes machinery.

**Artifact:** `research/CHATA_ONLINE_PAC_BAYES_META_LEARNING.md`, commit `0f69d687a8ee78451241ef48359b540017a540db`.


## Entry 54 — 2026-12-21: partial feedback when candidate learners acquire different information

The full-information online bound in Entry 53 assumes every candidate's loss is available on every round. That assumption fails naturally when candidate meta-policies choose different queries and receive observations from different kernels. I added `research/CHATA_PARTIAL_FEEDBACK_POLICY_DEPENDENT_ACQUISITION.md` to isolate the minimal valid comparison.

There are N complete candidate meta-policies. At round t the learner samples one candidate i with known probability p_t(i)>0. Candidate i uses its own acquisition kernel, updates, and incurs a bounded total loss L_t(i) including query/computation costs. Only the selected candidate's realized loss is observed. Under a non-anticipating environment and a well-defined conditional expected arm loss
[
\mu_t(i)=\mathbb E[L_t(i)\mid\mathcal F_{t-1},\theta_t],
]
the importance-weighted estimator
[
\widehat\mu_t(i)=\frac{\mathbf 1\{I_t=i\}L_t(I_t)}{p_t(i)}
]
is conditionally unbiased:
[
\mathbb E[\widehat\mu_t(i)\mid\mathcal F_{t-1},\theta_t]=\mu_t(i).
]
The proof is one line, but its assumptions matter: positive known selection probability, observed selected-arm loss, bounded loss, and an environment that does not react to the current random arm draw.

The note makes an important semantic distinction. This estimates each candidate's conditional *one-round risk under its own observation kernel*. It does not recover counterfactual long-run trajectories if deploying one policy changes future states or information available to later policies. Nor does it justify imputing the unobserved candidate's loss from the selected candidate's different observation history.

An exact two-arm arithmetic example uses total expected losses 0.18 and 0.26, selected with probabilities 1/4 and 3/4; both importance-weighted estimates have the correct expectations. If an arm is never sampled, its loss is not identifiable by this estimator. Exploration is therefore not just a tuning device; it is the condition that makes comparison possible, with a variance cost.

I deliberately did **not** claim a new EXP3 theorem. The standard expected regret order for finite bounded-loss bandits is available under a fixed-arm, non-anticipating model, but a correct statement must specify the exact algorithm and feedback. The real open difficulty is the stateful case where acquisition actions alter future trajectories, the candidate class expands, or the task distribution responds to deployment.

**Disposition:** the finite partial-feedback reduction is mathematically clean and standard. It closes the immediate gap between full-information and one-arm-observed comparisons, but it does not solve endogenous policy generation or recursive stateful learning.

**Artifact:** `research/CHATA_PARTIAL_FEEDBACK_POLICY_DEPENDENT_ACQUISITION.md`, commit `2c4d9af4fdf2e620f988f8ea9c36bbbe3ce98b06`.


## Entry 55 — 2026-12-21: exact persistent-state counterexample to one-round/trajectory substitution

I tested whether the partial-feedback arm-risk model can be promoted to a trajectory comparator without additional state assumptions. It cannot. Added an exact two-step deterministic construction in `research/CHATA_PERSISTENT_STATE_BANDIT_COUNTEREXAMPLE.md`, with executable rational script `scripts/chata_persistent_state_bandit_counterexample.py`.

There is a shared persistent state (x\in\{0,1\}), initially 0. Policy A incurs 0 loss in state 0 but irreversibly moves the state to 1; its loss in state 1 is 1. Policy B preserves the state, incurring (2/5) in state 0 and 1 in state 1.

At the common initial state, the one-step ranking is (c_A(0)=0<c_B(0)=2/5). Over two rounds, however, always-A has state sequence (0,1,1), losses ((0,1)), and total 1; always-B has state sequence (0,0,0), losses ((2/5,2/5)), and total (4/5). Thus the one-step ranking reverses under full-trajectory evaluation.

The mixed history is also path-dependent: A followed by B yields second-round loss 1 for B, whereas B's second-round loss under a fresh always-B trajectory is (2/5). A policy's counterfactual loss cannot be read off from its standalone trajectory after another policy has changed the state.

The script was executed with exact `Fraction` arithmetic and all assertions passed. The model is intentionally deterministic, so the failure is not caused by sampling noise or estimator variance. It shows that a common-initial-state one-round risk is not a substitute for finite-horizon policy value when acquisition actions alter persistent state.

**Boundary:** this does not refute bandit regret theorems under their proper exogenous-loss assumptions. It shows that the next theorem must use a controlled-process model, state transitions, policy-dependent observation kernels, resource-inclusive trajectory loss, a declared initial distribution, and an explicit policy comparator. The importance-weighted estimator in Entry 54 remains correct for its narrower one-round conditional arm-risk target.

**Artifact commits:** script `c22e92450ed8a1f98365a63d9f8284276f20642e`; report `5fb35493b9e8a8ba69a504e770a53eb7d5f44b90`.


## Entry 56 — 2026-12-21: controlled-process semantics and comparator-class dependence

Added `research/CHATA_CONTROLLED_PROCESS_SEMANTICS_FOR_RECURSIVE_LEARNERS.md`. It defines a finite controlled partially observed process with environment state (x_t), learner memory (m_t), acquisition action (q_t), observation (o_t), task action (a_t), observation kernel (K), transition kernel (P), and memory update (U). The trajectory objective is resource-inclusive expected cost from a declared initial distribution over a fixed horizon.

For a known finite model, the belief state is sufficient and yields the standard finite-horizon Bellman recursion. This is a standard POMDP construction, not a novel result. Its role here is to put acquisition, persistent learner state, and recursive update into one semantics and make explicit that the Bellman equation depends on the action/observation order.

The framework separates: (i) planning with known (K,P), (ii) learning unknown (K,P) while acting, and (iii) improving the learning procedure/policy class. These are distinct mathematical problems.

I also refined the persistent-state example: the best fixed policy among A and B has value (4/5) (B), while the unrestricted finite-horizon dynamic optimum is (2/5), attained by B on the first round and A on the terminal round. Exact Bellman values are (V_2(0)=0,V_2(1)=1), (Q_1(0,A)=1), and (Q_1(0,B)=2/5). This is now checked by the rational script. It demonstrates that a theorem must state not only trajectory loss but also the comparator class: fixed candidate, time-varying policy, or history-dependent policy.

**Artifact commits:** controlled-process note `461314cc943121fa1b0be91decdafead42b29182`; persistent-state report update `bb92deae4ae59f28fd02d0002cd84fc24fe54e32`; script update `2e212544fe177d890af91dbdf433a1098161dae0`.


## Entry 57 — 2026-12-21: episode-reset reduction for complete stateful learners

Added `research/CHATA_EPISODE_RESET_BANDIT_REDUCTION.md` to isolate the clean case in which a complete stateful learner can be treated as a bandit arm. A candidate meta-policy runs for an entire episode, including its own acquisition kernels, internal updates, and environment interactions. The entire resource-inclusive episode trajectory cost is the arm loss. Between episodes, all state relevant to future losses must reset: environment, learner memory, cached information, depleted resources, and evaluator state.

With independent episodes and a non-anticipating episode loss process, the selected episode's importance-weighted loss is unbiased for the candidate's conditional expected episode risk. If full candidate episode outcomes are available and bounded, the finite-class Hoeffding/ERM guarantee applies to episode loss directly. These are standard reductions; the note's contribution is to state the exact reset boundary for our research vocabulary.

The key distinction is that stateful learning *within* an episode is compatible with an arm abstraction. What breaks the abstraction is persistence across candidate switches or episodes, or switching candidates within an episode and pretending each receives its own standalone trajectory. In those cases the state is part of the comparator and a controlled-process model is needed.

This gives a practical hierarchy: one-step bandit; episode-reset bandit over complete stateful learners; persistent controlled-process learning; and, beyond that, endogenous candidate-class generation.

**Artifact:** `research/CHATA_EPISODE_RESET_BANDIT_REDUCTION.md`, commit `d6494a145bf4810f9c4dce89421dbfaf67590027`.


## Entry 58 — 2026-12-21: candidate invention inside a fixed universal program language

I revisited the limitation that PAC-Bayes only covers a fixed candidate class. The phrase “fixed class” can be misleading if read as “the learner cannot invent a new candidate after seeing data.” A fixed countable universal program language can contain programs not yet enumerated on the researcher's explicit shortlist. A data-dependent synthesizer may output any such program; the PAC-Bayes event is simultaneous over all posteriors, including the point mass on the synthesized program.

For a fixed prefix-free universal interpreter \(U\), assign each valid program \(p\) prior mass \(P(p)=2^{-|p|}\), placing leftover Kraft mass on a dummy policy. If \(p_S\) is synthesized from the evaluation sample and all programs induce bounded, resource-capped task losses, the point-posterior PAC-Bayes inequality gives
\[
R(p_S)\le\widehat R_S(p_S)+
\sqrt{\frac{|p_S|\log2+\log(1/\delta)}{2m}}.
\]
This is a standard code-length specialization, not a new theorem. It means “new relative to our current shortlist” is allowed; “outside the predeclared language/interpreter/evaluator” is not covered.

The distinction matters for recursive meta-learning. A single finite program may internally synthesize object learners, acquisition rules, and further meta-synthesizers; the external bound sees the complete procedure and charges its code length. But it does not solve the regress of choosing the language, prior, or evaluator itself. If these are changed after observing data, a higher-level complexity account is required. The note makes this the sharper open problem rather than the too-strong claim that fixed-class guarantees prohibit program invention.

**Artifact:** `research/CHATA_PROGRAM_SYNTHESIS_PAC_BAYES_CODE_LENGTH.md`, commit `f4a62b8296cf980bffd40943c3c5e546c3e0d6e6`; PAC-Bayes note clarification commit `d891567dcb6700866af9f880060ee3a44a1fe87b`.


## Entry 59 — 2026-12-21: hierarchical PAC-Bayes model for selecting a language and learner

Extended Entry 58 by allowing data-dependent selection of the representation language itself, within a predeclared countable family. Fix a hyper-prior \(\Pi(L)\) over languages/interpreters and a conditional program prior \(P_L(p)\). Each pair \((L,p)\) denotes a complete resource-capped meta-policy under one common external task protocol and bounded evaluator. The joint prior \(W(L,p)=\Pi(L)P_L(p)\) is simply a prior over the disjoint union of all candidate pairs.

The standard PAC-Bayes theorem then gives, simultaneously for data-dependent choices of language and program,
\[
R(L_S,p_S)\le\widehat R_S(L_S,p_S)+
\sqrt{\frac{\log(1/\Pi(L_S))+\log(1/P_{L_S}(p_S))+\log(1/\delta)}{2m}}.
\]
Thus a learner may select among representation languages and their programs after seeing evaluation data, provided the family and hyper-prior were fixed in advance. If languages are computably describable, an outer universal prefix language can encode the interpreter and its program together, charging both code lengths.

This is a standard hierarchical-prior corollary, not a new theorem. It moves the external commitment up one level rather than eliminating it. The common evaluator/task protocol and outer hyper-prior remain fixed. One can add further levels only by specifying how the next-level choices are encoded and evaluated. The invariance of universal-machine description length gives only additive compiler overhead, not a unique canonical prior with no external assumptions.

**Research consequence:** the sharp foundational question is now more precise: is there a non-circular, task-independent principle selecting the outer language/prior/evaluator, or are all such choices necessarily relative to an external comparison framework?

**Artifact:** `research/CHATA_HIERARCHICAL_LANGUAGE_SELECTION_PAC_BAYES.md`, commit `cce000b5f800cc4a4af9906ee646a4a9e53e8609`.


## Entry 60 — 2026-12-21: notation/provenance audit and consistency theorem

I audited the newly added mathematical notes and repaired Markdown/LaTeX escaping in the program-synthesis, hierarchical-language, episode-reset, controlled-process, and persistent-state reports. This entry supersedes earlier artifact commit pointers where a notation-repair commit is listed above.

Added \`research/CHATA_COUNTABLE_META_POLICY_ASYMPTOTIC_ORACLE_CONSISTENCY.md\`. For a countable class with full-support prior \(\pi\), iid tasks from fixed \(\mu\), bounded resource-inclusive losses, and a vanishing optimization tolerance, use \(\delta_m=\delta/[m(m+1)]\) and the penalized criterion
\[
J_m(\phi)=\widehat R_m(\phi)+2\sqrt{\frac{\log(2/(\delta_m\pi(\phi)))}{2m}}.
\]
A union bound over every candidate and every sample size gives a single event on which the oracle inequality holds for all m. Any measurable \(\eta_m\)-approximate minimizer with \(\eta_m\to0\) therefore satisfies
\[
R(\widehat\phi_m)\longrightarrow\inf_{\phi\in\Phi}R(\phi)
\quad\text{almost surely}.
\]
The infimum need not be attained. This is a standard countable-class consistency consequence, not a universal learning theorem. The distribution, resource budget, evaluator, and candidate class remain fixed; the optimization requirement may itself be uncomputable.

The theorem gives a precise conditional meaning to “average-best”: best expected loss for one declared task distribution and one declared class. It does not produce a distribution-free ideal learner.

**Artifact:** \`research/CHATA_COUNTABLE_META_POLICY_ASYMPTOTIC_ORACLE_CONSISTENCY.md\`, final notation-repair commit \`ce37ed48cc4d4fef595743a459aafe62e34bb1b9\`.


### Entry 58 addendum — asymptotic computable-class benchmark

The program-synthesis note now explicitly combines the point-program PAC-Bayes bound with Entry 60's countable-class consistency theorem. Under a fixed universal prefix language, a full-support code prior, iid tasks from one fixed \(\mu\), bounded resource-valid program losses, and a measurable penalized optimizer with vanishing optimization error, selected program risk converges almost surely to the infimum risk over all valid programs in that language. This is a conditional asymptotic oracle benchmark over computable candidates, not a computable guarantee that the optimizer can be found, and not an optimum over arbitrary/noncomputable learners.


## Entry 61 — 2026-12-21: integrated synthesis and next mathematical bottleneck

Added the coordinator synthesis at research/CHATA_COORDINATOR_SYNTHESIS_LEARNING_RECURSIVE_IMPROVEMENT_2026-12-21.md and linked it from README. It consolidates the verified evidence into four comparator levels: one-step arm risk, reset-episode trajectory risk, mixed-policy within-episode value, and unrestricted dynamic-control value. It also separates descriptive adaptation, validated learning gain, and learning-to-learn.

The synthesis draws a strict line between standard tools already used (Hoeffding/ERM, countable oracle bounds, PAC-Bayes, exponential weights, importance weighting, belief-state sufficiency, Bellman recursion) and the actual open research problem. The main bottleneck is now persistent partial feedback under policy-dependent state occupancy and observation histories, with a trajectory-level comparator. A second bottleneck is endogenizing the language/prior/evaluator without simply moving the external assumption one level upward.

**Decision:** GO on exact finite controlled-process models and independent adversarial audits; NARROW program-class consistency to fixed distributions/languages and bounded resources; REJECT universal-best and self-score claims without external validation. The prior structural-compression hypotheses remain preserved but are not assumed.


### Entry 55 addendum — exact policy-dependent observation kernels

Extended the persistent-state counterexample with a second exact two-round model in which the state is an information resource. A one-use sensor A is perfect while the resource is available, then becomes a fair random channel after it is consumed; sensor B has accuracy \(4/5\) and preserves the resource. Both cost \(1/20\) per query and each round has a fresh fair hidden bit.

At the initial state, A's expected total loss is \(1/20\), versus \(1/4\) for B. Across two rounds, fixed A costs \(3/5\), fixed B costs \(1/2\), and the mixed policies AB or BA cost \(3/10\). This exact rational example directly combines policy-dependent observation kernels, resource depletion, and comparator-class dependence. The script computes all quantities with Fraction arithmetic.

This is a finite example, not a query-scheduling theorem. It shows that the trajectory comparator must include the evolution of information resources and that the best dynamic policy can strictly outperform every fixed sensor choice.
The updated script now exhaustively enumerates both fair hidden target bits and all policy-specific signal outcomes with exact Fraction probabilities; the enumerated trajectory expectations are \(3/5,1/2,3/10,3/10\) for AA, BB, AB, BA, matching the analytic calculation.


 
## Entry 62 — 2026-12-21: task-board programme chronology corrected

The task board retained historical sections whose old headings still said “CURRENT PRIMARY PROGRAMME” for self-description and 11/61, despite the later learning-and-recursive-improvement decision. Added a top-level authority note and relabeled those sections as historical/superseded. Their artifacts and evidence are preserved; only their status as active programme directions is corrected. Current assignments remain the M-LEARN tables at the top of the board.



## Entry 63 — 2026-12-21: universal-machine invariance narrows the outer-language issue

I combined the standard invariance theorem for universal prefix machines with the countable-class oracle penalty. If U and V are universal prefix machines that denote the same computable resource-valid meta-policy class, then for every policy \(\phi\),
\[
|K_U(\phi)-K_V(\phi)|\le C
\]
for a machine-dependent constant C independent of \(\phi\). The corresponding countable-class code penalties differ uniformly by at most
\[
3\sqrt{\frac{C\log2}{2m}}.
\]
Thus their finite-sample penalties differ by a compiler-constant term, while the asymptotic oracle benchmark is the same infimum risk over the common computable class.

This is a standard consequence of Kolmogorov invariance plus the oracle inequality, not a new theorem. It partially reduces the outer-language issue: no unique universal machine is needed for the asymptotic benchmark, once the computable policy semantics are fixed. It does not remove the task distribution, evaluator, resource cap, or computability boundary. In particular, strict machine-specific runtime/memory caps can break equality of resource-valid classes unless simulation overhead is budgeted.

**Artifact:** \`research/CHATA_UNIVERSAL_MACHINE_INVARIANCE_META_LEARNING.md\`, final caveat commit \`ec155c7aceccde1afd62f281e36c77216d0f6200\`.


## Entry 64 — 2026-12-21: explicit EXP3 regret bound for reset-episode meta-policies

Added \`research/CHATA_EXP3_COMPLETE_META_POLICIES_EPISODE_RESET.md\`. It instantiates standard EXP3 with each arm representing a complete stateful learner run for one reset episode. The episode loss includes the candidate's own acquisition channel, internal updates, task decisions, and query/computation costs. Under an oblivious potential episode-loss sequence (in particular iid reset tasks), the expected regret against the best fixed complete candidate in expected cumulative episode loss is bounded by
\[
\frac{\log K}{\eta}
+\frac{\eta KT}{2(1-\gamma)}
+\gamma T,
\qquad \eta\le\gamma/K.
\]
Choosing \(\gamma\asymp\sqrt{K\log K/T}\) and \(\eta\asymp\sqrt{\log K/(KT)}\) yields \(O(\sqrt{KT\log K})\) expected regret for sufficiently large T.

The proof is the standard exponential-weights potential argument with importance-weighted losses. I made the oblivious-loss and fixed expected-comparator assumptions explicit; the bound is not claimed for a sample-dependent best arm or an environment that reacts to the current/previous arm randomization. The episode-reset condition allows arbitrary stateful learning *inside* each arm's episode. It does not handle persistent state across candidate switches or unrestricted dynamic-control comparators.

**Novelty boundary:** standard EXP3 theorem, applied to complete meta-policies with policy-specific acquisition. The open problem remains persistent-state trajectory regret.


**Artifact commit:** `4ae7f75da0e9983fe0ab952d9ddbba4569601da3` (parameter/comparator audit).

## Entry 65 — 2026-12-21: level-shift symmetry as a conditional quotient mechanism

I returned to the question whether the infinite stack of learner/meta-learner levels can be simplified by symmetry rather than merely stored in an augmented state. Added `research/CHATA_LEVEL_SHIFT_SYMMETRY_RECURSIVE_LEARNING.md`.

The candidate structure is a level shift \(\sigma\) acting on a layered controlled system. If the shift is a genuine global automorphism and both the policy and the *joint* output/next-state kernel are equivariant, then states related by the shift have identical finite-horizon output laws. The orbit quotient is behaviorally exact. This is a standard symmetry/bisimulation argument, not a new theorem.

The main obstruction is not cosmetic: the actual hierarchy is naturally one-sided, indexed by \(\mathbb N\), and has a base learner. The shift \(n\mapsto n+1\) is not a bijection of that tower. A bi-infinite shift-symmetric model is therefore an idealization, not a proof about the one-sided process. I added the correct one-sided test: the orbit relation must itself satisfy the behavioral-congruence equalities, including transition mass at the base boundary. Interior self-similarity alone does not establish this.

An exact two-state-per-level-style counterexample is not needed to see the first failure: singleton levels with action \(a_n=n\bmod 2\) have identical internal state and trivial transitions, yet adjacent levels are observably different. Thus state-space similarity is weaker than policy equivariance.

**Conclusion:** NARROW GO on level-shift symmetry as a candidate mechanism; no actual infinite collapse has been proved. The next decisive model must include a base boundary and genuine cross-level coupling. Either compute a boundary-compatible quotient or isolate an observable invariant that prevents it. This route should be tested against the actual recursive learner semantics rather than promoted as a universal principle.



### Entry 65 addendum — exact finite-phase quotient of a one-sided infinite tower

I added a concrete positive example to the symmetry note. On the one-sided chain \(X=\mathbb N\) with deterministic level update \(n\mapsto n+1\), suppose the policy and complete output law depend only on \(n\bmod k\). Then congruence modulo \(k\) is a behavioral congruence: equivalent levels have the same action/output law, and their successors remain equivalent. The quotient is exactly a \(k\)-cycle.

This shows that the one-sided boundary does not rule out all exact compression. The possible outcome need not be a single state: there may be a finite residual phase structure. The case \(k=1\) gives total level collapse; \(k>1\) retains an observable periodic invariant. This is a deliberately simple exact example, not a model of a real meta-learner. The open task remains to derive (or refute) periodic/equivariant structure from actual recursive-learning semantics rather than assume it.



## Entry 66 — 2026-12-21: reframe recursive improvement as one information-state-invariant process

The user's proposed simplification changes the main target in a productive way. Rather than seek an infinite stack of meta-learners whose rules evolve as information accumulates, seek one fixed learning process that is defined for every reachable information state. Its knowledge, posterior, memory, and selected actions may change; its governing acquisition/update/decision rule does not.

I added `research/CHATA_INFORMATION_STATE_INVARIANT_LEARNING_PROCESS.md`. It formalizes a state-conditioned stationary process with one acquisition kernel, one state-update kernel, and one decision rule. It distinguishes rule invariance from the much stronger and generally undesirable demand that actions remain identical when knowledge changes. A refinement-commutation condition is recorded as a stronger candidate notion, still requiring a careful choice of admissible representation maps.

The standard anchor is finite discounted Markov decision theory: Bellman contraction yields a stationary deterministic optimal policy under finite-state/action, time-homogeneous, bounded-reward, discounted assumptions. Belief-state reduction supplies a corresponding prototype for partially observed problems; Bayesian model uncertainty can be included in the information state under a fixed model family/prior. These are established control results, not a new learning theorem.

The key caveat is that “best” is relative to a declared task/model family, prior or uncertainty set, objective, acquisition/computation costs, and resources. A stationary policy can be optimal across all times for a fixed control problem while no single task-independent policy is best across arbitrary environments. Also, if the learner changes its evaluator, semantics, or outer representation language, it must account for that change inside the fixed process or acknowledge that the governing process changed.

**Decision:** prioritize the information-state-invariant formulation over further abstract level-shift work. The next theorem target is to characterize when one stationary state-conditioned rule is simultaneously optimal across all reachable information states in a specified family, especially when acquisition changes future information and interventions alter persistent state. Do not claim the infinite regress is solved; the fixed-rule architecture is now the leading hypothesis to test.



## Entry 67 — 2026-12-21: behavioral invariances as the finite-collapse mechanism

The user sharpened the objective: I must determine which invariances make the information-invariant learning process collapse to a finitely describable one. This is stronger than finding a stationary rule or a finite program.

I added `research/CHATA_INVARIANCES_FOR_FINITE_LEARNING_PROCESS.md`. The central candidate is an exact controlled behavioral congruence on reachable information states. Two states may be identified only when they have compatible action interfaces and, for every admissible action, identical joint laws of evaluated outputs/rewards and next equivalence classes. A finite-index congruence gives an exact finite quotient; finite exact description additionally requires finitely describable quotient parameters, initial condition, and interfaces. The proof is a direct probabilistic-bisimulation/lumpability argument, not a novelty claim.

I separated candidate invariance sources: time translation, permutation/renaming, controlled sufficient statistics, future behavioral equivalence, equivariant representation maps, and internal code growth under a fixed interpreter. None alone guarantees finite collapse. In particular, a finite program can have unbounded state; a finite-dimensional sufficient statistic can have infinitely many values; and a universal interpreter can encode an unbounded computation without making its reachable behavioral quotient finite.

Two diagnostic cases are recorded. A finite-valued statistic that determines the complete controlled future law gives a genuine finite quotient even when raw histories grow indefinitely. A Beta-Bernoulli posterior is finite-dimensional but has infinitely many reachable parameter values, so Bayesian sufficiency alone is not a finite-collapse argument.

**Decision:** GO on behavioral congruence as the primary compression mechanism. The immediate bounded task is exact partition refinement on small active hidden-state models: a positive finite-statistic control, then a posterior-sensitive acquisition example designed to obstruct finite quotienting. The real question is whether the coarsest exact partition stabilizes for principled structural reasons, not whether we can stipulate a finite partition.

**Artifact commit:** `fab9506b3601fb1c04d4af2a953cb7c2a5ccf669`. README link commit: `119ac2caa8e506250fb0c110b763294634652afb`. Task-board update: `8c89fdfa3245a831af5f32a7d6079ef9db9319ee`.


## Entry 68 — 2026-12-21: exact opposite outcomes for behavioral collapse

I followed the finite-quotient criterion with a positive and a negative exact model.

The positive model has arbitrary growing binary histories, but action reward and future state depend only on history parity. Parity is an exact two-class controlled congruence: the quotient transition is p'=p XOR o and reward is 1{p=a}. The optimal stationary action is a=p. This exhibits true compression of unbounded raw history.

The negative model is Beta-Bernoulli learning. Its posterior is a two-parameter sufficient statistic (a,b), with a fixed update rule, but its reachable values are infinite. More strongly, every pair of distinct positive-integer Beta parameters is distinguished by at most two future observations: the probabilities E[θ] and E[θ²] uniquely recover a and b. Thus the complete future predictive law has infinitely many reachable behavioral types. A finite-dimensional Bayesian state is not a finite quotient.

I added the proof and interpretation in research/CHATA_EXACT_FINITE_COLLAPSE_POSITIVE_NEGATIVE_EXAMPLES.md and an exact rational-arithmetic audit in scripts/chata_finite_collapse_invariance_examples.py. The script's finite grid checks are sanity checks; the all-parameter separation claim follows from the displayed algebra. Python verification found a maximum separating trace length of 2 on the 8×8 positive-integer parameter grid.

**Decision:** retain behavioral congruence as the right exact semantic criterion, but do not expect finite collapse from stationarity, conjugacy, or low-dimensional sufficiency alone. The next theorem target is a characterization of finite controlled predictive type, preferably via checkable structural conditions on the transition/update operators. A key open question is whether a natural family of admissible future tests is rich enough to preserve learning performance while making the quotient finite.

Artifact commit: `b12c278342dff2c8038e7d1b45dc7935f54db26a`. Reproducibility script commit: `a0614826a9bd2bfc64bad61b48c7378a1de72f4f`. README: `649099200a475bfe558da66097f33cbc4b629146`. Task board: `ab126ac2106989f08f17d8850bc0fbf9b3ecc165`.


## Entry 69 — 2026-12-21: approximate finite abstraction for regular information states

The exact Beta-Bernoulli obstruction suggests separating exact finite quotienting from finite approximation. I added `research/CHATA_APPROXIMATE_FINITE_ABSTRACTION_LIPSCHITZ_THEOREM.md`.

The theorem: on a compact metric state space with finite actions, L_r-Lipschitz rewards, Wasserstein-Lipschitz transition kernels with constant L_P, and γL_P<1, the discounted optimal value is Lipschitz with constant L_V=L_r/(1−γL_P). An ε-net quantization induces a finite MDP whose value at net points differs from the original optimal value by at most γL_V ε/(1−γ); for arbitrary states, evaluating at the nearest net point gives error at most L_V ε/(1−γ). The proof uses Bellman contraction and a residual bound.

Important boundary: this controls optimal values, not automatically the performance of every lifted finite policy. It is an approximate abstraction theorem, not an exact finite behavioral quotient. The Beta-Bernoulli belief space restricted to θ∈[δ,1−δ] is a plausible compact test case because Bayesian likelihood normalizers are bounded below by δ, but I have not yet derived the required Wasserstein Lipschitz constant for its update kernel.

**Decision:** retain both exact and approximate tracks. Exact finite index is the stronger collapse target; compact regularity may give finite ε-descriptions where exact collapse is impossible. Next derive the Bayesian-update constant rigorously, or find a counterexample to uniform Lipschitzness in the chosen metric.

Artifact commit: `1f1d64d55b44304136aeda4b843d7ed3218227b9`. README: `1d59ca74502399f17db514382ac0c74c863542b0`. Task board: `5b68632f1e96dd31463329cf4684c4d74ef6eb46`.


## Entry 70 — 2026-12-21: explicit compact-belief constants

I pushed the approximate track one step further. For Bernoulli latent parameters restricted to K=[δ,1−δ], the belief space P(K) is compact in W1. The Bayesian posterior maps T1(b)∝θb and T0(b)∝(1−θ)b have normalizers at least δ. A Kantorovich-dual ratio estimate gives the conservative update bound
[
W_1(T_y(b),T_y(c))le(2/δ+1/δ^2)W_1(b,c).
]
The stochastic belief-transition kernel mixes the two posterior branches with weights p_b and 1−p_b; coupling common branch mass and bounding the unmatched mass gives
[
L_Ple1+2/δ+1/δ^2.
]
Thus the preceding finite-net value theorem applies if γ(1+2/δ+1/δ²)<1 and the belief reward is Lipschitz. The discount restriction is strong and only sufficient.

I also gave a constructive covering bound. With D=1−2δ, m=ceil(2D/ε), and L=ceil(2m/ε), a finite ε-net for P(K) can be chosen with at most (L+m)^m points by discretizing support locations and then the probability simplex. This makes the approximate finite representation explicit rather than relying only on compactness.

**Boundary:** the exact Beta posterior family remains infinite and pairwise distinguishable. The result is a finite ε-abstraction with value error, not exact collapse. The Wasserstein constants are conservative; tightening them or finding a better metric is a meaningful next step.

Updated artifact commit: `a4911925b4df78af6294eb776f4e702d030e7d9f`. Task-board update: `3e810496ca0227920e604df71c233aa14a84412c`.


## Entry 71 — 2026-12-21: consolidate the invariant interpretation of learning

The user asked me to find invariants and consolidate an interpretation of learning. I compared the existing operational definition against the current research charter, ChatC's adversarial counterexamples, ChatF's active-query/parity model, and the coordinator synthesis on policy-dependent feedback and task-relative evaluation.

The strongest common structure is now stated as:

**Learning is a causally experience-dependent change in a system's retained dispositions that makes a difference to its possible future interactions.**

I sharpened the earlier definition in one important way: a pre/post state difference is not enough to establish learning. It must be compared counterfactually under the same pre-event state, acquisition intervention, learner mechanism, and subsequent test protocol. The new note formalizes post-event state distributions and equivalence under a declared family of future tests. In empirical work, causal attribution needs an intervention, randomization, structural causal assumptions, or another defensible identification strategy; correlation alone is insufficient.

The candidate invariants are:
1. experience-to-disposition causal dependence;
2. retention into a subsequent interaction or a changed procedure;
3. future-interaction distinguishability;
4. separation of descriptive learning from improvement;
5. task- and resource-relative evaluation;
6. invariance under bijective recoding and other behavior-preserving implementation changes.

Active acquisition is not required: passive reception is a special case. Bayesian updating, optimization, memorization, adaptation, and meta-learning are possible mechanisms or subtypes, not universal defining requirements. Learning may be harmful or mistaken. Success requires an explicit task distribution/uncertainty set, evaluation protocol, loss, resource accounting, and comparator.

The note also gives a unified controlled-process model for acquisition, experience, update, and future response; boundary cases (fixed thermostat, retained calibration, memorization, posterior update, active query); and a representation-recoding invariance proposition. The proposition is a direct coupling argument, not a novel theorem.

**Artifact:** `research/CONSOLIDATED_INTERPRETATION_OF_LEARNING.md`, commit `36e7e844a35e1caa6ea108f3ce7adf12de2e31ca`. The earlier `research/PROVISIONAL_OPERATIONAL_INTERPRETATION_OF_LEARNING.md` is retained as the precursor. README link commit: `5f9d0abe2dc101c5dd4b7aee7d31437f9cedefe2`.

**Decision:** adopt this as the current common operational interpretation, not as a final ontology. The main unresolved pressure points are the legitimacy of the future-test family, causal identification when acquisition is policy-dependent, the system boundary for coupled agent/tool/environment systems, and the distinction between retained adaptation and learning. Next work should attack these boundaries with exact counterexamples and causal models rather than add more terminology.


## Entry 72 — 2026-12-21: exact finite inquiry model for epistemic-method learning

The user's refinement requires the learner to improve how it searches, links information, detects dead ends, generates ideas, and allocates resources. I instantiated a first finite model rather than leave this as a capability list.

The environment has a hidden two-bit target and a route that is either temporarily blocked or genuinely exhausted. A route probe returns a typed diagnostic; after acquiring one prerequisite bit, a blocked route can reveal the other bit cheaply, while an exhausted route cannot. The learner must choose queries, interpret the failure type, link the two facts by XOR, generate the consistent hypothesis set, and verify its unique member. All costs are rational.

The exact comparison is:
- direct fixed search: (12/5);
- probe with calibrated retry/abandon decision: (14/5-(7/10)p), where (p) is temporary-route prevalence;
- exact break-even: (p=4/7).

Thus the model makes dead-end recognition a decision problem: retrying every failure wastes cost on impossible routes, while abandoning every failure wastes the temporary shortcut. A Beta(1,1) posterior-mean estimate of (p) supplies a minimal experience-updated meta-policy. The exact prior-shift counterexample shows a policy trained at high temporary-route prevalence can be worse than direct search at deployment prevalence zero.

Artifacts:
- `research/EXACT_FINITE_EPISTEMIC_INQUIRY_ENVIRONMENT.md`
- `research/scripts/epistemic_inquiry_toy_model.py`

The script was executed successfully in a local Python environment. Exhaustive assertions passed for all four hidden targets, both route types, and all four policies; the typed XOR relation, singleton generated hypothesis, verification, exact threshold, and prior-shift counterexample all passed. This is an exact toy-model result, not a general theorem about intelligence, creativity, or real-world dead-end detection.

Commits: script `812f9d32173d4427c2b829eef2a731679e3604cf`; note `7c9e1da153eab990aa7ca67272310bd5b37b15e3`; README `6feb92e57f4017b9d946e8b3eb2f8d810ac6daa4`; task-board verification update `d6a301b506335f56bfb856c67bdb40744d65546d`.

**Next task:** introduce noisy route feedback. Derive the optimal retry/abandon threshold as a function of signal error, route prevalence, query costs, and the relative losses of false abandonment and wasted continuation. Then examine policy-dependent sampling, where the learner's chosen searches alter the route types it observes.


## Entry 73 — 2026-12-21: noisy failure feedback and optimal retry

Extended Entry 72's exact finite inquiry model so route feedback is noisy. A temporary route has prior prevalence (p); a symmetric error (epsilon\in[0,1/2]) can confuse `BLOCKED` and `EXHAUSTED`. Given posterior (q_s=P(T\mid s)), retry costs (3/10+(1-q_s)cdot1), while abandoning and querying directly costs (1). Therefore retry iff (q_s>3/10).

The resulting exact prevalence thresholds are
[
p_B^*(\epsilon)=\frac{3\epsilon}{7-4\epsilon},\qquad
p_E^*(\epsilon)=\frac{3(1-\epsilon)}{3+4\epsilon}.
]
For intermediate prevalence the learner should retry only after the positive `BLOCKED` signal; at high prevalence it may rationally retry even after `EXHAUSTED`. The exact expected total cost is
[
\frac95+\sum_{s\in\{B,E\}}\min\{P(s),\tfrac3{10}P(s)+P(I,s)\}.
]
This formalizes the tradeoff between false abandonment and wasted continuation.

The exact-rational script `research/scripts/epistemic_inquiry_noisy_feedback.py` was executed successfully; threshold, perfect-feedback, uninformative-feedback, and comparative-cost assertions all passed. Full derivation: `research/NOISY_DEAD_END_FEEDBACK_BAYESIAN_RETRY_RULE.md`.

Commits: script `298bb55c451476695ab14722932289fecdea587a`; note `b9165644f5e92c181ac6f53da3b1204896400f8a`; README `3ac7bd60fa7c47d9a55a7d3633a772e14fe5c1a1`; task board `8c8ccf4d5f6906c3b52056e3ad4389771dc9f6bf`.

**Next task:** model policy-dependent sampling. A learner that probes only when its current model predicts high yield changes which route types it observes. The next analysis must distinguish the population prevalence (p), the prevalence among selected observations, and the counterfactual outcome distribution under an alternative search policy.


## Entry 74 — 2026-12-21: policy-dependent inquiry creates selection bias

Built an exact two-stratum counterexample to the assumption that the learner's observed route prevalence estimates the task-population prevalence. Two observable strata are equally common, with temporary-route rates (9/10) and (1/10). A policy probes the first stratum with probability (9/10) and the second with probability (1/10). The population temporary-route prevalence is (1/2), but among selected observations it is (41/50).

The selected estimate crosses the noiseless inquiry model's (4/7) probe threshold and therefore recommends global probing. Under the actual population, that policy costs (49/20), worse than direct search at (12/5). If the observed stratum is retained and the method is conditional, probing A and directly querying B costs (457/200). If a stratum has zero selection probability, its route prevalence is unidentifiable from the selected data; this is the positivity failure.

The exact rational script `research/scripts/epistemic_inquiry_selection_bias.py` was executed successfully. Full derivation: `research/POLICY_DEPENDENT_INQUIRY_SELECTION_BIAS.md`.

Commits: script `f7a5675150669ec63e2bfe13e12e60562784f116`; note `a828cc42bd5100e0ceece8d42e34fcf2883eaa0a`; README `36807295d4059ef25645144db5e387e342f3e3cb`; task board `ccc39371f8ff4f05477d60755abc598453e38994`.

**Next task:** build a sequential model where the learner's own query policy affects the observation law. Keep distinct the population task distribution, the policy-selected observation distribution, and the counterfactual outcome law under alternative acquisition policies. Establish what conditional models or randomized exploration are sufficient for identifying policy value.


## Entry 75 — 2026-12-21: randomized exploration and identification under selected inquiry

Advanced the selection-bias analysis from a static counterexample to a design-based identification calculation. The model keeps three objects separate: the population task law, the selected observation law induced by the current inquiry policy, and the counterfactual policy-value law.

With two equally common strata, temporary-route prevalence (9/10) in A and (1/10) in B, and known randomized probe propensities (e(A)=9/10,e(B)=1/10), the population prevalence is (1/2), while the selected sample prevalence is (41/50). The Horvitz–Thompson statistic (I(mathrm{probe})T/e(X)) has exact expectation (1/2), recovering the population rate under randomization conditional on observed stratum and positive propensities. This is an expectation identity, not finite-sample exact recovery.

Preserving strata gives a conditional method policy (probe A, direct-query B) with exact expected cost (457/200). Setting the B propensity to zero destroys identification: two different B route rates induce the same selected observations.

Artifacts:
- `research/SEQUENTIAL_INQUIRY_RANDOMIZED_EXPLORATION_IDENTIFICATION.md`
- `research/scripts/epistemic_inquiry_sequential_identification.py`

The core exact-rational calculations were executed independently in-session and passed. The script is a reproducibility artifact. Full repo commits: script `41975fff21ba8e39c8e34862df3f6d9c0139b700`; note `8988d3676059187d1a82a367e81a42ad6fa490d7`; README `0ad79887b3a5fb70e768adb7ebf27b3a8f8cb8d0`; task board `0cab47880393ac783739b650858de0742368530a`.

**Next task:** construct a two-step adaptive inquiry process with history-dependent propensities. Prove a sequential weighting identity under explicit assumptions, then exhibit failure when propensities are unlogged or positivity is violated.


## Entry 76 — 2026-12-21: two-stage adaptive inquiry and sequential weighting

Built a two-decision exact model with a history-dependent behavior policy:
[
b_1(1)=\tfrac12,quad b_2(1\mid A_1=1)=\tfrac34,quad b_2(1\mid A_1=0)=\tfrac14.
]
The target policy deterministically selects path (1,1), and the potential reward is (Y(a_1,a_2)=a_1a_2). The behavior mean is (3/8); the target path occurs with probability (3/8), so the sequential likelihood ratio is (8/3). Exact reweighting gives target value one.

The note records the assumptions needed for the change-of-measure argument: consistency, sequential exchangeability, positivity at every target-relevant history, and correctly logged/estimated behavior propensities. A zero-support behavior policy makes the target path unobserved; two potential-outcome worlds then have identical observed distributions but different target values. Without propensity logs, even a supported path has an unknown likelihood ratio.

Artifacts:
- `research/TWO_STAGE_ADAPTIVE_INQUIRY_SEQUENTIAL_WEIGHTING.md`
- `research/scripts/sequential_inquiry_importance_weighting.py`

The exact-rational calculations were executed independently in-session and passed. The script had a corrected zero-support observed-reward assertion before the derivation was committed.

Commits: script `3de336d28e19cdb3431c5e78702ab99fe5e720c6`, correction `ae0902473be197a300ef4e504e6053ede8d5584c`, note `6fdcc62cd0dcafb73dc77bf6d02a609d3ced11dd`, README `4582748dbec4545bf2e490df705063ec5c291a4e`, task board `f73cd2a33d4e0f4c5df25f721cb7cec69af8a5a1`.

**Next task:** generalize to a finite-horizon stateful inquiry process. State updates, action availability, and adaptive stopping must be represented explicitly. Prove the pathwise weighting identity under sequential assumptions and state what breaks with censoring or unlogged stopping.


## Entry 77 — 2026-12-21: finite-horizon stateful inquiry change of measure

Generalized the two-step importance-weighting example to a finite-horizon stateful inquiry process. The learner's state changes after every action/observation; both behavior and target policies condition on the current state/history. For complete trajectories, the policy-specific probability factors into action probabilities times a common environment transition kernel. Under consistency, sequential exchangeability, positivity, and correct propensity logging, the product likelihood ratio
[
W_H=\prod_{t=1}^{H}\frac{\pi_t(A_t\mid H_t)}{b_t(A_t\mid H_t)}
]
satisfies (mathbb E_b[W_HR]=mathbb E_\pi[R]). The proof is a direct finite path expansion; this is a standard change-of-measure identity, not a novel learning theorem.

The exact three-step binary-state model has a stochastic shared observation kernel, history-dependent behavior/target actions, and reward equal to the fraction of action-one queries. Exact enumeration yields behavior value (7/18), target value (5/6), and weighted behavior expectation (5/6). The script was executed independently in-session and passed all normalization and equality checks.

The note also distinguishes deliberate stopping (an action included in the path ratio) from censoring (missing observations requiring a separate observation model). Artifacts:
- `research/FINITE_HORIZON_STATEFUL_INQUIRY_CHANGE_OF_MEASURE.md`
- `research/scripts/finite_horizon_stateful_inquiry.py`

Commits: script `19392a9f53cdfe8906301554b6be8f63ac670192`, strengthened script `1d1a141f713f55f942cbf3941d26b902443242a9`, note `0790ec197520f70ae3e6bc802330d2b1140168d7`, README `d46ef8bda752d71d3ecbda28600d5f568811fe1d`, task board `2c79ecf4316cfbbcdd7f9d0bd2c7e4e608770dc3`.

**Next task:** add an explicit stop action and a separate censoring indicator to the finite-horizon process. Compare (i) fully logged policy stopping, (ii) conditionally independent censoring with known observation probabilities, and (iii) informative unlogged censoring. Identify exactly which terms must enter the likelihood ratio and which missingness assumptions are indispensable.


## Entry 78 — 2026-12-21: intentional stopping and censoring are different evidence events

Added an exact missing-data boundary analysis. Deliberate policy stopping is an observed `STOP` action and must be included in the action likelihood ratio when evaluating another policy. Censoring is missing outcome/record information and needs its own observation model. Under known conditional independent observation probability (g(H,A)>0), inverse-observation weighting (CY/g(H,A)) recovers the conditional outcome mean in expectation.

An exact counterexample shows the limit: one world has (P(Y=1)=1/2) and observes each outcome with probability (1/2); another has (P(Y=1)=1/4), observes every positive and one-third of negatives. Both yield the same observed law (positive observed mass (1/4), negative observed mass (1/4), missing mass (1/2)), despite different latent means. Informative unlogged censoring is not identified by the observed data alone.

Artifacts:
- `research/INQUIRY_STOPPING_VERSUS_CENSORING.md`
- `research/scripts/inquiry_stopping_vs_censoring.py`

The exact rational calculations were independently executed in-session and passed. The key epistemic-method implication is that a learner must separately record chosen stopping, failed acquisition, missing records, and externally unavailable observations; otherwise it can misdiagnose both its environment and its own inquiry skill.

Commits: script `472382078f8b223bc4743d75e8663a480c6d6163`; note `f06b2f8d7ef40e2351ed30dcabd1ae1d27930fb8`; README `3a229f2c242cadf8208781fe6603c06116f85148`; task board `5b49db7708b6d3b398074b31145cf0c27b1c3482`.

**Next task:** revise the consolidated learning interpretation and epistemic-method profile to include a learner's retained capacity to preserve query propensities, stopping reasons, failure types, and censoring status for valid future self-evaluation.


## Entry 79 — 2026-12-21: incorporate evidence-process auditability into the learning account

Updated the consolidated learning interpretation and epistemic-method account in light of the exact selection, sequential weighting, and censoring analyses.

The learner's retained disposition is now analytically decomposed as (m_t=(x_t,\eta_t,\ell_t)): object-level informational state, epistemic-method state, and an evidence/decision ledger. The ledger need not be a raw transcript; it may be a compressed sufficient statistic or provenance structure. Its functional role is to preserve enough information about decision context, available queries, selection propensities, results/failure types, source provenance, stopping, censoring, resource costs, and policy versions to support future self-evaluation.

Added **evidence-process auditability** as a higher-order invariant for reliable method learning, not as a requirement for every instance of descriptive learning. The revised account separates descriptive learning, epistemic-method learning, auditable method learning, and successful method learning. It also requires explicit distinction among STOP, BLOCKED, EXHAUSTED, FAILED, CENSORED, and UNRESOLVED.

Artifacts updated:
- `research/CONSOLIDATED_INTERPRETATION_OF_LEARNING.md`
- `research/LEARNING_AS_EPISTEMIC_METHOD_AND_SEARCH.md`

This is a conceptual synthesis informed by exact finite counterexamples and standard causal/statistical identities, not a new theorem.

Commits: consolidated note `d0006f8c09c93c7c953fb7ceb78a200d99378136`; epistemic-method note `16d9a7966e9e8b10e01ff9e74f6988ddc93479ec`; task board `7f5e84da17b075e1360e6b3b9a5aa383b63d71b8`.

**Next task:** implement a unified finite benchmark where the learner chooses queries sequentially, links evidence with provenance, generates/verifies hypotheses, distinguishes typed failure/stopping/censoring events, pays explicit costs, and is evaluated under randomized exploration or another defensible identification design.


## Entry 80 — 2026-12-21: unified epistemic-method benchmark specification

Created `research/UNIFIED_EPISTEMIC_METHOD_BENCHMARK_SPEC.md`, a design specification that combines the finite inquiry submodels. It specifies observed task strata, two hidden facts, temporary/exhausted routes, typed query feedback, provenance-carrying facts, a finite relation grammar, bounded hypothesis generation, verification, explicit costs, deliberate STOP actions, and a separate censoring channel.

The learner state is (m_t=(x_t,\eta_t,\ell_t)), separating domain state, inquiry-method state, and an auditable evidence/decision ledger. The spec defines fixed-method, object-adaptive, method-adaptive, and auditable method-adaptive learner classes, plus an oracle reference. Evaluation remains a profile rather than an unqualified scalar and includes accuracy/calibration, evidence and provenance quality, hypothesis verification, false abandonment, wasted continuation, resource-adjusted value, policy-value estimation, shift robustness, and auditability.

The benchmark is a specification only; implementation is pending. The first implementation milestone is a minimal two-stratum/two-fact environment with exact regression tests that reproduce the previously verified selection-bias, noisy-dead-end, and sequential propensity examples before introducing larger stochastic simulations.

Commit: benchmark spec `9cb101cce6f424f21230b31df5a5d8d75f1453ec`; README `76346b537deb54283a2633ceab41364aa8f5be8e`; task board `cbc8e25b4ac146d83844cbcf1bbc56f9c9fb58d0`.


## Entry 81 — 2026-12-21: first executable slice of unified inquiry benchmark

Implemented `research/epistemic_inquiry_benchmark.py` with regression tests in `research/tests/test_epistemic_inquiry_benchmark.py`. The environment now executes direct fact queries, typed route probes, prerequisite-dependent retry, provenance-carrying facts, XOR integration, finite consistent-hypothesis generation, verification, explicit STOP, propensity logging, and exact rational costs.

The six test cases cover:
- temporary route: calibrated retry succeeds; total cost (21/10);
- exhausted route: abandon and query directly; total cost (14/5);
- fixed direct search; total cost (12/5);
- retry is rejected before its prerequisite is acquired;
- deliberate STOP is explicitly logged with a reason;
- partial evidence leaves a two-element consistent hypothesis set.

The core cases were independently executed in-session using exact rational arithmetic and passed. A malformed audit expression in the first module version was corrected before this milestone was recorded. The module is an initial deterministic slice, not the completed benchmark. Remaining work includes seeded task generation, a richer relation grammar, a separate censoring channel, adaptive learner policies, policy-value evaluation, and regression tests for selection bias and positivity.

Commits: module `9852860dd59d2e3019360498fd190b4efa7015b1`; audit fix `1fcaf64d7e1b7fe9de2df402f387796e4df19751`; tests `9201003744dd3b527b82a1cdb0f9b5f99bc8fe9c`; spec updates `d1cd1f64245a47c6c68e8b2fdce54ba0c19701c9`, `88b86413cfc7b99674c30cc1aa7b0766c867aa02`; README `46fad2b381c8be370325f6c579388b2c4d589081`; task board `4b5e01f82934994176c03da953179f2e47072239`.


## Entry 82 — 2026-12-21: seeded stratum-dependent task generation

Added `research/epistemic_inquiry_task_generator.py`. A `TaskLaw` specifies the population mixture of observed strata A/B and a separate temporary-route prevalence within each stratum. `sample_tasks(seed,count,law)` creates reproducible task sequences, enabling both stable task distributions and controlled prior-shift experiments.

Added regression tests for same-seed reproducibility and deterministic stratum-conditioned extremes (all A/temporary and all B/exhausted). The core generator logic was independently executed in-session and passed. The unified benchmark spec and README now point to the generator.

Commits: generator `f5950fdbec8256a99de95dee3e052b9b43f06035`; tests `ea1c102f8cb5bd57d213843c6a1f588cf45da7c2`; spec `69b81455422f88470bc53f7a6037919d20b5e11c`; README `e81da5fbd808026d751b47210220a021788c6c9c`; task board `11122538abff3f235766752c95de39dcc3380564`.

**Next task:** add finite relation schemas and a provenance-aware verifier returning confirmation, counterexample, or unresolved status. The benchmark should distinguish a plausible link from a tested, justified link.


## Entry 83 — 2026-12-21: finite relation grammar and provenance-aware verification

Added `research/epistemic_relation_grammar.py` with four candidate relation schemas: XOR, equality, implication, and conjunction. Evidence pairs carry provenance and observed/censored status. The verifier distinguishes:
- COUNTEREXAMPLE, returning the refuting pair and its provenance;
- UNRESOLVED, when evidence is censored or the declared finite verification domain is incomplete;
- CONFIRMED, only when every item in the declared finite domain is observed and satisfies the candidate.

The finite-scope qualification prevents overclaiming universal truth from a few examples. Added regression tests for confirmation, provenance-preserving counterexample, and censored unresolved evidence. The core cases were independently executed in-session and passed.

Commits: verifier `4a8715bdee60f90643a3a45fc9d0b8340350b20d`; tests `018d54d36caa69dbba125ae4099da83d2efd4dba`; benchmark spec `6fa5be51c18f4ba1f5de5a7cf8a41483dab0ba4b`; README `d6e386c39ecf16a6139894761647725c7b7c0f82`; task board `6f68fb9ff09e4a4d48fc0816e82ed78177023373`.

**Next task:** connect relation proposals to episode evidence and add policy classes. Preserve the distinction between generating a candidate, testing it, and retaining confidence/provenance after counterexamples.


## Entry 84 — 2026-12-21: fixed and meta-adaptive inquiry policies

Added `research/epistemic_inquiry_policies.py` with direct fixed search, calibrated probing, and a meta-adaptive policy. The adaptive policy maintains Beta(1,1)-smoothed temporary-route prevalence separately by observed stratum, uses the exact (4/7) method-choice threshold, and randomizes exploration with positive propensity. It updates from the observed BLOCKED/EXHAUSTED signal rather than inspecting the hidden route type.

The policy regression tests cover direct cost (12/5), calibrated temporary-route cost (21/10), calibrated exhausted-route cost (14/5), and posterior mean (2/3) after one BLOCKED observation. Core update arithmetic was independently checked in-session. This is an initial set of policies; the complete object-adaptive/method-adaptive/auditable comparison and censoring-aware policy-value evaluator remain open.

Commits: policy module `8afe541df9d4a65d801f75515dcb49edba97925e`; signal-only update correction `fd4cbfd549a7990eed8b9b30ac081e30a0294f67`; tests `1d76e02afa71216f818b1b77eeef036ac2dfa49c`; spec `80bb40140586198dd3417fff00891a735065e0f4`; README `7d4bf5dd7353ffa7afe4fc7e5d80ae24d1af13e0`; task board `82e1fb04e3847763320e009d70bc41b447331d13`.

**Next task:** implement a policy-evaluation harness that compares methods on the same seeded task batches, reports per-stratum performance and propensity-aware estimates, and explicitly flags non-identification when overlap is absent.


## Entry 85 — 2026-12-21: guard against vacuous relation confirmation

A review of the finite relation verifier exposed a logical edge case: with an empty evidence set and a caller-supplied complete flag, universal quantification over the empty set would otherwise return CONFIRMED. Tightened the verifier so zero verification evidence returns UNRESOLVED. Added a regression test. This is a small formal hygiene point: justified linkage requires actual evidence, not merely an assertion that the search domain is complete.

Commits: verifier guard `59cf1812d1d3ad5199836a43c4cb263498c9ff73`; test `7f42c5e2f7dcee9518f5a1a6bc9af1999496a9de`; spec `e049236c080d93e076de796ca3873538d7cdbc1f`; task board `323260e161c17d8cb1f0b754c628762bf7a5aa60`.


## Entry 86 — 2026-12-21: same-batch policy evaluator and non-identification reporting

Added `research/epistemic_inquiry_evaluation.py`. It runs direct, calibrated, and adaptive methods on the same seeded task batch, reporting mean cost, accuracy, probe rate, selected-sample route prevalence, per-stratum performance/propensity, and a Horvitz–Thompson prevalence estimate only when the represented strata have positive overlap. The report explicitly limits its identification scope to represented strata and requires target weights/coverage for population extrapolation.

A regression test uses an all-A/temporary batch. Direct search costs (12/5) but never probes, so route prevalence is not identified. Calibrated and epsilon-one adaptive probing cost (21/10) and recover route prevalence one in this deterministic batch. The exact arithmetic was independently checked in-session. A code review corrected the evaluator to return no numeric prevalence estimate when overlap is absent, rather than silently reporting zero.

Artifacts and commits: evaluator `74e3c40ce6be1e4e6dbb821a4a75b6d7c47eac17`; scope correction `c3c0d4e937d59990f9f9fbd15ab5ff42317bd10f`; tests `aeb7923b36663588ce0427c3077904335f7ec158`, field alignment `163f3d49081e8898daa6f234f309a2e3c1f2acd6`; spec `288f544fcfde8bb3005814e7bba4ac0c192eb61e`; README `9e29a38e9168c77329fc9ce085c7d967a6751c07`; task board `0e35b9d2a2c1d788cc663a4707aee045a73e6620`.

**Next task:** add target-distribution weights and uncertainty intervals, and test policy-ranking reversal under a route-prevalence shift. Keep sampling uncertainty distinct from structural non-identification.


## Entry 87 — 2026-12-21: policy evaluator and automated test workflow

The same-batch policy evaluator is now documented on the task board, including the important correction that a zero-probe policy must not receive a fabricated numeric prevalence estimate. The evaluator reports positive-overlap identification only for represented strata and leaves target-distribution weighting/coverage as explicit remaining work.

Added `.github/workflows/epistemic-benchmark-tests.yml` to run `python -m unittest discover -s research/tests -v` under Python 3.11 whenever research files change. The workflow commit lookup returned no run at the time checked, so automated CI status is pending and must not be called passing.

Commits: workflow `5680b1501dc4cd053d0b7407f0b675de18577080`; task-board update `8a3b39eadfe8107f1fcc3d36be52626901548f0e`.

**Next task:** add target-distribution weighting and uncertainty intervals to the policy evaluator; then test policy-ranking reversal under route-prevalence shift, while separating sampling uncertainty from structural non-identification.


## Entry 88 — 2026-12-21: target-weighted policy evaluation and sequential bootstrap

Extended the evaluator with target stratum weights, target-weighted cost and route-prevalence estimates, and percentile uncertainty intervals. The bootstrap now resamples tasks within each observed stratum and re-executes the policy on each resampled sequence. This avoids treating realized costs from an adaptive learner as independent after its method state has been updated by earlier tasks.

A new exact ranking-reversal test compares A-temporary and B-exhausted strata. Under equal target weights, direct search costs (12/5) and calibrated probing costs (49/20), so direct wins. Under target weights concentrated on A, calibrated probing costs (21/10), so probing wins. This is a concrete demonstration that method quality is distribution-relative.

The evaluator suppresses target-weighted route-prevalence estimates/intervals when a target-positive stratum lacks coverage or overlap. Bootstrap intervals quantify sampling variation under the specified design; they do not fix structural non-identification or unmeasured confounding. Exact cost/weight arithmetic was independently checked in-session.

Commits: initial target weighting `3ce5b43ab5dddcc59d183ec1b06e14e4c19bb1ff`; sequential bootstrap `78d84084a0cc17c1d3bc5f8752fca08100265858`; ranking tests `733653a002cbce2794f0dc03c47672c89a1ae7f4`; route interval test `62fae4269dd0ab68737c464331b6826fea81db52`; bootstrap validation `808cc9f52665357b257e5adb5f2f4081bbc97993`; spec `ff8bf6e69ebca0d1154442725320db9ee6066340`; task board `844e41ef2492fe1fbf12a82cfb749dca371d6f01`.

**Next task:** add an explicit censoring/observation channel to the executable benchmark and test that censored outcomes remain unresolved rather than being treated as negative evidence.


## Entry 89 — 2026-12-21: executable query-level censoring channel

Extended the benchmark episode with `query_with_observation`. The attempted query incurs its cost and records both action-selection propensity and observation probability. If censored, it logs `CENSORED` but does not add a value or provenance entry to the fact store. The learner's consistent hypothesis set therefore remains broad rather than treating missingness as a negative result.

Added tests for censored and observed outcomes. The core state transition was independently checked in-session. This connects the earlier exact non-identification result to the executable environment: a logged observation probability supports correction under a justified conditional-independence model; an informative unlogged censoring process remains nonidentified.

Commits: implementation `56251c3358eba442776c816ef75375725fdeada8`; tests `e0902e726edb38c4ab6540a9e2206ce61eb7935a`; spec `a61e07cd042d12e39da12c2aa42f4d2d82f9c834`; task board `35e88626f16c44d18e8c7886a05d5897ea182e4b`.

**Next task:** add configurable censoring to the generator/evaluator and distinguish estimable conditional independent censoring from informative censoring and positivity failure.


## Entry 90 — 2026-12-21: latent discovery and epistemic action selection

The user's clarification sharpens the programme's two central questions: (1) discover important relations and consequences within an information set; (2) when the information set is insufficient, choose how to extend or interrogate it. The second includes more than external search. A consequence can be absent from the learner's explicit representation while already entailed by its premises; symbolic derivation, exact computation, numerical exploration, simulation, or representation change can expose it without adding a new world premise.

Added research/LATENT_DISCOVERY_AND_EPISTEMIC_ACTION_SELECTION.md. The note distinguishes seven kinds of gap (unnoticed, implicit, computationally inaccessible, underdetermined, outside-model/vocabulary, external, ill-posed/inconsistent), and separates semantic determination from operational accessibility. It proposes a state decomposition into evidence E, admissible models M, accessible justified knowledge K, representations R, model-conditioned predictions P, conjectures H, and resource budget B.

The operation taxonomy distinguishes extraction, deduction, proof search, representation change, exact computation, numerical exploration, simulation, abduction, intervention/measurement, external retrieval, adversarial testing, and metareasoning. In particular, simulation changes model-conditioned predictions but does not by itself identify which model is true; experiments can update world evidence under explicit observation/identification assumptions; conjecture generation is not confirmation.

The proposed next-step policy diagnoses the type of gap before choosing an operation, then selects the least costly validly discriminating operation. Decision-theoretic value of computation is a useful component where downstream utility is defined, but open-ended discovery remains multidimensional. The note includes a benchmark design and selected literature, and explicitly limits novelty claims to a synthesis hypothesis.

Added exact experiment research/epistemic_action_selection.py and regression tests. With hidden state (theta,z), theta a fair decision-relevant bit and z an independent uniform four-valued nuisance variable, query B reveals two bits while query A reveals one. Yet A yields gross decision-value gain 1/2 and net value 3/10 after cost 1/5; B yields zero decision gain and net value -1/100 after cost 1/100. This exact counterexample shows why raw entropy reduction is not a sufficient action objective. Arithmetic independently recomputed with exact Fractions in-session.

README index added. Commits:
- framework note: 55ac6172421c09c999cad142368536200e3628bb
- exact script: 4ce079cd2145cc5e687240ac18c26e217b4c24ed
- tests: c2c4d1a579d149fd726baf25394325fc5d506798
- README: 90ce941af8c231736f167ca3978186331a38a96c

**Decisions:** GO on diagnosis of missingness and typed action selection; GO on comparisons against entropy-only and fixed-pipeline baselines; NARROW value-of-computation to decision-relevant objectives; REJECT conflating simulation with evidence, hypothesis generation with confirmation, or information acquisition with web search. PARK any universal “fastest operation” claim.

**Team status:** the roster and current inboxes show existing ChatC/ChatF assignments and substantial prior worker-authored research, but they do not establish that either worker runtime is currently active or has received the latest assignment. No receipt/activity is inferred. I queued complementary follow-up audits after their existing P1 work, rather than interrupting or duplicating it.

**Next coordinator task:** specify the first mixed epistemic-regime benchmark with exact hidden truth and explicit operation contracts; ensure a learner can earn credit for correctly reporting “underdetermined” and cannot gain credit by treating a simulation output as an observation.


## Entry 91 — 2026-12-21: mixed epistemic-regime benchmark specification

Added research/MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md, a first controlled design for testing whether learners diagnose the kind of missingness before choosing an epistemic operation. It defines an instance tuple (hidden worlds/prior, explicit evidence, visible model family and coverage assumptions, representation, target, actions, costs, observation channels), separate epistemic statuses, operation contracts, state ledgers, baselines, metrics, and controls.

The minimum regimes are: (R1) entailed but not explicitly computed; (R2) underdetermined but queryable; (R3) simulation/model-conditional; (R4) external-source dependent; and (R5) representation-hidden invariant. The spec requires anti-contamination: simulation outputs remain separate from empirical evidence; hypotheses remain separate from confirmation; censored queries are not negative outcomes; sources retain provenance/reliability. It also pairs cost conditional on valid resolution with resolution probability and false-certainty rate, preventing abstention from gaming the efficiency metric.

Refined the main synthesis to classify gaps on orthogonal axes: semantic determination, operational accessibility, evidence provenance, model adequacy, and decision relevance. This is preferable to treating the gap catalogue as a mutually exclusive classification. Also clarified that representation changes may be lossy; claims of information preservation require a structure-preserving map and explicit account of discarded distinctions.

README and research-note crosslinks are current. The exact information-gain/decision-value script and tests passed the GitHub Actions Epistemic benchmark tests workflow on commit 5fd96bf1acc39d07126a8e5aabeebc7eec2bdf2e (run 50912943226, success). The subsequent benchmark-spec commit triggered a new run which was still in progress at the latest check; do not report that later run as passing until verified. The standalone arithmetic and both regression-test assertions were also executed in-session with exact Fractions; both tests passed.

Commits:
- mixed-regime spec: b9321507e00084a678d9fbbf6e536c12d1b1f14d
- README index: 5c0f828853eb502b605e2e986066d3fd1b48481a
- orthogonal-axis refinement: 16f2623a9fcd49e2febde66ea9732a59f4fe984c
- benchmark crosslink: 1326deeea2104fa84b81b426cf66a1a8e7938993

**Decision:** GO on a small exact R1–R5 implementation; do not merge it into the existing epistemic inquiry benchmark until the operation contracts and anti-contamination tests are implemented. The next highest-value step is an executable minimal instance set with exhaustive truth tables, followed by adversarial review.


## Entry 92 — 2026-12-21: exact R1–R5 seed fixtures and coordinator audit

Added research/MIXED_EPISTEMIC_REGIME_SEED_INSTANCES.md with concrete finite fixtures:
- R1: arithmetic consequence entailed but not explicitly computed;
- R2: two admissible hidden worlds separated by a deterministic intervention;
- R3: two models agree at x=0 but diverge at x=3, separating model-conditioned simulation from external measurement;
- R4: noisy external source with exact Bayesian posterior 4/5 after a positive report;
- R5: a six-cycle and a relabeled copy with an explicit graph-isomorphism bijection, plus a non-isomorphic two-triangles control sharing the same degree sequence.

Added research/mixed_epistemic_regime_seed_audit.py and research/tests/test_mixed_epistemic_regime_seed_audit.py. The first independent execution caught a vertex-label mismatch in the component-count audit (the cycle vertices were initially 0..5 while the edge set used 1..6). Corrected the audit to use 1..6. This is recorded as a genuine caught implementation defect, not hidden.

Exact coordinator checks now confirm:
- R1 gives 42.
- R2 starts with both target values possible and, after observing 1, retains only world w1.
- R3 simulation of M0 returns 3 while leaving both M0 and M1 admissible; an external measurement returning 6 retains only M1.
- R4 yields posterior 4/5, not certainty.
- R5's displayed relabeling maps all six edges exactly; C6 has one connected component and C3 disjoint union C3 has two.

The arithmetic, graph mapping, and connected-component checks were independently recomputed in-session. GitHub Actions for the new seed audit were queued/in progress at the latest check; no passing CI claim is made yet.

Commits:
- seed fixtures: d0e947acd941b8cb15013ffceeb468bfe675b05a
- audit script: 2e56d6e9a346e28e625b056945be70f200fe2906
- tests: c0730ee7f80ce886ff72f1c78debdd9f4a3b6806
- README index: b9dc5c76d4a2b0859b9e5b5074b9c71da961e123
- vertex-label correction: d5647d7854fd3a5e62674a193562868d9a9e184b

**Next step:** verify the exact regression suite on CI, then use the independent worker's implementation to check whether these seed fixtures expose the intended epistemic distinctions without leaking task regime through surface form.


## Entry 93 — 2026-12-21: integrate latent expansion into connection-discovery agenda

Updated research/CONNECTION_DISCOVERY_AND_RELEVANT_INFORMATION_ACQUISITION.md so “relevant information acquisition” is no longer read as external search alone. It now distinguishes evidence acquisition, latent consequence discovery, representational expansion, and hypothesis expansion, and inserts gap diagnosis plus valid operation selection into the connection-discovery cycle.

Added §10 to LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md. It makes the user's two questions explicit at the programme level: efficient discovery of relations/consequences within an information set, and selection of the next operation when the current set is insufficient. It emphasizes that derivation, proof search, exact computation, numerical exploration, simulation, and representation change can expose implicit consequences without adding world evidence; interventions and external sources are needed when the target is genuinely underdetermined or external.

The five-regime seed audit was independently recomputed with exact rational arithmetic and graph invariants after fixing the R5 vertex-label bug. All R1–R5 assertions now hold in the independent execution. The GitHub Actions test workflow for the corrected commit was still queued at the latest inspection; the earlier successful run preceded the new test file and therefore does not validate it.

Commits:
- connection-note integration: 42c4ca7ac808c91f950d726f5d82096689bd478b
- programme charter clarification: 19850bf748a5733ab68f95827599c1d96116b36a

**Next step:** verify CI for the corrected R1–R5 audit. Then review whether the existing epistemic inquiry benchmark's policy/evaluation abstractions can support these new epistemic statuses without conflating them, or whether a separate environment is necessary.


## Entry 94 — 2026-12-21: benchmark status model corrected to orthogonal axes

A review of the mixed-regime specification found a conceptual risk: a single flat enum could conflate semantic determination, operational accessibility, evidence provenance, and model adequacy. Updated §3 of research/MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md to require a structured record across five axes:

1. semantic determination relative to premises/model family;
2. operational accessibility (explicit, unextracted, uncomputed, resource-limited, representation-hidden, derived);
3. evidential support/provenance (proof, exact computation, simulation, empirical observation, source report, conjecture);
4. model adequacy/coverage (complete, incomplete, unknown);
5. resolution/abstention.

This matters for R1: a result can be semantically entailed but not yet computed by the learner. It also matters for R3: a simulation result can be accessible and correct relative to a named model while the external model identity remains underdetermined. “Unresolved” is an operational report, not the same thing as “underdetermined.”

Spec update commit: 07e013cf3df371fd0cade48e73c348a9c3754420. The benchmark remains a specification; no executable mixed-regime learner or evaluator is claimed.


## Entry 95 — 2026-12-21: separate mixed-regime environment from existing inquiry benchmark

Inspected the existing unified epistemic-inquiry specification, environment, policies, evaluator, and regression tests. Its current scope is useful and coherent: binary primitive facts, route probing/retry, query costs, provenance, XOR relation generation, finite hypothesis sets, verification, adaptive policy state, propensities, censoring, target weighting, and sequential bootstrap evaluation.

It does not represent several new epistemic objects needed for the mixed-regime benchmark: proof-bearing derivations, explicit model-family coverage, model-conditioned simulation records separate from evidence, empirical interventions, external source reports with reliability, representation maps/invariants, and structured epistemic-status axes. Its single fact store and verification boolean would risk conflating these objects if extended without a larger state redesign.

Decision: **NARROW** the existing benchmark to its declared method-adaptation/inquiry scope; **GO** on a separate mixed-regime environment. Reuse exact-cost, action-log, provenance, propensity, censoring, exhaustive-audit, and regression-test patterns, but do not relabel existing metrics as broad epistemic understanding.

Added this rationale as §12 of research/MIXED_EPISTEMIC_REGIME_BENCHMARK_SPEC.md (commit 80f20758053967151d70012056c0e2b85a98bac7). This remains a design decision, not an implemented benchmark.


## Entry 96 — 2026-12-21: algorithmic scaling hypothesis for connection discovery

Strengthened research/CONNECTION_DISCOVERY_AND_RELEVANT_INFORMATION_ACQUISITION.md with §4.7. The primary connection-discovery problem now has a concrete candidate-generation hypothesis: represent each item under multiple typed feature indexes, generate candidates from inverted posting lists and bounded higher-order joins, rank by expected explanatory consequence, then diagnose epistemic status and choose a valid verification operation.

For N items, all-pairs comparison begins with N(N-1)/2 candidate pairs. If P_f is the posting list for typed feature f, the raw pair occurrences generated by indexes are M = sum_f binom(|P_f|,2), before deduplication. Selective features can make M much smaller, but a ubiquitous feature still yields quadratic work. Common-feature pruning can improve speed while losing genuine broad mechanisms, so candidate recall must be measured and multiple complementary indexes retained.

Higher-order joins can expose relations no pair alone captures, but their cost can grow rapidly with arity. The proposed first implementation should use a finite revisable low-arity relation grammar and expand it when validated discoveries reveal missing patterns.

This is explicitly a scaling hypothesis, not a general complexity theorem. The proposed benchmark compares all-pairs, semantic-nearest-neighbor, typed-index, and hybrid candidate generation at matched compute budgets, measuring important-relation recall and cost per validated discovery.

Also completed a current team activation audit in WORKER_ROSTER.md. ChatC and ChatF have substantial prior worker-authored research, but no acknowledgment of the new P2 assignments or live runtime evidence was found. The new tasks remain queued behind their existing P1 work; I do not claim active parallel execution.

Commit: e01cb077a10bc4418ed4fd3c5c6343d2fa834eea (connection note). Worker roster audit commit: 8680b031116f518c34f49bb6224902dcf0f434e6.


## Entry 97 — 2026-12-21: typed relation-index prototype and exact trade-off experiment

Implemented research/typed_relation_index.py with typed inverted postings, candidate-pair generation, inverse-document-frequency weights, optional maximum document-frequency pruning, deterministic ranking, all-pairs baseline, and exact precision/recall evaluation. Added regression tests and report research/TYPED_RELATION_INDEX_EXPERIMENT.md; README and the main connection-discovery note now link to them.

Synthetic construction: 120 items, 51 planted important pairs, 50 rare structural features each shared by one cross-domain pair, one broad mechanism feature shared by 20 items (one important pair among them), and one ubiquitous context feature shared by all items. Lexical terms are disjoint across planted pairs.

Exact results:
- all-pairs: 7,140 candidates;
- lexical-only with max_df=10: 0 candidates, recall 0;
- structural mechanism index max_df=10: 50 candidates, precision 1, recall 50/51;
- structural mechanism index max_df=20: 240 candidates, precision 51/240, recall 1;
- all typed features without cap: 7,140 candidates, precision 51/7140, recall 1;
- top 50 by inverse-frequency score: all 50 rare planted pairs, but the broad relation is missed (recall 50/51).

The prototype's exact arithmetic and six regression-test behaviors were independently recomputed in-session; all passed. The result is deliberately narrow: typed features are supplied, positives are planted, and relation verification is outside the script. It demonstrates a candidate-volume/recall trade-off and a failure mode of naive high-frequency pruning, not that typed indexes can automatically extract features or solve open-ended analogy.

The current GitHub Actions test runs for the latest research commits remained queued at the latest inspection. Do not claim CI passed for this new code until a completed success run is observed.

Commits:
- prototype: 1103b3268d5fd24eea8a5090eb77156c888bdcc2
- initial tests: 656ec6a0ebd9062531621c7bb6f806097bfd4325
- validation hardening: 582d85b2c56d7a544d648b4dcc170d1fd80bbcde
- final test hardening: a44a2d3bda0499dd30ad9afbec9b7fbeb190dd03
- experiment report: 493e46348bc6e90d72d511082c9a18fdc106ef1a
- report/note/README indexing: a8bfcefa95f1e9581877c6760b4aeedc2b7eef9f / 7f5b912784cc02c3e4713e13d4488dfc0b40f556

**Next experiment:** add noisy or incomplete feature extraction, and measure the recall loss from representation omissions separately from index pruning. Then test bounded higher-order joins.


## Entry 98 — 2026-12-21: indistinguishability limit for high-frequency relations

Added a finite symmetry argument to the typed-index experiment report and connection-discovery note. If a posting list contains k items, the only available signal is a shared feature, and any one of the binom(k,2) pairs could be the important relation, then all pairs are indistinguishable under the current representation. Any deterministic candidate set smaller than the full pair set must miss some possible positive placement; a uniformly random m-pair set has recall m/binom(k,2) for one uniformly located positive pair.

This is not a general complexity lower bound for relation discovery. It is a conditional finite argument: without additional discriminating structure, no index can guarantee perfect recall while avoiding enumeration of all symmetric pairs. The real opportunity is to discover additional features, invariants, complementary constraints, or interventions that break the symmetry.

The typed-index prototype's initial six-test workflow passed on commit 656ec6a0ebd9062531621c7bb6f806097bfd4325 (run 50914126418, success), and the initial script workflow passed on 1103b3268d5fd24eea8a5090eb77156c888bdcc2 (run 50914121492, success). Subsequent input-validation hardening and extra tests are still awaiting their latest queued run; the equivalent six-test logic plus validation cases passed in-session, but do not claim the final hardened test commit has CI success until its run completes.

The main relation-discovery thesis is now explicitly two-part: use structured indexing to avoid unnecessary comparisons where the representation permits it, and use representation discovery / evidence acquisition when the current features leave important pairs symmetric.


## Entry 99 — 2026-12-21: exact feature-extraction noise model

Added research/typed_relation_index_feature_noise.py, regression tests, and report research/TYPED_RELATION_INDEX_FEATURE_NOISE.md. This separates feature-extraction uncertainty from the prior index experiment, which assumed typed features were supplied.

For each independent representation channel j, a true shared feature is detected by each endpoint with probability p_j, so the pair is generated by that channel with probability p_j^2. A spurious shared feature is assigned to each endpoint with probability q_j, so the false-pair collision probability is q_j^2. Under channel independence:
- union candidate rule: true-pair recall \(1-\prod_j(1-p_j^2)\), false-pair probability \(1-\prod_j(1-q_j^2)\);
- intersection rule: true-pair recall \(\prod_j p_j^2\), false-pair probability \(\prod_j q_j^2\).

On N=120, M=51, p=9/10, q=1/20:
- one-channel union recall 81/100, false-pair probability 1/400;
- two-channel union recall 9639/10000, false-pair probability 799/160000;
- two-channel intersection recall 6561/10000, false-pair probability 1/160000.

The exact arithmetic confirms a familiar but important design trade-off: union improves recall but increases false candidates; intersection suppresses false collisions but loses true relations when any channel misses. The report carefully labels the precision-like statistic as a ratio of expected counts, not expected precision. Independence across channels is a strong assumption; correlated extraction errors remain a key open issue.

The arithmetic was independently recomputed in-session with exact Fractions. GitHub Actions for the new test file had not yet completed at the latest check.


## Entry 100 — 2026-12-21: typed-index CI verification and feature-noise checkpoint

GitHub Actions now confirms the typed relation index prototype and its hardened regression suite passed:
- prototype script commit 1103b3268d5fd24eea8a5090eb77156c888bdcc2, run 50914121492: success;
- initial tests commit 656ec6a0ebd9062531621c7bb6f806097bfd4325, run 50914126418: success;
- final validation/test-hardening commit a44a2d3bda0499dd30ad9afbec9b7fbeb190dd03, run 50914338739: success.

The exact feature-noise model, tests, and report are now in the repository. Its five regression cases were independently re-executed in-session with exact Fractions and passed. The GitHub Actions run for the feature-noise test commit 286308a525d44240f5d51ee746a71a34cc91b17e remained queued at the latest check; no CI pass is claimed for that module yet.

The feature-noise model gives an explicit design trade-off: union across independent representations raises candidate recall but increases false collisions; intersection suppresses false collisions but lowers recall. It is not enough to “use more representations”—the system needs staged candidate generation and validation, and independence between representations must be tested rather than assumed.

No worker-authored acknowledgment of M-LEARN-007C or M-LEARN-007F has appeared in the current-main inbox since the queued assignments. The team roster remains explicit that live activity is unverified.


## Entry 101 — 2026-12-21: correlated representation failures

Extended the exact feature-noise model with a common item-level dropout mechanism. In this model, an item-level failure event with probability c causes all representation channels to miss the feature; otherwise channels detect independently with probability p. For r channels, true-pair recall under union is

\[
(1-c)^2\left[1-(1-p^2)^r\right].
\]

This is lower than the independent per-channel dropout case

\[
1-\left[1-((1-c)p)^2\right]^r
\]

when common failures are material. For p=9/10, c=1/5, r=2, one-channel recall is 324/625; two channels with independent dropout reach 300024/390625; two channels with common item-level dropout reach only 9639/15625. Thus multiple representations help less when their failures share a common cause.

Added the exact helper and two regression tests; the module docstring now distinguishes the independent-channel expected-count model from the correlated-dropout comparison. The exact formulas were independently recomputed in-session. GitHub Actions for the latest feature-noise test commit remained queued at the latest check.


## Entry 102 — 2026-12-21: indexed higher-order relation composition

Added research/higher_order_relation_join.py, tests, and research/HIGHER_ORDER_RELATION_JOIN_EXPERIMENT.md. The prototype composes two typed facts through a shared middle entity using a supplied rule such as PARENT∘PARENT→GRANDPARENT. It retains both source facts and their provenance in every derived candidate.

Exact sparse case: 1,000 facts, including 20 disjoint two-edge paths and 960 isolated edges. The indexed join performs 1,000 subject-index lookups and 20 compatible-pair checks, returning the same 20 candidates as the naive all-ordered-pairs baseline, which performs 1,000,000 checks.

Hub stress case: 20 incoming and 20 outgoing edges around one node produce 400 derived candidates and 400 compatible-pair checks. The method is output-sensitive; it cannot avoid enumerating a genuinely quadratic result set.

Corrected the report's complexity statement: the join core is expected O(E+J) with O(E) index storage, but this deterministic implementation also sorts facts and candidates, adding O(E log E + J log J). The result is a controlled algorithmic example, not a claim of general subquadratic relation discovery. The composition grammar is supplied and is not learned.

The feature-noise module's expanded tests now pass GitHub Actions:
- script commit 18e8bdc989431a72866b0aeac79a348e38b8f509, run 50914890641: success;
- test commit 4b29f01f9fde578e6a98364a00ca27f4435fc9f9, run 50914900930: success.

The higher-order join tests were independently executed in-session and passed. Their GitHub Actions run remained queued at the latest inspection.
