# Explicit specialization of Peschmann's genus-five T4 cover at s=4

**Date:** 2026-12-12  
**Status:** exact elliptic curve, rational order-four point, branch divisor, and a free involution giving a genus-three quotient. The identification of that quotient with the original genus-three curve C_A is not yet proved here.

## 1. The specialized elliptic curve

Peschmann's genus-three family is
\[
C_A:\quad w^2=\lambda^8+A\lambda^4+1,\qquad A=2-4c^2,
\]
where
\[
c=\frac{s^4-6s^2+1}{(1+s^2)^2}.
\]
At s=4,
\[
c=\frac{161}{289},\qquad A=2-4c^2=\frac{63358}{83521}.
\]
The distinguished elliptic quotient is
\[
E_A:\quad y^2=(x+A)(x-2)(x+2)
=x^3+Ax^2-4x-4A.
\]
Write its rational two-torsion points as
\[
T_1=(-A,0),\quad T_2=(2,0),\quad T_3=(-2,0).
\]

## 2. The rational order-four point and a labeling correction

A rational point halving T_2 is
\[
\boxed{T_4=\left(\frac{1538}{289},\frac{1015680}{83521}\right).}
\]
The tangent slope at T_4 is
\[
m_2=\frac{3x(T_4)^2+2A x(T_4)-4}{2y(T_4)}
=\frac{1058}{289},
\]
and the duplication formula gives
\[
2T_4=(2,0)=T_2.
\]
Thus T_4 has exact order four.

This also identifies a labeling inconsistency in the proof of Theorem 5.4(c) of arXiv:2604.09328v1. That proof says to take 2T_4=T_1 and then uses generators T_4,T_2. In this family T_1 is not divisible by 2 over Q: the halving criterion would require
\[
(-A)-2=-(A+2)
\]
to be a rational square, which is impossible since A+2>0. The rational order-four point instead doubles to T_2; T_3 is the independent two-torsion generator, and T_1=T_2+T_3. The divisor-parity argument may be repairable with this relabeling, but the displayed translation table in the paper does not apply as written to the actual rational order-four point in this model. This observation does not by itself disprove the claimed nontriviality of the character.

## 3. An explicit equation for the T4 cover

Peschmann defines
\[
f(P)=\frac{2y(P)}{(x(P)-2)(x(P)+2)},\qquad
g(P)=\frac{f(P+T_4)}{f(P)}.
\]
The proposed genus-five curve is
\[
\boxed{C_{T_4}:\quad z^2=g(P),\quad P\in E_A.}
\]
For P=(x,y), put r=1538/289, s_4=1015680/83521 and
\[
m=\frac{y-s_4}{x-r},\qquad
x_+=m^2-A-x-r,\qquad
y_+=-y+m(x-x_+).
\]
Then P+T_4=(x_+,y_+), and the cover has the explicit function-field equation
\[
\boxed{
z^2=\frac{y_+(x^2-4)}{y(x_+^2-4)}.
}
\]
This is a compact rational model over Q; expanding the numerator and denominator produces unnecessarily large coefficients.

The divisor of f is
\[
\operatorname{div}(f)=(T_1)-(T_2)-(T_3)+(O).
\]
Since 2T_4=T_2 and T_1=T_2+T_3, the divisor of g is
\[
\begin{aligned}
\operatorname{div}(g)={}&(T_4+T_3)+(3T_4)-(T_4)-(3T_4+T_3)\\
&-(2T_4+T_3)+(2T_4)+(T_3)-(O).
\end{aligned}
\]
These are eight distinct rational points, each with odd coefficient. Thus the double cover is branched at eight points, and Riemann--Hurwitz gives genus five.

## 4. A free involution and a genus-three quotient

The translation formula for T_3 in Peschmann's Theorem 5.4 gives
\[
\frac{f(P+T_3)}{f(P)}=\frac{1}{f(P)^2}.
\]
Consequently
\[
g(P+T_3)=\frac{1}{g(P)}.
\]
Therefore
\[
\boxed{\sigma(P,z)=(P+T_3,z^{-1})}
\]
is an involution of C_{T_4}. It is fixed-point-free because translation by the nonzero point T_3 has no fixed points on E_A. Hence its quotient D has genus three:
\[
2g(C_{T_4})-2=2(2g(D)-2),\qquad 8=2(2g(D)-2),\qquad g(D)=3.
\]
The invariant z+z^{-1} satisfies
\[
(z+z^{-1})^2=g(P)+2+g(P)^{-1}.
\]
The right side is invariant under P\mapsto P+T_3 and descends to the 2-isogenous elliptic quotient E_A/\langle T_3\rangle. This is a concrete genus-three quotient of the very cover Peschmann proposes.

## 5. What this establishes and what remains

1. The genus-five cover in the discussion of arXiv:2604.09328v1 can be written explicitly over Q at s=4.
2. Its branch divisor is completely rational and supported on eight 4-torsion points.
3. It has a free involution with genus-three quotient. This gives a direct structural route to studying its Prym, rather than treating the four-dimensional Prym in the paper as an opaque abelian variety.
4. The quotient equation above has not yet been transformed into the standard model C_A. That identification, and an explicit comparison of its Prym with the split Prym in the existing s=4 calculation, are the next proof obligations. No Chabauty rank bound or rational-point exclusion for C_{T_4} is claimed here.

## References

- René Peschmann, *Quartic reductions and elliptic obstructions for perfect Euler bricks*, arXiv:2604.09328v1, especially §§4--6 and the discussion of the genus-five cover in §8: https://arxiv.org/abs/2604.09328
- Existing specialization calculations in this repository: `PESCHMANN_S4_HYPERELLIPTIC_MODEL_AND_SPLIT_PRYM_2026-12-12.md`.


## 6. Subsequent exact elliptic-rank resolution (2026-12-13)

The remaining elliptic factor E_A'' in the five-factor Jacobian decomposition has now been resolved by an exact PARI/GP 2-descent:
\[
\operatorname{rank}E_A''(\mathbb Q)=0.
\]
Together with the other four factor ranks 1,1,1,0, this gives
\[
\operatorname{rank}J(C_{T_4})(\mathbb Q)=3<5.
\]
Thus classical Chabauty is now available in principle for this genus-five curve. This does not yet compute C_{T_4}(Q), nor does it settle perfect-cuboid nonexistence. Full certificate and reproducible workflow:
[PESCHMANN_S4_EA_DOUBLE_PRIME_EXACT_RANK_2026-12-13.md](PESCHMANN_S4_EA_DOUBLE_PRIME_EXACT_RANK_2026-12-13.md).
