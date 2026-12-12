# Three-network valuation fingerprint at balanced ordinary-edge primes

**Date:** 2026-12-11  
**Type:** exact cross-theorem synthesis and independence audit.  
**Status:** hand proof conditional on a hypothetical primitive positive perfect cuboid with integral face and body diagonals. It records a genuine third local parity observable, not a global obstruction and not evidence that the balanced stratum is globally realized.

## 1. The branch-wide pattern and question

This scan deliberately crosses early physical-atom results with the later aggregate triangle networks, rather than restricting attention to the latest M-numbers.

- M-75 classifies the six pairwise-coprime physical gcd atoms and their prime supports.
- M-153/M-154 isolate a balanced ordinary-edge prime: for example (p\mid v,x_E), with (c=v_p(v)>0) and \(\alpha=v_p(x_E)>0\). M-154 shows that the simultaneous Master and space-diagonal square radicands are locally soluble at such a prime.
- M-171 repairs the 81-entry area–hypotenuse gcd energy by a balanced-overlap factor.
- M-172 gives the eighteen-object area/hypotenuse product.
- M-175 gives a six-leg/area-product quotient squareclass.

These are three different aggregate observations of the same local profile. The question is:

> **Do the M-171, M-172, and M-175 aggregate invariants together contain a local parity bit not determined by the two endpoint valuations modulo two?**

**Answer: yes.** The M-171 correction contributes a third, nonlinear threshold character. It is not a function of the two endpoint parities. This is a genuine local-information pattern, but it does not by itself rule out the balanced stratum globally.

## 2. Local profile and the three aggregate observables

It is enough to treat (p\mid v,x_E); the cases (p\mid u,x_F) and (p\mid e,x_G) follow by permuting the edges. Write
\[
c=v_p(v)>0,\qquad \alpha=v_p(x_E)>0.
\]
M-171's balanced-prime calculation gives the nine area valuations
\[
\mathbf a_p=(0,c,c,c,c,c+\alpha,0,0,2c)
\]
and the nine hypotenuse valuations, in its ordering,
\[
\mathbf h_p=(0,0,\alpha,0,0,0,\alpha,\alpha,0).
\]

Let
\[
\Pi_A=\prod_{U\in\mathcal A_9}U,\quad
\Pi_H=\prod_{K\in\mathcal H_9}K,\quad
\Pi_{18}=\Pi_A\Pi_H,
\]
and let \(\mathcal B\) be the M-171 balanced correction factor. Let \(\mathcal L_6\) be the product of the six normalized matching-triangle legs.

The three observations are:

**(a) Eighteen-object product (M-172 aggregate).** Summing the nine area valuations gives (7c+\alpha); summing the nine hypotenuse valuations gives (3\alpha). Thus
\[
\boxed{v_p(\Pi_{18})=7c+4\alpha,\qquad
v_p(\Pi_{18})\equiv c\pmod2.}
\tag{1}
\]
This is the balanced-stratum extension of the M-172 product identity, obtained directly from M-171's local vectors. The balanced prime is outside (N_{\rm odd}), so (1) is not an application of M-172's stated (p\mid N_{\rm odd}) valuation clause.

**(b) Six-leg/area quotient (M-175).** At this balanced prime (p\nmid N_{\rm odd}D), while (v_p(P)=c) and (v_p(Z)=\alpha). M-175's identity
\[
\left[\frac{\mathcal L_6}{\Pi_A}\right]=[N P D Z]
\]
therefore gives
\[
\boxed{v_p(\mathcal L_6/\Pi_A)\equiv c+\alpha\pmod2.}
\tag{2}
\]

**(c) Corrected 81-entry cross-gcd energy (M-171).** Its local exponent is
\[
v_p(\mathscr C)=12\min(c,\alpha)+3\alpha+3\min(2c,\alpha).
\]
The old M-143 contribution is (3\alpha), so the correction factor itself satisfies
\[
\boxed{v_p(\mathcal B)
=12\min(c,\alpha)+3\min(2c,\alpha)
\equiv\min(2c,\alpha)\pmod2.}
\tag{3}
\]

Consequently the three parity observations are exactly
\[
\boxed{
\left(
v_p(\Pi_{18}),v_p(\mathcal L_6/\Pi_A),v_p(\mathcal B)
\right)
\equiv
\left(c,\ c+\alpha,\ \min(2c,\alpha)\right)
\pmod2.}
\tag{4}
\]

## 3. The third bit is not determined by the first two

The first two coordinates of (4) recover only
\[
c\pmod2,\qquad \alpha\pmod2.
\]
The third coordinate is not a function of those two bits. For example:
\[
(c,\alpha)=(1,1)\quad\Longrightarrow\quad
(c,c+\alpha,\min(2c,\alpha))\equiv(1,0,1),
\]
whereas
\[
(c,\alpha)=(1,3)\quad\Longrightarrow\quad
(c,c+\alpha,\min(2c,\alpha))\equiv(1,0,0).
\]
The endpoint parities agree in these two profiles, but the M-171 correction parity differs.

More explicitly, the third bit is
\[
\min(2c,\alpha)\equiv1\pmod2
\quad\Longleftrightarrow\quad
\alpha\text{ is odd and }\alpha\le 2c.
\tag{5}
\]
Thus it detects an odd normalized-face-hypotenuse valuation lying below the twice-atom threshold. It is a threshold/capped-valuation character, not another linear function of the endpoint parity vector.

This is the unaccounted-for cross-network pattern found by the scan: M-172 and M-175 see the two endpoint parities, while M-171's correction retains an additional threshold bit.

## 4. Compatibility with the local square conditions

M-154 treats the corresponding master-tuple configuration
\[
p\mid U_2W_1,\qquad p\nmid U_1V_1V_2,
\]
with (c=v_p(U_2)>0) and (\alpha=v_p(W_1)>0). It proves that both simultaneous radicands
\[
(U_1V_2)^2+(V_1U_2)^2,\qquad
(U_1V_2)^2+(W_1U_2)^2
\]
are units and squares in \(\mathbb Z_p\), for every such positive pair of valuations. Hence the third bit in (5) is not immediately forced to vanish by the two local square conditions. This is consistent with M-154's exact signed-root congruence; no global integral roots or perfect cuboid are produced by that local statement.

The two sample valuation pairs above are algebraically distinct inputs to the fingerprint. They are not claimed to be globally realized by a perfect cuboid. The conclusion is an information-content statement about the local formulas, not a global existence assertion.

## 5. Literature search and answer

A targeted search asked for the combined prime-local invariant involving (i) products of primitive triangle areas and hypotenuses, (ii) the six normalized matching legs, and (iii) the corrected area–hypotenuse gcd energy at an ordinary-edge/normalized-face-hypotenuse overlap.

No published answer or equivalent three-network fingerprint was located. The inspected literature supplies adjacent cuboid and prime-support constraints, but not this normalized aggregate comparison:

- Korec, *Lower Bounds for Perfect Rational Cuboids*, *Mathematica Slovaca* 42 (1992), 565–582, proves body-diagonal restrictions, including exclusion of prime-power and two-prime body diagonals. https://dml.cz/handle/10338.dmlcz/132903
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), develops congruence and segment-divisibility restrictions, including the (1\bmod4) condition on body-diagonal prime factors. https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Plick, *A New Constraint on Perfect Cuboids*, *Integers* 17 (2017), A3, gives a modulo-125 divisibility alternative among the seven segment lengths. https://math.colgate.edu/~integers/r3/r3.pdf
- Leech, *A Remark on Rational Cuboids*, *Canadian Mathematical Bulletin* 24 (1981), 377–378, uses simultaneous quadratic conditions for rational-cuboid constructions. https://doi.org/10.4153/CMB-1981-058-1
- The recent AMRAL common-hypotenuse programme studies body-diagonal prime support and bounded searches, not this eighteen-object/81-entry local valuation fingerprint. https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

The literature conclusion is deliberately narrow: no equivalent statement was found in this targeted search. This is not an exhaustive MathSciNet/zbMATH or multilingual priority search. The arithmetic answer (4)–(5) is derived directly from M-171 and M-175's exact identities and local profiles.

## 6. Disposition: real pattern, limited consequence

- **Real and proved:** the three aggregate parities satisfy (4) on every balanced prime in the stated hypothetical-cuboid setting.
- **Genuinely additional local information:** the M-171 correction parity is not determined by the two endpoint parities; (1,1) and (1,3) witness the algebraic independence.
- **Locally compatible:** M-154 supplies no one-prime square obstruction to the balanced profile.
- **Not established:** global realization of either sample profile on a perfect cuboid; a global relation forcing the third bit to vanish; E1; or perfect-cuboid nonexistence.

The next arithmetic target is now precise: determine whether the global Master-Hit/E1 equations or the shared Gaussian face/body gluing force
\[
\prod_{p\in\mathcal P_{\rm bal},\ \alpha_p\text{ odd},\ \alpha_p\le2c_p}p
\]
to be a square (equivalently, whether its prime support is empty). M-171 shows this is exactly the odd squarefree support of the balanced correction \(\mathcal B\); M-172 and M-175 alone cannot see it.
