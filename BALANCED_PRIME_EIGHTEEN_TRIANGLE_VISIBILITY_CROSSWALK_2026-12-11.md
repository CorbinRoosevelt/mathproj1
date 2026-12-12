# M-177 — balanced-prime visibility in the eighteen-triangle aggregate

**Date:** 2026-12-11  
**Type:** cross-era synthesis of M-164, M-171, M-172, and M-176.  
**Status:** exact hand-proved prime-local theorem conditional on a hypothetical primitive perfect cuboid realizing the balanced master-tuple prime. This is a new cross-channel accounting identity relative to the inspected repository and targeted literature, not a new global obstruction, a construction, or a proof of E1.

## 1. The pattern and question

M-176 identifies a balanced ordinary-edge prime that is invisible in two prominent early channels:
- its valuation in the product of the six normalized matching legs is \(2c\), hence even;
- it divides neither E1 Brahmagupta root \(r_+,r_-\).

But M-176 also shows that the same prime can be visible in the later 81-entry area–hypotenuse gcd energy. M-172 supplies another later aggregate, the product \(\Pi_{18}\) of all nine primitive triangle areas and all nine primitive triangle hypotenuses. Its prime-local valuation table was stated only for primes in \(N_{\rm odd}\), whereas the balanced primes of M-164 lie outside \(N_{\rm odd}\).

This suggests the cross-era question:

> **Question.** For a balanced prime \(p\mid v,x_E\) outside \(N_{\rm odd}\), does the eighteen-triangle aggregate remain blind like the six matching legs and the E1 roots, or does it detect the prime? If it detects it, is that signal the same as the 81-entry cross-energy correction?

**Answer:** it detects \(p\) exactly when \(c=v_p(v)\) is odd, independently of \(\alpha=v_p(x_E)\). This is generally a different parity test from the 81-entry correction, which detects \(p\) exactly when \(\alpha\) is odd and \(\alpha\le 2c\).

## 2. Balanced-prime hypotheses and known local data

Assume the M-164 balanced stratum for an odd prime \(p\):
\[
p\mid v,x_E,\qquad
c=v_p(v)=v_p(A)=v_p(B)>0,\qquad
\alpha=v_p(x_E)>0.
\]
Then
\[
v_p(C)=v_p(D)=0,\quad
p\nmid N_{\rm odd},\quad
v_p(x_F)=v_p(x_G)=0,
\]
and \(q_A,q_B,q_C\) are \(p\)-units. Since
\[
E=vq_Cx_E,\qquad Z=x_Ex_Fx_G,
\]
we have
\[
v_p(E)=c+\alpha,\quad v_p(F)=v_p(G)=0,\quad v_p(Z)=\alpha.
\]
M-164/M-176 further give:
\[
v_p(\text{six-leg product})=2c,\qquad p\nmid r_+r_-,
\]
and exactly one of the secondary Euclid factors \(r'-s'\), \(r'+s'\) has valuation \(c\).

## 3. The eighteen-triangle signal

M-172 proves the exact global identity
\[
\Pi_{18}=2EFGZ\,(D^2ZW)^2,
\]
where \(W\) is an integer. This identity is global and does not require \(p\mid N_{\rm odd}\); only M-172's separate support-stratified valuation table has that restriction.

Taking \(p\)-adic valuations and using the balanced data,
\[
\begin{aligned}
v_p(\Pi_{18})
&=v_p(EFGZ)+2v_p(D^2ZW)\\
&=(c+\alpha+0+\alpha)+2(0+\alpha+v_p(W))\\
&=\boxed{c+4\alpha+2v_p(W)}.
\end{aligned}
\]
Consequently
\[
\boxed{v_p(\Pi_{18})\equiv c\pmod2.}
\]
Thus the eighteen-triangle squareclass detects this balanced prime precisely when \(c\) is odd, with no condition on \(\alpha\).

## 4. Comparison with the other channels

M-176 gives the 81-entry cross-energy correction exponent
\[
\beta_p=12\min(c,\alpha)+3\min(2c,\alpha),
\]
so
\[
\boxed{\beta_p\equiv\min(2c,\alpha)\pmod2.}
\]
The complete local comparison is therefore:

| Channel | \(p\)-valuation parity |
|---|---:|
| Six normalized matching-leg product | \(0\) |
| Either E1 Brahmagupta root \(r_+,r_-\) | \(0\) (prime absent) |
| Selected secondary Euclid factor \(r'-s'\) or \(r'+s'\) | \(c\) |
| Eighteen-triangle aggregate \(\Pi_{18}\) | \(c\) |
| 81-entry area–hypotenuse cross-energy correction | \(\min(2c,\alpha)\) |

The two later aggregate statistics are not the same local character. For example, at the abstract valuation level:
- if \(c\) is odd and \(\alpha\) is even, \(\Pi_{18}\) detects \(p\) but the correction does not;
- if \(c\) is even and \(\alpha\) is odd with \(\alpha\le2c\), the correction detects \(p\) but \(\Pi_{18}\) does not.

These are implications about the displayed parity formulas, not assertions that every pair \((c,\alpha)\) is globally realizable by a perfect cuboid.

The M-153 Euler-brick local model \((A,B,C)=(85,720,132)\), \(p=5\), \(c=\alpha=1\), gives both parities odd. It is an Euler brick, not a perfect cuboid, and is only a local consistency check.


## 4A. A sharper bridge: the area normalizer has exactly three atom copies

**Question.** Does the sign-selected secondary Euclid factor from M-156 account for the same balanced-prime parity that appears in the M-172 area normalizer, and can the multiplicity be determined exactly?

**Answer.** Yes: the secondary factor has valuation \(c\), while the area normalizer has valuation exactly \(3c\). Their valuations therefore have the same parity, with a precise factor-of-three magnitude relation.

The preceding parity calculation can be sharpened by bringing in the **individual** area and hypotenuse valuation vectors, rather than only the eighteen-object product.

M-171 gives the nine primitive-area valuations at this balanced prime as
\[
(0,c,c,c,c,c+\alpha,0,0,2c),
\]
whose sum is \(7c+\alpha\). M-176 gives the nine primitive-hypotenuse valuations
\[
(0,0,\alpha,0,0,0,\alpha,\alpha,0),
\]
whose sum is \(3\alpha\). Hence
\[
v_p(\Pi_{18})=7c+4\alpha.
\tag{5}
\]
Comparing (5) with the exact M-172 factorization
\[
v_p(\Pi_{18})=c+4\alpha+2v_p(W)
\]
forces the stronger identity
\[
\boxed{v_p(W)=3c.}
\tag{6}
\]
Thus the M-172 area normalizer \(W\) absorbs exactly three copies of the balanced physical-atom valuation. M-156, independently, says that exactly one of \(r'-s'\) and \(r'+s'\) has valuation exactly \(c\). If \(r_\eta\) denotes that sign-selected factor, then
\[
\boxed{v_p(W)=3v_p(r_\eta),\qquad
v_p(\Pi_{18})\equiv v_p(r_\eta)\equiv c\pmod2.}
\tag{7}
\]
This is an equality of valuation magnitudes/parities, not an equality of the integers or of their full \(p\)-adic unit squareclasses.

The comparison is now more informative than “both later aggregates see the prime”:
- the secondary Euclid factor carries one copy, valuation \(c\);
- the area normalizer \(W\) carries three copies, valuation \(3c\);
- the full eighteen-object product has valuation \(7c+4\alpha\), with the same parity \(c\);
- the 81-entry correction has parity \(\min(2c,\alpha)\), a genuinely different statistic.

The new statement is a direct cross-theorem consequence of M-156, M-171, M-172, and M-176. It is not a new independent M-claim; it sharpens M-177's explanation of where the eighteen-object parity is stored.

## 5. Proof status and limits

The proof is the valuation calculation in §3, using the exact M-172 identity and the balanced local coordinates already established in M-164/M-176. No new existence or nonexistence statement is used.

In particular:
- \(p\nmid N_{\rm odd}\) does **not** imply that \(p\) is invisible to every aggregate built from the nine primitive areas and nine primitive hypotenuses.
- The eighteen-object product sees the balanced prime through \(EFGZ\), even though the six-leg product and the two E1 roots do not.
- The 81-entry correction has a different threshold character and can supply a second, independent-looking parity measurement.
- This does not show that either global aggregate is nonsquare, that a balanced prime occurs in a genuine perfect cuboid, or that E1 or perfect-cuboid nonexistence follows.

## 6. Literature check

A targeted search for a published statement comparing balanced ordinary-edge/normalized-face-hypotenuse primes with (i) E1-root divisibility, (ii) the eighteen primitive triangle area–hypotenuse product, and (iii) the 81-entry gcd energy did not locate an equivalent result.

The inspected literature gives adjacent but different constraints:
- Plick, *A New Constraint on Perfect Cuboids*, **Integers** 17 (2017), A3, gives divisibility constraints on the seven physical segment lengths, not this normalized aggregate comparison: https://math.colgate.edu/~integers/r3/r3.pdf.
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), treats congruence and prime-divisibility restrictions on the segment lengths: https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf.
- Korec, *Lower Bounds for Perfect Rational Cuboids*, **Mathematica Slovaca** 42 (1992), 565–582, gives body-diagonal prime restrictions: https://dml.cz/handle/10338.dmlcz/132903.
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), develops Gaussian-integer parametrization, not the eighteen-object or 81-entry gcd-energy statistics: https://www.fq.math.ca/Scanned/32-3/colman.pdf.

**Literature result:** no answer to this exact cross-network question was found in the targeted search. The answer is derived here from the repository's exact identities. This is a candidate-new explanatory crosswalk relative to the inspected sources, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search was completed.

## 7. Dependencies

- M-156: sign-selected secondary Euclid factor and its exact valuation c.
- M-164: balanced-prime physical support, six-leg valuation, E1-root blindness, and secondary Euclid allocation.
- M-171: corrected 81-entry area–hypotenuse gcd-energy formula.
- M-172: exact eighteen-triangle product identity.
- M-176: balanced-prime cross-energy visibility criterion.
