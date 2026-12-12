# M-176 — balanced-prime cross-energy visibility despite E1-root blindness

**Date:** 2026-12-11  
**Type:** cross-theorem synthesis of M-164 and M-171; exact prime-local squareclass criterion.  
**Status:** hand-proved conditional local theorem for any hypothetical primitive positive perfect cuboid realizing the stated balanced master-tuple prime. It is not a construction, an exclusion, or a new independent global obstruction.

## 1. The pattern and question

The early six-leg/E1 analysis and the later 81-entry area–hypotenuse energy appear to give contradictory signals for a balanced ordinary-edge prime:

- M-164 says that a balanced prime (pmid v,x_E) is absent from both E1 Brahmagupta roots (r_+,r_-), while its full valuation is routed into exactly one secondary Euclid factor (r'-s') or (r'+s').
- M-171 says that the same overlap contributes an extra factor to the 81-entry cross-gcd energy. Its correction is not automatically a square.

This raises the question:

> **Does the E1-root blindness of a balanced prime force its contribution to the 81-entry area–hypotenuse cross-energy to be a square, or can the cross-energy detect a prime that neither E1 root sees?**

**Answer:** the cross-energy can detect it. Its correction is odd precisely when the normalized face-hypotenuse valuation (alpha) is odd and (alphale 2c), where (c) is the valuation in the ordinary physical gcd atom. Thus E1-root blindness and cross-energy squareclass blindness are different properties.

## 2. Hypotheses and local coordinates

Take an odd prime (p) in the balanced master-tuple stratum of M-164:
[
pmid U_2W_1,qquad p
mid U_1V_1V_2.
]
Write
[
c=v_p(v)=v_p(A)=v_p(B)>0,qquad
alpha=v_p(x_E)>0,
]
where (v=gcd(A,B)) and (x_E=E/(vq_C)).

M-164 gives
[
v_p(C)=v_p(D)=0,quad p
mid N_{m odd},quad
v_p(x_F)=v_p(x_G)=0.
]
The nine primitive hypotenuse valuations are
[
(0,0,alpha,0,0,0,alpha,alpha,0)
]
in the order ((F_A,F_B,F_C,H_A,H_B,H_C,h_A,h_B,h_C)). The six normalized matching-leg valuations are
[
(0,0,0,0,0,2c).
]
The E1 roots satisfy
[
p
mid r_+r_-,
]
whereas exactly one of (r'-s') and (r'+s') has valuation (c).

M-171 supplies the nine-area valuation vector
[
(0,c,c,c,c,c+alpha,0,0,2c).
]

## 3. Exact cross-energy contribution

Let
[
mathscr C=prod_{Uinmathcal A_9}prod_{Kinmathcal H_9}gcd(U,K)
]
be the 81-entry area–hypotenuse cross-gcd product. Exactly three hypotenuse columns are (p)-divisible, each to exponent (alpha). Each such column pairs with the area vector above, so
[
egin{aligned}
v_p(mathscr C)
&=3left(4min(c,alpha)+alpha+min(2c,alpha)ight)\
&=12min(c,alpha)+3alpha+3min(2c,alpha).
end{aligned}
]
The uncorrected M-143 baseline contributes (3alpha). Therefore the M-171 balanced correction has exponent
[
oxed{eta_p=12min(c,alpha)+3min(2c,alpha).}
]
Modulo two,
[
oxed{eta_pequivmin(2c,alpha)pmod2.}
]
Since (2c) is even, this gives the exact criterion
[
oxed{pmidoperatorname{sf}(mathcal B)
iff alpha	ext{ is odd and }alphale2c.}
]
Here (mathcal B) is M-171's product of balanced-prime correction factors.

Thus three distinct channels coexist:
1. the six-leg product sees exponent (2c), hence has even (p)-valuation;
2. neither E1 root sees (p), but one secondary Euclid factor sees exponent (c);
3. the 81-entry cross-energy correction sees (p) in its squareclass exactly when (alpha) is odd and at most (2c).

The criterion depends on the size of (alpha) relative to (2c), not on the sign (eta) selecting (r'-s') versus (r'+s').

## 4. Check on the known Euler-brick local model

M-153's Euler brick ((A,B,C)=(85,720,132)) has (p=5) and (c=alpha=1). The formulas give
[
v_5(mathscr C)=12+3+3=18,qquad eta_5=12+3=15.
]
So the uncorrected baseline exponent is (3), and the missing correction exponent is (15), which is odd. This verifies that the local profile can produce a nontrivial correction squareclass in an Euler brick.

This example is **not** a perfect cuboid: its body diagonal is not integral. It does not establish global realizability of the balanced prime in a hypothetical perfect cuboid.

## 5. Literature check

A targeted search for a published perfect-cuboid result combining (i) an ordinary-edge gcd prime shared with its normalized face hypotenuse, (ii) invisibility in the two E1 square roots, and (iii) the 81-entry area–hypotenuse gcd-energy correction found no equivalent statement.

The inspected literature gives adjacent ingredients:
- Peschmann, *Exponent-one blockers and a Mordell–Weil construction of Euler bricks*, arXiv:2605.00573, develops the master-tuple and simultaneous-square framework, but the inspected material does not give this balanced-prime/cross-energy squareclass criterion. https://arxiv.org/abs/2605.00573
- Korec, *Lower bounds for perfect rational cuboids*, Mathematica Slovaca 42 (1992), 565–582, develops body-diagonal prime restrictions, not the normalized 81-entry cross-energy. https://dml.cz/handle/10338.dmlcz/132903
- Roberts, *Some Constraints on the Existence of a Perfect Cuboid* (2010), and Plick, *A New Constraint on Perfect Cuboids* (2017), give divisibility constraints on the seven physical segment lengths, not the E1-root/cross-energy comparison. https://www.austms.org.au/wp-content/uploads/Gazette/2010/Mar10/TechPaperRoberts.pdf and https://math.colgate.edu/~integers/r3/r3.pdf
- Leech, *A Remark on Rational Cuboids* (1981), treats rational-cuboid constructions and simultaneous quadratic conditions, not this normalized cross-gcd statistic. https://doi.org/10.4153/CMB-1981-058-1

**Literature result:** no answer to this exact cross-network question was found in the targeted sources. The answer above is derived from the local valuation profiles already proved in M-164 and M-171. This is a candidate-new synthesis relative to the inspected corpus, not an absolute priority claim; no exhaustive MathSciNet/zbMATH, dissertation, or multilingual search was completed.

## 6. Dependencies and limits

- M-164: balanced-prime support, six-leg valuation, E1-root blindness, and secondary Euclid sign allocation.
- M-171: corrected 81-entry cross-gcd product and the balanced correction factor.
- M-153/M-154: local balanced-overlap model and local square compatibility.

The result is a prime-local crosswalk under the stated balanced master-tuple hypothesis and a hypothetical global cuboid. It does not prove that any such prime occurs in a genuine perfect cuboid, that the global correction (mathcal B) is nonsquare, that the E1 roots exist for an actual tuple, or that a perfect cuboid exists or does not exist.
