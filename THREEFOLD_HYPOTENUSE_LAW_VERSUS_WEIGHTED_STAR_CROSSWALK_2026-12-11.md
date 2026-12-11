# M-169 — the nine-hypotenuse threefold law is not the weighted K4-star sum

**Date:** 2026-12-11  
**Type:** cross-theorem question, exact prime-local answer, and literature audit.  
**Scope:** every hypothetical primitive positive perfect cuboid with integral face and body diagonals. This note is an explanatory crosswalk, not an independent existence or nonexistence theorem.

## 1. Question from the theorem sequence

The early M-83 valuation-leader theorem says that each odd prime in the physical squarefree support selects one of four weight-three stars in the physical (K_4). Its weighted refinement gives the three positive normalized matching-leg valuations. Much later, M-139 proves the striking identity
[
\sum_{K\in\mathcal H_9}v_p(K)=3\max_{K\in\mathcal H_9}v_p(K)
\]
for every prime, and hence
[
\prod_{K\in\mathcal H_9}K=\operatorname{lcm}(\mathcal H_9)^3.
]

**Question.** Is M-139's factor of three simply the weighted version of the weight-three star from M-83, or is it a different conservation law? What exactly survives when one passes from the six normalized matching legs to the nine primitive hypotenuses?

The distinction matters: a support star has three occupied coordinates, but their valuations need not be equal.

## 2. Answer: same physical support input, different valuation law

Let an odd prime (p\mid N=\operatorname{sf}(ABCD/2)) have unique valuation leader (X\) among (A,B,C,D). M-83 says the three positive normalized matching-leg valuations lie on the three edges incident to (X).

For singleton support at (X), the weighted star profile is
[
(r,r,r),\qquad \text{sum}=3r=3\max.
]
For a two-vertex physical atom with endpoint valuations (r,s>0), the weighted star profile is
[
(r+s,\ |r-s|,\ |r-s|),
\]
with the sum-leg on the physical atom edge and the two gap-legs on the other star edges. Since the support parity makes (r\ne s), and both endpoints are positive,
[
(r+s)+2|r-s|<3(r+s).
]
Thus the M-83 weighted-star sum is **not** generally three times its maximum. The weight-three statement in M-83 is a support-count statement; its weighted refinement is a sum/gap reconstruction statement, not a threefold valuation-conservation identity.

M-139's identity is a different consequence of the same physical support classification after changing the observed objects from normalized matching legs to the nine primitive triangle hypotenuses.

## 3. Why the hypotenuse network has the exact factor three

Use M-139 notation
[
F_A=q_Ax_G,\
F_B=q_Bx_F,\
F_C=q_Cx_E,\
H_A=D/q_A,\
H_B=D/q_B,\
H_C=D/q_C,\
h_A=x_Ex_F,\
h_B=x_Ex_G,\
h_C=x_Fx_G,
]
where (Z=x_Ex_Fx_G), (Q=q_Aq_Bq_C\mid D), and \(\gcd(D,Z)=1\).

There are two disjoint prime regimes.

### 3.1 A prime on the (Z)-side

Put
[
\alpha=v_p(x_E),\quad\beta=v_p(x_F),\quad\gamma=v_p(x_G).
]
At least one of these is zero because \(\gcd(x_E,x_F,x_G)=1\). Each coordinate exponent is counted exactly three times in the nine hypotenuses: once in its corresponding face hypotenuse and twice in the two matching hypotenuses containing it. Therefore
[
\sum_{K\in\mathcal H_9}v_p(K)=3(\alpha+\beta+\gamma)=3v_p(Z).
]
If one coordinate is positive, the maximum is that coordinate. If two are positive, say \(\alpha,\beta>0\), the positive valuation profile is
[
(\alpha,\beta,\alpha+\beta,\alpha,\beta),
]
whose maximum is \(\alpha+\beta=v_p(Z)\). This proves the threefold law on the (Z)-side.

### 3.2 A prime on the (D)-side

Write \(d=v_p(D)\). For singleton-(D) support, the three body hypotenuses each have valuation (d), so the sum is (3d).

For support on a diagonal atom (XD), write \(x=v_p(X)\), with \(x\ne d\). The four possible positive entries in the nine-hypotenuse family have the following profiles:
- if \(x>d\): \((d,d,d)\);
- if \(d>x\): \((x,d-x,d,d)\).

In the second case the sum is
[
x+(d-x)+d+d=3d,
]
and the maximum is (d). Thus the threefold law holds on every (D)-support stratum as well.

This is the exact mechanism: on the (Z)-side it is the threefold coordinate incidence (one face occurrence plus two matching occurrences); on the (D)-side it is the body/face absorption split (x+(d-x)=d), together with the two untouched body hypotenuses. It is not obtained by summing the three weighted M-83 star legs.

## 4. The area network is a decisive negative control

M-158 gives, for a (D)-leading diagonal atom (XD), with \(d=v_p(D)>a=v_p(X)>0\), the nine-area valuation vector (up to the symmetric ordering)
[
(a,a,0,0,0,0,a+d,d-a,d-a).
]
Its sum and maximum are
[
a+3d,\qquad a+d,
]
so
[
\sum_{U\in\mathcal A_9}v_p(U)
=3\max_{U\in\mathcal A_9}v_p(U)-2a.
]
The exact defect (2a) shows that the threefold law is not a generic property of a nine-object cuboid network or of the physical (K_4) star. It depends on the particular multiplicative formulas for the hypotenuses. M-142's area-product squareclass law, not a cube-LCM law, is the correct area-side global invariant.

## 5. Crosswalk with the earlier Kummer and atom theorems

The dependency chain is:
- M-75/M-83: pairwise-coprime physical atoms and the unique valuation-leader star;
- M-23–M-38/M-78: in the specified all-odd rank-two Kummer-(T) branch, the same leader selects the nonunit half-angle index, with torsion sign requiring additional local data;
- M-92: the six normalized matching-leg product has odd valuation at each (p\mid N\), with local exponent (3r) for singleton support and (3r-s) for a two-vertex atom with leader valuation (r) and other endpoint valuation (s);
- M-139/M-140: after passing to the nine hypotenuses, the valuation sum becomes exactly three times the maximum for every prime, and the full higher-gcd spectrum follows.

The M-92 scalar is a useful warning against conflating the layers: its two-vertex exponent (3r-s) is generally not (3r), just as the weighted-star sum is not three times its maximum. The exact cube-LCM law appears only after the nine-hypotenuse reorganization.

M-159 then combines the area product and the three-fold hypotenuse gcd energy with the six-atom product (P=uveQ):
[
P\,\Pi_{\mathcal A}\,\mathfrak G_3(\mathcal H_9)
=2(DEFG\,W\,R^4\Delta)^2.
]
That identity is a further cross-network squareclass synthesis; it does not make the area valuations obey the hypotenuse threefold law.

## 6. Literature audit

I searched for the exact threefold valuation identity, its equivalent cube-of-the-LCM formulation, and a published identification with a valuation-leader star or weighted matching-triangle profile.

The inspected literature gives adjacent inputs, not this nine-object identity:
- Korec, *Lower bounds for perfect rational cuboids* (1992), develops prime-power restrictions on the body diagonal and the classical fact that its prime divisors are (1\pmod4). The inspected sections do not state the nine-hypotenuse valuation-sum identity.
- Roberts, *Some constraints on the existence of a perfect cuboid* (2010), proves segment divisibility restrictions and the (1\pmod4) body-diagonal prime condition; it does not use the nine primitive triangle hypotenuse family.
- Plick, *A New Constraint on Perfect Cuboids* (2017), proves modular restrictions among the seven physical segment lengths, including a strengthened 5-adic condition; it does not state the weighted-star / nine-hypotenuse crosswalk.
- Colman, *A Perfect Cuboid in Gaussian Integers* (1992), supplies Gaussian-integer parametrization background, not the nine-hypotenuse valuation conservation law.
- The recent AMRAL common-hypotenuse/body-diagonal work studies body-diagonal prime support and factorization cases, but the inspected paper does not state the nine-hypotenuse cube-LCM identity or identify it with the M-83 weighted star.

**Literature conclusion:** no equivalent published statement was located in the inspected sources. The local formulas in this note are deductions from the repository's M-83 and M-139 theorems; no novelty is claimed for the classical physical support or Pythagorean parametrizations. The candidate contribution is the explicit distinction between (i) weight-three support, (ii) weighted sum/gap data, and (iii) the separate nine-hypotenuse threefold valuation conservation law. This is a targeted literature assessment, not an absolute priority certificate.

Sources:
- Korec (1992): https://dml.cz/bitstream/handle/10338.dmlcz/132903/MathSlov_42-1992-5_4.pdf
- Roberts (2010): https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf
- Plick (2017): https://math.colgate.edu/~integers/r3/r3.pdf
- Colman (1992): https://www.fq.math.ca/Scanned/32-3/colman.pdf
- AMRAL (2026): https://amral.evemisslab.com/en/perfect-cuboid/papers/body-diagonal-factorization/

## 7. Status and limitations

- The valuation profiles and the separation from the M-83 weighted-star sum are exact hand deductions under the stated hypothetical-cuboid hypotheses.
- The literature result is negative only relative to the inspected sources and targeted searches.
- The area-side failure is conditional on a (D)-leading diagonal prime; no assertion is made that every hypothetical cuboid has such a prime.
- This does not prove E1, force any residual content to be a square, construct a perfect cuboid, or prove nonexistence.
