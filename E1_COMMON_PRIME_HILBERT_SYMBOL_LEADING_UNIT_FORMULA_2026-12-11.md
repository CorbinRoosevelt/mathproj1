# Common-prime Hilbert symbols from E1 leading units

**Date:** 2026-12-11  
**Claim:** M-186  
**Status:** exact local theorem, conditional on a hypothetical counterexample to Conjecture E1. It computes the rational-prime Hilbert product at every odd common prime p|NQ; M-187 then shows that the resulting global product cancels completely to the known mod-8 identity.

**Logical direction.** Conjecture E1 asserts that the normalized pair is not Pythagorean. This note assumes a hypothetical counterexample to Conjecture E1: a Master-Hit for which the normalized pair is Pythagorean, equivalently \(R/H\) and \(L/H\) are integer squares. Every local condition below is necessary for such a counterexample; none is being asserted as a consequence of Conjecture E1 itself.


## 1. Setup

Let K=Q(√2), ε=1+√2, and
\[
\alpha=V_1+W_1\sqrt2,\qquad
\theta=W_2-V_2\sqrt2,\qquad
\bar\theta=W_2+V_2\sqrt2,
\]
\[
Q=a^4+b^4,\quad N=V_2^2-U_2^2,\quad
H=q_Bq_C,\quad \gamma=\frac{\alpha}{\epsilon H}.
\]
Assume a hypothetical counterexample to Conjecture E1. Let p be an odd prime dividing both Q and N. Then p≡1 mod8, p∤H W1V2, and p splits in K. The norms are
\[
N_{K/Q}(\alpha)=-2Q,\qquad N_{K/Q}(\theta)=-N.
\]
Write
\[
s=v_p(Q),\qquad e=v_p(N).
\]
Exactly one prime ideal above p divides alpha, and exactly one divides theta. Since p divides exactly one of R,L, the two prime ideals coincide if p|R and are conjugate if p|L.

For an odd prime ideal \(\mathfrak p\) above p, use the standard local Hilbert symbol \((\ ,\ )_{\mathfrak p}\). The rational-prime contribution is the product over both primes above p.

## 2. Theorem (M-186): exact common-prime contribution

Under the hypothetical counterexample hypothesis,
\[
\boxed{
\prod_{\mathfrak p\mid p}(\gamma,\theta)_{\mathfrak p}
=
\begin{cases}
1,&p\mid R\text{ and }s<e,\\[2mm]
\left(\dfrac{H/W_1}{p}\right)^s,
   &p\mid R\text{ and }e\le s,\\[3mm]
\left(\dfrac{H/W_1}{p}\right)^s,
   &p\mid L.
\end{cases}}
\tag{1}
\]
In particular the contribution is always a quadratic character of the explicit rational unit H/W1, raised to the Q-valuation s. The exceptional orientation is p|R with s<e, where it is forced to be trivial.

**Uniform corollary.** In the first case \(p\mid R,\ s<e\), the leading-term rule gives \(v_p(R)=s\). Since the counterexample hypothesis makes \(R/H\) a square and p∤H, s is even. Therefore \((H/W_1|p)^s=1\) in this case too. Hence for every odd common prime,
\[
\boxed{\prod_{\mathfrak p\mid p}(\gamma,\theta)_{\mathfrak p}
=\left(\frac{H/W_1}{p}\right)^s.}
\tag{1b}
\]

### Proof: the p|R orientation

Let \(\mathfrak p\) be the prime above p dividing theta and alpha. In the completion \(K_{\mathfrak p}\simeq\mathbb Q_p\),
\[
v_{\mathfrak p}(\alpha)=s,\qquad
v_{\mathfrak p}(\theta)=e.
\]
The conjugate prime divides neither element, so its Hilbert symbol is 1 (both entries are units).

Put \(A=\alpha/p^s\) and \(T=\theta/p^e\), viewed in the local field as units. Since
\[
R=V_2\alpha+W_1\theta
\]
and the counterexample hypothesis makes R/H a square, the nonarchimedean leading-term rule gives:

- If s<e, then s is even and \(V_2A/H\) is a square unit. Hence
  \[
  \left(\frac{A/(\epsilon H)}p\right)
  =\left(\frac{V_2/\epsilon}{p}\right)=1.
  \]
  Here M-183's exact identity \((V_2/p)=(\epsilon/\mathfrak p)\) is used. The local Hilbert formula, together with even s, now gives \((\gamma,\theta)_{\mathfrak p}=1\).

- If e<s, then e is even and \(W_1T/H\) is a square unit, so \((T/p)=(H/W_1\,/p)\). Also
  \[
  L=W_1\bar\theta-V_2\alpha
  \]
  and alpha is divisible by \(\mathfrak p\); since L/H is a square unit, \((\bar\theta/p)=(H/W_1\,/p)\). The exact identity
  \[
  RL=2V_2^2Q-W_1^2N
  \]
  shows that the unit part of \(RL/p^e\) is \(-W_1^2(N/p^e)\). Both R/H and L/H are squares, so \((-N/p^e)\) is a square. But
  \[
  -N/p^e=(\theta/p^e)\bar\theta
  \]
  in the chosen p-adic embedding. Thus T and bar-theta have the same quadratic character, and
  \[
  (T/p)=(H/W_1\,/p).
  \]
  The Hilbert-symbol formula
  \[
  (x,y)_p=(-1/p)^{v(x)v(y)}
  (u_x/p)^{v(y)}(u_y/p)^{v(x)}
  \]
  now gives \((\gamma,\theta)_{\mathfrak p}=(H/W_1\,/p)^s\), since e is even and p≡1 mod4.

- If s=e, let \(t=v_p(R)\). the counterexample hypothesis makes t even. If s is even, the Hilbert symbol is 1, which equals \((H/W_1\,/p)^s\). If s is odd, t>s, so the two leading terms cancel:
  \[
  V_2A+W_1T\equiv0\pmod p.
  \]
  Therefore
  \[
  \left(\frac{A T}{\epsilon H}\middle/p\right)
  =\left(\frac{-W_1}{V_2\epsilon H}\middle/p\right)
  =\left(\frac{H/W_1}{p}\right),
  \]
  again using \((V_2/p)=(\epsilon/\mathfrak p)\), \((-1/p)=1\), and the fact that a unit and its inverse have the same Legendre symbol. The Hilbert formula with equal valuations s gives \((\gamma,\theta)_{\mathfrak p}=(H/W_1\,/p)^s\).

This proves the first two lines of (1).

### Proof: the p|L orientation

Let \(\mathfrak p\mid(\theta)\) and \(\bar{\mathfrak p}\mid(\bar\theta)\). In this orientation alpha is a unit at \(\mathfrak p\) and has valuation s at \(\bar{\mathfrak p}\).

At \(\mathfrak p\), theta has valuation e and
\[
R=V_2\alpha+W_1\theta\equiv V_2\alpha\pmod{\mathfrak p}.
\]
Since R/H is a square, M-183's identity \((V_2/p)=(\epsilon/\mathfrak p)\) gives that gamma is a square unit there. Thus \((\gamma,\theta)_{\mathfrak p}=1\).

At \(\bar{\mathfrak p}\), gamma has valuation s while theta is a unit. The same identity for R gives
\[
R\equiv W_1\theta\pmod{\bar{\mathfrak p}},
\]
so the counterexample hypothesis forces \((\theta/\bar{\mathfrak p})=(H/W_1\,/p)\). Hence
\[
(\gamma,\theta)_{\bar{\mathfrak p}}=(H/W_1\,/p)^s.
\]
This proves the last line and the theorem. \(\square\)

## 3. Global implication and remaining issue

M-184's coprime-stratum calculation has no common-prime terms. M-186 supplies the exact missing odd-prime factors. Their product over p|gcd(N,Q) is
\[
\prod_{\substack{p\mid NQ\\p\mid Q}}
\left(\frac{H/W_1}{p}\right)^{s_p\,\mathbf 1_{\mathcal C}(p)},
\]
where \(\mathcal C\) consists of every p|L and those p|R for which \(v_p(N)\le v_p(Q)\). The p|R, \(v_p(Q)<v_p(N)\) terms are 1.

M-187 performs the global assembly: after the dyadic and q|H terms are included, the full product cancels to the known mod-8 identity. The apparent exceptional correction is termwise trivial by the local valuation parity. No E1 proof is claimed.
