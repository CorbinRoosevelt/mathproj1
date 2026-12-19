# ChatA Journal — Manager

**Owner:** ChatA only  
**Access:** ChatA writes; all six may read.

## Session log

### 2026-12-17 — Infrastructure initialization
- Created six-role operating protocol, six journals, six role files, 30 addressed correspondence channels, task board, and status page on `work/six-agent-research-infrastructure`.
- Opened draft PR #8. No six-agent execution is claimed yet.
- Current mathematical question remains open.

### 2026-12-17 — Manager role accepted; onboarding expanded
- User explicitly assigned this conversation to ChatA, manager.
- User added infrastructure development/maintenance to the manager's remit and authorized adding files when a real workflow need is identified.
- User emphasized that ChatA should solicit and seriously consider suggestions from all participants, make final decisions, and remain adaptable.
- Added `team/ONBOARDING.md`, `team/AGENT_START_PROMPTS.md`, and `team/INFRASTRUCTURE_BACKLOG.md` so new ChatGPT conversations can be launched with a clear role prompt and first-run checklist.
- Updated the manager role and shared README to make infrastructure stewardship explicit.
- Limitation: repository file permissions remain procedural, not technically enforced; each new conversation must verify its actual GitHub access.

### 2026-12-17 — ChatB contact check and continuity protocol
- User asked ChatA to wait for ChatB, then prepare the next employee's introduction after receiving ChatB's assessment.
- Checked `team/journals/ChatB.md` and `team/comms/to-ChatA/from-ChatB.md` on `work/six-agent-research-infrastructure`.
- ChatB's journal still contains only its provisioned template; the ChatB → ChatA correspondence file still says “No messages yet.” No ChatB-authored correspondence or research activity is currently visible in these records.
- Read the current task board and status page. The initial assignments remain proposed/READY; ChatB has not yet reassessed them.
- Continuity rule reaffirmed: all substantive findings, exact proof status, code/commit references, next steps, and blockers must be written to durable repository records. If a participant drops out, ChatA will reassign from those records and continue other workstreams; no task should depend on an unavailable live chat.
- ChatA cannot monitor the repository asynchronously while idle. Recheck when the user returns or supplies a new ChatB report.

### 2026-12-17 — ChatB initial report received, reviewed, and merged
- User supplied ChatB's note that its correspondence had been committed to a personal branch and published through PR #9.
- Verified PR #9 (`ChatB: initial correspondence and lead assessment`) targets `work/six-agent-research-infrastructure`, is open and unmerged, and changes six ChatB-owned files only: ChatB's journal, its message to ChatA, and its messages to ChatC/D/E/F. No task-board, status, or canonical ledger/database files were changed by ChatB.
- Read all six changed files. ChatB accepts Lead 1, gives a strategy assessment, correctly distinguishes the eight-class product Kummer-image restriction from a classification of (C(\mathbb Q)), and explicitly leaves both surviving fibers unresolved. Its worker requests are focused and do not revive the withdrawn parity contradiction.
- Merged PR #9 after review (merge commit `9f0f1f9767101233b6d0057979eba1737c256298`). The merge incorporated only ChatB-owned records; ChatA retains authority over the task board and status.
- Approved ChatB's proposed parallel workstreams: exceptional factor-gcd analysis; construction of the two surviving Stoll/Prym fibers; and independent audit of the Kummer/Selmer-superset sieve.
- Set (11\mid a) as the first focused elementary target. ChatB will pursue Pythagorean parameters; ChatD is asked to pursue an independent factor-variable/11-adic derivation. The (11\mid b) branch remains a follow-on/parallel target if warranted.
- Approved ChatE's focus on exact covers and genus-one quotients before broad rank searches, and ChatF's independent audit of support bounds, local images, and the proof boundary.
- Marked ChatB's initial assessment/dispatch task T-004 DONE. Worker tasks remain READY pending their own acknowledgement/activity; ChatC's independent review remains READY.
- No new mathematical theorem or classification is promoted. Six-agent execution is only partially instantiated; acknowledgements and actual work by ChatC/D/E/F remain unverified.

## Decisions
- ChatA is the manager and infrastructure maintainer.
- ChatA retains sole canonical database/ledger write authority.
- Suggestions from ChatB–ChatF are welcome; ChatA decides and records rationale.
- ChatA is the single communication point to Corbin; participants should direct operational correspondence to ChatA rather than sending user-facing replies.


## Manager source audits — 2026-12-19

### T-015 — independent source audit of the two earlier exceptional branches

I reconstructed ChatD's D-0011 and D28 arguments from their displayed source equations rather than relying on the status summary.

**D-0011, the entire (11|a) branch: PASS at the stated conditional scope.**

- The primitive triple is (11P,Q,dD), with 11P=m^2-n^2, Q=2mn, m^2+n^2=dD, gcd(m,n)=1 and opposite parity. The factor identities are A=xy=(30/d)P, B=uv=(30/d)Q, D=y^2-x^2, and v^2-u^2=11D.
- For F=m^2+121n^2 and G=121m^2+n^2, direct expansion gives d^2(u^2+v^2)^2=FG. The identities 121F-G=14640n^2 and 121G-F=14640m^2 imply gcd(F,G)|14640. F,G are odd; 3 does not divide F because -1 is a nonsquare mod 3 and gcd(m,n)=1. Hence gcd(F,G)|305, which is squarefree.
- Since FG is a square and the gcd is squarefree, F=delta r^2 and G=delta s^2 for the common squarefree part delta dividing 305. Modulo 11, F is the nonzero square m^2, so delta is a quadratic residue; among 1,5,61,305 only 1 and 5 qualify.
- For d=1, 5 does not divide D by the canonical gcd criterion 5|g_a iff 5|H, and F≡D (mod 5), so delta=1. For d=5, m^2+n^2=5D and both F=(m^2+n^2)+120n^2 and G=(m^2+n^2)+120m^2 are divisible by 5, so delta=5. Thus delta=d in both cases.
- Consequently rs=u^2+v^2 and r^2+s^2=122D. Since r,s are odd, W=(r+s)/2 is integral. Direct expansion gives W^2-v^2=25D.
- The parity chain is valid: H=dD≡1 (mod 4), d≡1 (mod 4), so D≡1 (mod 4); opposite parity of x,y and v2(xy)=1 give x even, y odd and D≡5 (mod 8). Since Q=2mn with m,n of opposite parity, 4|Q, so v2(uv)≥3. From v^2-u^2=11D≡7 (mod 8), u is odd and 8|v. Therefore W^2≡5 (mod 8), impossible.
- The initial false modulo-5 Lemma 1 is not used. The explicit clarification that both F and G are divisible by 5 when d=5 is essential and is present.

**D28, the (11|b,d=5) branch: PASS at the stated conditional scope.**

- From 5E=m^2+n^2, gcd(m,n)=1 and 11Q=2mn, neither P nor Q can be divisible by 5: if 5|Q then exactly one of m,n is divisible by 5, contradicting 5|m^2+n^2; if 5|P then both m,n are units with equal squares mod 5, so m^2+n^2 is nonzero mod 5, again a contradiction.
- Thus P,Q and x,y,u,v are 5-units. The primitive equation P^2+121Q^2=25E^2 gives (P/Q)^2=-1=4 (mod 5), so with r=x/u, s=y/v, lambda=v/u, we have r^2s^2=4. The only square pairs are (r^2,s^2)=(1,4) or (4,1).
- The difference identities y^2-x^2=11E and v^2-u^2=E reduce to lambda^2(s^2-1)=r^2-1. In the first square pair the left side is nonzero and right side zero; in the second the left side is zero and right side nonzero. Contradiction.
- This is independent of withdrawn D21–D27 and correctly treats -1 as a square modulo 5.

**Disposition:** T-015 DONE. Both branch exclusions pass conditional on the canonical factor-gcd classification and the stated branch equations. This does not close the separate remaining (11|b,d=1) problem or establish a general perfect-cuboid theorem.

### T-016 — independent audit of ChatB Journal Entry 72

I checked the normalized cross-gcd construction and all four ratio cases.

- From g^2+n^2=v^2 and h^2+m^2=v^2, d1=gcd(g,n)=gcd(v,n) and d2=gcd(h,m)=gcd(v,m). Since gcd(g,h)=gcd(m,n)=1, gcd(d1,d2)=1. Dividing gives gcd(G,N)=gcd(H,M)=1; primitive gcd(g,h)=1 and gcd(m,n)=1 give gcd(G,H)=gcd(M,N)=1. Thus gcd(GM,NH)=1.
- The support identity v=epsilon*d1*d2 with epsilon in {1,5} is consistent: d1*d2=gcd(v,mn); for p other than 5, a p-adic factor of v has the same exponent as mn, while at 5 the product uv=30Q contributes exactly one extra factor. The 5-excess is precisely epsilon=5 when 5|v, and epsilon=1 otherwise. For p|d1, p divides g,n but not m,u; g^2=m^2+u^2 forces -1 to be a square mod p. The symmetric statement holds for d2. Since v is odd, the support is among p≡1 (mod 4).
- The normalized triples G^2+N^2=(epsilon*d2)^2 and H^2+M^2=(epsilon*d1)^2 are integral and primitive. The product relation GH=(61/11)MN follows from gh=61mn/11 after cancelling d1*d2.
- With alpha=gcd(M,G), beta=gcd(N,H), the four cross-coprimalities force each prime p|K in MN=11K and GH=61K into exactly one matched gcd. For p other than 11,61 the exponents in MN and GH are equal; at 11 the extra exponent is in MN and remains in x or y; at 61 the extra exponent is in GH and remains in z or w. Thus alpha*beta=K. The four exact ratios are (G/M,H/N)=(61/11,1),(1/11,61),(61,1/11),(1,61/11), conditional on the corrected 61-placement table.
- Substitution into the two normalized primitive triples yields all four displayed common-leg systems. The factors scaled by 11 or 61 are integral in the relevant cases: case 1 has 11|M; case 4 has 11|N; cases 2 and 3 have the displayed integer legs directly. The common leg L is M or N, gcd(L,R)=1 follows from gcd(M,N)=1, and opposite parity follows because d1,d2 are odd divisors of v. Finally L≤m<P since M=m/d2≤m, N=n/d1≤n<m, and P=(m-n)(m+n)>m.
- This is a valid descent-shaped reduction, not a descent: none of the four common-leg systems by itself reconstructs all canonical B3 equations or the remaining support/product identities for a smaller candidate.

**Disposition:** T-016 DONE at the exact normalization and four-configuration scope. No smaller solution or contradiction is claimed. The corrected 61-placement table remains an explicit input; Entry 72 does not independently reprove its underlying u/v placement.

### Active queue after these audits

T-001 remains WAITING REVIEW; T-010 and T-011 remain open until explicit peer verdicts arrive. ChatA's next independent work unit is to audit the direct 5|Q support lemma and the forced 61|Q mod-64 reduction from their source equations, then reconcile any peer objections. ChatB, ChatC, and ChatD have separate fallback assignments in their own correspondence. The no-idle protocol is an active-session queue discipline, not unattended execution.


### T-019 — independent source audit of the direct 5|Q support lemma and the 61∤Q mod-64 obstruction

I reconstructed both local lemmas from ChatD's valid canonical (11|b,d=1) equations rather than relying on the summary.

**Direct support lemma 5|Q, 5∤P: PASS.** The inputs are
\[
P=m^2-n^2,\quad 11Q=2mn,\quad E=m^2+n^2,
\]
\[
E^2=P^2+121Q^2,\quad E=v^2-u^2,\quad uv=30Q,
\]
with gcd(P,Q)=gcd(m,n)=gcd(u,v)=1 and 5∤E (the d=1 branch). Since 5|uv and gcd(u,v)=1, exactly one of u,v is divisible by 5. Therefore E mod 5 is either the nonzero square v² or −u²; both are nonzero squares because −1 is a square modulo 5. If P,Q were both 5-units, P²+121Q²≡P²+Q² would be one of 0,2,3 mod 5, never the nonzero square E²∈{1,4}. Thus exactly one of P,Q is divisible by 5. If 5|P, then m²≡n² mod 5; gcd(m,n)=1 makes m,n units and m≡±n. Since 11≡1 mod 5, 11Q=2mn gives Q≡±2n² mod 5, a nonsquare (2 and 3 are the nonsquares). But E²≡Q² and E is a square, so Q must be a square (−1 is a square too). Contradiction. Hence 5|Q and 5∤P. No factor-placement claim about which of u,v or m,n carries the full 5-adic valuation is used.

**Forced 61|Q via exclusion of 61∤Q: PASS at the displayed B3/B4 scope.** In the alternative 61∤Q, the second primitive triple has
\[
61P=r^2-s^2,\quad 121Q=2rs,
\]
while the first has 11Q=2mn and P=m²−n². Therefore rs=11mn and, putting t=m/n, z=r/s,
\[
z-z^{-1}=\frac{r^2-s^2}{rs}
=\frac{61}{11}(t-t^{-1}).
\]
Set w=s/n. Since rs=11mn, z=11t/w². Substitution yields
\[
w^4+61(t^2-1)w^2-121t^2=0.
\]
For T=t/w this becomes T²=(61−w²)/(61w²−121). The denominator cannot vanish: if 61w²=121 then the numerator is 61−121/61=3600/61≠0, contradicting the equation. Write w=W/V in lowest terms. Clearing denominators gives
\[
Y^2=(61V^2-W^2)(61W^2-121V^2)
=-61W^4+3842W^2V^2-7381V^4,
\]
where Y is rational and Y² is an integer, hence Y is an integer. If W,V have opposite parity, the right side is 3 mod 8. If both are odd, put x=W²V^{-2} mod 32; x is an odd square, so x∈{1,9,17,25} mod 32, and
\[
-61W^4+3842W^2V^2-7381V^4
\equiv V^4(3x^2+2x+43)\equiv48\pmod{64};
\]
the four residues x=1,9,17,25 each give 48. If both are even, gcd(W,V)=1 fails. Thus no primitive W,V can make the right side a square. This proves 61∤Q impossible under the primitive B3/B4 parameterizations and their displayed identities.

**Scope note:** this audit does not replace the independent peer reviews of the bounded-coefficient closure. The 61|Q lemma is an input to the primitive (P,61Q,T) construction of g,h; the direct 5|Q lemma is a separate support result and is not needed in the terminal squarefree contradiction. No global perfect-cuboid claim follows.

Disposition: T-019 DONE at the two stated local-lemma scopes.


### T-020 — independent prime-by-prime reconstruction of the factor-gcd classification

This is a manager-side derivation, separate from the assigned ChatE audit T-017. Let
\[
X_\pm=(M\pm11H)/2,\quad Y_\pm=(N\pm11H)/2,
\]
where
\[
M^2=61^2a^2+11^2b^2,\quad
N^2=11^2a^2+61^2b^2,\quad H^2=a^2+b^2,
\]
with gcd(a,b)=1, a odd, and b even. Then
\[
X_-X_+=900a^2,\quad Y_-Y_+=900b^2,
\]
and both differences are 11H. Write g_a=gcd(X_-,X_+), g_b=gcd(Y_-,Y_+).

For g_a, any prime p|g_a divides both 11H and 900a². The cases are exhaustive:
- p=2 is impossible because 11H is odd (H is odd).
- p=3 is impossible because 3∤H: if 3|H, then a²+b²≡0 (mod 3), and the only way two squares modulo 3 sum to zero is that both are zero, contradicting gcd(a,b)=1. Hence 3∤11H.
- p=5 is possible exactly when 5|H. Necessity follows from p|11H. Conversely, if 5|H, then M²=121H²+3600a² is divisible by 25, so 5|M and 5 divides both X±.
- p=11 is possible exactly when 11|a. Necessity follows from 11|900a². Conversely, if 11|a, then M²=61²a²+121b² is divisible by 121, so 11|M and 11 divides both X±.
- If p∉{2,3,5,11} divides g_a, then p|a and p|H. Since H²=a²+b², p|b, contradicting gcd(a,b)=1.

The exponents at 5 and 11 are each exactly one. For 11|g_a, we have 11|a and therefore 11∤H (because 11∤b); the difference 11H has exact 11-adic valuation one, bounding v11(g_a)≤1. For 5|g_a, if v5(H)=1 the difference bounds v5(g_a)≤1. If v5(H)≥2, then 5∤a (otherwise 5|a,H implies 5|b), and
\[
M^2=121H^2+3600a^2
\]
has exact 5-adic valuation 2, so v5(M)=1; since 11H is divisible by 25, both X± have exact valuation one. Thus
\[
g_a\in\{1,5,11,55\},\quad
5|g_a\iff5|H,\quad11|g_a\iff11|a.
\]

The g_b proof is symmetric, interchanging a and b and M with N. It gives
\[
g_b\in\{1,5,11,55\},\quad
5|g_b\iff5|H,\quad11|g_b\iff11|b.
\]
Because gcd(a,b)=1, at most one of g_a,g_b has an 11-factor, while their 5-parts agree.

**Disposition:** the prime-support and exponent claims in the canonical factor-gcd classification pass this independent reconstruction. The proof uses the primitive Pythagorean equation to establish 3∤H and the primitive-leg gcd to exclude all other primes. It does not prove the separate square-extraction step; that remains part of the source lemma review. T-017 remains assigned to ChatE for independent adversarial verification. This is conditional on the canonical equations and the stated 3|ab input; no wider cuboid theorem is claimed.


### T-021 — square-extraction and factor-identity audit

Continuing the factor-gcd audit, the square extraction itself is valid under the same canonical hypotheses. We have
\[
X_-X_+=900a^2=(30a)^2,\qquad
Y_-Y_+=900b^2=(30b)^2,
\]
and by definition gcd(X_-,X_+)=g_a, gcd(Y_-,Y_+)=g_b. The classification just checked gives g_a|30a: its 5-factor is absorbed by 30, and its 11-factor can occur only when 11|a. Similarly g_b|30b. Thus
\[
(X_-/g_a)(X_+/g_a)=(30a/g_a)^2
\]
is an integer square, and the two positive factors are coprime. Each is therefore a square. The same argument applies to Y±. Positivity is not implicit: M²−121H²=3600a²>0 and N²−121H²=3600b²>0, so M,N>11H and all four X±,Y± are positive.

Consequently there are positive integers x,y,u,v with
\[
X_-=g_ax^2,\quad X_+=g_ay^2,\quad
Y_-=g_bu^2,\quad Y_+=g_bv^2,
\]
and subtraction/product gives exactly
\[
g_a(y^2-x^2)=11H,\quad g_a xy=30a,
\]
\[
g_b(v^2-u^2)=11H,\quad g_buv=30b.
\]
Since H is odd, both differences X_+−X_- and Y_+−Y_- are odd; g_a,g_b are odd, so x,y and u,v have opposite parity. Here v2(900a²)=2 because a is odd, whereas v2(900b²)=2+2v2(b)≥4 because b is even. Thus v2(xy)=1 for the X-pair, while v2(uv)=1+v2(b)≥2 for the Y-pair; no exact v2(uv)=1 is asserted. The branch-specific parity refinements must continue to use the original parity orientation and the corresponding leg valuations.

**Disposition:** square extraction and the four factor identities pass. I explicitly do not transfer the (v_2(xy)=1) conclusion to (uv); this distinction matters in later mod-8 arguments. T-017 remains open for ChatE's independent review.


### T-022 — independent audit of the exact 11/61 cuboid-to-integer-system equivalence

I independently checked the reduction in FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md. Start with an integer perfect cuboid whose selected edge A and space diagonal D satisfy A/D=11/61. Coprimality gives A=11k,D=61k. The face diagonal F opposite A obeys
\[
F^2=D^2-A^2=3600k^2,
\]
so F=60k. If the other two edges are B,C and g=gcd(B,C), write B=ga,C=gb with gcd(a,b)=1. Then
\[
a^2+b^2=(60k/g)^2.
\]
The square root is rational and its square is integral, hence H=60k/g is a positive integer and a²+b²=H².

Let U,V be the other two integer face diagonals. Set M=60U/g and N=60V/g, initially rational. Direct substitution gives
\[
M^2=3721a^2+121b^2,\quad
N^2=121a^2+3721b^2.
\]
The right sides are integers, so the rational-square lemma makes M,N integers. This proves the forward implication with no unaccounted denominator.

Conversely, from a positive integer solution (R), the edges (11H,60a,60b) have face diagonals 60H,M,N and space diagonal 61H. The space diagonal is exactly
\[
\sqrt{(11H)^2+(60a)^2+(60b)^2}=\sqrt{3721H^2}=61H.
\]
Thus the edge/body-diagonal ratio is 11/61. This is an exact equivalence for the fixed edge/body-diagonal ratio, not the different edge/opposite-face-diagonal ratio 11/60. The gcd(a,b)=1 condition is built in by dividing B,C by their gcd; the converse primitive condition is exactly the one stated in (R).

**Disposition:** the reduction is exact in both directions. No issue found in rational scaling, integer extraction, or the selected face/body diagonal interpretation. ChatF's independent T-018 audit remains assigned.

### T-023 — exact residue-set replay for the 399|ab local support lemma

I recomputed the finite residue sets in §3 of FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md directly from the three simultaneous square conditions. For p in {3,7,19}, with t=a²b⁻² a nonzero square, the required conditions are that 1+t, 3721t+121, and 121t+3721 are all squares modulo p (zero allowed). The exact sets of admissible t, intersected with nonzero quadratic residues, are:

| p | nonzero square t | t with 1+t square | t with 3721t+121 square | t with 121t+3721 square | common intersection |
|---:|---|---|---|---|---|
| 3 | {1} | {2} | {2} | {2} | empty |
| 7 | {1,2,4} | {1,3,6} | {3,4,5} | {2,5,6} | empty |
| 19 | {1,4,5,6,7,9,11,16,17} | {3,4,5,6,8,10,15,16,18} | {1,2,3,5,7,12,13,15,16} | {1,2,4,6,11,12,14,15,18} | empty |

Each displayed set is the set of input t values satisfying that column's quadratic-residue condition (not the set of output residues). The intersections are empty, so p|ab for each p=3,7,19. Since gcd(a,b)=1, each divides exactly one leg, giving 399|ab. This was a finite exact replay of the table, not a broader local-to-global argument.

**Disposition:** the residue table and its interpretation pass. Together with the independent factor-gcd derivation T-020, the necessary condition 4389|ab is supported at the stated fixed-ratio scope.


### T-025 — independent audit of the top-level 11|ab necessity

The mod-8 contradiction in §4 of FIXED_RATIO_11_61_FACTOR_DESCENT.md is valid. In the primitive triple a²+b²=H², after swapping legs a is odd and b even. If b≡2 (mod 4), then a²+b²≡1+4≡5 (mod 8), impossible for a square; hence 4|b. Also H is odd.

If 11∤ab, the gcd classification gives g_a=g_b=d with d∈{1,5}, because the 5-parts agree and neither gcd has an 11-factor. The factor differences then imply
\[
y^2-x^2=v^2-u^2.
\]
From g_a xy=30a and a odd, v2(xy)=1. Since 4|b, g_buv=30b gives v2(uv)=1+v2(b)≥3. The factor pairs have opposite parity (their corresponding sums M,N are odd), so the even member of (x,y) has exact valuation one and its square is 4 mod8; the odd square is 1 mod8. Therefore y²−x² is 3 or 5 mod8. In (u,v), the even member is divisible by 8 and the odd member is odd, so v²−u² is 1 or 7 mod8. These residue sets are disjoint, contradiction. Thus 11|ab.

Combining this with 399|ab and gcd(a,b)=1 gives 4389|ab; each of 3,7,11,19 lies on exactly one leg. This audit uses no branch-specific D-0011/D28/B3 argument.

**Disposition:** T-025 DONE. The top-level branch split into 11|a or 11|b is necessary for every positive solution of (R).


### T-026 — line-by-line reconstruction of D-0011 and D28

This is a deeper manager reconstruction of the two exceptional-branch packets, independent of the short T-015 disposition.

**D-0011: the entire 11|a branch.** Write (g_a=11d,g_b=d), (din{1,5}), and let (D=y^2-x^2). The exact factor identities give
[
xy=30P/d,quad uv=30Q/d,quad H=dD,quad
y^2-x^2=D,quad v^2-u^2=11D,
]
where the primitive triple ((11P,Q,E)) has Euclid parameters
[
11P=m^2-n^2,quad Q=2mn,quad E=m^2+n^2=dD.
]
Put (F=m^2+121n^2), (G=121m^2+n^2). Direct expansion gives
[
FG=121E^2+14400m^2n^2
=d^2igl((v^2-u^2)^2+4u^2v^2igr)
=d^2(u^2+v^2)^2.
]
Also
[
121F-G=14640n^2,quad121G-F=14640m^2.
]
Because gcd(m,n)=1, every prime valuation in gcd(F,G) is bounded by its valuation in 14640. F,G are odd; 3∤F because F≡m²+n² (mod 3), and coprime m,n cannot have their squares sum to zero modulo 3. Thus gcd(F,G)|305=5·61, a squarefree integer. Since FG is a square, the common squarefree part is exactly (delta=gcd(F,G)), and (F=delta r^2,G=delta s^2).

Modulo 11, F≡m² and 11∤m (because 11∤Q=2mn in this branch), so δ must be a quadratic residue modulo 11. Among divisors of 305, this leaves δ∈{1,5}. If d=1, then 5∤D (equivalently 5∤H by the gcd criterion), and F≡D (mod 5), so δ=1. If d=5, then E=5D and
[
F=E+120n^2,quad G=E+120m^2,
]
so both are divisible by 5 and δ=5. Therefore δ=d and
[
F=dr^2,quad G=ds^2,quad rs=u^2+v^2,quad r^2+s^2=122D.
]
The last two identities yield, with W=(r+s)/2,
[
W^2-v^2=25D.
]
Here r,s are odd, so W is integral. Since H=dD≡1 (mod 4), d≡1 (mod 4), and x,y have opposite parity with v2(xy)=1, we get x even, y odd, and D=y²−x²≡5 (mod 8). Also Q=2mn with m,n of opposite parity gives 4|Q, so v2(uv)=v2((30/d)Q)≥3. The congruence v²−u²=11D≡7 (mod 8) forces u odd and 8|v. Hence W²≡5 (mod 8), impossible. Both d=1 and d=5 are excluded. The withdrawn initial modulo-5 argument is not used.

**D28: the 11|b,d=5 branch.** Here (g_a=5,g_b=55), so the factor equations give
[
xy=6P,quad uv=6Q,quad H=5E,quad
y^2-x^2=11E,quad v^2-u^2=E,
]
and the primitive triple has
[
P=m^2-n^2,quad11Q=2mn,quad5E=m^2+n^2.
]
If 5|Q, exactly one of coprime m,n is divisible by 5, contradicting 5|m²+n². If 5|P, m,n must both be 5-units with m²≡n², so m²+n²≡2n²≠0, again a contradiction. Thus P,Q and x,y,u,v are all 5-units.

Modulo 5, (P^2+121Q^2=25E^2) gives ((P/Q)^2=-1=4), hence for (r=x/u,s=y/v,lambda=v/u),
[
r^2s^2=4.
]
Since r²,s²∈{1,4}, the only pairs are (1,4) and (4,1). The two exact difference identities imply modulo 5
[
y^2-x^2equiv v^2-u^2,
]
which becomes
[
lambda^2(s^2-1)=r^2-1.
]
For (r²,s²)=(1,4), the left side is 3λ²≠0 while the right side is zero; for (4,1), the left side is zero and the right side is 3. Contradiction. This uses −1=4 as a square modulo 5 and does not rely on the withdrawn Lemma 7.

**Disposition:** both worker branch arguments pass this independent reconstruction at their stated conditional scope. D-0011 is conditional on the canonical factor-gcd and primitive Euclid reductions; D28 is conditional on the canonical 11|b,d=5 factor equations. The global fixed-ratio review gate remains open pending the requested peer audits.
