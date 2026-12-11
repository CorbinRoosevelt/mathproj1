# Excluding signed unit-coefficient 2-torsion relations

**Date:** 2026-12-09  
**Status:** proved for coefficients \(\pm1\); does not cover arbitrary odd coefficients.

Let \(Q_i=(t_i,\eta_i)\) be a positive cuboid configuration on
\[
D_N:\quad N\eta^2=t(1-t^2),\qquad
0<t_i<1,\quad t_1t_2+t_1t_3+t_2t_3=1,
\]
with \(N\) positive squarefree. Consider the positive-coordinate isomorphism
\[
F(t,\eta)=\left(N\frac{1+t}{1-t},\frac{2N^2\eta}{(1-t)^2}\right)
\]
to \(E_N:y^2=x^3-N^2x\).

## Theorem

There are no signs \(\sigma_i\in\{\pm1\}\) and no \(T_0\in E_N[2]\) for which
\[
\sigma_1F(Q_1)+\sigma_2F(Q_2)+\sigma_3F(Q_3)=T_0.
\]

### Translation to \(D_N\)

Asiryan's standard isomorphism is \(G(t,\eta)=(-Nt,N^2\eta)\). Direct addition shows
\[
F(Q)=U_E-G(Q),\qquad U_E=(-N,0).
\]
Because \(\sigma_1+\sigma_2+\sigma_3\) is odd, a signed relation in the theorem is equivalent, under \(G\), to
\[
\sigma_1Q_1+\sigma_2Q_2+\sigma_3Q_3=R
\]
for some \(R\in D_N[2]\). As \(T_0\) varies, \(R\) runs through all four rational 2-torsion points
\[
O,\quad S=(0,0),\quad T=(-1,0),\quad U=(1,0).
\]
We exclude each target.

## 1. Target \(S=(0,0)\)

Asiryan, *On the Rank Condition for Perfect Cuboids*, Lemma 1, proves that every signed sum of the three points of a positive cuboid configuration differs from \(S\). This excludes this case directly.

## 2. Target \(O\)

If three signed points sum to \(O\), their three signed points lie on a line \(\eta=at+b\). Substitution into \(N\eta^2=t-t^3\) gives a cubic with roots \(t_1,t_2,t_3\):
\[
t^3+Na^2t^2+(2Nab-1)t+Nb^2=0.
\]
Its root product is \(-Nb^2\le0\), contradicting \(t_1t_2t_3>0\). If \(b=0\), the product is zero, also impossible.

## 3. Target \(T=(-1,0)\)

The divisor relation for a signed sum equal to \(T\) gives a function in \(L(2O+T)\), whose basis is
\[
1,\quad t,\quad \frac{\eta}{t+1}.
\]
It has the form \(f=\alpha t+\beta+\gamma\eta/(t+1)\), with \(\alpha\gamma\ne0\); otherwise its pole degree is less than three. At each zero,
\[
\eta=-\frac{(t+1)(\alpha t+\beta)}{\gamma}.
\]
Substitution in \(D_N\) and cancellation of \(t+1\) gives
\[
(t+1)(\alpha t+\beta)^2-\frac{\gamma^2}{N}t(1-t)=0.
\]
The three \(t_i\) are the roots of this cubic. Its leading coefficient is \(\alpha^2\), while its constant coefficient is \(\beta^2\). Hence
\[
t_1t_2t_3=-\frac{\beta^2}{\alpha^2}\le0,
\]
again impossible.

## 4. Target \(U=(1,0)\)

The divisor relation gives a function in \(L(2O+U)\), with basis
\[
1,\quad t,\quad \frac{\eta}{t-1}.
\]
Write \(f=\alpha t+\beta+\gamma\eta/(t-1)\), where \(\alpha\gamma\ne0\). Its zeros satisfy
\[
(t-1)(\alpha t+\beta)^2+\frac{\gamma^2}{N}t(t+1)=0.
\]
Put \(u=\beta/\alpha\) and \(v=\gamma^2/(N\alpha^2)\). The cubic with roots \(t_1,t_2,t_3\) has elementary symmetric functions
\[
s_1=1-2u-v,\quad s_2=u^2-2u+v,\quad s_3=u^2.
\]
Compatibility says \(s_2=1\), so
\[
v=1-u^2+2u,\qquad s_1=u^2-4u,\qquad s_3=u^2.
\]
For each root \(t=t_i\), set \(x=-u\). Its cubic equation becomes
\[
(t^2+1)x^2+4t^2x-t(t^2+1)=0.
\]
Since \(x\in\mathbb Q\), the discriminant is a rational square, yielding
\[
z^2=t(t^2+1)^2+4t^4
=t^5+4t^4+2t^3+t,\qquad z\in\mathbb Q.
\]

### Local lemma: each \(t_i\) is a rational square

Let \(p\) be any prime and \(e=v_p(t)\).

- If \(e>0\), then \(t^4+4t^3+2t^2+1\) is a \(p\)-adic unit (including at \(p=2\)). Thus \(2v_p(z)=e\), so \(e\) is even.
- If \(e<0\), write the right side as
  \[
  t^5\left(1+\frac4t+\frac2{t^2}+\frac1{t^4}\right).
  \]
  The parenthesized factor is a \(p\)-adic unit. At \(p=2\), the three nonconstant terms have valuations at least \(3,3,4\). Hence \(2v_p(z)=5e\), so \(e\) is even.
- If \(e=0\), the valuation is already even.

All rational prime valuations of \(t\) are even. Since \(t>0\), it is a rational square. This applies to each root, so \(t_i\in\mathbb Q^{\times2}\).

The original curve equations now imply
\[
[1-t_i^2]=[N]\quad\text{in }\mathbb Q^\times/\mathbb Q^{\times2}.
\]
If an odd prime \(p\mid N\), then \(v_p(1-t_i^2)\) is odd. This forces \(v_p(t_i)=0\) and \(t_i^2\equiv1\pmod p\). Therefore \(t_i\equiv\epsilon_i\pmod p\) with \(\epsilon_i=\pm1\). Compatibility becomes
\[
1\equiv\epsilon_1\epsilon_2+
\epsilon_1\epsilon_3+
\epsilon_2\epsilon_3\pmod p.
\]
The right side is either \(3\) or \(-1\), neither congruent to \(1\) modulo an odd prime. Thus \(N\) has no odd prime divisor, so \(N=1\) or \(2\).

Both 1 and 2 are non-congruent numbers, whereas a positive cuboid configuration forces \(\operatorname{rank}E_N(\mathbb Q)\ge2\) by Asiryan's rank theorem. This contradiction excludes the \(U\) target.

## Consequence and scope

All four 2-torsion targets are excluded. In particular, a positive cuboid configuration cannot satisfy
\[
\pm P_1\pm P_2\pm P_3\in E_N[2]
\]
in the positive-coordinate model.

This is a genuine exclusion of the unit-coefficient relation, not merely a Kummer parity condition. It does **not** exclude a primitive relation with odd coefficients of absolute value greater than one. For those, the division-polynomial preimages do not satisfy the original compatibility equation, so the cubic argument above cannot simply be reused.

## References

- V. Asiryan, *On the Rank Condition for Perfect Cuboids*, arXiv:2610.10643 (2026), Lemma 1 and Theorem 1: https://arxiv.org/abs/2610.10643
- W. Stein, *The Congruent Number Theorem*, lecture notes (the non-congruence of 1 and 2): https://www.wstein.org/edu/fall05/168/notes/2005-10-17/168notes-2005-10-17.pdf
