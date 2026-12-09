# All-odd rank-two branch: a conic and a local prime-factor obstruction

**Date:** 2026-12-09  
**Branch:** `research/internet-update-2026-12-09`  
**Status:** proved necessary condition for one rank-two parity branch; not a perfect-cuboid nonexistence result.

## 1. Setup

Assume a positive cuboid configuration gives
\\[
N\eta_i^2=t_i(1-t_i^2),\qquad 0<t_i<1,
\]
\\[
t_1t_2+t_1t_3+t_2t_3=1,
\\]
with (N) positive and squarefree. Suppose the three associated points on
\\[
E_N:Y^2=X(X-N)(X+N)
\\]
satisfy a primitive rank-two relation
\\[
r_1P_1+r_2P_2+r_3P_3=T_0,
\qquad T_0\in E_N[2],
\\]
and **all three** (r_i) are odd. The corrected positive-coordinate Kummer calculation gives (T_0\in\{O,T=(N,0)\}).

Write
\\[
q=t_1t_2t_3,\quad
A=\prod_{i=1}^3(1+t_i),\quad
B=\prod_{i=1}^3(1-t_i).
\\]
The compatibility equation gives the exact identity
\\[
A=2+(t_1+t_2+t_3)+q,\quad
B=2-(t_1+t_2+t_3)-q,
\]
hence
\\[
\boxed{A+B=4.}
\\]

Multiplying the three curve equations gives another exact identity:
\\[
N^3(\eta_1\eta_2\eta_3)^2
=qAB,
\]
so in rational squareclasses
\\[
\boxed{[qAB]=[N].}
\\]

## 2. The (T_0=O) branch produces a norm conic

For the all-odd Kummer branch with (T_0=O), the corrected Kummer conditions are
\\[
[q]=1,\qquad [B]=[2N].
\\]
Combining these with ([qAB]=[N]) forces
\\[
[A]=[2].
\\]
Since (A,B>0), there are (r,u\in\mathbb Q_{>0}) such that
\\[
A=2r^2,\qquad B=2Nu^2.
\\]
The identity (A+B=4) therefore yields
\\[
\boxed{r^2+Nu^2=2.}\tag{*}
\\]

Thus a hypothetical all-odd rank-two relation with torsion sum (O) forces (2) to be a rational norm from (\mathbb Q(\sqrt{-N})). This is an additional consequence of using all three curve equations simultaneously; it is not visible from any one-point Kummer branch.

## 3. Odd prime divisors of (N)

Let (p) be an odd prime dividing squarefree (N). If (*) has a rational solution, view it over (\mathbb Q_p). Put
\\[
\alpha=v_p(r),\qquad \beta=v_p(u).
\\]
The two summands on the left of (*) have valuations
\\[
v_p(r^2)=2\alpha,\qquad
v_p(Nu^2)=1+2\beta.
\\]
These valuations have opposite parity, so they are unequal and the valuation of their sum is their minimum. Since the right side has valuation zero,
\\[
\min(2\alpha,1+2\beta)=0.
\\]
The even valuation must therefore be zero: (\alpha=0), while (\beta\ge0). Reducing (*) modulo (p) gives
\\[
r^2\equiv2\pmod p.
\\]
Consequently
\\[
\boxed{\left(\frac2p\right)=1
\quad\text{and hence}\quad p\equiv1\text{ or }7\pmod8.}
\\]

This is a genuine local obstruction: if (N) has even one odd prime factor congruent to (3) or (5\pmod8), the all-odd (T_0=O) rank-two branch is impossible.

Equivalently, if (M) denotes the odd part of (N), the condition at all odd primes implies
\\[
M\equiv1\text{ or }7\pmod8.
\\]

## 4. Combining with the established congruent-number restriction

A positive cuboid configuration gives (\operatorname{rank}E_N(\mathbb Q)\ge2), by Asiryan's rank theorem. In particular, (N) is a squarefree congruent number. The classical congruent-number congruence restriction is
\\[
N\equiv5,6,\text{ or }7\pmod8.
\\]
Combining this with (M\equiv1\text{ or }7\pmod8) sharpens the all-odd (T_0=O) branch to
\\[
\boxed{\operatorname{oddpart}(N)\equiv7\pmod8.}
\\]

Indeed:
- if (N) is odd, then (N=M\in\{5,7\}\pmod8), so (M\equiv7\pmod8);
- if (N=2M) is even, then (N\equiv6\pmod8), so (M\equiv3\pmod4); together with (M\equiv1\text{ or }7\pmod8), this gives (M\equiv7\pmod8).

So the all-odd (T_0=O) branch can occur only when the odd part of the squarefree cuboid invariant is (7\pmod8), and every odd prime factor of that invariant is (1) or (7\pmod8).

## 5. The other all-odd branch

For (T_0=T=(N,0)), the Kummer conditions instead give
\\[
[q]=[N],\qquad [B]=1.
\\]
Using ([qAB]=[N]) gives ([A]=1). Hence
\\[
A=a^2,\qquad B=b^2,qquad a^2+b^2=4,
\]
and (q=Nc^2) for some rational (a,b,c). This is a different arithmetic branch; the norm-conic obstruction in §§2–4 does **not** apply to it.

## 6. Scope, novelty, and next test

**Proved in this note:** the conic (*) is necessary in the all-odd (T_0=O) branch; every odd prime divisor of (N) must be (1) or (7\pmod8); and, using the established rank-at-least-two theorem, the odd part of (N) must be (7\pmod8).

**Not proved:** that this branch is empty for all (N); that the (T_0=T) branch is impossible; or that any rank-two configuration exists. The condition is a branch-specific filter, not a proof of nonexistence.

A targeted search of the perfect-cuboid rank and finiteness papers did not locate this exact all-odd conic reduction or its prime-factor consequence. That is not proof of priority or novelty: the deduction uses standard Kummer identities, the elementary norm equation, and the established rank theorem. It should be described as a newly isolated consequence in this project, not yet as a published-literature novelty claim.

### References

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643 (2026): https://arxiv.org/abs/2610.10643
- V. Asiryan, *Finiteness in Square Classes and Weighted Zero Density of Perfect Cuboids*, arXiv:2609.38650 (2026): https://arxiv.org/abs/2609.38650
- The corrected Kummer setup used here is recorded in [RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md](RANK_TWO_KUMMER_REDUCTION_CORRECTED_2026-12-09.md).
