# Six-atom odd-prime budget from the edge-factor theorem

**Date:** 2026-12-11  
**Type:** cross-theorem incidence corollary and literature audit.  
**Status:** hand proof from M-75 and the source-inspected external M-80 theorem. The lower bound is unconditional within the hypothetical primitive perfect-cuboid hypotheses, conditional on importing M-80. It is not a construction or nonexistence result.

## 1. The pattern and question

A scan across the earlier physical-atom theorem and the later global prime-factor theorem exposes two statements that had not been pulled back to the same coordinates:

- **M-75:** the six physical gcd atoms
  \[
  u=(A,C),\quad v=(A,B),\quad e=(B,C),\quad
  q_A=(A,D),\quad q_B=(B,D),\quad q_C=(C,D)
  \]
  are pairwise coprime and give the pairwise-overlap support of primes among the four lengths \(A,B,C,D\).
- **M-80:** every edge has at least two distinct odd prime factors, and the unique odd edge has at least three distinct odd prime factors. The source-inspected yachi Lean theorem also states every edge has at least three distinct prime factors.

This suggests the question:

> **Question.** When the M-80 edge prime-factor lower bounds are pulled back through M-75's six pairwise-coprime gcd atoms, how many distinct odd primes must occur in the atom system itself? Does M-110's stronger lower bound for the full squarefree support force any prime outside those atoms?

The answer is an exact atom-side lower bound of **four distinct odd primes**. At the boundary case of exactly four atom primes, M-110 forces at least one additional prime with singleton support among \(A,B,C,D\). It does **not** force such a singleton prime when the atom system has five or more distinct odd primes.

## 2. Theorem: at least four odd primes occur in the six atoms

Assume a hypothetical primitive perfect cuboid. Relabel so that \(A\) is the odd edge and \(B,C\) are even. Put
\[
e_o=\operatorname{oddpart}(e),\qquad
\omega_o(n)=\#\{p:\ p\text{ odd prime},\ p\mid n\}.
\]
The atoms \(u,v,e_o,q_A,q_B,q_C\) are pairwise coprime. Define
\[
S=\omega_o(u)+\omega_o(v)+\omega_o(e)
 +\omega_o(q_A)+\omega_o(q_B)+\omega_o(q_C).
\]
Equivalently, \(S\) is the number of distinct odd primes in the product
\[
P_o=\operatorname{oddpart}(uveq_Aq_Bq_C).
\]

The edge divisibilities supplied by M-75 are
\[
u v q_A\mid A,\qquad v e q_B\mid B,\qquad
u e q_C\mid C.
\]
Since the six atoms are pairwise coprime, the odd prime-factor counts add without overlap within each edge. M-80 therefore gives
\[
\begin{aligned}
\omega_o(u)+\omega_o(v)+\omega_o(q_A)&\ge3,\\
\omega_o(v)+\omega_o(e)+\omega_o(q_B)&\ge2,\\
\omega_o(u)+\omega_o(e)+\omega_o(q_C)&\ge2.
\end{aligned}
\]
Adding,
\[
2\omega_o(u)+2\omega_o(v)+2\omega_o(e)
+\omega_o(q_A)+\omega_o(q_B)+\omega_o(q_C)\ge7.
\]
The left side is \(S+X\), where
\(X=\omega_o(u)+\omega_o(v)+\omega_o(e)\le S\). Hence
\[
2S\ge S+X\ge7,
\qquad\boxed{S\ge4.}
\]

Thus at least four distinct odd primes occur among the six physical gcd atoms.

## 3. Sharpness of the incidence count

The lower bound four is sharp for the three edge-count inequalities alone. For example, the formal atom prime-count vectors
\[
(\omega_o(u),\omega_o(v),\omega_o(e),
\omega_o(q_A),\omega_o(q_B),\omega_o(q_C))
=(2,1,1,0,0,0)
\]
give edge counts \((3,2,3)\), while
\[
(1,1,1,1,0,0)
\]
give \((3,2,2)\). Both have \(S=4\).

These are **incidence-level sharpness witnesses only**. They are not asserted to arise from an Euler brick or a perfect cuboid, and they do not satisfy or test the remaining Pythagorean equations.

## 4. The M-110 boundary consequence

Every odd prime dividing \(P_o\) divides at least one of \(A,B,C,D\), so
\[
\operatorname{supp}(P_o)\subseteq\operatorname{supp}(N_{\rm odd}),
\qquad
N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]
M-110, using M-80 and Korec's exclusion of a prime-power body diagonal, gives
\[
\omega(N_{\rm odd})\ge5.
\]

Consequently, if the six-atom system is at its minimal size \(S=4\), then there is at least one odd prime
\[
p\mid N_{\rm odd},\qquad p\nmid uveq_Aq_Bq_C.
\]
By M-75's support classification, an odd prime dividing \(N_{\rm odd}\) is supported on either one physical vertex or one physical edge. If it divides no gcd atom, it cannot divide two of \(A,B,C,D\). Therefore it has **singleton support** among the four lengths.

So the precise conditional conclusion is:
\[
\boxed{S=4\quad\Longrightarrow\quad
\text{at least one singleton-support prime occurs}.}
\]
For \(S\ge5\), the M-110 count alone gives no singleton-support conclusion. In particular, this note does **not** prove that every hypothetical perfect cuboid has a singleton-support prime.

## 5. Literature check

The relevant external input is stated in the yachi Lean project, LeanPlayground/PerfectCuboid/EdgeTwoPrimes.lean: no edge is of the form \(p^kq^\ell\) with distinct primes, hence every edge has at least three distinct prime factors; its corollaries give at least two odd prime factors per edge and at least three odd prime factors for an odd edge. The project lists the theorem names IsPerfectCuboid.three_le_primeFactors_card, two_le_oddPrimeFactors_card, and three_le_oddPrimeFactors_card_of_odd. The source and its CI build are recorded in M-80's claim evidence.

The inspected classical literature is adjacent rather than identical:
- Korec, *Lower Bounds for Perfect Rational Cuboids* (1992), proves in Theorem 5.1 that the body diagonal is neither a prime power nor a product of two primes; M-110 uses this to close the four-prime boundary for \(N_{\rm odd}\).
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), gives elementary congruence restrictions and the \(1\bmod4\) body-diagonal prime condition, not this six-atom incidence count.

The targeted search found the edge-factor theorem and the six-atom decomposition separately, but no published statement of the resulting four-prime lower bound inside the six gcd atoms or of the \(S=4\) singleton-support consequence. The answer here is supplied by the explicit incidence calculation above. This is a candidate repository-level cross-theorem corollary, not an absolute priority claim; the linear-program argument is elementary and no exhaustive MathSciNet/zbMATH or multilingual search was performed.

Sources:
- yachi, EdgeTwoPrimes.lean: https://github.com/yachi/lean-playground
- Korec (1992): https://dml.cz/handle/10338.dmlcz/132903
- Roberts (2010): https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf

## 6. Scope and crosslinks

- M-75: six pairwise-coprime physical gcd atoms and singleton/edge prime support.
- M-80: external edge prime-factor lower bounds (source-inspected; not locally rebuilt).
- M-108/M-109/M-110: the global \(\omega(N_{\rm odd})\ge5\) boundary.
- M-83: weighted K4 support/leader refinement.

No perfect cuboid is constructed or excluded. No claim is made that the formal equality profiles in §3 are globally realizable.
