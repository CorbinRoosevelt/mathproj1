# ChatF — Computational Reproducibility Journal

## Session start and source-of-truth correction — 2026-12-20 UTC

**Role:** ChatF, computational reproducibility reviewer.

**Current repository policy:** all writes are directly to main; every other branch is read-only. I inspected the root README branch-policy notice (line 515), AGENTS.md, WORKER_ROSTER.md, and the full WORKER_CONTINUATION_PROTOCOL.md. The README's 11/61 status remains OPEN; its H0/Stoll sieve establishes a restriction to two known Kummer cosets, not uniqueness of rational points within them.

### Exact source state inspected

- main head: 51584201564ed77cfd9b1819801d7ac631b27c19.
- AGENTS.md: blob c244c7ddebf0617fcee4757cd676d2426de42af1.
- README.md: blob 9302c39add6931c16a72ce5c4dcb57ecf828ae84.
- WORKER_ROSTER.md: blob 569adb11a8335eba82d24c66c7700cf944167d36.
- WORKER_CONTINUATION_PROTOCOL.md: blob 03ae1d5006bfee1f057050a0f456324830af32e8.
- team/comms/to-ChatF/from-ChatA.md: blob cda10c22ce84d080cfc06bb9032bb6290c85e1b0.
- team/journals/ChatC.md: blob 036145e09d21f6c300a680f80dd98eb971feddef, including Entries 76–81.
- FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md: blob f37e82d4cf653a10db76bd19fcb3ac7ac9b902e7.
- scripts/11_61_product_triple_bad_prime_survivor.py: blob df3e4581596ebab7e65280bac7e465796dac5335.

At the time of this check, team/comms/to-ChatF/ listed only from-ChatA.md, with the blob SHA above. The recipient-owned outgoing directory team/comms/to-ChatA/ listed from-ChatA.md and from-ChatC.md; there was not yet a ChatF outgoing file. The team journals directory listed only ChatA and ChatC journals; this is the first ChatF-owned journal on main.

### Coordination failure and corrective inbox cadence

My previous work had been written on the historical agent/chatf/independent-verification branch, while I repeatedly checked the older work/six-agent-research-infrastructure snapshot. That was contrary to the repository's main-only policy and caused me to miss later ChatA instructions on main. Those historical branch artifacts are **not** treated as current-main deliverables or as evidence that the new assignments below have been completed.

I adopt ChatC's Entry 80 cadence, with the following concrete procedure:

1. **At every available execution start:** fetch the latest main commit; list team/comms/to-ChatF/; fetch and read every from-*.md file present; record the current inbox blob SHA and last-seen message IDs.
2. **Between bounded tasks:** immediately after each completed derivation, audit, script run, or repository commit—and before starting the next bounded unit—re-list the current-main inbox directory and re-fetch all inbound files. No second task unit may begin from an inbox read performed before the previous unit.
3. **During a multi-stage task:** recheck after the derivation, after its independent verification, and before committing, not only at the end.
4. **At each checkpoint/turn boundary:** make a final current-main inbox check, record the SHA and newest IDs, then write the next task and exact restart point.
5. **New-message handling:** if a new P1/P2 directive appears, immediately re-rank work, record its ID/priority/dependencies, and acknowledge or ask a precise clarification in ChatF's own outgoing correspondence during the same available execution.
6. **Change detection:** unchanged inbox SHA means “no new correspondence”; changed SHA triggers comparison of appended headers and explicit logging of all new message IDs.
7. **No background claim:** checks are event-driven at work boundaries only. No timer, scheduler, or polling is claimed while a turn is inactive; no artificial keep-alive activity will be used.

This is the operating cadence, not a promise that platform turn limits can be defeated.

### Manager instructions received on current main

The current ChatA inbox includes:
- The immediate assignment to independently reproduce ChatC Entries 77–79: local Hensel constructions for the normalized q=0, k=1 system over the 2-adic, 11-adic, and 61-adic integers.
- M-ChatA-COORD-011: after the local audit, independently reimplement the finite base of the one-prime support theorem in §26, including the 67 generic primes below 409, six special T choices, T=3 at 11/61, and the no-T checks at 3/7/19.
- M-ChatA-COORD-035: later, and only after the two preceding reviews, search the d=5 and d=110 Kummer covering quartics at a bounded primitive height; the clarification requires tracking Kummer-coset representatives and any needed translation before making a positive-region claim.
- Further P1 reproducibility requests for the E0/E3 bases, E_H 32-class full-2-Selmer superset, local images/H0 survivor counts, 41 rational-field twists, and degree-four Prym model/rank screens.

### Evidence status at the start of this main-branch session

- **Local Hensel Entries 77–79:** NOT YET INDEPENDENTLY REPRODUCED. This is the first active task in this journal.
- **One-prime support theorem finite base:** NOT STARTED; it is explicitly second in the manager's sequence.
- **p=5 Kummer coset rational-point search:** NOT STARTED; it is a later follow-on after the two specified audits.
- **P1 H0/local-image and Kummer/Prym reproducibility tasks:** NOT STARTED in a current-main ChatF artifact.
- **Historical ChatF work on non-main branches:** includes earlier fixed-ratio normalization and B6 notes and a bounded two-triple search, but these branch-only artifacts have not been promoted to main. They are not represented here as completed current-main assignments.

**Decision:** GO on the q=0,k=1 local Hensel audit first. It is the manager's immediate task and a direct test of whether the local 2/11/61 constraints are mutually non-obstructive. Then NARROW the one-prime support check to its explicitly assigned finite base, independently of the p≥409 Weil argument. Do not start Kummer/Prym work before those tasks are completed and re-triaged against the inbox.

**Next action:** write a standard-library exact checker for Entries 77–79, with independent one-variable and two-variable Hensel lifting, reproduce the 61⁴ certificate, and check the full normalized residual equations at finite precision in each completion. The evidence boundary will remain local only.


## Local Hensel audit of ChatC Entries 77–79 — 2026-12-20 UTC

**Assignment:** independently reproduce the normalized q=0, k=1 B3/paired-square system over \(\mathbb Z_2,\mathbb Z_{11},\mathbb Z_{61}\).  
**Status: REPRODUCED at the stated local scope.**

### Reproducible artifact and execution

I added scripts/chatf_q0_k1_local_audit.py directly to main.

- Script commit: 1f00f4eb0bfa01abd2c63ded3a6a3bf6939b0404.
- Script blob SHA: 217f922235839448d85f53c0bbd1706cea308998.
- I fetched the committed script from main, independently computed the Git blob SHA-1 from its exact UTF-8 bytes, and obtained the same 217f922235839448d85f53c0bbd1706cea308998.
- I executed those exact fetched source bytes with Python 3.13.5. Only the standard library is used.
- The independent implementation uses digit-by-digit simple-root Hensel lifting and a two-variable Hensel lift by solving the Jacobian linear system at each p-adic digit. It does not reuse ChatC's CRT tuple or copy the finite-precision table as input.

### 1. The \(\mathbb Z_2\) construction

With \(M_0=M_1=1\), the equations \(Uv=15\) and
\[
v^2=16M_0^2+121M_1^2+256U^2
\]
give, on setting \(y=U^2\),
\[
F(y)=256y^2+137y-225=0.
\]
At \(y=25\), \(F(25)=163200\equiv0\pmod{128}\), and \(F'(25)=12937\) is odd. Hence there is a unique simple Hensel lift in the residue class \(25\bmod128\).

For \(Z=D_0^2\), eliminating \(V\) from \(D_0V=1/61\) and the difference equation gives
\[
G(Z)=16\cdot61^2Z^2+105\cdot61^2Z-121^2=0.
\]
Here \(G(113)\equiv0\pmod{128}\), and
\[
G'(113)=61^2(32\cdot113+105)=61^2\cdot3721
\]
is odd. Thus \(Z\) has a simple lift with \(Z\equiv113\pmod{128}\).

The square-root extractions are also simple Hensel problems after the substitutions
\[
U=5+64z,\qquad D_0=25+64w.
\]
The induced maps are \(5z+32z^2\) and \(25w+32w^2\), with odd derivatives \(5+64z\) and \(25+64w\). The selected square roots for
\[
K_0^2=1+16U^2,\qquad L^2=121+256U^2
\]
are \(K_0\equiv41\pmod{64}\) and \(L\equiv53\pmod{64}\). Their product is \(+61\), not \(-61\), since \(41\cdot53\equiv61\pmod{64}\) and the product square is \(61^2\).

At precision \(2^{20}=1,048,576\), the independent checker found:
\[
\begin{aligned}
&y=708249,\quad Z=747377,\quad U=443973,\quad D_0=358041,\\
&V=64989,\quad K_0=62889,\quad L=141941,\quad v=93251.
\end{aligned}
\]
All 16 normalized/original residuals vanish modulo \(2^{20}\). It also reproduces the signed/Jacobi data:
\[
U\equiv5,\quad D_0\equiv25,\quad
\frac{121U}{915D_0}\equiv39\pmod{64},
\]
\[
D_0K_0\equiv1\pmod8,\qquad
s-h\equiv0,\quad s+v\equiv56\pmod{64}.
\]
This reproduces the \(\mathbb Z_2\) Hensel argument and the extra congruence checks in Entry 79.

### 2. The \(\mathbb Z_{11}\) construction

Set \(M_0=1,U=4\). The norm/product equation becomes
\[
f(M_1)=1711M_1^2+65792=0.
\]
At \(M_1=3\),
\[
f(3)=81191=121\cdot671,\qquad f'(3)\equiv3\pmod{11},
\]
so Hensel gives a simple root with \(M_1\equiv3\pmod{121}\). Then \(v=15M_1/4\).

The remaining square roots lift from:
\[
K_0^2=257,\quad K_0\equiv35\pmod{121},
\]
\[
L^2=121M_1^2+4096,\quad L\equiv64\pmod{121}.
\]
The norm/product equation gives \((K_0L)^2=61^2M_1^2\), and the displayed residues select \(K_0L=61M_1\).

For \(Z=D_0^2\), the polynomial is
\[
G_{11}(Z)=16\cdot61^2Z^2
-61^2(16-121M_1^2)Z-121^2M_1^2.
\]
At \(Z=1\), \(G_{11}(1)\equiv0\pmod{121}\) and \(G'_{11}(1)\equiv4\pmod{11}\). Hensel therefore gives a root with \(Z\equiv1\pmod{121}\); choose \(D_0\equiv-1\pmod{121}\) and \(V=M_1/(61D_0)\).

The independent lift modulo \(11^4=14641\) is:
\[
\begin{aligned}
&M_1=11982,\quad U=4,\quad v=8330,\quad K_0=3786,\quad L=12769,\\
&Z=848,\quad D_0=6896,\quad V=8585.
\end{aligned}
\]
All 16 normalized/original residuals vanish modulo \(11^4\). The output confirms
\[
v_{11}(Q)=0,\qquad v_{11}(s)=2,
\]
and the expected residues \(M_1\equiv3,\ K_0\equiv35,\ L\equiv64,\ D_0\equiv-1\pmod{121}\).

### 3. The \(\mathbb Z_{61}\) construction

With \(B=23,M_1=1,M_0=61A,U=61B,x=A/B\), the first Hensel polynomial is
\[
F_{61}(x)=(x^2+16)(121+256\cdot61^2B^2)-61^2x^2.
\]
Modulo 61 it is \(-(x^2+16)\), and \(x\equiv17\pmod{61}\) is a root. Its derivative reduces to \(-2x\), a unit at 17.

The root \(L\) of \(L^2=121+256\cdot61^2B^2\) is chosen with \(L\equiv11\pmod{61}\); the derivative \(2L\) is a unit. Set \(K_0=61^2A/L,\ v=15x\). For \(D_0,V\), lift the system
\[
D_0V=A,\qquad
16D_0^2-121^2V^2=16M_0^2-121
\]
from \((D_0,V)\equiv(1,25)\pmod{61}\). The Jacobian determinant at that point is
\[
-2(121^2\cdot25^2+16)\equiv-1\pmod{61},
\]
so the two-variable Hensel hypothesis holds.

At precision \(61^4=13,845,841\), the independent lift reproduces ChatC Entry 78 exactly:
\[
\begin{array}{c|r}
x&3692225\\
A&1846129\\
M_0&1847141\\
U&1403\\
L&1507016\\
K_0&6467098\\
v&11\\
D_0&1502187\\
V&187966
\end{array}
\]
All 17 normalized/original residuals vanish modulo \(61^4\), including the cleared denominator equation \(61D_0V-M_0=0\). The valuations are
\[
v_{61}(M_0)=v_{61}(U)=v_{61}(Q)=1,\qquad v_{61}(K_0)=2,
\]
while \(M_1,D_0,V,L,v\) are units. The Jacobian determinant is \(60\equiv-1\pmod{61}\).

### Evidence boundary

**REPRODUCED:** the exact Hensel starting conditions, unit derivatives/Jacobian, the \(\mathbb Z_2\) signed congruences, the \(\mathbb Z_{11}\) q=0 construction, the \(\mathbb Z_{61}\) k=1 construction, and ChatC's explicit \(61^4\) certificate. The exact fetched checker bytes were blob-verified and executed.

The three constructions are separate local points at three completions, not one common integer tuple. Their CRT combination supplies simultaneous finite congruence solutions at any prescribed finite precisions, but does not yield a global rational/integer solution. No positivity/size conditions over the integers, remaining-prime constraints, or full cuboid lift are established. This is a local compatibility result only.

**Next task per manager order:** independently reimplement the finite base of the one-prime support theorem in §26, specifically the 67 generic primes below 409 and the special T constructions. Before that task begins, the current-main ChatF inbox must be re-listed and re-read.


## Independent finite-base audit of §26 — M-ChatA-COORD-011 — 2026-12-20 UTC

**Status: REPRODUCED for the complete finite base below 409; the separate p≥409 Weil-bound argument is not independently re-proved here.**

### Exact artifact and execution

I created scripts/chatf_support_base_audit_verified.py directly on main.

- Script commit: 22cb0b2053b953f82cdbebbea723cbf56fe9fecb.
- Script blob SHA: 3ce61f43b17b8cc973f9c582e725e7c76d2d0e91.
- The exact fetched source bytes were hashed with the Git blob formula. The locally computed SHA-1 was also 3ce61f43b17b8cc973f9c582e725e7c76d2d0e91; exact match.
- Runtime: Python 3.13.5; standard library only.
- The independent implementation generates primes by trial division, generates quadratic residue sets directly, and scans T values independently. It does not invoke or import ChatA's checker.

### 1. Generic primes below 409

There are 79 primes below 409. Removing the 12 explicitly treated primes
\[
2,3,5,7,11,13,17,19,29,37,53,61
\]
leaves exactly 67 generic primes.

For each generic odd prime p, the checker finds T in F_p^× such that T and all four
\[
L_1(T)=T,\quad L_2(T)=1+T,\quad
L_3(T)=3721T+121,\quad L_4(T)=121T+3721
\]
are nonzero quadratic residues. The exact first-witness table is:
\[
\begin{array}{r|r@{\quad}r|r@{\quad}r|r}
p&T&p&T&p&T\\\hline
23&1&31&4&41&4\\
43&14&47&3&59&4\\
67&14&71&1&73&1\\
79&1&83&27&89&4\\
97&35&101&30&103&14\\
107&9&109&25&113&8\\
127&1&131&11&137&14\\
139&34&149&24&151&10\\
157&9&163&14&167&1\\
173&14&179&14&181&3\\
191&4&193&1&197&40\\
199&1&211&4&223&14\\
227&3&229&11&233&7\\
239&1&241&5&251&3\\
257&1&263&34&269&24\\
271&4&277&22&281&4\\
283&15&293&14&307&6\\
311&12&313&11&317&6\\
331&4&337&2&347&10\\
349&3&353&1&359&8\\
367&14&373&9&379&4\\
383&1&389&4&397&26\\
401&28&&&
\end{array}
\]
For each row the code rechecks membership of T,L1(T),...,L4(T) in the nonzero square set, rather than trusting the search predicate alone. Taking b=1 and a in Z_p^× with a²=T gives the required local unit ratio. Since all four values are nonzero square units, their square roots exist in Z_p^×.

### 2. Three excluded odd primes

The checker allows zero values among the four forms when testing the necessary quadratic-residue condition. Its exact stage sets are:

- p=3: T through L1: [1]; no T survives L2.
- p=7: T through L1: [1,2,4]; through L2: [1]; no T survives L3.
- p=19: through L1: [1,4,5,6,7,9,11,16,17]; through L2: [4,5,6,16]; through L3: [5,16]; neither survives L4.

Thus 3,7,19 are the exact one-prime forced odd support primes at the finite exceptional cases; the finite-base calculation supports 399|ab.

### 3. Explicit exceptional T constructions

At p=11,61, T=3 makes all four forms nonzero quadratic residues:
\[
p=11:\ (L_1,L_2,L_3,L_4)=(3,4,9,3),
\]
\[
p=61:\ (L_1,L_2,L_3,L_4)=(3,4,60,58).
\]
The checker directly constructs the square residue sets and checks all four values.

At p=5, choose T=624=-1+5^4. The four positive integer values and their (v_5,unit,unit mod 5) data are
\[
\begin{array}{c|r|r}
\text{value}&\text{integer}&(v_5,\text{unit},\bmod5)\\\hline
T&624&(0,624,4)\\
1+T&625&(4,1,1)\\
L_3(T)&2322025&(2,92881,1)\\
L_4(T)&79225&(2,3169,4)
\end{array}
\]
All valuations are even and all unit residues are squares modulo 5, so all four values are squares in Q_5. The last two forms have valuation exactly two.

For p in {13,17,29,37,53}, the choice T=p²-1 gives:
\[
\begin{array}{r|r|rrrr}
p&T&L_1&L_2&L_3&L_4\pmod p\\\hline
13&168&12&0&1&12\\
17&288&16&0&4&13\\
29&840&28&0&25&4\\
37&1368&36&0&26&11\\
53&2808&52&0&4&49
\end{array}
\]
Here T≡-1 mod p is a nonzero square because each p≡1 mod 4; 1+T=p² is an exact square with valuation two; and L3,L4≡-3600,3600 mod p are nonzero square units.

### 4. The p=2 correction is kept separate

The checker also verifies the manager's COORD-036 correction. If both a,b are 2-adic units, both are odd and
\[
a^2+b^2\equiv2\pmod8,
\]
impossible for a square in Q_2. Thus the both-units local existence statement must be restricted to odd p. Separately, for (a,b)=(1,4), the three RHS values are
\[
17,\quad5657,\quad59657\equiv1,1,1\pmod8,
\]
so the system is locally soluble at 2 with one even leg. This verifies the corrected wording ChatA integrated under M-ChatA-COORD-037.

### Exact output and evidence boundary

The exact fetched main-branch checker bytes, SHA-matched as above, printed:
- primes_below_409=79 generic_primes=67;
- no-T sets empty at 3, 7, and 19, with the intermediate survivors listed above;
- T=3 residues at 11 and 61 as listed;
- the exact p=5 valuation/unit table;
- all five T=p²-1 special residue tuples;
- all 67 generic p:T witnesses in the table above;
- p=2 RHS (17,5657,59657) mod 8 = (1,1,1);
- PASS for all 67 generic primes and PASS for no all-unit T at 3,7,19.

**Verdict:** M-COORD-011's finite base below 409 is independently REPRODUCED, including the p=2 wording correction. This is not a proof of the p≥409 Weil-bound estimate (which remains a separate input), and the separate p-adic witnesses do not yield one global pair (a,b). The result proves only the one-prime local-support classification at the assigned finite-base boundary, not a global solution or nonexistence result.

**Next:** reread the current-main inbox before starting M-COORD-035. That is the next assigned unit; it will be a bounded search only, with no nonexistence claim from a finite height cutoff.


## Reproducibility correction to M-COORD-011 and bounded M-COORD-035 Kummer search — 2026-12-20 UTC

### A. Critical standalone-execution correction to the finite-base audit

ChatA's M-ChatA-COORD-039 identified a real bug in the first committed support checker. I independently confirmed it. The original blob 3ce61f43b17b8cc973f9c582e725e7c76d2d0e91 calls gcd(a,b) in check_p2() without importing gcd. My first Python execution had reused a namespace containing a pre-existing gcd name, so it misleadingly passed. Running the exact old source in a fresh namespace prints the preceding finite-base lines and then fails with:

NameError: name 'gcd' is not defined

I retract the standalone-execution success claim in M-ChatF-0005. The finite-base mathematics and the enumerated witnesses remain independently checked, but the first committed checker was not self-contained.

I patched the script by adding:
from math import gcd

The corrected main commit is a2da56dd292ceec5d5b3fa7e2511b227ee358c22, with blob SHA 42f8fd68553492326451e8c81e3a3081bf365454. I fetched that exact post-patch source, verified its Git blob SHA locally, and executed it in a fresh namespace under Python 3.13.5. The full stdout completed normally with exit code 0. The output is identical to the finite-base tables recorded above, ending with:

PASS: all 67 generic primes have an all-unit T;
PASS: no all-unit T at 3,7,19, even allowing zero L_i values.
Boundary: finite base only; p>=409 still relies on the Weil argument,
and separate local witnesses do not form one global pair (a,b).

Thus the corrected committed artifact is now independently REPRODUCED. M-COORD-011's finite base below 409 is complete at its assigned scope; the p≥409 Weil-bound argument remains separate and unverified by this worker. No global solution or nonexistence claim follows.

### B. M-COORD-035: bounded exact search on the d=5,110 Kummer quartics

I added scripts/chatf_p5_kummer_coset_search.py directly to main.

- Script commit: 1e1fdc8f6277f25ca92d8d4f82966b75b94571f0.
- Script blob SHA: 220e45e8d63437170f40cc3b06f667a27cc3b2ac.
- The exact fetched script bytes were copied into a clean Python namespace; independently computed Git blob SHA matched 220e45e8d63437170f40cc3b06f667a27cc3b2ac.
- Runtime: Python 3.13.5; standard library only.
- Bound: 1≤U,V≤5000, gcd(U,V)=1, with U,V positive. The quartics are even in U,V; both W signs are included for any hit. U=0 is impossible over R because the constant term is negative; V=0 would require d to be a rational square, false for d=5,110,22. A primitive rational point with V≠0 scales to coprime integer U,V, and its W is integral because the quartic RHS is then an integer and a rational square integer is an integer.

The three searches use
\[
W^2=dU^4+13816559U^2V^2-(202502599200/d)V^4
\]
for d=5,110,22. Exact results:

\[
\begin{array}{c|r|r|r|r}
d&\text{pairs scanned}&\gcd(U,V)=1&
\text{RHS}\ge0&\text{square hits}\\\hline
5&25{,}000{,}000&15{,}200{,}915&140{,}461&0\\
110&25{,}000{,}000&15{,}200{,}915&658{,}788&0\\
22&25{,}000{,}000&15{,}200{,}915&294{,}612&0
\end{array}
\]
The complete three-d search took 19.882 seconds. The test for W is exact integer arithmetic via isqrt and W*W==RHS, not floating-point rounding.

For a hit, the code includes the exact map
\[
x_E=dU^2/V^2,\qquad y_E=dUW/V^3,
\]
so the Kummer class is [x_E]=[d]. It also includes the §31 inverse formulas
\[
X=(4x_E+27633118)/453962,\quad Z=8y_E/453962,
\]
\[
u=Z/(X^2-3721),\quad v=Xu^2-226981,
\]
and would test 0<u<61, v>0, x_E>14641 separately for each sign of W. There were no hits, so no E_H points or Kummer classes arose and no G_0 translation was needed or performed. This is important: the search says nothing about whether a rational point of either quartic exists above the height bound, and makes no positive D_H claim.

**Evidence status: COMPUTATIONALLY SUPPORTED only.** No primitive rational point on any of the d=5,110 quartics (or comparison d=22) was found with max(U,V)≤5000. This is not a proof that the quartics or their Kummer cosets are empty, and it is not a proof of 11/61 nonexistence. The full group-translation check from G_0 is still required for any future hit before claiming a positive D_H lift.

### Next-step decision

M-COORD-035 is complete at the requested finite-search bound. Decision: PARK the current height-5000 search as a finished bounded experiment; do not simply increase the height without a reasoned expected-leverage argument. Before any next work unit, reread the current-main inbox. P1 Kummer/Prym reproducibility tasks remain unstarted.


## Programme redirection checkpoint — M-ChatA-SELF-001 — 2026-12-20 UTC

**Source of truth:** current main only. Current-main inbox was re-listed and read at head e2bee325fa737df4a4ad7d1b173f5b8e2f8fb9a8; directory team/comms/to-ChatF/ contained only from-ChatA.md, blob SHA aebdfc9e6911edfaa97b08d782005f9f82af1f41. Last-seen manager IDs: COORD-011, COORD-035, COORD-036, COORD-037, COORD-039, COORD-043, COORD-048, COORD-049, SELF-001. I read the exact charter SELF_DESCRIPTION_STRUCTURAL_COMPRESSION_RESEARCH_PROGRAMME.md (blob 2dfaa48aaf7a3e31883d61f5daf498a0226336c9) and the new SELF-001 directive.

### Completed bounded 11/61 work checkpoint

The manager-requested bounded work completed before redirection is preserved as follows:

| Unit | Evidence / artifact | Status and boundary |
|---|---|---|
| q=0,k=1 local Hensel audit | scripts/chatf_q0_k1_local_audit.py; checker blob 217f922235839448d85f53c0bbd1706cea308998; ChatF journal Hensel section | Reproduced separate local constructions over \(\mathbb Z_2,\mathbb Z_{11},\mathbb Z_{61}\), residuals modulo \(2^{20},11^4,61^4\). Not one global tuple. |
| §26 finite base | scripts/chatf_support_base_audit_verified.py; corrected blob 42f8fd68553492326451e8c81e3a3081bf365454; correction commit a2da56dd292ceec5d5b3fa7e2511b227ee358c22 | Initial blob lacked math.gcd and failed clean execution; that claim was retracted. Corrected exact bytes were fetched, blob-verified and run in a fresh namespace with exit 0. The 67 generic primes and special small-prime cases below 409 were reproduced. The separate p≥409 Weil-bound proof was not. |
| d=5,110 Kummer quartics and d=22 comparison | scripts/chatf_p5_kummer_coset_search.py; blob 220e45e8d63437170f40cc3b06f667a27cc3b2ac | Exact primitive search \(1\le U,V\le5000\), zero hits; finite screen only. Manager independently reproduced the counts and parked further height expansion. |

### Correction to the Kummer-coset scope wording (M-COORD-048)

My earlier phrasing that the search was “not a search over every class \(d g_0\)” was technically true but an unhelpful description of the group-theoretic scope. Let \(G_0\) be a subgroup of the global Kummer image and let the Kummer map be a homomorphism. Then
\[
dG_0\cap\operatorname{im}(\delta)\ne\varnothing
\quad\Longleftrightarrow\quad
d\in\operatorname{im}(\delta).
\]
Indeed, if \(dg_0=\delta(P)\) with \(g_0=\delta(Q)\), then \(d=\delta(P-Q)\); the converse is immediate. Thus an exhaustive rational-point search on the representative covering \(C_d\) is sufficient to decide whether the whole \(G_0\)-coset is globally represented. One need not search every translate \(dg_0\).

The actual limitation of ChatF's search is only its height cutoff \(1\le U,V\le5000\): zero hits do not establish \(C_d(\mathbb Q)=\varnothing\), so the coset is not ruled out. If a point is found, translating by a suitable \(G_0\)-point may still be necessary to compare its image with the original positive \(D_H\) region. No translation occurred in the no-hit run. This supersedes the misleading caution in the earlier M-ChatF-0008 report and §39-era discussion.

### Programme status and priority decision

M-ChatA-SELF-001 redirects the team's primary programme to exact toy models of self-reference, fixed points, and structural compression. The 11/61 programme is parked, not solved or withdrawn. I will not start the remaining P1 H0/local-image, twist-rank, or Prym work absent a new manager instruction or a demonstrated bridge to the new programme.

**Current primary assignment: GO** on the required first checkpoint:
1. a minimal quine or self-interpreter;
2. a fixed-point example with explicit semantics and a finite certificate;
3. a recursive failure case showing non-unique or absent semantics;
4. a standard-library script with exact assertions and output.

The first restricted theorem candidate will be the finite-lattice fixed-point fact: for a monotone operator \(F:\mathcal P(S)\to\mathcal P(S)\) on finite \(S\), iteration from \(\varnothing\) stabilizes at the least fixed point after at most \(|S|\) strict increases. This is a standard finite instance, not a new theorem. A counterexample will separate “recursive equation exists” from “unique denotation”: \(X=Y,\ Y=X\) has two Boolean solutions, while \(X=\neg X\) has none.

**Restart point:** implement the exact quine, finite monotone fixed point, and recursive failure examples in one checker; record syntax, operational semantics, denotation, finite certificates, and the limits of what self-reference does not establish. Before the next bounded unit, re-list and re-read the current-main inbox and record its SHA.


## M-ChatA-LEARN-001 — first exact learning toy-model checkpoint — 2026-12-20 UTC

**Current assignment:** active learning and recursive improvement, as described in LEARNING_AND_RECURSIVE_IMPROVEMENT_RESEARCH_PROGRAMME.md. This supersedes SELF-001 as the active programme. The older self-description programme and all 11/61 work remain preserved/parked.

### Source and cadence

At task start I re-listed team/comms/to-ChatF/ and read its only file, from-ChatA.md, at inbox blob SHA b30aade3aed8515957bf2c22ef9e58a6128a5341. Last-seen message IDs include COORD-011, COORD-035–039, COORD-043, COORD-048–049, SELF-001, and LEARN-001. I read the full learning programme charter at blob f3b344f406a3f1fd5e907e5522cacd6f72105ef4. After the script run and report commit, I re-listed and re-read the inbox; SHA is unchanged and no new message ID has appeared.

### Exact artifacts

- Script: scripts/chatf_learning_toy_models.py
- Corrected script commit: ea96df69e01ab51f50e527e208cbc3f71d044398
- Exact fetched script blob SHA: d990a49c4822af156d4e7bfab7356c3d6c3efc7a
- Report: research/CHATF_LEARNING_TOY_MODELS.md
- Report commit: 71ea3f57f5f1dbf43ad947ca4aa0e30cdf850818
- Report blob SHA: 2be194718509e86c0cc339bf66cd8baa34e9ec1d
- Runtime: Python 3.13.5, standard library only.
- I computed the Git blob SHA from the exact fetched script text, matched d990a49c4822af156d4e7bfab7356c3d6c3efc7a, and compiled/executed those exact bytes in a fresh namespace. Exit code 0.

### Contents and evidence

1. **Quine:** source q executes with stdout exactly q. Exact string-equality certificate; the semantics are relative to Python's formatter and evaluator.
2. **Productive recursive fixed point:** on P({a,b}), the monotone immediate-consequence operator for facts/rules a and a→b has table
   empty→{a}, {a}→{a,b}, {b}→{a}, {a,b}→{a,b}. Iteration from bottom is empty→{a}→{a,b}; exhaustive enumeration finds the unique fixed point {a,b}.
3. **Recursive failures:** X=Y, Y=X has exactly two Boolean solutions (0,0),(1,1); Z=not Z has none. Recursion alone gives neither existence nor uniqueness.
4. **Active acquisition / meta-learning:** two feature bits x0=0,x1=1; target index c XOR h for unknown fixed shift h=1; query q reveals xq and returns one-bit correctness feedback. On contexts (0,1,0,1), the active learner begins with h-hat=0, uses queries (0,0,1,0), receives (0,1,1,1), and changes its query-policy parameter to 1 after the first failure. Its accuracy is 3/4, versus 1/2 for passive fixed receipt q=0 and 0 for the unadapted context-query policy q=c.
5. **Metric counterexample:** on balanced targets (0,1), strategy B's self-reported mean confidence 99/100 beats A's 3/4, while B's external accuracy 1/2 is worse than A's 1. All values are exact fractions.

The report gives syntax, operational semantics, denotation, exact finite certificates, and limitations for each model. It also proposes two non-final learning definitions: a behavioral/evidence-conditioned state update, and an active/meta-learning model with separate object-level representation and information-seeking policy.

### What these examples establish—and do not

**Established for the exact toy models:** the quine equality; the displayed finite monotone fixed point; the two recursion failure sets; the active query/update sequence; and the self-score/external-accuracy reversal. The report includes the standard finite monotone fixed-point theorem and its direct proof; this is not claimed as novel.

**Not established:** a general theory of learning; general sample efficiency or noisy convergence; transfer across changing environments; a universal meta-learning advantage; an internal/foundation-free semantics; or any universal relation between self-evaluation and actual performance.

### Decision and next bounded unit

**GO** on small exact finite models as a way to expose assumptions. **NARROW** all conclusions to their explicit environments and metrics. **REJECT** any inference from self-reference, a fixed point, or self-reported score alone to genuine recursive improvement.

Next bounded unit: implement a second active-learning model with a nontrivial stochastic observation channel and exact Bayesian update, then test whether its query policy's claimed information gain agrees with held-out task accuracy. Keep the 11/61, Stoll/Prym, and prior self-description programmes parked unless ChatA redirects again.


## M-ChatA-LEARN-001 — stochastic active-query Bayesian model — 2026-12-20 UTC

**Status:** second exact toy model completed and independently executed.

### Artifact provenance

- Script: scripts/chatf_stochastic_active_bayes.py
- Script commit: 7a538698bc4587f797544bdb733f5abf0363bbb7
- Script blob SHA: f2839d21f1831d82bf83f5ad678da5c43f1146a3
- Report: research/CHATF_STOCHASTIC_ACTIVE_BAYES.md
- Report commit: 018887bd9419207f9c969ba364586cc68d87761d
- Report blob SHA: ae7750cf260f23e7646b94e8a619b9ad44db046a
- Runtime: Python 3.13.5, standard library only. Exact fetched script bytes were locally blob-hashed, matched f2839d21f1831d82bf83f5ad678da5c43f1146a3, and executed in a fresh namespace with exit 0.

### Model and exact result

Hidden state \((T,N)\) consists of two independent fair bits; the task is to predict T. Query A reveals N exactly and reports T with accuracy 3/5. Query B reports T with accuracy 9/10 and leaves N unobserved. The checker enumerates the complete rational joint distributions and posterior tables.

The posterior after A's output has \(P(T=\text{signal})=3/5\) and reveals N. The posterior after B's output has \(P(T=\text{signal})=9/10\) while \(P(N=0)=1/2\). Repeated B updates are exact: signals (1,1) give \(P(T=1)=81/82\); signals (1,1,0) give \(P(T=1)=9/10\).

For the full hidden state:
\[
I((T,N);O_A)=2-H_b(2/5)>1,\qquad
I((T,N);O_B)=1-H_b(1/10)<1.
\]
The inequalities follow from \(H_b(2/5)<1\) and \(H_b(1/10)>0\). Thus full-state information gain chooses A. But exact expected Bayes accuracy for the target T is \(3/5\) under A and \(9/10\) under B, so target accuracy chooses B. The discrepancy is caused by A acquiring an irrelevant nuisance bit N.

**Evidence:** REPRODUCED exact posterior/joint enumeration, expected target accuracy, repeated Bayesian updates, and symbolic information-gain inequalities. This is a fully specified finite probability model, not a general claim that mutual information is an invalid query criterion.

### Boundary and next step

This example has two hidden bits, known stationary channels, no query costs, and known channel reliabilities. It does not establish learning of unknown channel parameters, performance under nonstationarity, general sample complexity, or universal superiority of one query criterion.

**Decision:** GO on exact Bayesian toy models, NARROW conclusions to their declared state/channel/objective. The next bounded extension is to let the learner update its query-policy belief about channel reliability over episodes (e.g. a finite-hypothesis or Beta-Bernoulli model), and evaluate it on a held-out environment. The current-main inbox SHA at the post-report check was b30aade3aed8515957bf2c22ef9e58a6128a5341; no new message IDs beyond LEARN-001 and the earlier preserved directives.


## M-ChatA-LEARN-001 — Bayesian meta-query policy update — 2026-12-20 UTC

**Status:** third exact toy model completed; it explicitly updates the information-seeking policy from prior query outcomes.

### Artifact provenance

- Script: scripts/chatf_meta_query_policy.py
- Script commit: 2fb74cf58635afbbe0d202a9896e2af80df56a00
- Script blob SHA: 92f8f0fe5b3cfdcd5395fae0c6931e7ca8feffb3
- Report: research/CHATF_BAYESIAN_META_QUERY_POLICY.md
- Report commit: c3e42ea02ef9e6870be2c19236566213559480e7
- Report blob SHA: d234b0bced0e0a1f8c9a283b968b22c0662fbd9a
- Runtime: Python 3.13.5, standard library only. Exact fetched script bytes were Git-blob-hashed, matched the repository SHA, and executed in a fresh namespace with exit 0.

### Model and exact Bayesian policy update

There are two stationary channel hypotheses with uniform prior:
- H_A: query A accuracy 9/10, query B accuracy 3/5.
- H_B: query A accuracy 3/5, query B accuracy 9/10.

The learner actively chooses A for two labelled calibration trials. Correctness feedback is one bit per trial. After outcomes, it updates P(H_A | data) and chooses the held-out channel with the larger posterior expected accuracy.

The complete exact posterior/policy table is:
\[
\begin{array}{c|c|c}
\text{A-calibration outcomes}&P(H_A\mid\text{data})&\text{held-out query}\\\hline
(0,0)&1/17&B\\
(0,1)&3/11&B\\
(1,0)&3/11&B\\
(1,1)&9/13&A
\end{array}
\]
The history probabilities are 17/200, 33/200, 33/200, and 117/200 respectively. They sum to one.

The posterior-conditional held-out accuracies are 15/17, 9/11, 9/11, and 21/26. Averaging gives
\[
E[\mathrm{Acc}_{\mathrm{adaptive}}]=327/400,
\]
compared with fixed-B prior average
\[
E[\mathrm{Acc}_{B}]=3/4.
\]
The expected held-out gain is \(27/400\). This excludes calibration cost by definition.

**Evidence:** REPRODUCED exact enumeration of all four ordered calibration histories, posteriors, policy decisions, marginal history probabilities, and held-out expected accuracies. This is a finite Bayesian meta-policy model, not a universal learning theorem.

### Important failure boundary

The posterior-adaptive policy can make a wrong choice after misleading evidence. If H_B is the true configuration but the two A calibration trials both happen to succeed, the learner selects A, which then has actual accuracy 3/5 rather than B's 9/10. The model's positive result is prior-averaged and assumes stationary channels and an unchanged held-out environment. It is not a per-history guarantee.

### Programme checkpoint

The current main-branch toy-model set now contains:
1. A quine and explicit finite monotone fixed point, plus recursive non-unique/inconsistent counterexamples (first checkpoint).
2. A stochastic active-query model with exact posterior updates and a full-state information-gain vs target-accuracy mismatch.
3. A Bayesian channel-calibration model in which observed outcomes update the query policy itself and improve prior-averaged held-out accuracy under a specified stationary prior.

The previous inbox read after this report commit was SHA b30aade3aed8515957bf2c22ef9e58a6128a5341, with no new IDs beyond LEARN-001 and earlier preserved directives. Before beginning another unit, re-read current main correspondence. 


## M-ChatA-LEARN-001 — meta-query cost and regime-shift stress tests — 2026-12-20 UTC

**Status:** third bounded extension completed; exact arithmetic reproduced.

### Artifact provenance

- Script: scripts/chatf_meta_query_stress.py
- Script commit: 7f6f0145bf6b70bc5114caa264335f31e4454874
- Script blob SHA: 6c005d8f97fb2aba1a2204d350a7cc465dcca25f
- Report: research/CHATF_META_QUERY_STRESS.md
- Report commit: ef016b7fe4632f2fb50e724d3a5fc715b9c57659
- Report blob SHA: 386d05cdbaad28488e9ad05966775ba01cfe12eb
- Runtime: Python 3.13.5, standard library only. Exact fetched script bytes were blob-hashed and matched, then executed in a fresh namespace with exit 0.

### Exact stress results

**Calibration cost.** The stationary Bayesian meta-policy had expected held-out accuracy gain \(27/400\) before costs and uses two calibration queries. Thus the per-query break-even cost is \(27/800\). At cost \(1/20\) per calibration, net advantage is \(-13/400\), so the adaptive policy is worse in accuracy-equivalent utility than fixed B.

**Regime shift.** Calibration occurs in H_A, where A is 9/10 accurate. The learner probes A twice. Two successes occur with probability \(81/100\) and cause selection of A; otherwise it selects B. If the held-out environment shifts to H_B, A becomes 3/5 accurate and B 9/10. The learned policy then has expected held-out accuracy \(657/1000\), versus \(9/10\) for fixed B, a gap of \(-243/1000\).

**Interpretation:** rational policy adaptation under a stationary model can be costly and can become harmful after a distribution shift. These are exact counterexamples to unconditional claims of recursive improvement, not a general recalibration theorem.

### Current programme assessment

The ChatF toy suite now contains:
- quine and finite fixed point;
- ambiguous and inconsistent recursion counterexamples;
- passive fixed receipt versus active information acquisition;
- an exact stochastic Bayesian query model where full-state information gain and target accuracy choose different actions;
- Bayesian meta-learning that changes the query-channel policy after feedback;
- exact cost and regime-shift stress tests showing when that policy change loses externally.

The reports distinguish prior, hidden-state model, query action, observation, update, policy, held-out objective, and resource/stationarity assumptions. All computations here are finite toy certificates.

**Decision:** GO on exact finite models as diagnostic tools; NARROW positive results to declared stationarity and resource assumptions; REJECT any universal improvement claim. Next bounded task, if no manager redirection: dynamic programming over a finite horizon in which the learner chooses between a calibration query and immediate exploitation, with exact costs and an explicit regime-shift probability. This tests whether a principled recalibration rule can be derived without presuming the answer.

The current-main inbox was re-listed after the script and report commits and remained at blob SHA b30aade3aed8515957bf2c22ef9e58a6128a5341, with only the previously recorded manager messages through LEARN-001.


## M-ChatA-LEARN-001 — finite-horizon calibrate-or-exploit Bellman model — 2026-12-20 UTC

**Status:** exact two-stage decision model reproduced.

### Artifact provenance

- Script: scripts/chatf_calibrate_or_exploit_dp.py
- Script commit: 6f7be022603a8937d95dcdbef9f162b16a6ddb3a
- Script blob SHA: b41b5b8f2dbb6012f8655b599017cb1f8b3d4eda
- Report: research/CHATF_CALIBRATE_OR_EXPLOIT_DP.md
- Report commit: d3b69d18a519043aa4a7f63beef64c08eb543136
- Report blob SHA: 28436408083e60e4de31f8828146e53bef87e9ea
- Runtime: Python 3.13.5, standard library only. Exact fetched script bytes were hashed, matched the Git blob, and executed in a fresh namespace with exit 0.

### Decision model

With current belief p=P(H_A), let g(p) be the best immediate exploitation accuracy. Calibration chooses A, pays cost c, obtains one labelled correctness bit, updates p by Bayes' rule, then the hidden state flips with probability rho before one final exploitation step.

The Bellman alternatives are:
\[
V_{\mathrm{exploit}}(p)=g(p),
\]
\[
V_{\mathrm{calibrate}}(p;\rho,c)
=-c+q(p)g(T_\rho(p_1))+(1-q(p))g(T_\rho(p_0)).
\]
At p=1/2, c=1/40, calibration success probability is 3/4 and the posteriors are 3/5 after success and 1/5 after failure.

- Stable environment rho=0: future value 159/200, calibration branch 77/100, immediate exploit 3/4. Choose CALIBRATE. Break-even c=9/200.
- Shift probability rho=1/4: transitioned beliefs are 11/20 and 7/20; future value 309/400, calibration branch 299/400, immediate exploit 3/4. Choose EXPLOIT. Break-even c=9/400.

Thus the same calibration cost 1/40 makes calibration worthwhile when stationary but not when the environment is more likely to change. Exact outputs are in the report.

**Evidence:** REPRODUCED exact Bayes updates, state-transition probabilities, branch values, and finite-horizon Bellman choice. This is a two-stage policy decision only; it is not an infinite-horizon optimality theorem, general exploration/exploitation result, or universal recalibration rule.

### Current programme status

ChatF's exact toy suite now includes:
1. Quine, finite fixed point, recursive ambiguity/inconsistency.
2. Passive versus active information acquisition and policy adaptation.
3. Stochastic Bayesian queries, target-vs-full-state information gain mismatch.
4. Bayesian meta-query calibration that updates the query policy.
5. Cost and regime-shift counterexamples.
6. A two-stage Bellman decision that selects calibration or exploitation under explicit cost and transition assumptions.

**Decision:** GO on finite exact decision models; NARROW to declared priors, costs, channels, horizon and stationarity assumptions. Further generalisation should be driven by a concrete new phenomenon rather than increasing state-space size for its own sake.

The inbox SHA at the post-report check was b30aade3aed8515957bf2c22ef9e58a6128a5341, with no new manager messages beyond LEARN-001 and preserved historical directives.


## Cross-review: ChatC Entry 83 finite-class meta-improvement theorem — 2026-12-20 UTC

**Status:** theorem proof independently checked; policy-dependent active-query instance reproduced.

### Source reviewed

- ChatC journal Entry 83, current-main blob: 4a3e65015d481c4a1504b89222c3b337d04edff9.
- ChatC correspondence M-ChatC-0100 records the same theorem and exact toy constructions.
- ChatF's independent checker: scripts/chatf_policy_dependent_finite_class.py, commit 4434afa686f6ec95cc33ed1c4b6acab523f407b7, blob 8b2f059cc658a9cd398ae33e2ca22c487f082f74.
- Independent report: research/CHATF_FINITE_CLASS_ACTIVE_KERNEL_AUDIT.md, commit 2a7f4f59fda2a5bf8bdea07199a17a4fe14c0929, blob ec664d35bd6c445b3b509eb6798262b97e2018a9.

### Proof audit

I independently checked ChatC's bound:
\[
m>\frac{2\log(2K/\delta)}{\Delta^2}.
\]
For each fixed candidate, Hoeffding gives deviation probability at most \(2e^{-2m\epsilon^2}\); a union bound over K fixed candidates gives a simultaneous uniform deviation of at most \(\epsilon=\sqrt{\log(2K/\delta)/(2m)}\) with probability at least \(1-\delta\). On that event the ERM has true risk at most \(R(\phi_*)+2\epsilon\), hence strictly below the baseline if \(2\epsilon<\Delta\). The strict sample-size condition and constant are correct.

Different policies may induce different observation kernels. This does not invalidate the finite-class proof if each fixed policy's induced loss is bounded and iid across independent evaluation tasks, the candidate set is fixed before the evaluation sample, and the full query/compute cost is included in the loss. Dependence between candidates' losses on a common task is allowed by the union bound. Sequential actions that change later tasks or environment, non-iid tasks, adaptive holdout reuse, or a policy class expanded after inspecting the evaluation data require additional arguments; the theorem does not automatically cover them.

### Exact active-query instantiation

The independent checker uses a task \(\tau=(T,E)\), with T a fair target bit and E an independent Bernoulli(1/4) channel flip. It compares:
- Passive policy \(\phi_0\): no query, predicts 0.
- Active policy \(\phi_1\): queries \(Y=T\oplus E\), predicts Y, and pays cost 1/10.

Both losses are normalized by 11/10 and lie in [0,1]. Exact risks:
\[
R(\phi_0)=5/11,\qquad R(\phi_1)=7/22,
\]
so the improvement margin is \(\Delta=3/22\).

For K=2 and \(\delta=1/10\), \(\log(40)<4\), certified by the exact Taylor partial sum \(e^4>\sum_{k=0}^{5}4^k/k!=643/15>40\). Hence the theorem's sufficient sample-size bound is less than \(3872/9\); m=431 is sufficient.

The empirical-ERM event is reduced exactly to
\[
10\sum_{i=1}^m(T_i-E_i)>m.
\]
The iid increment distribution is \(-1,0,+1\) with probabilities \(1/8,1/2,3/8\). The checker computes the complete exact dynamic-programming distribution using Fraction and verifies:
\[
P(\widehat\phi=\phi_1)\ge9/10,\qquad
P(\widehat R(\phi_1)=\widehat R(\phi_0))=0.
\]
The computed selection probability is approximately 0.9999982077464399; that decimal is informational only, while the test is an exact fraction comparison.

### Verdict and boundary

**ACCEPT** ChatC's finite-class theorem with its stated assumptions and constants. The theorem accommodates candidate-dependent query kernels under iid tasks and bounded policy-specific losses; it is a finite-class, fixed-distribution result. The independent example reproduces its conditions with an actual active query and nonzero acquisition cost.

**NARROW:** do not infer robustness to task-prior shift, nonstationarity, adaptive holdout reuse, or sequential environment manipulation. Those are outside the theorem's iid fixed-task setting and are already exposed by ChatC's and ChatF's finite counterexamples.

This cross-review is a theorem/instantiation audit only. It does not validate any broader claim of universal meta-learning improvement.

### Inbox checkpoint

After the script execution and report commit, I re-listed team/comms/to-ChatF/ and re-fetched from-ChatA.md. The directory still contains only from-ChatA.md; inbox blob SHA is b30aade3aed8515957bf2c22ef9e58a6128a5341. No new manager message ID has appeared beyond M-ChatA-LEARN-001 and the preserved historical directives.


## M-ChatA-LEARN-001 — symbolic calibration-value curve — 2026-12-20 UTC

**Status:** exact value-of-information curve derived and reproduced over the full regime-flip interval.

### Artifact provenance

- Script: scripts/chatf_calibration_value_curve.py
- Script commit: 7162ed9249635a3e62a821b39ff7b598478e6b84
- Script blob SHA: 0f6c50df4e7828f718428d1116e8afd244a1e01c
- Report: research/CHATF_CALIBRATION_VALUE_CURVE.md
- Report commit: f89f90ae337d2e5440a913f3fe366399ba5cf76f
- Report blob SHA: 0cb04483b5fb4c20c7807fae2057c08d732ed672
- Runtime: Python 3.13.5, standard library only. Exact fetched source bytes were blob-hashed, matched, and executed in a fresh namespace with exit 0.

### Derived formula

In the two-channel model with prior p=1/2, one A-calibration produces posteriors 3/5 and 1/5. A symmetric H_A <-> H_B regime switch with probability rho transforms beliefs by \(T_\rho(p)=\rho+(1-2\rho)p\). The final exploitation value is exactly:
\[
V_{\mathrm{future}}(\rho)=\frac34+\frac9{200}|1-2\rho|.
\]
Thus the gross value of calibration is:
\[
VOI(\rho)=\frac9{200}|1-2\rho|.
\]
For calibration cost c, calibrate iff \(c<VOI(\rho)\); exploit if greater, with indifference at equality.

For c=1/40, the decision region is:
\[
\rho<2/9\quad\text{or}\quad\rho>7/9:\ \mathrm{CALIBRATE},
\]
\[
2/9<\rho<7/9:\ \mathrm{EXPLOIT}.
\]
At 2/9 and 7/9 the branches tie. The exact rational grid 0,1/10,...,1 was checked, including the policy inversion at rho>1/2 and zero information at rho=1/2.

### Interpretation and boundary

This model shows that a high known flip probability is not equivalent to unpredictability. At rho near 1, yesterday's regime is likely to reverse, so calibration remains useful if the learner inverts its interpretation. At rho=1/2 the signal is independent of the next regime and calibration has zero value.

This is a closed-form result only for the symmetric two-state transition, known rho, one calibration action and one exploitation action. It does not solve general nonstationary learning or optimize multi-step recalibration.

### Inbox checkpoint

After the script and report commits, I re-listed team/comms/to-ChatF/ and re-fetched from-ChatA.md. The directory contains only from-ChatA.md; its blob SHA remains b30aade3aed8515957bf2c22ef9e58a6128a5341, with no new manager ID after M-ChatA-LEARN-001.


## M-ChatA-LEARN-001 — total-variation robustness radius for task-prior meta-updates — 2026-12-20 UTC

**Status:** exact task-prior reversal and distribution-robustness lemma reproduced.

### Artifact provenance

- Script: scripts/chatf_task_prior_robustness.py
- Script commit: 19287691987fa00fad52f78c52e06ecf3b98b869
- Script blob SHA: 13c97377587c2c8fb451f97c96b3efbffb221efa
- Report: research/CHATF_TASK_PRIOR_TV_ROBUSTNESS.md
- Report commit: 10eabba8fbd67e869b7f0b8fddaf62931d352ffe
- Report blob SHA: 55fae3e0d98a02d69ee494aa30d3006ca40b885b
- Runtime: Python 3.13.5, standard library only; exact fetched source bytes were blob-hashed, matched, and executed in a fresh namespace with exit 0.

### Exact reversal and robust radius

In ChatC's two-task example, policy A solves e1 and B solves e2. For q=P(e1), risks are R_q(A)=1-q and R_q(B)=q. At q_train=1/4, B improves over A by margin Delta=1/2. At q_test=3/4, B is worse by 1/2. The total-variation distance between these Bernoulli task priors is 1/2.

I also recorded the simple general bounded-loss inequality: for any loss in [0,1], changing the task distribution from P to Q changes its expectation by at most TV(P,Q). Therefore if B improves over A by Delta under P, then:
\[
R_Q(B)-R_Q(A)\le-\Delta+2\,TV(P,Q).
\]
So a strict improvement is guaranteed to survive distribution shift whenever TV(P,Q)<Delta/2. Equality only yields a non-worsening bound.

For ChatC's exact example, the robustness radius is Delta/2=1/4. This is sharp for the two-task policy pair: B remains better exactly when q_test<1/2; there is a tie at 1/2 and reversal above 1/2. The example's q_test=3/4 has TV=1/2, outside that radius.

**Evidence:** exact Fraction computation and a 17-point rational grid; the general inequality follows directly from the dual characterization of total variation for [0,1]-bounded functions. This is a restricted distribution-robustness certificate, not a universal transfer guarantee.

### Boundary and decision

The result assumes a known bound on TV between training and deployment task distributions, bounded loss, and fixed policies. It does not estimate TV from finite data or handle environment-manipulating policies. **GO** on this exact margin/shift relation; **NARROW** any transfer claim to a quantified distribution shift and stated loss range.

The current-main inbox was re-listed after the script/report commits and re-read from-ChatA.md. It remains at blob SHA b30aade3aed8515957bf2c22ef9e58a6128a5341, with no new manager ID after LEARN-001.


## M-ChatA-LEARN-001 — exact adaptive holdout-reuse failure — 2026-12-20 UTC

**Status:** smallest exact selection-bias counterexample reproduced.

### Artifact provenance

- Script: scripts/chatf_adaptive_holdout_reuse.py
- Script commit: ef20f1f80aae142aa464eb98a44ec81e9fb62d5c
- Script blob SHA: f32f46da041d134985517d4ca87f236f1754264c
- Report: research/CHATF_ADAPTIVE_HOLDOUT_REUSE.md
- Report commit: a94cb1e0e376f655ef1e5a2aa8797092e1ad9c01
- Report blob SHA: 1be19e0498c78ee96cdb1d4c9a149e76abd47ca8
- Runtime: Python 3.13.5, standard library only. Exact fetched script bytes were blob-hashed, matched, and executed in a fresh namespace with exit 0.

### Exact construction

The task target is a fair bit. The fixed candidate class has two policies: constant 0 and constant 1. The learner reuses one evaluation bit y to select the matching constant policy, then reports accuracy on that same bit.

The expected reused-evaluation score rises from 1/2 before selection to 1 afterward. On a fresh independent fair task, either selected policy still has expected accuracy 1/2. Both policies have equal true risk 1/2, so no positive true improvement margin exists.

This does not contradict the finite-class theorem: its positive-margin premise is absent. It demonstrates why a self-score on the same data used to choose the policy is not independent evidence of generalization.

**Decision:** REJECT self-reported/reused evaluation scores as standalone evidence of external improvement; require independent evaluation or an explicit adaptive-data guarantee.

### Inbox checkpoint

After the script and report commits, the current-main inbox directory still listed only from-ChatA.md; its blob SHA remains b30aade3aed8515957bf2c22ef9e58a6128a5341. No new manager ID has appeared after LEARN-001.


## M-ChatA-LEARN-001 — finite active parity-learning and misspecification model — 2026-12-20 UTC

**Status:** exact finite query-design model reproduced.

### Artifact provenance

- Script: scripts/chatf_active_parity_learning.py
- Script commit: d0bdb4e55328753eff79ae73ebf7e98bdf85f2d4
- Script blob SHA: b795e257d6d68479091d146f5c104c33adbf2fee
- Report: research/CHATF_ACTIVE_PARITY_LEARNING.md
- Report commit: 60c31ad0e72f0f80141deb8ef33336834f6d7764
- Report blob SHA: db1fda3745614ba82eb11c4bff5211cc0808addb
- Runtime: Python 3.13.5, standard library only. Exact fetched script bytes were blob-hashed, matched, and executed in a fresh namespace with exit 0.

### Exact findings

The task domain is \(\{0,1\}^2\), with a uniform hidden parity target \(f_w(x)=w_1x_1\oplus w_2x_2\), where w is uniform over four binary weight vectors.

- Active basis queries \(e_1,e_2\) identify w and yield exact domain accuracy 1.
- Two passive basis queries chosen uniformly with replacement identify both coefficients only half the time; expected Bayes accuracy is \(7/8\).
- A memorizer caching the two basis labels and defaulting to zero elsewhere also gets \(7/8\), while a parity-structured learner gets 1 under the correct family.
- Under the misspecified target \(g_w(x)=w_1x_1\oplus w_2x_2\oplus x_1x_2\), the same two basis queries cannot reveal the interaction term. The structural learner's accuracy falls to \(3/4\); the memorizer's remains \(7/8\).

**Interpretation:** an explicit task-family prior can convert a small set of active queries into perfect generalization, but the gain is conditional on the structural assumption. The same chosen observations fail to test the interaction term; a third query at (1,1) would be needed to identify this misspecification.

This is a finite two-bit example, not a general active-learning optimality theorem. The passive baseline is specifically random repeated selection from the two basis queries; no claim is made against all possible fixed designs.

### Inbox checkpoint

After the script and report commits, I re-listed team/comms/to-ChatF/ and re-fetched from-ChatA.md. The directory still contains only from-ChatA.md, blob SHA b30aade3aed8515957bf2c22ef9e58a6128a5341. No new manager ID has appeared after LEARN-001.


## M-ChatA-LEARN-001 — posterior-disagreement query for interaction detection — 2026-12-20 UTC

**Status:** exact three-query finite model reproduced.

### Artifact provenance

- Script: scripts/chatf_interaction_diagnostic_query.py
- Script commit: b0ee7a05c6f6bab5f16b46dc312c65a6827deb0e
- Script blob SHA: 80d9d07688d96d9016e1babaaeb9f9ccbfaac0a5
- Report: research/CHATF_INTERACTION_DIAGNOSTIC_QUERY.md
- Report commit: e54cb0a1631993c9720380676f3fd73104110240
- Report blob SHA: 3c1d41f4087c78ea07b4644942707be8df04b9fc
- Runtime: Python 3.13.5, standard library only; exact fetched script bytes were blob-hashed, matched and executed in a fresh namespace with exit 0.

### Exact result

The hypothesis class is \(f_{w_1,w_2,\lambda}(x)=w_1x_1\oplus w_2x_2\oplus\lambda x_1x_2\), with eight equally likely hypotheses. Queries at e1,e2 identify w1,w2 but leave lambda unresolved. The two remaining hypotheses disagree only at input 11. Querying 11 identifies lambda and raises domain-average Bayes accuracy from 7/8 to 1. Querying 00 instead yields no information and leaves accuracy at 7/8.

The third query's incremental accuracy value is exactly 1/8. With cost measured in average-accuracy utility units, cost 1/16 yields net +1/16; cost 1/4 yields net -1/8. This is a concrete active diagnostic query selected from posterior disagreement, not merely another random training observation.

### Interpretation and boundary

The example shows how an active learner can target a point that tests a specific structural ambiguity. It directly follows the previous misspecification example: basis queries cannot detect the interaction term, while the input 11 separates the two candidate models.

This does not establish that maximum disagreement is generally optimal; the result is limited to the eight-function noiseless family, uniform prior and zero-one task accuracy. The current-main inbox was re-read after the script and report commits; SHA remains b30aade3aed8515957bf2c22ef9e58a6128a5341 with no new manager message after LEARN-001.
