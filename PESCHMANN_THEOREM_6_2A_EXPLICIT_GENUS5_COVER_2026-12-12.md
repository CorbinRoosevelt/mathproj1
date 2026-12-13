# Explicit genus-5 cover for square values on the δ₃=1 stratum

**Date:** 2026-12-12  
**Status:** exact birational correspondence on the non-degenerate locus; genus computed by Riemann–Hurwitz. This is a reduction, not a proof that the curve has no rational points.

## 1. Derivation

Let
\[
E_A:y^2=(x+A)(x-2)(x+2),\qquad A=2-4c^2,
\]
where \(c\) comes from a coprime opposite-parity Euclid pair. Under the literal descent definition, \(\delta_3=1\) is equivalent to
\[
x+2=q^2,\qquad q\in\mathbb Q.
\]
Suppose also that \(f(P)=t^2\) with \(t\in\mathbb Q^*\), where
\[
f(P)=\frac{2y}{(x-2)(x+2)}.
\]
Squaring and using the curve equation gives
\[
t^4=\frac{4(x+A)}{x^2-4}.
\]
Substituting \(x=q^2-2\) and \(A=2-4c^2\) yields
\[
\boxed{\quad
t^4=\frac{4(q^2-4c^2)}{q^2(q^2-4)}.
\quad}\tag{1}
\]

Conversely, any rational solution \((q,t)\) of (1), with
\[
q(q^2-4)(q^2-4c^2)t\ne0,
\]
gives a rational point on \(E_A\) by
\[
x=q^2-2,\qquad y=\frac{t^2(x^2-4)}2.
\]
Indeed, equation (1) is exactly the identity needed to verify
\(y^2=(x+A)(x^2-4)\), and the reconstructed point has
\(x+2=q^2\) and \(f(P)=t^2\). Thus (1) parametrizes exactly the non-degenerate rational square-value points on the \(\delta_3=1\) stratum, with the sign of \(y\) selected by \(f(P)>0\).

## 2. Genus calculation

Consider the degree-four Kummer extension
\[
\mathbb Q(q,t)/\mathbb Q(q),\qquad
t^4=F(q):=\frac{4(q^2-4c^2)}{q^2(q^2-4)}.
\]
For the admissible Euclid parameters, \(c\ne0\) and \(c^2\ne1\), so the branch points are distinct.

The orders of \(F\) are:
- order \(+1\) at \(q=2c,-2c\);
- order \(-2\) at \(q=0\);
- order \(-1\) at \(q=2,-2\);
- order \(+2\) at \(q=\infty\).

For a Kummer cover \(t^4=F(q)\), a place where \(\operatorname{ord}(F)=n\) has ramification index
\(4/\gcd(4,n)\), with total contribution over that place
\(4-\gcd(4,n)\). Therefore the four order-odd branch places contribute
\(4\cdot3=12\), while the two order-two places contribute
\(2\cdot2=4\). Total ramification is 16.

Riemann–Hurwitz gives
\[
2g-2=4(-2)+16=8,
\qquad\boxed{g=5.}
\]

The smooth projective normalization of (1) is therefore a genus-5 curve.

## 3. Its genus-one quotient

Set
\[
W=\frac{t^2q}{2}.
\]
Equation (1) becomes
\[
\boxed{W^2(q^2-4)=q^2-4c^2.}\tag{2}
\]
For generic admissible \(c\), (2) is a smooth curve of bidegree \((2,2)\) in
\(\mathbb P^1_q\times\mathbb P^1_W\), hence has genus one.

The genus-5 curve (1) is the double cover of (2) obtained by imposing the additional square condition
\[
\frac{2W}{q}=t^2.
\]
This identifies precisely where the extra arithmetic difficulty lies: rational points on the genus-one quotient do not suffice; the indicated rational function must itself be a rational square.

## 4. The 2-adic sieve

For coprime opposite-parity \(a,b\),
\[
c=\frac{a^4-6a^2b^2+b^4}{(a^2+b^2)^2}
\]
is a 2-adic unit. The 2-adic argument in the companion note proves that every rational point on (1) must satisfy
\[
v_2(q)\equiv1\pmod2,
\qquad
v_2(q^2)=v_2(x+2)\equiv2\pmod4.
\]
This is a local necessary condition on the genus-5 rational points.

## 5. Mathematical status

This gives an explicit genus-5 model for the square-value obstruction and a local sieve. It does **not** prove that the genus-5 curve has no rational points. A global argument (for example, a suitable descent, Chabauty method, or Mordell–Weil sieve) is still required for each relevant parameter.

The paper also discusses a genus-5 cover in §8, but its cover is specifically \(z^2=f(P+T_4)/f(P)\), intended to compare squareclasses at a 4-torsion translate. The curve (1) here is a different genus-5 cover: it encodes the simultaneous conditions \(\delta_3=1\) and \(f(P)\in\mathbb Q^{*2}\). The explicit equation and ramification calculation above are derived directly from those two conditions; this is not the same construction as the paper's \(C_{T_4}\).
