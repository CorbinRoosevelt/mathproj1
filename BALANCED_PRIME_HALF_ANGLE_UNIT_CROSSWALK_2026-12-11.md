# Balanced ordinary-edge primes are units in all three half-angle coordinates

**Date:** 2026-12-11  
**Type:** exact cross-era crosswalk; no new M-number.  
**Scope:** the balanced ordinary-edge local stratum of M-153/M-154/M-164, viewed through the three derived-triangle half-angle coordinates of M-13/M-76. The conclusion is conditional on the balanced-prime hypotheses and a hypothetical perfect cuboid.

## 1. The question

The early congruent-number construction attaches three rational half-angle coordinates to the three primitive matching-derived triangles:
[
t_A=\frac{AD/K_A}{EF/K_A+BC/K_A},\quad
t_B=\frac{BD/K_B}{EG/K_B+AC/K_B},\quad
t_C=\frac{CD/K_C}{FG/K_C+AB/K_C}.
]
Their product has squareclass
[
[t_At_Bt_C]=[N],\qquad N=\operatorname{sf}(ABCD/2)
]
(M-13/M-76).

The later balanced-prime analysis finds an odd prime (p) dividing an ordinary physical atom and a normalized face hypotenuse, yet (p\nmid N). It remains visible in one normalized matching leg and three of the nine primitive hypotenuses (M-153/M-164).

This suggests the cross-era question:

> **Question.** Does such a balanced prime merely disappear from the *product* (t_At_Bt_C), or is it already absent valuation-by-valuation from each of the three half-angle coordinates?

**Answer:** it is absent valuation-by-valuation: all three (t_A,t_B,t_C) are (p)-adic units. The prime is nevertheless visible in the hypotenuse and leg coordinates of the underlying triangles. This is a precise separation between the half-angle/Kummer coordinates and the later hypotenuse network.

## 2. Balanced-prime data

Use the M-153/M-154/M-164 balanced stratum, with odd (p) and
[
p\mid U_2W_1,qquad p\nmid U_1V_1V_2.
]
Write
[
\rho=v_p(U_2)=v_p(A)=v_p(B)>0,qquad
\alpha=v_p(W_1)=v_p(x_E)>0,
]
where
[
x_E=\frac{E}{v q_C},\quad x_F=\frac{F}{u q_B},\quad
x_G=\frac{G}{e q_A}.
]
M-164 gives
[
v_p(C)=v_p(D)=0,quad
v_p(v)=\rho,quad
v_p(q_Aq_Bq_C)=v_p(u e)=0,
]
and
[
v_p(x_E,x_F,x_G)=(\alpha,0,0).
]
The three matching-triangle normalizers are
[
K_A=uvq_Bq_C,quad K_B=veq_Aq_C,quad K_C=ueq_Aq_B,
]
so
[
v_p(K_A)=v_p(K_B)=\rho,qquad v_p(K_C)=0.
]

The derived triangles are
[
T_A=(AD/K_A,BC/K_A,h_A),quad
T_B=(BD/K_B,AC/K_B,h_B),quad
T_C=(CD/K_C,AB/K_C,h_C),
]
where (h_A=x_Ex_F, h_B=x_Ex_G, h_C=x_Fx_G).

Their six normalized-leg valuations and three matching-hypotenuse valuations are therefore
[
(0,0,0,0,0,2\rho),qquad
(v_p(h_A),v_p(h_B),v_p(h_C))=(\alpha,\alpha,0).
]
This agrees with M-164's full nine-hypotenuse signature: (F_C,h_A,h_B) have valuation \(\alpha\), while the other six hypotenuses are (p)-units.

## 3. Proof that each half-angle coordinate is a unit

By definition,
[
t_A=\frac{AD/K_A}{h_A+BC/K_A},quad
t_B=\frac{BD/K_B}{h_B+AC/K_B},quad
t_C=\frac{CD/K_C}{h_C+AB/K_C}.
]

The numerator valuations are
[
v_p(AD/K_A)=\rho+0-\rho=0,
]
[
v_p(BD/K_B)=\rho+0-\rho=0,qquad
v_p(CD/K_C)=0+0-0=0.
]

For the denominators, use the six-leg and nine-hypotenuse valuations above:
- (v_p(h_A)=\alpha>0), but (v_p(BC/K_A)=\rho-\rho=0). Hence (v_p(h_A+BC/K_A)=0).
- (v_p(h_B)=\alpha>0), but (v_p(AC/K_B)=\rho-\rho=0). Hence (v_p(h_B+AC/K_B)=0).
- (v_p(h_C)=0), while (v_p(AB/K_C)=2\rho>0). Hence (v_p(h_C+AB/K_C)=0).

In each sum exactly one summand is a (p)-adic unit and the other is divisible by (p), so no cancellation can raise the valuation. Therefore
[
oxed{v_p(t_A)=v_p(t_B)=v_p(t_C)=0.}
]

This is stronger than the product-squareclass statement: the balanced prime is not merely canceled in ([t_At_Bt_C]); none of the three half-angle coordinates has positive or negative (p)-adic valuation.

Also
[
v_p(ABCD/2)=2\rho,
]
so (p\nmid N), consistently with M-164. The identity ([t_At_Bt_C]=[N]) is thus compatible with the stronger coordinatewise unit statement.

## 4. What this does—and does not—say about the elliptic points

The half-angle equations are
[
N\eta_i^2=t_i(1-t_i^2).
]
Since (p\nmid N) and each (t_i) is a (p)-adic unit, this balanced-prime profile does not enter the valuations of the (t_i) through a numerator or denominator. It can still affect their unit residues, and the equation can still carry information through (1-t_i^2) and the ordinates \(\eta_i\). Thus “invisible” here means **valuation-invisible in the three abscissas**, not invisible to the full elliptic points or to every local unit character.

The contrast with M-164 is exact:
- the six normalized matching legs see (p^{2\rho}) in the single coordinate (AB/K_C);
- the nine-hypotenuse network sees (p^\alpha) in exactly (F_C,h_A,h_B);
- all three half-angle abscissas (t_A,t_B,t_C) have valuation zero.

This explains why the (N_{\rm odd})-based star decoder and the congruent-number half-angle squareclass do not detect the balanced valuation, even though later geometric networks do.

## 5. Literature check

The literature search located the established congruent-number/elliptic-curve reformulation:
- Paulsen–West, *On perfect cuboids and CN-elliptic curves* (Houston J. Math. 48 (2022), 227–240), identifies the three derived-triangle angles with a common congruent number and gives the associated elliptic-curve configuration. [Journal contents and abstract](https://math.uh.edu/~hjm/Vol48-2.html).
- Asiryan, *On the Rank Condition for Perfect Cuboids* (arXiv:2610.10643), studies the positive three-point configuration on the congruent-number curve and proves the rank-at-least-two condition. [arXiv](https://arxiv.org/abs/2610.10643).
- Peschmann, *Exponent-one blockers and a Mordell-Weil construction of Euler bricks* (arXiv:2605.00573), supplies the master-tuple norm and separate space-diagonal square condition. [arXiv](https://arxiv.org/abs/2605.00573).

The inspected material supplies the half-angle coordinates, common congruent-number class, and master-tuple prime framework. It does **not** state the balanced-prime hypothesis (p\mid U_2W_1), (p\nmid U_1V_1V_2) as a criterion forcing (v_p(t_A)=v_p(t_B)=v_p(t_C)=0), nor the comparison with the M-164 leg/hypotenuse signature. The answer above is an internal hand deduction from those exact coordinate definitions and M-164's valuation table. This is a targeted literature check, not an absolute priority claim.

## 6. Disposition

- **Mathematical status:** proved conditional local identity, by direct valuation calculation.
- **Repository status:** cross-era crosswalk only; no new M-number and no duplicate of M-164.
- **Novelty:** candidate-new explanatory synthesis relative to the inspected sources, not a claim that the half-angle formula itself is new.
- **No-go claims:** none. The result does not exclude balanced primes globally, establish their realization on a perfect cuboid, prove E1, or prove perfect-cuboid nonexistence.

The remaining useful question is global: can the unit residues of the three half-angle points be coupled to the signed secondary-Euclid channel from M-154/M-156, even though their valuations are all zero? The present valuation calculation alone cannot answer that.
