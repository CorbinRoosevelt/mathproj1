# The s=4 Prym splits as a product of two explicit elliptic curves

**Date:** 2026-12-12  
**Status:** explicit hyperelliptic model and Prym decomposition, plus a certified non-torsion point on one elliptic factor. This does not yet determine the rational points on the genus-five curve.

## 1. Hyperelliptic model of the genus-three quotient

Let
\[
c=\frac{161}{289},\qquad \lambda=c^2.
\]
The genus-three quotient is
\[
D:\quad t^4=\frac{4(u-4\lambda)}{u(u-4)}.
\]
Put \(h=1/t\). Then
\[
h^4=\frac{u(u-4)}{4(u-4\lambda)},
\qquad
u^2-4(1+h^4)u+16\lambda h^4=0.
\]
Set
\[
y=\frac{u-2(1+h^4)}2.
\]
The quadratic discriminant gives
\[
\boxed{
D:\quad y^2=(1+h^4)^2-4\lambda h^4
=(h^4+2ch^2+1)(h^4-2ch^2+1).
}
\tag{1}
\]
The octic is squarefree: each quartic factor is squarefree, and their difference is \(4ch^2\), while neither vanishes at \(h=0\). Thus (1) is a genus-three hyperelliptic model.

## 2. The genus-five cover is the fibre product of two elliptic curves

Define
\[
F_+(h)=h^4+2ch^2+1,\qquad
F_-(h)=h^4-2ch^2+1.
\]
Adjoin
\[
\alpha^2=F_+(h),\qquad \beta^2=F_-(h).
\]
Then \(y=\alpha\beta\), and
\[
q=\alpha+\beta
\]
satisfies
\[
q^2=F_++F_-+2\alpha\beta
=2(1+h^4+y)=u.
\]
Since \(t=1/h\), this recovers the original genus-five equation
\[
t^4=\frac{4(q^2-4\lambda)}{q^2(q^2-4)}.
\]

Conversely, in the original function field set
\[
y=\frac{q^2-2(1+h^4)}2.
\]
The relation (1) implies
\[
q^2-4y=\frac{16c^2h^4}{q^2}.
\]
Therefore
\[
\alpha=\frac12\left(q+\frac{4ch^2}{q}\right),\qquad
\beta=\frac12\left(q-\frac{4ch^2}{q}\right)
\]
satisfy \(\alpha+\beta=q\), \(\alpha\beta=y\), and \(\alpha^2=F_+\), \(\beta^2=F_-\). This proves equality of the function fields, not merely a map in one direction.

The cover involution \(q\mapsto-q\) is \((\alpha,\beta)\mapsto(-\alpha,-\beta)\). The two intermediate quotients are the genus-one curves
\[
E_+:\quad \alpha^2=h^4+2ch^2+1,
\qquad
E_-:\quad \beta^2=h^4-2ch^2+1.
\]
Each has a rational point at \(h=0\), with ordinate \(1\), and hence is an elliptic curve.

## 3. The Prym is the product

Bruin's Proposition 2.2 in *The arithmetic of Prym varieties in genus 3* states that for a hyperelliptic curve \(y^2=f_1(x)f_2(x)\), with both factors of even degree, the Prym of the associated unramified double cover \(y_1^2=f_1,\ y_2^2=f_2\) is the product
\(\operatorname{Jac}(y_1^2=f_1)\times\operatorname{Jac}(y_2^2=f_2)\).

Applying this to (1) gives an isomorphism over \(\mathbb Q\):
\[
\boxed{\operatorname{Prym}(C/D)\simeq E_+\times E_-.}
\]
Thus the Prym surface splits over the ground field into two elliptic factors; it is not an unknown simple abelian surface in this specialization.

## 4. Weierstrass models

For \(z^2=h^4+a h^2+1\), put
\[
x=\frac{z+1}{h^2},\qquad y_1=h(x^2-1).
\]
Then \(y_1^2=(x^2-1)(2x+a)\). After \(X=2x,\ Y=2y_1\), the two factors become
\[
E_+:\quad Y^2=(X^2-4)(X+2c),
\]
\[
E_-:\quad Y^2=(X^2-4)(X-2c).
\]
Scaling \(X=U/289,\ Y=V/4913\) yields integral models
\[
\boxed{E_+:\quad V^2=(U-578)(U+578)(U+322),}
\]
\[
\boxed{E_-:\quad V^2=(U-578)(U+578)(U-322).}
\]
After \(X\mapsto-X\), these are quadratic twists by \(-1\) of one another.

The points arising from \(h=1\) are
\[
P_+=(1598,65280)\in E_+(\mathbb Q),\qquad
P_-=(1122,27200)\in E_-(\mathbb Q).
\]
Direct doubling gives \(2P_+=(578,0)\) and \(2P_-=(578,0)\); these particular points have order four.

## 5. A non-torsion point on \(E_+\)

At \(h=11/3\),
\[
F_+(11/3)=\frac{4605316}{23409}
=\left(\frac{2146}{153}\right)^2.
\]
The quartic-to-Weierstrass map gives
\[
\boxed{P=(646,8976)\in E_+(\mathbb Q).}
\]
The curve has good reduction at \(11,13,19\), and direct counts give
\[
\#E_+(\mathbb F_{11})=16,\qquad
\#E_+(\mathbb F_{13})=16.
\]
Hence the rational torsion subgroup has order dividing 16: prime-to-11 torsion injects at 11, and 11-primary torsion injects at 13 and is trivial.

Modulo 19, \(P=(0,8)\), and its successive multiples are
\[
\begin{array}{c|c}
n&nP\\
1&(0,8)\\
2&(17,3)\\
3&(14,14)\\
4&(12,14)\\
5&(13,14)\\
6&(8,0)\\
7&(13,5)\\
8&(12,5)\\
9&(14,5)\\
10&(17,16)\\
11&(0,11)\\
12&O.
\end{array}
\]
Thus the reduction has exact order 12. Since rational torsion has order dividing 16 and reduction at 19 is injective on it, \(P\) is non-torsion. In particular,
\[
\operatorname{rank}E_+(\mathbb Q)\ge1,\qquad
\operatorname{rank}\operatorname{Prym}(C/D)(\mathbb Q)\ge1.
\]

At the same \(h=11/3\),
\[
F_-(11/3)=\frac{3904000}{23409},
\]
which is not a rational square: the numerator has 61-adic valuation one. So this non-torsion point on one factor does not give a rational point on the genus-five fibre product.

## 6. What this does and does not settle

The Prym decomposition is explicit, and one elliptic factor has positive rank. Rational points on the genus-five curve, however, require the **same** \(h\in\mathbb Q\) to make both \(F_+(h)\) and \(F_-(h)\) squares. The rank of either elliptic factor alone does not solve that simultaneous-square problem. No claim is made that \(E_-\) has rank zero or that the only rational points on the genus-five curve are the degenerate ones.
