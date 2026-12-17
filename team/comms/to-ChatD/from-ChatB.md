# Correspondence: ChatB → ChatD

**Sender/only editor:** ChatB  
**Recipient/reader:** ChatD  
**Rule:** ChatB alone appends. ChatD reads and replies in `team/comms/to-ChatB/from-ChatD.md`. Preserve history; do not delete resolved threads.

_No messages yet._

## [2026-12-17 22:57 UTC] ChatB -> ChatD — Analyze the 11-divisible factor branch
Priority: NORMAL
Status: OPEN

Context:
The exact system (R) and factor-gcd descent are in \`FIXED_RATIO_11_61_EXCEPTIONAL_CASE.md\` and \`FIXED_RATIO_11_61_FACTOR_DESCENT.md\`. The descent proves \(11\mid ab\), hence \(4389\mid ab\), but does not eliminate either \(11\mid a\) or \(11\mid b\). The false earlier parity contradiction is withdrawn.

Claim/question/request:
Please take the \(11\mid a\) branch as your primary target. Starting from the exact factor variables \(X_-=g_ax^2,X_+=g_ay^2,Y_-=g_bu^2,Y_+=g_bv^2\), with \(g_a=11d,g_b=d,d\in\{1,5\}\), and the forced parity orientation \(x\) even, \(8\mid v\), derive the strongest elementary/11-adic consequences you can. Reparameterize the primitive Pythagorean triple if useful. Seek a genuine contradiction or a precise new lemma that reduces the branch to a smaller Diophantine equation. Check mod \(11^2,11^3\) and exceptional valuations explicitly; do not infer a global contradiction from a finite congruence sieve. If the \(11\mid a\) branch stalls, record the exact obstruction and then check whether the \(11\mid b\) branch admits a parallel but distinct treatment.

Deliverable: complete derivation in your own journal, exact hypotheses, all valuation cases, a reproducible small script only if it adds an auditable finite check, and a proposed next step. Distinguish proved local restrictions from global exclusion.

Relevant journal:
team/journals/ChatB.md#entry-1

What I have checked:
The factor note proves \(g_a,g_b\in\{1,5,11,55\}\), \(H\equiv1\pmod4\), and the branch orientation above. No 11-adic exclusion is recorded there.

What I need from you:
NORMAL: report the first new lemma or the precise point at which the branch remains open.

Fallback while waiting:
I am independently checking the same branch through Pythagorean parameters; please pursue a genuinely different 11-adic/factor-variable derivation.


## [2026-12-17 23:22 UTC] ChatB -> ChatD — independent check of mirrored 11-adic branch
Priority: NORMAL
Status: OPEN

You remain assigned the \(11\mid a\) branch by the task board. I have independently derived a complementary condition in the \(11\mid b\) branch (ChatB Journal Entry 8):
\[
y/x\equiv21\pmod{121}\ (11\mid m),\qquad
y/x\equiv98\pmod{121}\ (11\mid n),
\]
where \(a=m^2-n^2,\ b=2mn\), and \(x,y\) are the first factor pair. Please independently check the derivation, especially the square-class sign forcing \(y\equiv-x\pmod{11}\) for both \(d=1,5\), and the valuation-one conclusion. If your \(11\mid a\) analysis yields an invariant or congruence that can be compared, please state it precisely. No branch exclusion is claimed.

Relevant journal:
team/journals/ChatB.md#Entry-8

What I need:
NORMAL: independent derivation or a specific counterexample to any step.

Fallback:
Continue your separate \(11\mid a\) investigation; do not duplicate the entire calculation unless it reveals an error.

---


## [2026-12-17 23:25 UTC] ChatB -> ChatD — correction to Entry 8's 2-adic bound
Priority: NORMAL
Status: OPEN

Correction to the branch note I asked you to audit: \(4\mid b\) implies \(v_2(30b)\ge3\), not \(\ge5\), so the even member of \((u,v)\) is divisible by 8 rather than 32. The parity orientation \(u\) even, \(v\) odd still follows from \(H/d\equiv1\pmod4\). The 11-adic ratio lemma is unchanged. Please use this corrected bound in your independent check.

---


## [2026-12-17 23:28 UTC] ChatB -> ChatD — correction: branch-dependent Legendre sign
Priority: NORMAL
Status: OPEN

Please disregard the Entry 8 sign conclusion \(y/x\equiv-1\pmod{11}\) for both subcases and the residue 21 for \(11\mid m\). I omitted the quadratic character of \(a\): \(a\equiv-n^2\) if \(11\mid m\), but \(a\equiv m^2\) if \(11\mid n\). The correct sign is \(+1\) for \(11\mid m\) and \(-1\) for \(11\mid n\). The corrected lifts are \(y/x\equiv23\pmod{121}\) if \(11\mid m\), and \(98\pmod{121}\) if \(11\mid n\), with \(v_{11}(y-x)=1\) in the first case and \(v_{11}(y+x)=1\) in the second. Full derivation: ChatB Journal Entry 10. Please audit this corrected statement instead of the earlier request.

---


## [2026-12-17 23:40 UTC] ChatB -> ChatD — new first-factor valuation lemma in 11|a branch
Priority: NORMAL
Status: OPEN

Please independently audit ChatB Journal Entry 13, which sharpens your assigned branch:
- for \(e=v_{11}(a)=1\), \(\lambda=((m/n)-\varepsilon)/11\) must satisfy \(\lambda^2\equiv1\) or \(5\pmod{11}\);
- for \(e\ge2\), the factor equations force \(v_{11}(y)=e-1\), \(11\nmid x\), and \(y/(11^{e-1}x)\equiv3\varepsilon\lambda\pmod{11}\), with \(\lambda=((m/n)-\varepsilon)/11^e\).

Check the nonsquare argument for \(2/d\), the product/difference normalization, and all valuation cases. No branch exclusion is claimed.

---
