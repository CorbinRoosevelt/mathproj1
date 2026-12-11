# M-174 — the eighteen-triangle quotient completes the two-adic quarter-character code

**Date:** 2026-12-11  
**Type:** exact cross-theorem squareclass identity and false-positive audit.  
**Status:** hand-proved for every hypothetical primitive positive perfect cuboid with integral face and body diagonals. This is a necessary-condition synthesis, not a cuboid obstruction.

## 1. Question from scanning the early and late theorem families

The earlier derived-triangle and Gaussian-coordinate results and the later product-network results appear to measure different parts of the same two-adic data:

- **M-76:** the three half-angle parameters have product squareclass \([N]\), where \(N=\operatorname{sf}(ABCD/2)\); the strict gap between the two even-edge valuations is essential.
- **M-100:** the quarter-character classes satisfy
  \[
  ([W_A],[W_B],[W_C])=(c_2c_3,\;2c_1c_2,\;c_1c_3),
  \]
  with \(c_1=2^\epsilon[e q_A]\), \(c_2=[v q_C]\), \(c_3=[u q_B]\), and \(\epsilon=1\) exactly when \(v_2(B)<v_2(C)\). In particular \([W_AW_BW_C]=[2]\).
- **M-138:** the common physical atom content \(q_Bq_C\) has residue 5 modulo 8 exactly when the smaller even-edge valuation is 2; this is a stronger residue synchronization but does not determine the parity of the larger even-edge valuation.
- **M-173:** the quotient of the six normalized matching-leg product by the eighteen-object area/hypotenuse product has squareclass \([NP]\), where \(P=uveq_Aq_Bq_C\). Its odd-prime part reads the parity of the physical valuation leader.

This raises the question:

> **Question.** Does the 2-adic component of M-173's quotient supply the missing parity bit of the larger even-edge valuation, complementing M-100's quarter-character bit for the smaller even edge? Or does the apparent connection collapse because M-100's total quarter-character product is always \([2]\)?

**Answer:** the total-product comparison alone is a false positive, but the *individual* quarter-character coordinate together with the M-173 quotient gives an exact two-bit recovery of the parities of the smaller and larger even-edge valuations.

## 2. Exact 2-adic calculation for M-173

Write
\[
b=v_2(B),\qquad c=v_2(C),\qquad
m=\min(b,c),\qquad M=\max(b,c).
\]
For a primitive perfect cuboid, \(b,c\ge2\) and \(b\ne c\). Recall
\[
N=\operatorname{sf}(ABCD/2),\qquad
P=uveq_Aq_Bq_C.
\]
Since \(A,D,u,v,q_A,q_B,q_C\) are odd and \(e=\gcd(B,C)\), we have
\[
v_2(N)\equiv b+c-1\pmod2,\qquad
v_2(P)=v_2(e)=m.
\]
Therefore
\[
\begin{aligned}
v_2(NP)
&\equiv b+c-1+m\\
&=M+2m-1\\
&\equiv M-1\pmod2.
\end{aligned}
\]
M-173 proves
\[
\left[\frac{\mathcal L_6}{\Pi_{18}}\right]=[NP].
\]
Consequently the exact 2-adic component is
\[
\boxed{
v_2\!\left(\frac{\mathcal L_6}{\Pi_{18}}\right)
\equiv M-1\pmod2.
}
\tag{1}
\]
Equivalently, the rational squareclass of this quotient contains the factor 2 exactly when the *larger* of \(b,c\) is even.

This is an exact identity, not a numerical observation. Notice that the odd-prime valuation-leader statement in M-173 omitted this 2-adic component; (1) supplies it.

## 3. The quarter-character coordinate supplies the other bit

Let
\[
\epsilon=\mathbf 1_{b<c}.
\]
M-100 gives
\[
[W_C]=c_1c_3,
\qquad c_1=2^\epsilon[e q_A],
\qquad c_3=[u q_B].
\]
The factors \(q_A,u,q_B\) are odd, so
\[
\boxed{v_2(W_C)\equiv \epsilon+m\pmod2.}
\tag{2}
\]
Similarly M-100 gives
\[
v_2(W_B)\equiv1+\epsilon+m\pmod2,
\]
so \(W_B\) carries the same information as \(W_C\), shifted by the fixed factor 2. The product law \([W_AW_BW_C]=[2]\) by itself contains no endpoint-order information; it cancels the variable atom classes.

Combining (1) and (2), and using that \(\epsilon\) identifies which physical edge is the smaller one, gives
\[
\boxed{
m\equiv v_2(W_C)+\epsilon\pmod2,
\qquad
M\equiv
v_2\!\left(\frac{\mathcal L_6}{\Pi_{18}}\right)+1
\pmod2.
}
\tag{3}
\]
Thus the pair consisting of the M-100 quarter-character coordinate \([W_C]\) and the M-173 eighteen-network quotient determines the parity of *both* even-edge valuations, in their ordered (smaller/larger) roles.

The result is a two-bit coordinate completion:
- M-100 records the smaller-endpoint parity, with the known ordering correction \(\epsilon\).
- M-173 records the larger-endpoint parity, with the fixed shift by one.

No E1 square condition is used.

## 4. False-positive audit: the total quarter-character product is not enough

M-100's product identity is
\[
[W_AW_BW_C]=[2].
\]
It would be incorrect to identify this fixed class with the 2-adic part of M-173's quotient. By (1), the latter is \([2]\) if \(M\) is even and is the trivial 2-adic class if \(M\) is odd. The two possibilities are not distinguished by the fixed total product.

Nor does M-138 close this gap: its \(q_Bq_C\equiv5\pmod8\) criterion distinguishes \(m=2\) from \(m\ge3\), not the parity of \(M\). M-135 similarly distinguishes the gap \(|b-c|=2\) from a gap at least 3, but does not fix the parity of \(M\).

The apparent pattern is therefore **real only at the coordinate level**: the individual M-100 character and the M-173 quotient jointly recover the two endpoint parity bits. A claim that the quarter-character *product* alone determines the M-173 2-adic class is false.

## 5. Literature check and boundary

The targeted search looked for a published identity combining (i) the product of the six normalized matching legs, (ii) the product of the nine primitive areas and nine primitive hypotenuses, and (iii) the quarter-character classes of the three derived triangles to recover both even-edge valuation parities.

The inspected literature supplies adjacent ingredients, not this cross-network statement:

- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), records elementary segment divisibility and the condition that prime factors of the space diagonal are \(1\bmod4\); it does not state the normalized eighteen-triangle quotient or its two-adic interpretation. [Source](https://austms.org.au/wp-content/uploads/2025/02/Mar10-371.pdf). 
- Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, gives divisibility restrictions among the seven segment lengths, including powers of 2, but not the M-100/M-173 cross-coordinate recovery. [Source](https://math.colgate.edu/~integers/r3/r3.pdf).
- The AMRAL PC–PITC R19 package reports 18 stable two-adic valuation patterns and an exhaustive modulo-128 source scan for its selected Gaussian-source family. Its stated scope is a particular sieve/certification programme; the published summary does not state the quarter-character/eighteen-network identity derived here. [R19 summary](https://amral.evemisslab.com/en/research-packages/perfect-cuboid-pitc/Perfect_Cuboid_PITC_R19_20261121/).
- The standard primitive-Pythagorean residue facts used in M-138 and the half-angle congruent-number construction in M-76 are established ingredients, not claimed as new.

**No published answer to this exact cross-theorem question was found in this targeted search.** The answer above is a direct derivation from M-100 and M-173, with the two-adic atom valuation supplied by M-75. This is a candidate-new synthesis relative to the inspected sources, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search was completed.

## 6. Scope and dependencies

- M-76: common congruent-number class \([t_1t_2t_3]=[N]\) and the strict even-edge valuation gap.
- M-100: orientation-free quarter-character/legacy-Gaussian dictionary.
- M-135/M-138: two-adic residual and diagonal-atom synchronization.
- M-173: six-leg/eighteen-triangle quotient and odd-prime valuation-leader interpretation.
- M-75: pairwise-coprime physical atoms and \(e=\gcd(B,C)\).

The theorem is conditional only on a hypothetical primitive positive perfect cuboid with integral face and body diagonals. It does not prove E1, construct a cuboid, or prove nonexistence. It is a cross-coordinate necessary identity and a precise correction to the tempting total-product inference.

\(\square\)
