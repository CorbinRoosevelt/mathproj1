# Cubic divisibility of the six matching-triangle legs

**Date:** 2026-12-10  
**Claim:** M-112  
**Status:** exact global necessary condition for every hypothetical primitive perfect cuboid with integral body diagonal. This strengthens M-107's odd-valuation statement by retaining the full weighted star profile. It is not a nonexistence theorem.

## 1. Definitions and statement

Let
\[
K_A=uvq_Bq_C,\qquad K_B=veq_Aq_C,\qquad K_C=ueq_Aq_B,
\]
and define the six positive integer normalized legs
\[
L_{AD}=AD/K_A,\quad L_{BC}=BC/K_A,\quad
L_{BD}=BD/K_B,\quad L_{AC}=AC/K_B,\quad
L_{CD}=CD/K_C,\quad L_{AB}=AB/K_C.
\]
Put
\[
\mathcal P=L_{AD}L_{BC}L_{BD}L_{AC}L_{CD}L_{AB},
\qquad N_{\rm odd}=\operatorname{oddpart}(\operatorname{sf}(ABCD/2)).
\]

Partition the prime divisors of \(N_{\rm odd}\) into two squarefree, coprime factors:
- \(N_1\): primes whose support among \(A,B,C,D\) is a singleton;
- \(N_2\): primes whose support is a two-vertex edge of the physical \(K_4\).

The six-atom support theorem guarantees that these are the only two possibilities, and \(N_{\rm odd}=N_1N_2\).

**Theorem (M-112, cubic/supersquare divisibility).** Every hypothetical primitive perfect cuboid with integral body diagonal satisfies
\[
\boxed{N_1^3N_2^5\mid\mathcal P.}
\tag{1}
\]
In particular,
\[
\boxed{N_{\rm odd}^3\mid\mathcal P,\qquad
N_2^2\mid \mathcal P/N_{\rm odd}^3.}
\tag{2}
\]
The second divisibility records extra multiplicity for every prime supported on a physical gcd atom. A singleton-support prime contributes at least the third power; an atom-support prime contributes at least the fifth power.

## 2. Exact prime-by-prime valuation formula

Fix an odd prime \(p\mid N_{\rm odd}\), and write
\[
(a,b,c,d)=(v_p(A),v_p(B),v_p(C),v_p(D)).
\]
The primitive six-atom support theorem says that exactly one or exactly two of these four entries are positive. Since \(p\mid\operatorname{sf}(ABCD/2)\),
\[
a+b+c+d\equiv1\pmod2.
\]

The exact matching-normalizer formulas give
\[
\begin{aligned}
v_p(L_{AD})&=\max(a+d-b-c,0),&
v_p(L_{BC})&=\max(b+c-a-d,0),\\
v_p(L_{BD})&=\max(b+d-a-c,0),&
v_p(L_{AC})&=\max(a+c-b-d,0),\\
v_p(L_{CD})&=\max(c+d-a-b,0),&
v_p(L_{AB})&=\max(a+b-c-d,0).
\end{aligned}
\tag{3}
\]
Thus \(v_p(\mathcal P)\) is the sum of these six nonnegative integers.

### Singleton support

If only one coordinate is positive, say it equals \(r\), then \(r\) is odd. Exactly the three legs incident to that vertex have valuation \(r\); the other three have valuation zero. Hence
\[
\boxed{v_p(\mathcal P)=3r\ge3.}
\tag{4}
\]

### Two-vertex support

If the support is an edge with positive endpoint valuations \(r,s\), then \(r+s\) is odd, so \(r\ne s\). Let \(r>s\). The weighted valuation-leader theorem gives the three positive normalized-leg valuations
\[
r+s,\qquad r-s,\qquad r-s,
\]
and the other three are zero. Consequently
\[
\boxed{v_p(\mathcal P)=(r+s)+2(r-s)=3r-s\ge5.}
\tag{5}
\]
The lower bound is sharp at the formal local pattern \((r,s)=(2,1)\). It is a local valuation pattern, not a claim that a global cuboid realizes it.

Equations (4) and (5) prove (1) prime by prime. Since \(N_1,N_2\) are coprime and squarefree, each prime in \(N_1\) occurs in \(\mathcal P\) to exponent at least three, and each prime in \(N_2\) to exponent at least five.

## 3. The residual squareclass refinement

For every \(p\mid N_1\), equation (4) gives
\[
v_p(\mathcal P/N_{\rm odd}^3)=3(r-1)\equiv0\pmod2,
\]
because \(r\) is odd.

For every \(p\mid N_2\), equation (5) gives
\[
v_p(\mathcal P/N_{\rm odd}^3)=3r-s-3\equiv0\pmod2,
\]
because \(r+s\) is odd. It is also at least two. Therefore the residual quotient has even valuation at every prime of \(N_{\rm odd}\), and at least two at every prime of \(N_2\). This proves the second assertion of (2).

Equivalently, after removing the forced cube \(N_{\rm odd}^3\), the remaining \(N_{\rm odd}\)-supported squareclass is trivial, with an additional forced square factor \(N_2^2\). No claim is made that the entire quotient \(\mathcal P/N_{\rm odd}^3\) is a square: primes outside \(N_{\rm odd}\) are uncontrolled.

## 4. Why this is stronger than M-107

M-107 records only
\[
v_p(\mathcal P)\equiv1\pmod2
\quad(p\mid N_{\rm odd}).
\]
The weighted star actually gives the exact exponent:
- singleton support: \(3r\), with \(r\) odd;
- atom support: \(3r-s\), with \(r>s>0\) and \(r+s\) odd.

The resulting universal divisibility \(N_1^3N_2^5\mid\mathcal P\) is strictly more informative than \(N_{\rm odd}\mid\mathcal P\). In particular, the physical atom/singleton distinction—previously used to locate the three-leg star—now determines a different forced exponent in the global product.

## 5. Crosslinks and research use

- \`VALUATION_LEADER_STAR_THEOREM_2026-12-10.md\` — branch-independent three-edge star.
- \`WEIGHTED_VALUATION_LEADER_STAR_RECONSTRUCTION_2026-12-10.md\` — exact sum/gap valuation profile used in (4)–(5).
- \`GLOBAL_STAR_DIVISOR_CONSTRAINT_2026-12-10.md\` — simultaneous endpoint-factor gcd identities.
- \`ODD_SIX_LEG_PRODUCT_PARITY_CONSTRAINT_2026-12-10.md\` — M-107, the parity-only scalar consequence.
- \`FIVE_ODD_PRIME_GLOBAL_BOUND_2026-12-10.md\` — M-110's conditional lower bound \(\omega(N_{\rm odd})\ge5\).

The useful next arithmetic question is whether the forced factors \(N_1^3N_2^5\) can be compared with an independent upper bound or an exact product identity for \(\mathcal P\). The present theorem alone supplies no such upper bound and does not contradict the existence of a cuboid.

## 6. Scope and evidence boundary

- The theorem applies to every odd prime dividing \(N=\operatorname{sf}(ABCD/2)\), without any rank-two Kummer or torsion-branch hypothesis.
- It includes singleton support at any of \(A,B,C,D\); the T-branch exclusion of D-only support is not used.
- It depends only on the primitive six-atom support theorem and the exact three matching-triangle normalizers.
- The proof is universal. The companion script is a bounded regression over admissible local valuation patterns, not a cuboid search or a proof of global realizability.
- It does not constrain \(p=2\), primes outside \(N_{\rm odd}\), or establish a global square for \(\mathcal P/N_{\rm odd}^3\).
- It is a necessary global constraint, not a nonexistence theorem. External priority for this precise exponent-refined packaging has not been exhaustively established.

## 7. Reproducibility

Run \`cubic_six_leg_divisibility_audit.py\`. The script enumerates singleton and two-vertex valuation supports with odd total valuation, checks the six normalized-leg formulas, and verifies the exact totals and divisibility exponents. Its finite range is a regression check only; equations (3)–(5) give the proof for arbitrary valuations.
