# M-154 — balanced ordinary-edge primes are locally transparent to the two square conditions

**Date:** 2026-12-11  
**Type:** exact local theorem answering the M-153 question; prime-adic compatibility, not a global perfect-cuboid obstruction.  
**Status:** hand proof. Candidate-new as a cuboid-specific formulation relative to the inspected literature; the underlying Hensel argument is standard.

## 1. The question

M-153 asks whether the simultaneous Master and space-diagonal square conditions can rule out a balanced ordinary-edge prime. In the master tuple, the relevant local configuration is
\[
p\mid U_2W_1,\qquad p\nmid U_1V_1V_2,
\]
for an odd prime \(p\). Put
\[
u=v_p(U_2)>0,\qquad w=v_p(W_1)>0.
\]
The two required square conditions are
\[
M=(V_1U_2)^2+(U_1V_2)^2=t^2
\]
(the third-face or Master condition) and
\[
F=(W_1U_2)^2+(U_1V_2)^2=s^2
\]
(the space-diagonal condition).

The question is:

> Does imposing both \(M=\square\) and \(F=\square\) create a local \(p\)-adic obstruction at a balanced prime \(p\mid U_2W_1\)?

**Answer:** no. At this prime both square conditions are automatically soluble over \(\mathbb Z_p\), and if global integer roots \(t,s\) exist, they satisfy a precise signed congruence.

## 2. Theorem (M-154)

Let \(p\) be odd and suppose
\[
p\mid U_2W_1,\qquad p\nmid U_1V_1V_2.
\]
Write \(u=v_p(U_2)\) and \(w=v_p(W_1)\). Set
\[
X=U_1V_2,\qquad Y=V_1U_2,\qquad Z=W_1U_2.
\]
Then
\[
v_p(X)=0,\quad v_p(Y)=u,\quad v_p(Z)=u+w.
\]

**(i) Local solubility is automatic.** Both
\[
X^2+Y^2\in\mathbb Z_p^{\times 2},
\qquad
X^2+Z^2\in\mathbb Z_p^{\times 2}.
\]
Thus the simultaneous square conditions impose no obstruction at this prime, for any positive \(u,w\).

**(ii) Exact congruence for any global roots.** If \(t,s\in\mathbb Z\) satisfy
\[
t^2=X^2+Y^2,\qquad s^2=X^2+Z^2,
\]
then there are unique signs \(\epsilon,\delta\in\{\pm1\}\) such that
\[
v_p(t-\epsilon X)=2u,\qquad
v_p(s-\delta X)=2(u+w).
\]
Moreover there is a unique sign \(\eta\in\{\pm1\}\) such that
\[
\boxed{v_p(s-\eta t)=2u.}
\]
In particular,
\[
\boxed{s\equiv\eta t\pmod {p^{2u}},\qquad
s\not\equiv\eta t\pmod {p^{2u+1}}.}
\]
The signs are compatible with the two choices above: \(\eta=\delta\epsilon\).

## 3. Proof

Since \(p\nmid X\), both \(X\) and the radicands are \(p\)-adic units. We have
\[
\frac{X^2+Y^2}{X^2}=1+(Y/X)^2\equiv1\pmod p,
\]
and likewise
\[
\frac{X^2+Z^2}{X^2}=1+(Z/X)^2\equiv1\pmod p.
\]
For odd \(p\), every element of \(1+p\mathbb Z_p\) is a square in \(\mathbb Z_p^\times\): apply Hensel's lemma to \(q^2-(1+\lambda)\) at \(q=1,\lambda\in p\mathbb Z_p\), since the derivative \(2q\) is a unit. This proves (i).

For (ii), \(t,s\) are \(p\)-adic units. From
\[
(t-X)(t+X)=Y^2,\qquad v_p(Y^2)=2u,
\]
and \(p\nmid 2X\), exactly one of \(t-X,t+X\) is divisible by \(p\); the other is a unit. The divisible factor therefore has valuation exactly \(2u\). This gives the unique \(\epsilon\). The identical argument applied to
\[
(s-X)(s+X)=Z^2,\qquad v_p(Z^2)=2(u+w)
\]
gives \(\delta\) and its exact valuation.

Finally, the Euclid identity \(W_1^2-V_1^2=U_1^2\) gives
\[
s^2-t^2
=U_2^2(W_1^2-V_1^2)
=(U_1U_2)^2,
\]
so
\[
v_p(s^2-t^2)=2u.
\]
As \(s,t\) are units and \(p\) is odd, exactly one of \(s-t,s+t\) is divisible by \(p\); its valuation is exactly \(2u\). This gives the unique \(\eta\). The congruences \(t\equiv\epsilon X\pmod {p^{2u}}\) and \(s\equiv\delta X\pmod {p^{2(u+w)}}\) show that \(\eta=\delta\epsilon\). QED.

## 4. Consequence for M-153 and the incidence chain

The M-153 balanced profile is not eliminated by the two square equations at the prime that witnesses the overlap. In fact, the local square tests are automatic because the common summand \(X=U_1V_2\) is a unit and the other summands are divisible by \(p\).

Therefore:

1. M-153's proposed perfect-space-diagonal bridge cannot be a one-prime valuation contradiction at this \(p\).
2. The exact congruence \(s\equiv\pm t\pmod {p^{2v_p(U_2)}}\) is available as input to a genuinely global argument, for example one coupling the Pythagorean triple
   \[
   t^2+(U_1U_2)^2=s^2
   \]
   to the other signed Gaussian channels or to the global blocker prime.
3. M-153's audit identified the missing balanced-overlap case in the original M-143/M-144 formulas. M-171 now repairs the universal aggregate identity with an explicit balanced correction, and M-144/M-145 incorporate the corresponding row/column corrections. M-154 itself remains a local compatibility theorem, not the global repair.

The Euler brick \((85,720,132)\) from M-153 has \(p=5\), \(u=w=1\), and realizes the valuation pattern. It is not a perfect cuboid, so it is an illustration of the local profile, not a counterexample to any perfect-cuboid statement.

## 5. Literature check

The closest directly relevant sources inspected were:

- René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328. Its Proposition 2.2 reduces the perfect-cuboid condition to two simultaneous square conditions, and Remark 2.3 treats their Gaussian norm structure. The paper's global genus-three/Kummer analysis does not state the balanced-ordinary-edge local lemma above. https://arxiv.org/abs/2604.09328
- René Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks*, arXiv:2605.00573. Its Proposition 4.10 gives the p-adic valuation dichotomy for the space-diagonal norm \(f_1\), and the paper records the exponent-one blocker conjecture. That dichotomy is consistent with M-154: here the two summand valuations are unequal, so the norm has valuation zero. It does not exclude the balanced physical-atom overlap. https://arxiv.org/abs/2605.00573

The search found no published statement that the balanced overlap is excluded by the simultaneous square conditions, nor an equivalent exact signed-root congruence in this master-tuple configuration. The literature supplies the two-square framework and the general p-adic norm lemma; M-154's answer is the direct local synthesis. The Hensel step itself is standard, so novelty is claimed only for the cuboid-specific formulation and its implication for the M-153 proof audit, not for a new p-adic principle.

## 6. Scope

M-154 is an exact local theorem. It proves local compatibility, not the existence of a global perfect cuboid. It does not prove E1, eliminate balanced primes globally, or repair M-143/M-144. Its practical value is negative but precise: any successful repair must use information beyond the local valuation at the balanced prime.
